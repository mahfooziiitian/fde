# Build an AI evaluation harness

Two packaging lines share a printer. Operators sometimes receive a guide for
the wrong revision. The lead asks whether automatic routing would help. Agree
to stop if a lookup crosses revisions. Use synthetic requests and keep all
operator decisions manual.

## Run a baseline

Run `make evaluate` from the repository root. Inspect the seven cases in
`evaluations/revision-cases.json`. Record the revision, query, expected ID, returned ID
and total duration. An exact citation or a correct deferral counts as a pass.

| Scenario | Expected |
| --- | --- |
| A, printer jam | A-12 |
| B, label printer | B-26 |
| A, scanner error | A-33 |
| B, scanner error | Manual review |
| Unknown revision, ambiguous match or one word | Manual review for all three |

The retriever filters by revision, counts unique matching words and needs
at least two matches with a unique winner. Try “printer stuck” on revision
A. The baseline misses the synonym. Add a labeled case before changing the
ranking rule. Keep an unseen phrase for a final check.

## Compare an optional model

With an [existing local model](local-inference-and-open-models.md) served
by Ollama, set MODEL to its installed name. Run
`uv run --locked python -m lab.evaluation --model "$MODEL"`.
The model may confirm the retrieved ID or defer. The approved text remains
fixed. This limits what a generated response can change. A model service
error stops the benchmark. A wrong answer exits with a nonzero status.

Compare correct citations, unnecessary deferrals, cross-revision errors and
elapsed time. Save the model name and revision with each run. Explain why a
model applied after retrieval cannot recover the missing synonym.

## Example handoff

**Decision:** keep the offline lookup in a supervised pilot. The baseline
returns three correct citations and four correct deferrals. Seven curated
cases cannot estimate field accuracy. The operations lead should label new
queries from both lines before expansion.

**Recovery:** revert the ranking change, run the original seven cases and
verify the B scanner query still defers. Escalate any cross-revision result
to the knowledge owner. Deliver a private comparison table and a
[scored handoff](../reference/fde-assessment-rubric.md).
