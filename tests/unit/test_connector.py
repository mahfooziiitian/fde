import csv
import json
from contextlib import closing

import pytest

from lab.connector import sync_tickets
from lab.service import ROOT, snapshot


def test_overlapping_pages_resume_after_timeout(tmp_path):
    with (ROOT / "events.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    path = str(tmp_path / "backfill.sqlite")
    attempts = []
    delays = []

    def offline(cursor, timeout):
        attempts.append(cursor)
        assert timeout == 5
        if cursor == "second":
            raise TimeoutError
        return json.dumps({"records": rows[:4], "next_cursor": "second"}).encode()

    with closing(snapshot(path)) as db:
        with db:
            db.execute("DELETE FROM tickets")
            db.execute("DELETE FROM outbox")
        with pytest.raises(TimeoutError):
            sync_tickets(db, offline, delays.append)
        assert attempts == ["start", "second", "second", "second"]
        assert delays == [0.25, 0.5]
        assert db.execute("SELECT count(*) FROM tickets").fetchone() == (2,)

    def recovered(cursor, timeout):
        assert cursor == "second"
        return json.dumps({"records": rows[3:], "next_cursor": None}).encode()

    with closing(snapshot(path)) as db, closing(snapshot()) as reference:
        assert sync_tickets(db, recovered) == 1
        assert sync_tickets(db, recovered) == 0
        for table in ("tickets", "outbox"):
            query = f"SELECT * FROM {table} ORDER BY tenant,ticket,version"
            assert db.execute(query).fetchall() == reference.execute(query).fetchall()


def test_cursor_cycle():
    with closing(snapshot()) as db, pytest.raises(ValueError, match="Repeated"):
        sync_tickets(db, lambda *_: b'{"records":[],"next_cursor":"start"}')
