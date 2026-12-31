# Release and roll back the lab

For a broken local setup, see
[Troubleshoot the development environment](troubleshoot-development-environment.md).

## Release and rollback

Record the commit, lockfile changes and expected fixture results in
CHANGELOG.md. Run `make ci` with Docker available. It builds the site and UI,
checks both regions in a temporary stack, runs Chromium, injects a knowledge
outage and verifies recovery. The stack is removed on exit. The separate
Pages workflow also checks links before publishing.

For a release candidate, record the image digest and previous working commit.
Stop expansion on an incorrect citation, access regression or failed recovery.
Restore the prior image and compatible SQLite backup together. Recheck both
regions and a denied ticket before reopening the pilot. Record the rollback
duration, incident owner and next decision in the handoff.
