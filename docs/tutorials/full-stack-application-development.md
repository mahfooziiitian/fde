# Test the React workflow

Start the [desk](end-to-end-customer-engagement.md). Open the browser network inspector. Trace the form in `lab/app.tsx` to the FastAPI handler and back to the live output.

1. Look up north 101. Confirm the request includes the demo identity and the result cites N-7.
2. Switch identities without submitting. The old result should disappear immediately. Submit again and confirm S-2.
3. Use keyboard navigation to try 102 as south. Confirm the error clears the previous draft. Repeat with the browser offline and verify manual handling remains possible.
4. Add the returned topic to successful results. Keep the source and review requirement visible. Rebuild with `npm --prefix lab run build` and reload.

Submit a before-and-after capture and a table for loading, success, no match, denied access and network failure. Ask a peer to find the escalation path unaided. A TypeScript build checks code, so record browser behavior separately.

## Background: building customer-facing interfaces

- **Model every state:** loading, success, empty, denied, error and offline each
  need a clear message and a next step; operators work under time pressure.
- **Clear stale results:** when the identity or input changes, remove the old
  result so users never act on another tenant's or ticket's answer.
- **Show provenance:** display the source, citation and review requirement next
  to generated text so users can judge trust.
- **Keep secrets and authorization on the server:** the browser may hold a
  session token, but access decisions are enforced by the API.
- **Accessibility:** support keyboard navigation, visible focus and readable
  error text; test with real users rather than relying on type checks.
- **Fit the environment:** match the customer's terminology and, where
  required, embed in tools they already use.

Common pitfalls: hiding failures behind spinners, optimistic display of drafts
as final answers, and testing only the happy path.

Next, [package the service](cloud-infrastructure-and-devops.md).
