"""One authorized lookup, one optional local model decision, no write tools."""

import json
import os
import re
from http.client import HTTPConnection, HTTPException
from time import monotonic
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    question: str = Field(min_length=1, max_length=500)


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    action: Literal["cite", "defer"]
    citation: str | None = None


class Assistance(BaseModel):
    citation: str | None
    draft: str
    route: Literal["rules", "model", "fallback", "review"]
    elapsed_ms: float
    review_required: Literal[True] = True


def decide(model: str, question: str, citation: str, draft: str) -> Decision:
    conn = HTTPConnection("127.0.0.1", 11434, timeout=4)
    try:
        prompt = json.dumps(
            {"request": question, "candidate": {"citation": citation, "text": draft}}
        )
        body = dict(
            model=model,
            stream=False,
            format=Decision.model_json_schema(),
            options={"temperature": 0, "num_predict": 64},
            system="Select cite with the exact supplied ID only if relevant. Otherwise defer.",
            prompt=prompt,
        )
        conn.request(
            "POST", "/api/generate", json.dumps(body), {"Content-Type": "application/json"}
        )
        response = conn.getresponse()
        if response.status != 200:
            raise OSError("Model unavailable")
        return Decision.model_validate_json(json.loads(response.read(65536))["response"])
    finally:
        conn.close()


def assist(question: str, topic: str, citation: str | None, draft: str) -> Assistance:
    start = monotonic()
    route: Literal["rules", "model", "fallback", "review"] = "review"
    words = set(re.findall("[a-z]+", question.lower()))
    aliases = {"refund", "refunds", "reimbursement"} if topic == "refund" else {topic}
    if (
        citation
        and words & aliases
        and not words & {"issue", "approve", "transfer", "send", "delete"}
    ):
        route = "rules"
        if model := os.getenv("LAB_MODEL"):
            try:
                decision = decide(model, question, citation, draft)
                route = (
                    "model"
                    if decision.action == "cite" and decision.citation == citation
                    else "review"
                )
            except (OSError, HTTPException):
                route = "fallback"
            except (KeyError, ValueError, TypeError):
                route = "review"
    return Assistance(
        citation=citation if route != "review" else None,
        draft=draft if route != "review" else "Manual review",
        route=route,
        elapsed_ms=round((monotonic() - start) * 1000, 2),
    )
