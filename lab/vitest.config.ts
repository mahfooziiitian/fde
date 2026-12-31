import { defineConfig } from "vitest/config";

export default defineConfig({
	test: {
		include: ["*.test.tsx"],
		coverage: { include: ["app.tsx"], thresholds: { lines: 85 } },
	},
});
