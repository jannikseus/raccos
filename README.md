# RaccOS

RaccOS is a local-first personal AI platform for tasks, projects, and routines. Its assistant,
Racker, uses natural language to work with personal data and perform controlled actions.

This repository currently contains the initial scaffolding: a Svelte frontend, a Rust core, and a
stateless Python AI service, each with a basic health endpoint. Business logic, the database, and
LLM integration will come later.

## Architecture at a glance

- **Rust (`backend/`)**: API, business logic, and eventually the sole owner of the database.
- **Python (`ai-service/`)**: future LLM integration and agent loop; remains stateless.
- **SvelteKit (`frontend/`)**: TypeScript frontend with Tailwind CSS and shadcn-svelte.
- The frontend will communicate only with Rust. It will not call the AI Engine directly.

See [`docs/architecture.md`](./docs/architecture.md) for details and the service diagram.

## Requirements

- Rust stable with `rustfmt` and `clippy` (via [rustup](https://rustup.rs/))
- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- [Bun](https://bun.sh/) (current release)
- Optional: Docker Engine and Docker Compose

## Run locally

### Rust backend

```bash
cargo run -p raccos-backend
```

Health endpoint: `http://localhost:8001/health`

Useful checks:

```bash
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```

### Python AI service

From the repository root:

```bash
uv lock
uv sync --all-packages --all-groups
uv run --package raccos-ai-service uvicorn raccos_ai.main:app --reload --host 0.0.0.0 --port 8000
```

Health endpoint: `http://localhost:8000/health`

Useful checks:

```bash
uv run --package raccos-ai-service ruff check ai-service
uv run --package raccos-ai-service ty check ai-service/src
uv run --package raccos-ai-service pytest ai-service/tests
```

Commit the generated `uv.lock` and `Cargo.lock` files to Git.

### Svelte frontend

From the repository root:

```bash
cd frontend
bun install
bun run dev
```

The local URL is `http://localhost:5173` by default. Run checks with:

```bash
bun run check
bun run lint
bun run build
```

Commit the generated `bun.lock` file. Add shadcn-svelte components with a command such as
`bunx shadcn-svelte@latest add button`.

## Start with Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

The services bind to localhost only:

- Svelte frontend: `http://localhost:8080`
- Rust: `http://localhost:8001/health`
- Python: `http://localhost:8000/health`

## Repository structure

```text
.
├── frontend/         SvelteKit, Bun, Tailwind CSS, and shadcn-svelte
├── ai-service/       Python service, uv project, and Dockerfile
├── backend/          Rust crate and Dockerfile
├── docs/             Architecture and technical decisions
├── Cargo.toml        Cargo workspace
├── compose.yaml      Local container orchestration
└── pyproject.toml    uv workspace
```
