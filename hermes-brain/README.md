# hermes-brain — Hermes Agent as an always-on brain on Render (free tier)

Step 1 of the Hermes mobile-app plan: the brain lives on a server, the phone
app talks to it later (Jarvis pattern).

## What is here
- `Dockerfile` — builds Hermes Agent from the official repo (pinned commit
  `7822327`, MIT) with `uv sync --frozen --no-dev` (Python 3.14) and
  pre-builds the dashboard web UI (`pnpm --dir web run build`) so the 512 MB
  free-tier runtime never has to build it.
- `start.sh` — seeds `config.yaml`, starts the gateway only when
  `GEMINI_API_KEY` is set, serves the real dashboard when
  `HERMES_DASHBOARD_PASSWORD` is set, otherwise serves `status_server.py`.
- `config.yaml` — model `gemini-3.5-flash-lite`, provider `google`. No key.
- `status_server.py` — stdlib-only status page shown until the password is set.

## What Boss must add later (Render → hermes-brain → Environment)
- `HERMES_DASHBOARD_PASSWORD` — any password he chooses (dashboard login).
- `GEMINI_API_KEY` — his Google AI Studio key. Never in chat, never in git.

Then restart the service: the public URL becomes the real Hermes dashboard.
Telegram/WhatsApp gateway is step 2 (needs bot tokens — Boss's step later).
