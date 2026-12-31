"""Minimal retrieval-augmented answer baseline: retrieve, cite, or abstain.

Lexical retrieval keeps the example dependency-free. Replace `retrieve` with a
vector search when you need semantic matching, and keep the same cases.
"""

import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "evaluations" / "rag-cases.json"
STOPWORDS = {"the", "a", "an", "to", "of", "do", "i", "is", "what", "who", "where", "for", "in"}
MIN_OVERLAP = 2


def tokens(text: str) -> set[str]:
    return set(re.findall("[a-z]+", text.lower())) - STOPWORDS


def retrieve(question: str, documents: list[dict[str, str]]) -> dict[str, str] | None:
    """Return the best document, or None when evidence is weak or tied."""
    query = tokens(question)
    scored = sorted(
        ((len(query & tokens(d["title"] + " " + d["text"])), d["id"], d) for d in documents),
        key=lambda item: (-item[0], item[1]),
    )
    if not scored or scored[0][0] < MIN_OVERLAP:
        return None
    if len(scored) > 1 and scored[1][0] == scored[0][0]:
        return None
    return scored[0][2]


def answer(question: str, documents: list[dict[str, str]]) -> dict[str, str | None]:
    doc = retrieve(question, documents)
    if doc is None:
        return {"citation": None, "answer": "No supported answer. Use manual review."}
    return {"citation": doc["id"], "answer": doc["text"]}


def evaluate() -> dict[str, int]:
    data = json.loads(DATA.read_text())
    if not data["cases"]:
        raise ValueError("Empty retrieval suite")
    passed = sum(
        answer(case["question"], data["documents"])
        == {"citation": case["expected"], "answer": case["answer"]}
        for case in data["cases"]
    )
    return {"passed": passed, "total": len(data["cases"])}


if __name__ == "__main__":
    report = evaluate()
    print(json.dumps(report))
    sys.exit(int(report["passed"] != report["total"]))
