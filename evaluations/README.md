# Evaluations

Labeled datasets for evaluating retrieval and agent behavior. Use synthetic or
approved data only. Each case states the expected citation, or `null` when the
correct behavior is to abstain. Add a case before changing a ranking rule, and
keep an unseen set for a final check.

| File | Used by |
| --- | --- |
| `rag-cases.json` | `examples/rag/rag.py` and `tests/unit/test_rag.py` |

The manufacturing revision cases are in `evaluations/revision-cases.json` (`make evaluate`).

The desk cases in `agent-cases.json` pair regional identities with expected drafts
and citations. The integration tests also inject malformed model output and a timeout.
