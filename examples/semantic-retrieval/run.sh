#!/usr/bin/env bash
set -euo pipefail
container=$(docker run --rm --detach --network none --tmpfs /var/lib/postgresql/data -e POSTGRES_HOST_AUTH_METHOD=trust pgvector/pgvector:pg16)
trap 'docker stop "$container" >/dev/null' EXIT
for attempt in {1..45}; do
    if docker exec "$container" sh -c 'grep -q postgres /proc/1/comm && pg_isready -U postgres' >/dev/null; then
        docker exec -i "$container" psql -X -U postgres -v ON_ERROR_STOP=1 < "$(dirname "$0")/retrieve.sql"
        exit 0
    fi
    sleep 1
done
echo 'PostgreSQL did not become ready' >&2
exit 1
