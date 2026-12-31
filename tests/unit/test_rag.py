import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("rag", ROOT / "examples/rag/rag.py")
rag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rag)
DATA = json.loads((ROOT / "evaluations/rag-cases.json").read_text())


def test_all_cases_pass():
    assert rag.evaluate() == {"passed": 5, "total": 5}


def test_cites_and_abstains():
    docs = DATA["documents"]
    assert rag.answer("Who handles a chargeback dispute?", docs)["citation"] == "KB-2"
    result = rag.answer("shipping speed to Mars", docs)
    assert result["citation"] is None and "manual review" in result["answer"]
