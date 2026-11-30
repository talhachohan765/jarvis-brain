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

# pnpm is PINNED to 12.15.0 by the repo itself (pm/lock.json
# packages.pnpm.version). The root package.json `preinstall` guard reads
# that pin and refuses any other version (deploy dep-dc6olfom7kps738c7ps0
# failed at step [7/9] because the build ran pnpm 12.23.0 from
# `corepack prepare pnpm@latest`). The guard only checks
# npm_config_user_agent == "pnpm/12.15.0", so running the pinned pnpm
# satisfies it exactly. (The guard's suggested `source ./activate` was
# NOT used: activate runs hermes_sync, provisioning the full PM dev
# environment — heavyweight and fragile in a non-interactive Docker RUN
# layer — and unnecessary here, since only the pnpm version matters.)
# `corepack prepare ... --activate` is unconditional (no `||` shortcut):
# the base image may already ship a different pnpm.
RUN (uv --version || pip install --break-system-packages --no-cache-dir uv) \
    && corepack prepare pnpm@12.15.0 --activate \
    && pnpm --version

WORKDIR /opt/hermes
ARG HERMES_COMMIT=7822327987610a069bd091929874232c95fa4fbd
RUN git init -q . \
    && git remote add origin https://github.com/NousResearch/hermes-agent.git \
    && (git fetch -q --depth 1 origin ${HERMES_COMMIT} && git checkout -q ${HERMES_COMMIT}) \
       || (git fetch -q --depth 1 origin main && git checkout -q FETCH_HEAD) \
    && git rev-parse HEAD

# Locked Python deps (repo's own uv.lock; plain pip fails on a pillow pin)
RUN uv sync --frozen --no-dev

# Pre-build the dashboard web UI now (runtime on 512MB free tier must not build it).
# Re-pin pnpm here too: the preinstall guard demands exactly pnpm 12.15.0
# (see tooling layer above), and this RUN must not depend on an earlier
# layer's corepack activation surviving.
RUN corepack prepare pnpm@12.15.0 --activate \
    && pnpm --version \
    && pnpm install --frozen-lockfile \
    && pnpm --dir web run build

COPY start.sh config.yaml status_server.py /opt/hermes-brain/
RUN chmod +x /opt/hermes-brain/start.sh

ENV PATH=/opt/hermes/.venv/bin:$PATH
CMD ["/opt/hermes-brain/start.sh"]
