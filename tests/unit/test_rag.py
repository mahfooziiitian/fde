import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("rag", ROOT / "examples/rag/rag.py")
rag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rag)
DATA = json.loads((ROOT / "evaluations/rag-cases.json").read_text())


def test_all_cases_pass():
    size = len(DATA["cases"])
    assert size and rag.evaluate() == {"passed": size, "total": size}


def test_wrong_text_fails_even_when_source_is_correct(monkeypatch):
    original = rag.answer
    monkeypatch.setattr(rag, "answer", lambda *args: {**original(*args), "answer": "wrong"})
    assert rag.evaluate()["passed"] == 0


def test_cites_and_abstains():
    docs = DATA["documents"]
    assert rag.answer("Who handles a chargeback dispute?", docs)["citation"] == "KB-2"
    result = rag.answer("shipping speed to Mars", docs)
    assert result["citation"] is None and "manual review" in result["answer"]
