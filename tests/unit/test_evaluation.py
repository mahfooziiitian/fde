import re
from pathlib import Path

import pytest

from lab import evaluation
from lab.service import snapshot


def test_benchmark():
    assert evaluation.handler({}, None)["passed"] == len(evaluation.cases())
    assert evaluation.retrieve("B", "printer jam") == ("B-26", "Ask the revision B packaging team.")


def test_model_can_only_defer(monkeypatch):
    monkeypatch.setattr(evaluation, "approve", lambda *_: False)
    assert evaluation.evaluate("stub")["passed"] == sum(
        c["expected"] is None for c in evaluation.cases()
    )


@pytest.mark.parametrize(
    "page,expected",
    [
        ("distributed-system-design", ["('review', 3)"] * 3),
        (
            "sql-and-data-engineering",
            [
                "('north', 101, 2, 'C1', 3)",
                "('north', 102, 1, 'C1', 3)",
                "('north', 103, 1, None, 3)",
                "('south', 101, 1, 'C1', 1)",
            ],
        ),
    ],
)
def test_tutorial(page, expected, capsys):
    text = Path(f"docs/tutorials/{page}.md").read_text()
    snippet = re.search(r"<<'PY'\n(.*?)\nPY\n", text, re.S)
    assert snippet
    exec(compile(snippet[1], page, "exec"), {})
    assert capsys.readouterr().out.splitlines() == expected


def test_missing_fixture(monkeypatch, tmp_path):
    monkeypatch.setattr("lab.service.ROOT", tmp_path)
    with pytest.raises(FileNotFoundError):
        snapshot()


@pytest.mark.parametrize("answer,accepted", [("A-12", True), ("B-26", False), ("invented", False)])
def test_local_model_protocol(monkeypatch, answer, accepted):
    from unittest.mock import MagicMock

    connection = MagicMock()
    response = connection.getresponse.return_value
    response.status = 200
    response.read.return_value = '{"response":"' + answer + '"}'
    monkeypatch.setattr(evaluation, "HTTPConnection", lambda *args, **kwargs: connection)
    assert evaluation.approve("stub", "printer jam", ("A-12", "guide")) is accepted
    connection.close.assert_called_once()
    response.status = 503
    with pytest.raises(RuntimeError):
        evaluation.approve("stub", "printer jam", ("A-12", "guide"))
