"""Record two synthetic operator decisions, then simulate rework."""

import json
import os
from http.client import HTTPConnection
from typing import Any


def request(method: str, path: str, body: dict[str, object] | None = None) -> dict[str, Any]:
    conn = HTTPConnection("127.0.0.1", int(os.environ.get("LAB_PORT", "18080")), timeout=10)
    try:
        conn.request(
            method,
            path,
            json.dumps(body) if body else None,
            {"Authorization": "Bearer north-demo", "Content-Type": "application/json"},
        )
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(response.status)
        data: dict[str, Any] = json.loads(response.read())
        return data
    finally:
        conn.close()


if __name__ == "__main__":
    for ticket, status, duration in [
        (101, "completed", 50),
        (102, "escalated", 90),
        (101, "reopened", 130),
    ]:
        request(
            "PUT", f"/tickets/{ticket}/outcome", dict(status=status, seconds=duration, cost_cents=2)
        )
        print(json.dumps(request("GET", "/pilot")))
