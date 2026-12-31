# End-to-end tests

- `test_desk_http.py` checks a running desk over HTTP. It is skipped unless
  `E2E_URL` is set. Run `make test-e2e` after `make lab-up`.
- The Chromium browser test is `lab/browser.spec.ts` (`npm --prefix lab run browser`),
  which `make ci` runs against an isolated Docker stack.
