"""Read-only synthetic desk. Demo identities are public fixtures."""

import csv
import json
import logging
import os
import sqlite3
from collections import Counter
from collections.abc import Awaitable, Callable, Iterable, Mapping
from contextlib import closing
from pathlib import Path
from time import monotonic
from typing import Annotated
from uuid import uuid4

import jwt
from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi import Path as PathParam
from fastapi.responses import FileResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field

from lab.assistant import Assistance, Question, assist
from lab.outcomes import Outcome, summarize

ROOT = Path(__file__).parent
TENANTS = {"north-demo": "north", "south-demo": "south"}
app = FastAPI()
bearer = HTTPBearer()
log = logging.getLogger("uvicorn.error")
counts: Counter[int] = Counter()
MAX_ID = 2**63 - 1


class Guidance(BaseModel):
    topic: str
    citation: str | None
    draft: str
    review_required: bool = True


def ingest(db: sqlite3.Connection, rows: Iterable[Mapping[str, object]]) -> None:
    """Apply one batch, recording rejected rows and committed changes atomically."""
    with db:
        for row in rows:
            tenant, account, topic = (row.get(k) for k in ("tenant", "account", "topic"))
            try:
                ticket, version = (int(str(row[k])) for k in ("ticket", "version"))
                if (
                    tenant not in TENANTS.values()
                    or not isinstance(account, str)
                    or not account.strip()
                    or not isinstance(topic, str)
                    or not topic.strip()
                    or not 0 < ticket <= MAX_ID
                    or not 0 < version <= MAX_ID
                ):
                    raise ValueError
            except (KeyError, ValueError):
                db.execute(
                    "INSERT OR IGNORE INTO quarantine VALUES (?,?)",
                    ("invalid", json.dumps(dict(row), sort_keys=True)),
                )
                continue
            event = dict(
                tenant=tenant, ticket=ticket, account=account, topic=topic, version=version
            )
            previous = db.execute(
                "SELECT account,topic FROM tickets WHERE tenant=? AND ticket=? AND version=?",
                (tenant, ticket, version),
            ).fetchone()
            if previous and previous != (account, topic.strip().lower()):
                db.execute(
                    "INSERT OR IGNORE INTO quarantine VALUES (?,?)",
                    ("conflict", json.dumps(event, sort_keys=True)),
                )
                continue
            change = db.execute(
                """
                INSERT INTO tickets VALUES (:tenant,:ticket,:account,lower(trim(:topic)),:version)
                ON CONFLICT(tenant,ticket) DO UPDATE SET
                account=excluded.account, topic=excluded.topic, version=excluded.version
                WHERE excluded.version > tickets.version
            """,
                event,
            )
            if change.rowcount:
                db.execute(
                    "INSERT INTO outbox(tenant,ticket,version) VALUES (?,?,?)",
                    (tenant, ticket, version),
                )


def snapshot(path: str = ":memory:") -> sqlite3.Connection:
    db = sqlite3.connect(path)
    try:
        version = db.execute("PRAGMA user_version").fetchone()[0]
        if version == 1:
            return db
        if version != 0:
            raise ValueError("Unsupported lab database version")
        db.executescript("""
            BEGIN IMMEDIATE;
            CREATE TABLE IF NOT EXISTS crm(tenant TEXT, account TEXT, PRIMARY KEY(tenant,account));
            INSERT OR IGNORE INTO crm VALUES ('north','C1'),('south','C1');
            CREATE TABLE IF NOT EXISTS tickets(tenant TEXT, ticket INTEGER, account TEXT,
                topic TEXT, version INTEGER, PRIMARY KEY(tenant,ticket));
            CREATE TABLE IF NOT EXISTS articles(tenant TEXT, topic TEXT, citation TEXT,
                draft TEXT, PRIMARY KEY(tenant,topic));
            INSERT OR IGNORE INTO articles VALUES
                ('north','refund','N-7','Ask for the receipt before review.'),
                ('south','refund','S-2','Route to the regional desk.');
            CREATE TABLE IF NOT EXISTS quarantine(reason TEXT,payload TEXT,UNIQUE(reason,payload));
            CREATE TABLE IF NOT EXISTS outbox(tenant TEXT,ticket INTEGER,version INTEGER,
                delivered INTEGER DEFAULT 0,PRIMARY KEY(tenant,ticket,version));
            COMMIT;
        """)
        if db.execute("PRAGMA user_version").fetchone()[0] == 0:
            with (ROOT / "events.csv").open(newline="") as stream:
                ingest(db, csv.DictReader(stream))
            db.execute("PRAGMA user_version=1")
        return db
    except Exception:
        db.close()
        raise


@app.middleware("http")
async def observe(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    start = monotonic()
    trace = uuid4().hex
    response = await call_next(request)
    response.headers["X-Request-ID"] = trace
    if request.url.path.startswith("/tickets/"):
        counts[response.status_code] += 1
        log.info(
            json.dumps(
                dict(
                    request_id=trace,
                    status=response.status_code,
                    elapsed_ms=round(1000 * (monotonic() - start), 2),
                )
            )
        )
    return response


@app.get("/metrics")
async def metrics() -> dict[int, int]:
    return dict(counts)


@app.get("/ready")
def ready() -> dict[str, bool]:
    if os.getenv("LAB_OUTAGE") == "1" or not (ROOT / "dist/app.js").is_file():
        raise HTTPException(503, "Desk unavailable")
    with closing(snapshot(os.getenv("LAB_DB", ":memory:"))) as db:
        if not db.execute("SELECT 1 FROM articles LIMIT 1").fetchone():
            raise HTTPException(503, "Knowledge unavailable")
    return {"ready": True}


class IdentityConfig(BaseModel):
    issuer: str = Field(min_length=1)
    audience: str = Field(min_length=1)
    public_key: str = Field(min_length=1)
    readers: dict[str, str]


def resolve_tenant(token: str) -> str:
    path = os.getenv("LAB_IDENTITY_FILE")
    if path is None:
        tenant = TENANTS.get(token)
        if not tenant:
            raise HTTPException(401, "Unknown demo identity")
        return tenant
    try:
        config = IdentityConfig.model_validate_json(Path(path).read_bytes())
        claims = jwt.decode(
            token,
            config.public_key,
            algorithms=["RS256"],
            audience=config.audience,
            issuer=config.issuer,
            options={"require": ["exp", "iss", "aud", "sub"]},
        )
    except jwt.InvalidTokenError as exc:
        raise HTTPException(401, "Invalid access token") from exc
    except (ValueError, OSError, jwt.InvalidKeyError) as exc:
        raise HTTPException(503, "Identity configuration unavailable") from exc
    tenant = config.readers.get(claims["sub"])
    if not tenant or tenant not in TENANTS.values():
        raise HTTPException(403, "Reader access required")
    return tenant


@app.get("/tickets/{ticket}")
def suggest(
    ticket: Annotated[int, PathParam(gt=0, le=MAX_ID)],
    auth: Annotated[HTTPAuthorizationCredentials, Depends(bearer)],
) -> Guidance:
    tenant = resolve_tenant(auth.credentials)
    with closing(snapshot(os.getenv("LAB_DB", ":memory:"))) as db:
        row = db.execute(
            """
            SELECT t.topic, a.citation, a.draft FROM tickets t
            JOIN crm c USING (tenant, account)
            LEFT JOIN articles a USING (tenant, topic)
            WHERE t.tenant = ? AND t.ticket = ?
        """,
            (tenant, ticket),
        ).fetchone()
    if not row:
        raise HTTPException(404, "No accessible ticket")
    if os.getenv("LAB_OUTAGE") == "1":
        log.warning("dependency=knowledge status=unavailable")
        raise HTTPException(503, "Knowledge offline. Use manual review.")
    topic, citation, draft = row
    return Guidance(topic=topic, citation=citation, draft=draft or "Manual review")


@app.get("/")
def home() -> FileResponse:
    return FileResponse(ROOT / "index.html")


@app.get("/app.js")
def script() -> FileResponse:
    return FileResponse(ROOT / "dist/app.js", media_type="text/javascript")


@app.post("/tickets/{ticket}/assist")
def ask(question: Question, guidance: Annotated[Guidance, Depends(suggest)]) -> Assistance:
    return assist(question.question, guidance.topic, guidance.citation, guidance.draft)


# Synthetic practice only. One latest operator outcome per region and ticket.
outcomes: dict[tuple[str, int], Outcome] = {}


@app.put("/tickets/{ticket}/outcome")
async def record_outcome(
    ticket: int,
    outcome: Outcome,
    guidance: Annotated[Guidance, Depends(suggest)],
    auth: Annotated[HTTPAuthorizationCredentials, Depends(bearer)],
) -> Outcome:
    if outcome.status == "completed" and guidance.citation is None:
        raise HTTPException(422, "A completion needs cited guidance")
    outcomes[resolve_tenant(auth.credentials), ticket] = outcome
    return outcome


@app.get("/pilot")
def pilot(
    auth: Annotated[HTTPAuthorizationCredentials, Depends(bearer)],
) -> dict[str, float | int | None]:
    tenant = resolve_tenant(auth.credentials)
    with closing(snapshot(os.getenv("LAB_DB", ":memory:"))) as db:
        eligible = db.execute(
            """SELECT ticket FROM tickets JOIN crm USING(tenant,account)
            WHERE tenant=?""",
            (tenant,),
        ).fetchall()
    rows = [
        value for (ticket,) in eligible if (value := outcomes.get((tenant, ticket))) is not None
    ]
    return summarize(len(eligible), rows)
