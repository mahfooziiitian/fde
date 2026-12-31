# Evaluations

Labeled datasets for evaluating retrieval and agent behavior. Use synthetic or
approved data only. Each case states the expected citation, or `null` when the
correct behavior is to abstain. Add a case before changing a ranking rule, and
keep an unseen set for a final check.

| File | Used by |
| --- | --- |
| `rag-cases.json` | `examples/rag/rag.py` and `tests/unit/test_rag.py` |

The manufacturing revision cases are in `lab/evaluation.py` (`make evaluate`).
