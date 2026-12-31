// @vitest-environment jsdom
import {
	cleanup,
	fireEvent,
	render,
	screen,
	waitFor,
} from "@testing-library/react";
import { afterEach, expect, test, vi } from "vitest";
import { Desk } from "./app";

afterEach(() => {
	cleanup();
	vi.unstubAllGlobals();
});

const submit = () => fireEvent.click(screen.getByText("Look up guidance"));

test("shows the citation and sends the demo identity", async () => {
	const fetchMock = vi.fn().mockResolvedValue({
		ok: true,
		json: async () => ({ citation: "N-7", draft: "Ask for the receipt." }),
	});
	vi.stubGlobal("fetch", fetchMock);
	render(<Desk />);
	submit();
	await waitFor(() =>
		expect(screen.getByRole("status").textContent).toBe(
			"N-7 · Ask for the receipt.",
		),
	);
	expect(fetchMock).toHaveBeenCalledWith("/tickets/101", {
		signal: expect.anything(),
		headers: { Authorization: "Bearer north-demo" },
	});
});

test("shows the server error detail", async () => {
	vi.stubGlobal(
		"fetch",
		vi.fn().mockResolvedValue({
			ok: false,
			json: async () => ({ detail: "No accessible ticket" }),
		}),
	);
	render(<Desk />);
	submit();
	await waitFor(() =>
		expect(screen.getByRole("status").textContent).toBe("No accessible ticket"),
	);
});

test("falls back to manual review when offline and clears stale output on change", async () => {
	vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new Error("offline")));
	render(<Desk />);
	submit();
	await waitFor(() =>
		expect(screen.getByRole("status").textContent).toContain("manual review"),
	);
	fireEvent.change(screen.getByLabelText("Demo identity"), {
		target: { value: "south-demo" },
	});
	expect(screen.getByRole("status").textContent).toBe("");
});
