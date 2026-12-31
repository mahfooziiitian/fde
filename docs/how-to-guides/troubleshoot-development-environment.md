# Troubleshoot the development environment

Restore a working local setup for the docs and the support desk lab.
Settings are listed in the [configuration reference](../reference/configuration.md).

1. Run `make install` and `make lab-install` from the repository root.
   If uv reports a different active environment, deactivate that environment
   and rerun. Use Node 24 if a locally installed npm reports engine errors.
2. Run `make check`. If the UI bundle is missing, run `make lab-build`.
   After changing Node versions run `npm --prefix lab ci` to reinstall packages.
3. For a port collision start `make lab-up LAB_PORT=18082`, then use
   `make lab-smoke LAB_PORT=18082`. Run docs separately with
   `make docs-serve DOCS_PORT=9000`. Set CI_PORT for CI conflicts.
4. If the container fails, run `make lab-ps` and `make lab-logs`.
   Compare the homepage and /ready. During `make lab-outage` an unhealthy
   container is intentional. Run `make lab-up` and repeat the smoke check.
5. For unexpected 401 responses, check whether signed mode is enabled.
   For stale records, check LAB_DB. Keep the old file and use a new path
   for a clean rehearsal.
