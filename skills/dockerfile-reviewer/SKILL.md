---
name: dockerfile-reviewer
description: Reviews a Dockerfile for correctness, image size, build speed and security, explains each problem, and proposes a fixed Dockerfile plus a .dockerignore. Use when the user asks to review, check, fix, optimise, slim down or harden a Dockerfile or container image, or asks why their Docker build is slow or their image is large.
---

# Dockerfile reviewer

Find the problems that make an image slow to build, large, fragile or unsafe, and fix them without changing what the container does.

## Steps

1. **Read the Dockerfile and the project around it:** the language, lockfiles (`package-lock.json`, `requirements.txt`, `go.sum`...), how the app starts, which port it listens on, and whether a `.dockerignore` exists. Ask if something important is unclear, such as whether the app writes files at run time.
2. **Check each point:**
   - **Base image pinned:** no `latest` or missing tag. Pin at least the major and minor version the app is tested on (`python:3.12-slim`, `node:22-alpine`); pin a digest (`@sha256:...`) when builds must be fully reproducible. Prefer slim or distroless images when the app doesn't need a full OS.
   - **Layer order for caching:** copy only the dependency files, install dependencies, then copy the source. Otherwise every code change reinstalls everything.
   - **apt-get:** `apt-get update` and `apt-get install` in the same `RUN`, with `--no-install-recommends`, ending in `rm -rf /var/lib/apt/lists/*`. A separate `update` layer gets cached and goes stale, and files deleted in a later `RUN` still take up space in the earlier layer.
   - **.dockerignore:** exclude `.git`, dependency folders (`node_modules`, `.venv`), build output and local `.env` files. This keeps the build context small, stops secrets from being copied in, and avoids cache misses from unrelated files.
   - **Multi-stage builds** for compiled apps (Go, Rust, Java, front-end bundles): build with the full toolchain in one stage, then copy only the output into a small runtime image.
   - **Non-root user:** create a user and switch with `USER` after installing packages. Check the app doesn't need to write to root-owned folders.
   - **No secrets in the image:** `ENV` and `ARG` values stay readable in the image config and `docker history`, and a file deleted in a later layer is still in the earlier one. Pass secrets at run time (`docker run -e` or `--env-file`, or the platform's secret store). For secrets needed during the build, use `RUN --mount=type=secret`. If a real secret was baked in, say it must be rotated.
   - **Exec form for `CMD` and `ENTRYPOINT`:** a JSON array such as `["gunicorn", "app:app"]`. Shell form runs under `/bin/sh -c`, so the app may not be PID 1 and may never get the SIGTERM from `docker stop`, which then kills it after a timeout. The app itself must also handle SIGTERM, or run with `docker run --init`.
   - **HEALTHCHECK** for long-running services under Docker or Compose. The command must exist in the image (slim images have no `curl`). Kubernetes ignores it and uses its own probes.
   - Smaller points: `COPY` instead of `ADD` for local files, `WORKDIR` instead of `cd`, `pip install --no-cache-dir`, `npm ci` instead of `npm install`.
3. **Output**, in this order:
   - Findings, most serious first: what's wrong, why it matters, the fix.
   - The full fixed Dockerfile, and a `.dockerignore` if one is missing.
   - **Behaviour changes:** every change that could affect how the app runs (new base version, user, file paths, command), and how to test it.
   - Commands to check the result: `docker build`, `docker run`, and `docker history` or `docker image ls` to compare size.

## Rules

- Don't change what the container does without saying so. Keep the same command, port and settings unless the change is the fix, and then list it under behaviour changes.
- Don't quote size or speed savings you haven't measured. Say "smaller" or suggest measuring with `docker image ls`.
- Every fixed Dockerfile must be complete and buildable as written.
- Never repeat a secret value in your answer; refer to it by its variable name.

## Examples

**Input:** "Review this for our Fernway bookings API (Flask, served by gunicorn, has a GET /health endpoint). No .dockerignore."

```dockerfile
FROM python:latest
COPY . /app
WORKDIR /app
RUN apt-get update
RUN apt-get install -y curl
RUN pip install -r requirements.txt
ENV MAILER_API_KEY=mk_live_4f9c2e81d7
EXPOSE 8000
CMD gunicorn --bind 0.0.0.0:8000 app:app
```

**Output**

1. **Secret in the image (serious):** `MAILER_API_KEY` is readable by anyone who can pull the image. Remove it, pass it at run time, and rotate the key.
2. **Unpinned base:** `python:latest` changes Python version without warning. Pinned to `python:3.12-slim`; use the version you test on.
3. **Cache order:** `COPY . /app` comes first, so any code change reinstalls all packages. Copy `requirements.txt` and install first.
4. **apt-get split across layers:** merged, with `--no-install-recommends` and the lists cleaned. `curl` is kept for the health check.
5. **Runs as root:** added a user and `USER`.
6. **Shell-form CMD:** switched to exec form so gunicorn gets SIGTERM and shuts down gracefully.
7. **No health check:** added one against `/health`. **No .dockerignore:** added one.

```dockerfile
FROM python:3.12-slim
WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 10001 app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

USER app
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD curl -fsS http://localhost:8000/health || exit 1
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
```

`.dockerignore`:

```
.git
.venv
.env
**/__pycache__
**/*.pyc
```

**Behaviour changes:** Python is now fixed at 3.12. The slim image has no compilers, so if `pip install` has to build a package from source, use `python:3.12` or a build stage. The app runs as user `app` and can't write to `/app`. Pass the key at run time, for example `docker run -e MAILER_API_KEY -p 8000:8000 fernway-api` (`-e` with no value copies it from your shell).

**Input:** "Can this Go image be smaller? Has go.mod and go.sum, listens on 8080."

```dockerfile
FROM golang:1.23
WORKDIR /src
COPY . .
RUN go build -o /usr/local/bin/stockbot ./cmd/stockbot
EXPOSE 8080
CMD ["stockbot"]
```

**Output:** Yes: the image ships the whole Go toolchain. Use a multi-stage build, download modules before copying the source, and run as non-root:

```dockerfile
FROM golang:1.23 AS build
WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o /out/stockbot ./cmd/stockbot

FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=build /out/stockbot /stockbot
EXPOSE 8080
CMD ["/stockbot"]
```

**Behaviour changes:** the binary moves to `/stockbot` and runs as a non-root user. `CGO_ENABLED=0` builds a static binary; if the app needs cgo (for example some SQLite drivers), use `gcr.io/distroless/base-debian12` and drop that setting. The runtime image has no shell, so `docker exec ... sh` won't work and a `curl` health check isn't possible; use an HTTP probe in your orchestrator. Go 1.23 is past Go's support window, so plan an upgrade as a separate, tested change.
