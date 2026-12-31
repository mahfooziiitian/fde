# Configuration

Settings and prerequisites for the support desk lab and its documentation.
The HTTP interface is in the [API contracts](api-contracts.md).

| Setting | Default | Scope |
| --- | --- | --- |
| DOCS_PORT | 8001 | Local docs preview |
| LAB_PORT | 18080 | Native or Compose host port |
| CI_PORT | 18081 | Isolated CI stack |
| LAB_MODEL | Unset | Native desk only. An installed Ollama model on loopback port 11434 can confirm or defer a candidate. |
| LAB_OUTAGE | 0 | Set to 1 to simulate missing knowledge |
| LAB_DB | In memory | Native server path to a dedicated lab SQLite file |
| LAB_IDENTITY_FILE | Unset | Native API path to a trusted JSON configuration |
| PYTEST_ARGS | Empty | Extra pytest arguments |

Use Python 3.11 or later in the 3.x series, uv, Bash and GNU Make. CI uses
Node 24. The Makefile falls back to a pinned Node distribution if npm is
absent. Docker Compose with support for `up --wait` is required for CI.
Native and Compose modes share a port by default.

See [Troubleshoot the development environment](../how-to-guides/troubleshoot-development-environment.md)
for port collisions and tool problems.
