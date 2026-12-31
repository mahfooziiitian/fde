# Package and release the desk

Stop the native server first. With Docker Compose available, inspect `lab/Dockerfile` and `lab/compose.yaml`. The build copies the UI bundle into a Python runtime and binds the host port to loopback.

```bash
docker compose -f lab/compose.yaml config -q
docker compose -f lab/compose.yaml up --build --wait
curl -fsS -H 'Authorization: Bearer north-demo' http://127.0.0.1:18080/tickets/101
docker compose -f lab/compose.yaml down
```

Expect N-7. Recreate the stack and repeat. Save the image ID, response and teardown output. Compare these steps with `.github/workflows/support-lab.yml`. Introduce a failing assertion locally and identify the first CI step that would block release.

For a cloud design, map the container to managed compute, a private database, an identity provider and a log sink. Draw ingress and egress paths. Estimate monthly cost for one idle replica and peak demand. Document the previous image digest and the rollback owner. Keep this deployment local until the [release checks](../reference/production-readiness-checklist.md) pass.

Next, [simulate an incident](production-observability-and-sre.md).
