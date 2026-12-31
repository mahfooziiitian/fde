# Test regional retrieval with pgvector

Run `make vector-demo` with Docker available. The script starts a temporary
PostgreSQL instance with networking disabled and runs
`examples/semantic-retrieval/retrieve.sql`. It removes the container on exit.

The four coordinates represent refund, receipt, chargeback and account access.
These are hand-coded concept vectors. They make cosine similarity inspectable
without downloading an embedding model.

1. Compare “reimbursement proof” across regions. Only N-7 and S-2 are valid
   for their respective regions. A superseded north article is filtered out.
2. Inspect the remaining cases. The south dispute and ambiguous north query
   defer. North account login retrieves N-4.
3. Add another active north article with the same vector as N-7. The score
   margin should force deferral and break the expected citation assertion.
   Restore the fixture after recording the result.
4. Compare the [lexical baseline](build-rag-pipeline.md). For a larger pilot
   split source records into versioned chunks, replace the four coordinates
   with embeddings and rerank only authorized candidates. Re-test deleted
   records and hold out paraphrases before tuning thresholds.

Submit the five outcomes, the ambiguous failure and an explanation of
why the threshold cannot be transferred to a different embedding model.
