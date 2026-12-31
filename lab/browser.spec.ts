import { expect, test } from "@playwright/test";

test("regional guidance and manual review", async ({ page }) => {
	await page.goto(process.env.LAB_URL || "http://127.0.0.1:18080");
	const submit = page.getByRole("button", { name: "Look up guidance" });
	const result = page.getByRole("status");
	await submit.click();
	await expect(result).toContainText("N-7");
	await page.getByLabel("Demo identity").selectOption("south-demo");
	await expect(result).toBeEmpty();
	await submit.click();
	await expect(result).toContainText("S-2");
	await page.getByLabel("Ticket number").fill("102");
	await submit.click();
	await expect(result).toContainText("No accessible ticket");
	await page.getByLabel("Demo identity").selectOption("north-demo");
	await submit.click();
	await expect(result).toContainText("Manual review");
	await page.route("**/tickets/*", (route) => route.abort());
	await submit.click();
	await expect(result).toContainText("Service unavailable");
});

test("a free-text request stays inside the ticket scope", async ({ page }) => {
	await page.goto(process.env.LAB_URL || "http://127.0.0.1:18080");
	const input = page.getByLabel("Question (optional)");
	await input.fill("How do I request a refund?");
	await input.press("Enter");
	await expect(page.getByRole("status")).toContainText("N-7");
	await input.fill("Where is my package?");
	await input.press("Enter");
	await expect(page.getByRole("status")).toContainText("Manual review");
});
