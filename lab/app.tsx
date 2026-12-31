import { useState } from "react";
import { createRoot } from "react-dom/client";

export function Desk() {
	const [result, show] = useState("");
	const [busy, wait] = useState(false);
	return (
		<>
			<small>TRAINING / SYNTHETIC DATA</small>
			<h1>Support desk</h1>
			<form
				onSubmit={async (event) => {
					event.preventDefault();
					const data = new FormData(event.currentTarget);
					wait(true);
					show("Looking up ticket…");
					try {
						const response = await fetch("/tickets/" + data.get("ticket"), {
							signal: AbortSignal.timeout(10000),
							headers: { Authorization: "Bearer " + data.get("identity") },
						});
						const body = await response.json();
						show(
							response.ok
								? (body.citation ?? "No match") + " · " + body.draft
								: typeof body.detail === "string"
									? body.detail
									: "Check the ticket number.",
						);
					} catch {
						show("Service unavailable. Use manual review.");
					} finally {
						wait(false);
					}
				}}
			>
				<fieldset
					disabled={busy}
					style={{ border: 0, padding: 0 }}
					onChange={() => show("")}
				>
					<label>
						Demo identity
						<select name="identity">
							<option>north-demo</option>
							<option>south-demo</option>
						</select>
					</label>
					<label>
						Ticket number
						<input name="ticket" required pattern="[0-9]+" defaultValue="101" />
					</label>
					<button type="submit">Look up guidance</button>
				</fieldset>
			</form>
			<output aria-live="polite">{result}</output>
			<p>Human review required. No replies are sent.</p>
		</>
	);
}
const root = document.getElementById("root");
if (root) createRoot(root).render(<Desk />);
