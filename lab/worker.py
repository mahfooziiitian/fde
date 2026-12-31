"""Copy durable change notices to a synthetic downstream inbox."""

import argparse
import sqlite3
from contextlib import closing

from lab.service import snapshot


def deliver(source: sqlite3.Connection, sink: sqlite3.Connection, interrupt: bool = False) -> int:
    sink.execute("""CREATE TABLE IF NOT EXISTS inbox(
        tenant TEXT,ticket INTEGER,version INTEGER,PRIMARY KEY(tenant,ticket,version))""")
    sent = 0
    events = source.execute(
        "SELECT tenant,ticket,version FROM outbox WHERE delivered=0 ORDER BY rowid"
    ).fetchall()
    for event in events:
        with sink:
            sent += sink.execute("INSERT OR IGNORE INTO inbox VALUES (?,?,?)", event).rowcount
        if interrupt:
            raise InterruptedError("Committed to inbox before acknowledgement")
        with source:
            source.execute(
                "UPDATE outbox SET delivered=1 WHERE tenant=? AND ticket=? AND version=?", event
            )
    return sent


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("sink")
    parser.add_argument("--interrupt", action="store_true")
    args = parser.parse_args()
    with closing(snapshot(args.source)) as source, closing(sqlite3.connect(args.sink)) as sink:
        print("New inbox rows:", deliver(source, sink, args.interrupt))
