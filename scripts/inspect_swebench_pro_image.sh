#!/usr/bin/env bash
set -euo pipefail

IMG="$1"

docker run --rm --entrypoint /bin/bash "$IMG" -lc '
echo "=== /testbed ==="
ls -la /testbed 2>/dev/null || true

echo "=== /app ==="
ls -la /app 2>/dev/null | head -80 || true

echo "=== search repo markers ==="
find / -maxdepth 4 \( -name .git -o -name package.json -o -name pyproject.toml -o -name go.mod \) 2>/dev/null | head -100
'
