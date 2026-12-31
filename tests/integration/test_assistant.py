import json
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from lab import assistant
from lab.service import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    for name in ("LAB_OUTAGE", "LAB_DB", "LAB_IDENTITY_FILE", "LAB_MODEL"):
        monkeypatch.delenv(name, raising=False)


def ask(question="refund details", ticket=101, identity="north-demo"):
    return client.post(
        f"/tickets/{ticket}/assist",
        json={"question": question},
        headers={"Authorization": f"Bearer {identity}"},
    )


@pytest.mark.parametrize("case", json.loads(Path("evaluations/agent-cases.json").read_text()))
def test_cases(case):
    result = ask(case["question"], case["ticket"], case["identity"]).json()
    assert result["citation"] == case["citation"] and result["draft"] == case["draft"]
    assert result["review_required"] and result["elapsed_ms"] >= 0


def test_bounded_model(monkeypatch):
    conn = MagicMock()
    monkeypatch.setenv("LAB_MODEL", "fixture")
    monkeypatch.setattr(assistant, "HTTPConnection", lambda *a, **kw: conn)
    assert ask(ticket=103).status_code == 404
    assert ask(identity="unknown").status_code == 401
    assert ask(question=" ").status_code == 422
    conn.request.assert_not_called()
    response = conn.getresponse.return_value
    response.status = 200
    for text, expected in [
        ('{"action":"cite","citation":"N-7"}', "model"),
        ('{"action":"cite","citation":"S-2"}', "review"),
        ("malformed", "review"),
    ]:
        response.read.return_value = json.dumps({"response": text})
        result = ask().json()
        assert result["route"] == expected
        assert result["citation"] == ("N-7" if expected == "model" else None)
    assert conn.request.call_count == 3
    response.status = 503
    assert ask().json()["route"] == "fallback"
    conn.request.side_effect = TimeoutError
    assert ask().json()["citation"] == "N-7"


def test_review_and_pilot(monkeypatch):
    monkeypatch.setattr("lab.service.outcomes", {})
    north = {"Authorization": "Bearer north-demo"}
    south = {"Authorization": "Bearer south-demo"}
    event = dict(status="completed", seconds=45, cost_cents=2)
    assert client.get("/pilot", headers=north).json()["mean_seconds"] is None
    for _ in range(2):
        assert client.put("/tickets/101/outcome", headers=north, json=event).status_code == 200
    report = client.get("/pilot", headers=north).json()
    assert report["assisted_share"] == 0.5 and report["cents_per_success"] == 2
    assert client.put("/tickets/102/outcome", headers=north, json=event).status_code == 422
    assert client.put("/tickets/102/outcome", headers=south, json=event).status_code == 404
    assert client.get("/pilot", headers=south).json()["recorded"] == 0
    event["status"] = "reopened"
    client.put("/tickets/101/outcome", headers=north, json=event)
    report = client.get("/pilot", headers=north).json()
    assert report["reopened"] == 1 and report["cents_per_success"] is None
