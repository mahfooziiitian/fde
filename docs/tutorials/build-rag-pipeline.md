# Build a RAG pipeline

Build a retrieval-augmented answer flow that cites its source or abstains.
The runnable baseline is [`examples/rag/rag.py`](https://github.com/mahfooziiitian/fde/blob/master/examples/rag/rag.py)
and its cases are in `evaluations/rag-cases.json`. All data is synthetic.

## 1. Run the baseline

```bash
uv run python examples/rag/rag.py
```

Expect `{"passed": 6, "total": 6}`. Three questions return a cited document.
An unsupported question, a one-word query and a tie all defer.

## 2. Read the pipeline

1. **Ingest:** documents have an ID, title and text. In a real engagement the
   source system owns them and you record freshness and permissions.
2. **Retrieve:** score overlap between the question and each document. Require
   at least two matching terms and a unique winner.
3. **Answer:** return the approved text and its ID. A generated answer may
   only use retrieved text.
4. **Abstain:** weak or tied evidence returns manual review instead of a guess.

## 3. Extend it

- Add a case to `rag-cases.json` first, for example a synonym such as
  "reimbursement". The lexical baseline should miss it.
- Replace `retrieve` with embeddings and a vector store (for example pgvector).
  Keep the cases and compare correct citations, wrong citations and abstentions.
- Add per-user filtering before ranking so that results respect permissions,
  as the [support desk](end-to-end-customer-engagement.md) does by tenant.
- Hold out an unseen set for the final comparison.

## Evidence

A table of baseline and changed results, the cases that regressed, and a note
on what the data cannot show. Then continue to the
[evaluation harness](build-ai-evaluation-harness.md).
