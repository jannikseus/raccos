# Architecture

## Planned runtime architecture

```mermaid
flowchart TD
  UI[raccos-ui] -->|REST and SSE| CORE[raccos-core, Rust, Axum]
  CORE -->|internal chat request| AI[raccos-ai, Python, FastAPI]
  AI -->|tool calls| CORE
  CORE --> DB[(SQLite)]
  AI --> LLM[Ollama or opt-in cloud provider]
```

The frontend is a Svelte SPA built with Vite, Tailwind CSS, and shadcn-svelte. Both backend services
currently provide only a health endpoint; the UI is not connected to them yet.

## Responsibilities

- **Rust core**: sole public API, validation, business logic, and exclusive write access to the
  database. It will also provide tool schemas and execute tool calls.
- **Python AI engine**: LLM providers, agent loop, and context retrieval. It remains stateless and
  does not access the database directly.
- **Frontend**: communicates only with the Rust core.

The Rust core and Python AI engine communicate over HTTP for the MVP. Their process boundary keeps
AI/provider code separate and makes local and Docker execution predictable. PyO3 and RustPython
can be considered later for in-process performance or packaging scenarios, but they would blur the
services' responsibilities and are not needed for tool calling or agent orchestration.

## Local endpoints

| Service | Local port | Health endpoint |
| --- | ---: | --- |
| Svelte frontend | 5173 (Vite) / 8080 (Compose) | — |
| Rust core | 8001 | `/health` |
| Python AI engine | 8000 | `/health` |

Compose serves the frontend statically on port 8080 and binds all ports to `127.0.0.1` only.
Service authentication, SSE contracts, the database, and provider configuration will be added as
the corresponding features are implemented.

## Decisions

Short architecture decisions and their rationale are recorded in [`decisions/`](./decisions/).
