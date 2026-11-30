# Hermes Agent brain for Render (free tier) — Docker runtime.
# Clones the Hermes Agent repo at build time (pinned commit) instead of
# vendoring 27,911 files into this repo. No keys in this image: the model
# key comes from the Render env var GEMINI_API_KEY (set later by Boss),
# the dashboard password from HERMES_DASHBOARD_PASSWORD.
# Base image MUST be Node >= 26: Hermes's dashboard web UI (pnpm) refuses
# Node 22 (ERR_PNPM_UNSUPPORTED_ENGINE, deploy dep-dc6odemq1p3s73dfo3q0).
# Tag python3.14-nodejs26 verified on Docker Hub 30 Nov 2026
# (last updated 2026-11-11, amd64 + arm64).
FROM nikolaik/python-nodejs:python3.14-nodejs26

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && apt-get install -y --no-install-recommends \
        git curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# uv + pnpm WITHOUT pip/npm global installs.
# The base image already ships both: its Dockerfile runs
# `pip install -U pip pipenv uv` and `npm install -g corepack`.
# (Deploys 1+2 died in <60s in the old `pip install uv` / `npm i -g pnpm`
# layer, so that layer is gone; fallbacks stay in case a tag lacks them.)
RUN (uv --version || pip install --break-system-packages --no-cache-dir uv) \
    && (pnpm --version || corepack prepare pnpm@latest --activate)

WORKDIR /opt/hermes
ARG HERMES_COMMIT=7822327987610a069bd091929874232c95fa4fbd
RUN git init -q . \
    && git remote add origin https://github.com/NousResearch/hermes-agent.git \
    && (git fetch -q --depth 1 origin ${HERMES_COMMIT} && git checkout -q ${HERMES_COMMIT}) \
       || (git fetch -q --depth 1 origin main && git checkout -q FETCH_HEAD) \
    && git rev-parse HEAD

# Locked Python deps (repo's own uv.lock; plain pip fails on a pillow pin)
RUN uv sync --frozen --no-dev

# Pre-build the dashboard web UI now (runtime on 512MB free tier must not build it)
RUN pnpm install --frozen-lockfile \
    && pnpm --dir web run build

COPY start.sh config.yaml status_server.py /opt/hermes-brain/
RUN chmod +x /opt/hermes-brain/start.sh

ENV PATH=/opt/hermes/.venv/bin:$PATH
CMD ["/opt/hermes-brain/start.sh"]
