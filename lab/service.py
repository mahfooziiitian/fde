"""Local, synthetic support desk. All identities are public fixtures."""

import csv
import logging
import os
import sqlite3
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.security import HTTPBearer

ROOT = Path(__file__).parent
TENANTS = {"north-demo": "north", "south-demo": "south"}
app = FastAPI()
bearer = HTTPBearer()
log = logging.getLogger("uvicorn.error")


def ingest(db, rows):
    with db:
        for row in rows:
            db.execute(
                """
                INSERT INTO tickets VALUES (:tenant,:ticket,:account,lower(trim(:topic)),:version)
                ON CONFLICT(tenant,ticket) DO UPDATE SET
                account=excluded.account, topic=excluded.topic, version=excluded.version
                WHERE excluded.version > tickets.version
            """,
                row,
            )


def snapshot():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE crm(tenant TEXT, account TEXT, PRIMARY KEY(tenant,account));
        INSERT INTO crm VALUES ('north','C1'),('south','C1');
        CREATE TABLE tickets(tenant TEXT, ticket INTEGER, account TEXT,
            topic TEXT, version INTEGER, PRIMARY KEY(tenant,ticket));
        CREATE TABLE articles(tenant TEXT, topic TEXT, citation TEXT, draft TEXT,
            PRIMARY KEY(tenant,topic));
        INSERT INTO articles VALUES
            ('north','refund','N-7','Ask for the receipt before review.'),
            ('south','refund','S-2','Route to the regional desk.');
    """)
    with (ROOT / "events.csv").open(newline="") as stream:
        ingest(db, csv.DictReader(stream))
    return db


@app.get("/tickets/{ticket}")
def suggest(ticket: int, auth=Depends(bearer)):
    tenant = TENANTS.get(auth.credentials)
    if not tenant:
        raise HTTPException(401, "Unknown demo identity")
    db = snapshot()
    try:
        row = db.execute(
            """
            SELECT t.topic, a.citation, a.draft FROM tickets t
            JOIN crm c USING (tenant, account)
            LEFT JOIN articles a USING (tenant, topic)
            WHERE t.tenant = ? AND t.ticket = ?
        """,
            (tenant, ticket),
        ).fetchone()
    finally:
        db.close()
    if not row:
        raise HTTPException(404, "No accessible ticket")
    if os.getenv("LAB_OUTAGE") == "1":
        log.warning("dependency=knowledge status=unavailable")
        raise HTTPException(503, "Knowledge offline. Use manual review.")
    topic, citation, draft = row
    return {
        "topic": topic,
        "citation": citation,
        "draft": draft or "Manual review",
        "review_required": True,
    }


@app.get("/")
def home():
    return FileResponse(ROOT / "index.html")


@app.get("/app.js")
def script():
    return FileResponse(ROOT / "dist/app.js", media_type="text/javascript")
