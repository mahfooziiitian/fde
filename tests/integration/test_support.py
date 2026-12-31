import csv
from contextlib import closing

import pytest
from fastapi.testclient import TestClient

from lab.service import ROOT, app, ingest, snapshot

client = TestClient(app)


@pytest.fixture(autouse=True)
def demo_environment(monkeypatch):
    for name in ("LAB_DB", "LAB_IDENTITY_FILE", "LAB_OUTAGE"):
        monkeypatch.delenv(name, raising=False)


def lookup(identity, ticket):
    return client.get(f"/tickets/{ticket}", headers={"Authorization": f"Bearer {identity}"})


@pytest.mark.parametrize(
    "identity,ticket,citation",
    [("north-demo", 101, "N-7"), ("south-demo", 101, "S-2"), ("north-demo", 102, None)],
)
def test_guidance(identity, ticket, citation):
    result = lookup(identity, ticket).json()
    assert result["citation"] == citation
    assert result["review_required"]
    if citation is None:
        assert result["draft"] == "Manual review"


def test_boundaries():
    assert client.get("/tickets/101").status_code == 401
    assert lookup("invalid", 101).status_code == 401
    assert lookup("south-demo", 102).status_code == 404
    assert lookup("north-demo", 103).status_code == 404


def test_replay():
    with closing(snapshot()) as db, (ROOT / "events.csv").open() as stream:
        query = "SELECT * FROM tickets ORDER BY tenant,ticket"
        before = db.execute(query).fetchall()
        assert len(before) == 4
        ingest(db, reversed(list(csv.DictReader(stream))))
        assert db.execute(query).fetchall() == before


def test_recovery(monkeypatch):
    monkeypatch.setenv("LAB_OUTAGE", "1")
    assert lookup("north-demo", 101).status_code == 503
    monkeypatch.delenv("LAB_OUTAGE")
    assert lookup("north-demo", 101).status_code == 200


def test_outage(monkeypatch):
    monkeypatch.setenv("LAB_OUTAGE", "1")
    response = lookup("north-demo", 101)
    assert response.status_code == 503
    assert "manual review" in response.json()["detail"].lower()
    assert lookup("invalid", 101).status_code == 401


def test_durable_batch(tmp_path):
    path = str(tmp_path / "desk.sqlite")
    event = dict(tenant="north", ticket=101, account="C1", topic=" Review ", version=3)
    with closing(snapshot(path)) as db:
        ingest(db, [event, event, {**event, "topic": "conflicting"}, {"version": "bad"}])
    with closing(snapshot(path)) as db:
        assert db.execute("SELECT topic FROM tickets WHERE version=3").fetchall() == [("review",)]
        assert db.execute("SELECT reason FROM quarantine ORDER BY reason").fetchall() == [
            ("conflict",),
            ("invalid",),
        ]
        assert db.execute("SELECT count(*) FROM outbox WHERE version=3").fetchone() == (1,)


def test_telemetry_and_readiness(monkeypatch):
    response = lookup("north-demo", 101)
    assert response.headers["x-request-id"]
    assert client.get("/metrics").json()["200"] >= 1
    assert lookup("north-demo", 0).status_code == 422
    monkeypatch.setenv("LAB_OUTAGE", "1")
    assert client.get("/ready").status_code == 503


def test_interrupted_delivery(tmp_path):
    import sqlite3

    from lab.worker import deliver

    path = str(tmp_path / "source.sqlite")
    with closing(sqlite3.connect(tmp_path / "sink.sqlite")) as sink:
        with closing(snapshot(path)) as db, pytest.raises(InterruptedError):
            deliver(db, sink, True)
        with closing(snapshot(path)) as db:
            assert deliver(db, sink) == 4
            assert deliver(db, sink) == 0
            assert sink.execute("SELECT count(*) FROM inbox").fetchone() == (5,)


def test_identity_lifecycle(tmp_path, monkeypatch):
    import json
    import time

    import jwt
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import rsa

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public = key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
    )
    config = dict(
        issuer="fixture", audience="desk", public_key=public.decode(), readers={"agent": "south"}
    )
    path = tmp_path / "identity.json"
    path.write_text(json.dumps(config))
    monkeypatch.setenv("LAB_IDENTITY_FILE", str(path))
    claims = dict(iss="fixture", aud="desk", sub="agent", exp=int(time.time()) + 300)
    token = jwt.encode(claims, key, algorithm="RS256")
    assert lookup(token, 101).json()["citation"] == "S-2"
    assert lookup("south-demo", 101).status_code == 401
    assert lookup(jwt.encode({**claims, "exp": 1}, key, algorithm="RS256"), 101).status_code == 401
    path.write_text(json.dumps({**config, "readers": {}}))
    assert lookup(token, 101).status_code == 403
    path.unlink()
    assert lookup(token, 101).status_code == 503
