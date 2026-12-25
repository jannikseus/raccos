# Development and operations

## Local development

Run each service in a separate terminal from the repository root. This uses the local toolchains
and enables the frontend and Python development servers to reload on changes.

### Rust core

```bash
cargo run -p raccos-core
```

Health endpoint: `http://localhost:8001/health`

### Python AI service

Install the workspace dependencies once, then run the service:

```bash
uv sync --all-packages --all-groups
uv run --package raccos-ai uvicorn raccos_ai.main:app --reload --host 127.0.0.1 --port 8000
```

Health endpoint: `http://localhost:8000/health`; API docs: `http://localhost:8000/docs`.

### UI

```bash
cd raccos-ui
bun install
bun run dev
```

Development URL: `http://localhost:5173`.

Stop each development server with `Ctrl+C`.

## Run the containerized stack locally

From the repository root:

```bash
docker compose up --build
```

To run it in the background:

```bash
docker compose up --build -d
```

The Compose ports are bound to `127.0.0.1`:

| Service | URL |
| --- | --- |
| UI | `http://localhost:8080` |
| Rust core health | `http://localhost:8001/health` |
| Python AI health | `http://localhost:8000/health` |
| Python API docs | `http://localhost:8000/docs` |

Useful lifecycle commands:

```bash
docker compose ps
docker compose logs -f
docker compose logs -f raccos-ai
docker compose up --build -d raccos-ui
docker compose down
```

Use the Compose service names (`raccos-ui`, `raccos-core`, and `raccos-ai`) when targeting a single
service. `docker compose down` removes containers and the network for the current Compose
configuration; it does not remove volumes or containers left behind by older service names.

## Deployment status

The current Compose setup is for local development and integration checks, **not production
deployment**. The UI has no authentication, the backend services currently expose only basic health
endpoints, and the ports are intentionally published only on localhost. There is no TLS setup,
production reverse proxy, persistent database, or production secrets configuration yet.

Before deploying to a server, define and review at least:

- TLS termination and an authenticated public entry point.
- Private networking for the core and AI services; do not publish their ports publicly.
- Production secret management and service-to-service authentication.
- Persistent storage and backup/restore for the database when it is added.
- Health checks, resource limits, logging, and an update/rollback process.
- A production UI serving strategy and an explicit allowed-origin policy for API access.

Until those items are implemented and reviewed, keep this stack bound to localhost and do not expose
it to the public internet.
