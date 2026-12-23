# Architecture

## Planned runtime architecture

```mermaid
flowchart TD
  UI[Svelte frontend] -->|REST and SSE| CORE[Rust core, Axum]
  CORE -->|internal chat request| AI[Python AI engine, FastAPI]
  AI -->|tool calls| CORE
  CORE --> DB[(SQLite)]
  AI --> LLM[Ollama or opt-in cloud provider]
```

The frontend is a SvelteKit scaffold with client-side rendering, Tailwind CSS, and shadcn-svelte.
Both backend services currently provide only a health endpoint; the UI is not connected to them yet.

## Responsibilities

- **Rust core**: sole public API, validation, business logic, and exclusive write access to the
  database. It will also provide tool schemas and execute tool calls.
- **Python AI engine**: LLM providers, agent loop, and context retrieval. It remains stateless and
  does not access the database directly.
- **Frontend**: communicates only with the Rust core.

## Local endpoints

| Service | Local port | Health endpoint |
| --- | ---: | --- |
| SvelteKit frontend | 5173 (Vite) / 8080 (Compose) | — |
| Rust core | 8001 | `/health` |
| Python AI engine | 8000 | `/health` |

Compose serves the frontend statically on port 8080 and binds all ports to `127.0.0.1` only.
Service authentication, SSE contracts, the database, and provider configuration will be added as
the corresponding features are implemented.

## Decisions

Short architecture decisions and their rationale are recorded in [`decisions/`](./decisions/).
