# Architektur

## Geplante Laufzeitarchitektur

```mermaid
flowchart TD
  UI[Svelte-Frontend] -->|REST und SSE| CORE[Rust Core, Axum]
  CORE -->|interne Chat-Anfrage| AI[Python AI Engine, FastAPI]
  AI -->|Tool-Aufrufe| CORE
  CORE --> DB[(SQLite)]
  AI --> LLM[Ollama oder Opt-in Cloud-Provider]
```

Das Frontend ist ein SvelteKit-Grundgerüst mit clientseitigem Rendering, Tailwind CSS und
shadcn-svelte. Die beiden Backend-Services liefern derzeit jeweils nur einen Health-Endpunkt; die
UI ist noch nicht mit ihnen verbunden.

## Zuständigkeiten

- **Rust Core**: einzige öffentliche API, Validierung, Fachlogik und alleiniger Schreibzugriff auf
  die Datenbank. Er wird später auch Tool-Schemas bereitstellen und Tool-Aufrufe ausführen.
- **Python AI Engine**: LLM-Provider, Agent-Loop und Context Retrieval. Sie bleibt zustandslos und
  greift nicht direkt auf die Datenbank zu.
- **Frontend**: kommuniziert ausschließlich mit dem Rust Core.

## Lokale Endpunkte

| Service | Lokaler Port | Health-Endpunkt |
| --- | ---: | --- |
| SvelteKit-Frontend | 5173 (Vite) / 8080 (Compose) | — |
| Rust Core | 8001 | `/health` |
| Python AI Engine | 8000 | `/health` |

Compose liefert das Frontend statisch auf Port 8080 aus und bindet alle Ports ausschließlich an
`127.0.0.1`. Authentifizierung zwischen den Services, SSE-Verträge, Datenbank und
Provider-Konfiguration werden ergänzt, wenn die zugehörigen Funktionen implementiert werden.

## Entscheidungen

Kurze Architekturentscheidungen und ihre Begründungen werden in [`decisions/`](./decisions/)
festgehalten.
