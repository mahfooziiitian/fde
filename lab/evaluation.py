"""Offline manufacturing engagement. Optional local model selects approved text."""

import argparse
import json
import re
from http.client import HTTPConnection
from pathlib import Path
from time import monotonic

# Revision, article ID, searchable title and approved response.
ARTICLES = [
    ("A", "A-12", "label printer jam", "Consult the revision A label guide."),
    ("B", "B-26", "label printer jam", "Ask the revision B packaging team."),
    ("A", "A-33", "inventory scanner error", "Open the inventory support form."),
]


def cases() -> list[dict[str, str | None]]:
    root = Path(__file__).resolve().parent
    file = root / "revision-cases.json"
    if not file.is_file():
        file = root.parent / "evaluations" / file.name
    rows: list[dict[str, str | None]] = json.loads(file.read_text())
    if not rows:
        raise ValueError("Empty revision suite")
    return rows


def words(text: str) -> set[str]:
    return set(re.findall("[a-z]+", text.lower()))


def retrieve(revision: str, question: str) -> tuple[str, str] | None:
    # Apply the revision filter before ranking. Abstain on ties or weak evidence.
    ranked = sorted(
        (
            (len(words(question) & words(title)), key, answer)
            for rev, key, title, answer in ARTICLES
            if rev == revision
        ),
        reverse=True,
    )
    if not ranked or ranked[0][0] < 2 or (len(ranked) > 1 and ranked[1][0] == ranked[0][0]):
        return None
    return ranked[0][1], ranked[0][2]


def approve(model: str, question: str, article: tuple[str, str]) -> bool:
    conn = HTTPConnection("127.0.0.1", 11434, timeout=30)
    try:
        prompt = f"Return only the article ID if relevant, otherwise NONE. {question} {article}"
        conn.request(
            "POST",
            "/api/generate",
            json.dumps(dict(model=model, prompt=prompt, stream=False, options={"temperature": 0})),
            {"Content-Type": "application/json"},
        )
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(f"Local model returned {response.status}")
        return bool(json.loads(response.read())["response"].strip() == article[0])
    finally:
        conn.close()


def evaluate(model: str = "") -> dict[str, object]:
    start = monotonic()
    results = []
    for case in cases():
        rev, query, expected = case["revision"], case["query"], case["expected"]
        if not rev or not query:
            raise ValueError("Missing revision or question")
        article = retrieve(rev, query)
        if article and model and not approve(model, query, article):
            article = None
        actual = article[0] if article else None
        results.append(
            dict(
                revision=rev,
                query=query,
                expected=expected,
                actual=actual,
                draft=article[1] if article else "Manual review",
                passed=expected == actual,
            )
        )
    return {
        "cases": results,
        "passed": sum(bool(r["passed"]) for r in results),
        "total": len(results),
        "elapsed_ms": round((monotonic() - start) * 1000, 2),
    }


def handler(event: object, context: object) -> dict[str, object]:
    report = evaluate()
    if report["passed"] != report["total"]:
        raise RuntimeError("Revision benchmark failed")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="")
    report = evaluate(parser.parse_args().model)
    print(json.dumps(report, indent=2))
    raise SystemExit(int(report["passed"] != report["total"]))
