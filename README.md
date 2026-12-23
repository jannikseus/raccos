# RaccOS

RaccOS ist eine local-first Personal-AI-Plattform für Aufgaben, Projekte und Routinen. Der
Assistent Racker soll natürliche Sprache nutzen, um kontrolliert mit den eigenen Daten zu arbeiten.

Der Projektplan liegt in [`plan.md`](./plan.md). Dieses Repository enthält zunächst das
Entwicklungsgerüst: ein Svelte-Frontend sowie einen Rust-Core und einen zustandslosen
Python-AI-Service mit je einem Health-Endpunkt. Fachlogik, Datenbank und LLM-Integration kommen
später.

## Architektur im Überblick

- **Rust (`backend/`)**: API, Fachlogik und künftig alleiniger Besitzer der Datenbank.
- **Python (`ai-service/`)**: künftig LLM-Anbindung und Agent-Loop; bleibt zustandslos.
- **SvelteKit (`frontend/`)**: TypeScript-Frontend mit Tailwind CSS und shadcn-svelte.
- Das Frontend spricht später ausschließlich mit Rust. Die AI Engine wird nicht direkt vom
  Frontend angesprochen.

Mehr Details und das Service-Diagramm stehen in [`docs/architecture.md`](./docs/architecture.md).

## Voraussetzungen

- Rust stable mit `rustfmt` und `clippy` (über [rustup](https://rustup.rs/))
- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- [Bun](https://bun.sh/) (aktuelle Version)
- Optional: Docker Engine und Docker Compose

## Lokal starten

### Rust-Backend

```bash
cargo run -p raccos-backend
```

Aufruf: `http://localhost:8001/health`

Nützliche Checks:

```bash
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```

### Python-AI-Service

Im Repository-Stamm:

```bash
uv lock
uv sync --all-packages --all-groups
uv run --package raccos-ai-service uvicorn raccos_ai.main:app --reload --host 0.0.0.0 --port 8000
```

Aufruf: `http://localhost:8000/health`

Nützliche Checks:

```bash
uv run --package raccos-ai-service ruff check ai-service
uv run --package raccos-ai-service ty check ai-service/src
uv run --package raccos-ai-service pytest ai-service/tests
```

Die `uv.lock`- und `Cargo.lock`-Dateien werden von den jeweiligen Werkzeugen erzeugt und sollten
ins Git aufgenommen werden, sobald sie vorhanden sind.

### Svelte-Frontend

Im Repository-Stamm:

```bash
cd frontend
bun install
bun run dev
```

Die lokale URL ist standardmäßig `http://localhost:5173`. Für Checks:

```bash
bun run check
bun run lint
bun run build
```

Die erzeugte `bun.lock` sollte ins Git aufgenommen werden. Neue shadcn-svelte-Komponenten kannst du
zum Beispiel mit `bunx shadcn-svelte@latest add button` hinzufügen.

## Mit Docker Compose starten

```bash
cp .env.example .env
docker compose up --build
```

Die Dienste werden nur an localhost gebunden:

- Svelte-Frontend: `http://localhost:8080`
- Rust: `http://localhost:8001/health`
- Python: `http://localhost:8000/health`

## Repository-Struktur

```text
.
├── frontend/         SvelteKit, Bun, Tailwind CSS und shadcn-svelte
├── ai-service/       Python-Service, uv-Projekt und Dockerfile
├── backend/          Rust-Crate und Dockerfile
├── docs/             Architektur und technische Entscheidungen
├── Cargo.toml        Cargo-Workspace
├── compose.yaml      lokale Container-Orchestrierung
├── plan.md           Projektumfang und Produktplan
└── pyproject.toml    uv-Workspace
```
