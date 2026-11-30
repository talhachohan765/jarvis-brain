#!/bin/sh
# Hermes brain start script (Render free tier).
# - Seeds config.yaml (Google Gemini model; key comes from env, never here).
# - If HERMES_DASHBOARD_PASSWORD is set: set the dashboard password hash and
#   serve the real Hermes dashboard on $PORT (public bind needs auth).
# - If not set yet: serve a small status page on $PORT so Render stays live
#   and Boss can see what to set next. No key is ever invented here.
# - If GEMINI_API_KEY is set: also start the messaging gateway in background.
set -e
HERMES=/opt/hermes/.venv/bin/hermes

if [ ! -f "$HOME/.hermes/config.yaml" ]; then
  mkdir -p "$HOME/.hermes" "$HOME/.hermes/logs"
  cp /opt/hermes-brain/config.yaml "$HOME/.hermes/config.yaml"
fi

if [ -n "$GEMINI_API_KEY" ]; then
  "$HERMES" gateway run > "$HOME/.hermes/logs/gateway-render.log" 2>&1 &
fi

if [ -n "$HERMES_DASHBOARD_PASSWORD" ]; then
  printf '%s' "$HERMES_DASHBOARD_PASSWORD" | "$HERMES" dashboard password --password-stdin || true
  exec "$HERMES" dashboard --host 0.0.0.0 --port "${PORT:-10000}" --skip-build --no-open
else
  exec python3 /opt/hermes-brain/status_server.py
fi
