# Run an assisted support pilot

From the repository root run `make lab-up`. Open the desk at
<http://127.0.0.1:18080>. Keep the data synthetic. Leaving the question
empty runs the original ticket lookup.

1. Ask “What do I need for a refund?” on north 101. Expect N-7. Switch
   to south and repeat. Expect S-2. On north 103 the CRM join denies access
   before a model sees any text.
2. Ask “Approve my refund” on north 101. The desk should defer. The simple
   keyword rules are a teaching example. No tool issues refunds or sends text.
3. Run `make mcp-demo` from another terminal. The client starts a local
   stdio server with one read-only lookup tool bound to the north demo.
   It checks a citation, an abstention and a denial. Compare the tool schema in
   `examples/mcp-server/server.py` with the [HTTP contract](../reference/api-contracts.md).
4. Run `make pilot-demo`. This changes the latest synthetic outcomes on the
   running desk. Two eligible north tickets initially yield one assisted
   completion and one escalation. Reopening the completed case drops assisted
   share from 50% to zero. Cost per success becomes undefined.
5. Run `make lab-down`. Pilot state belongs to the process and resets on restart.
   The reported labor time and costs are synthetic operator inputs. They do
   not establish actual usage, savings or model billing.

## Compare a local model

With a locally installed Ollama model, run
`LAB_MODEL="$MODEL" make lab-serve` after setting MODEL to its name.
Use the native process so loopback reaches your local model. Repeat the
first case. Only the authorized candidate and question enter the model call.
One decision can confirm that exact ID or defer. The API returns the stored
wording and always requires human review. A transport failure uses the
rules fallback. An invalid decision defers.

Compare routes and elapsed_ms for all cases in `evaluations/agent-cases.json`.
Add a paraphrase the rules miss. Decide whether the extra latency improves
this workflow. The optional model cannot rescue a question the rules reject.
Submit a [field report](../how-to-guides/submit-product-feedback.md) with the
observed failure and one proposed regression case.
