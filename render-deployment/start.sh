#!/bin/sh
set -eu

echo "[Render] Starting GhostCorp Vault API..."

python3 -u /app/vault/server.py &

VAULT_PID=$!

sleep 2

if ! kill -0 "$VAULT_PID" 2>/dev/null; then
    echo "[Render] Vault API failed to start."
    exit 1
fi

echo "[Render] Vault API process started."
echo "[Render] Starting Nginx on port 10000..."

exec nginx -g "daemon off;"
