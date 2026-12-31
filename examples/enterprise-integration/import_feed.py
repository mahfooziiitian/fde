"""Serve the synthetic ticket export locally and import it over HTTP."""

import csv
import json
from contextlib import closing
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from lab.connector import sync_tickets
from lab.service import ROOT, snapshot


class Feed(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        with (ROOT / "events.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        data: dict[str, object]
        if self.path == "/start":
            data = dict(records=rows[:4], next_cursor="final")
        elif self.path == "/final":
            data = dict(records=rows[3:], next_cursor=None)
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())


def run() -> None:
    with HTTPServer(("127.0.0.1", 0), Feed) as server, closing(snapshot()) as db:

        def fetch(cursor: str, timeout: float) -> bytes:
            client = HTTPConnection("127.0.0.1", server.server_port, timeout=timeout)
            try:
                client.request("GET", "/" + cursor)
                response = client.getresponse()
                if response.status != 200:
                    raise RuntimeError(response.status)
                return response.read()
            finally:
                client.close()

        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            db.executescript("DELETE FROM tickets; DELETE FROM outbox;")
            pages = sync_tickets(db, fetch)
            tickets = db.execute("SELECT count(*) FROM tickets").fetchone()[0]
            notices = db.execute("SELECT count(*) FROM outbox").fetchone()[0]
            print(dict(pages=pages, tickets=tickets, notices=notices))
            assert (pages, tickets, notices) == (2, 4, 5)
            assert sync_tickets(db, fetch) == 0
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    run()
