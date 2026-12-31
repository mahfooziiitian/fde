import csv
from contextlib import closing

import pytest
from fastapi.testclient import TestClient

from lab.service import ROOT, app, ingest, snapshot

client = TestClient(app)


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
