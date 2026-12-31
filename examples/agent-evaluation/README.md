# Agent evaluation example

The offline benchmark is [`lab/evaluation.py`](../../lab/evaluation.py). Run it with:

```bash
make evaluate
```

It scores seven labeled cases (exact citation or correct deferral) and can
compare an optional local model that may only confirm or defer. Follow the
[evaluation harness tutorial](../../docs/tutorials/build-ai-evaluation-harness.md).
The retrieval-with-abstention pattern in [`examples/rag`](../rag/) uses cases
from [`evaluations/`](../../evaluations/).
