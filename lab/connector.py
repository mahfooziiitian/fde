"""Import a synthetic helpdesk feed with overlapping pages and bounded retries."""

import sqlite3
from collections.abc import Callable
from time import sleep

from pydantic import BaseModel

from lab.service import ingest


class Page(BaseModel):
    records: list[dict[str, object]]
    next_cursor: str | None


def sync_tickets(
    db: sqlite3.Connection,
    fetch: Callable[[str, float], bytes],
    pause: Callable[[float], None] = sleep,
) -> int:
    """One finite backfill. A NULL cursor means that the feed is complete."""
    db.execute("CREATE TABLE IF NOT EXISTS sync_state(id INTEGER PRIMARY KEY, cursor TEXT)")
    with db:
        db.execute("INSERT OR IGNORE INTO sync_state VALUES(1,'start')")
    cursor = db.execute("SELECT cursor FROM sync_state WHERE id=1").fetchone()[0]
    seen: set[str] = set()
    while cursor is not None:
        seen.add(cursor)
        for attempt in range(3):
            try:
                payload = fetch(cursor, 5.0)
                break
            except TimeoutError:
                if attempt == 2:
                    raise
                pause(0.25 * 2**attempt)
        page = Page.model_validate_json(payload)
        if page.next_cursor in seen:
            raise ValueError("Repeated pagination cursor")
        # Replay is safe if interrupted between data commit and cursor update.
        ingest(db, page.records)
        with db:
            db.execute("UPDATE sync_state SET cursor=? WHERE id=1", (page.next_cursor,))
        cursor = page.next_cursor
    return len(seen)
