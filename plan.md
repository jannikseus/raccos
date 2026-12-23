# RaccOS – Projektplan

## 1. Vision

**RaccOS** ist eine local-first Personal-AI-Plattform: eine Web-Anwendung für Aufgaben, Projekte, Routinen und Hobbys. **Racker** ist der Assistent darin, der per Chat auf die eigenen Daten zugreift und kontrolliert Aktionen ausführt.

Das Projekt soll im Alltag nützen und im Portfolio Rust-Backend, Python-AI-Engineering, Tool Calling und saubere Service-Architektur zeigen.

**Grundsatz „local-first“:** Standardmäßig läuft alles lokal über Ollama. Cloud-Modelle sind Opt-in, und die UI zeigt an, wenn Daten den Rechner verlassen.

## 2. Module

| Modul | Inhalt | Wann |
| --- | --- | --- |
| Tasks & Planning | Tasks, Projekte, Subtasks, Prioritäten, Fälligkeiten, Wiederholungen, Tags, Zeitaufwand, Routinen | MVP |
| Racker (Assistent) | Chat, Task-Erstellung aus Sprache, Fragen zu eigenen Daten, Tagesplanung, Zusammenfassungen | MVP |
| Running | Trainingshistorie, Distanz, Pace, Herzfrequenz, Ziele, Belastungsempfinden, Notizen | nach MVP |
| Guitar | Songs, Abschnitte, BPM-Ziele, Akkordfolgen, Übungseinheiten, Fortschritt | nach MVP |

**Lauf-Import:** manuell sowie per GPX-, FIT- oder CSV-Datei. Auf eine Strava-API-Integration verzichten wir vorerst, weil die aktuellen API-Regeln von Strava die Nutzung der Daten in AI-Anwendungen stark einschränken.

## 3. Architektur

```mermaid
flowchart TD
  UI[Svelte 5 Frontend] -->|REST und SSE| CORE[Rust Core, Axum]
  CORE -->|Chat-Anfrage| AI[Python AI Engine, FastAPI]
  AI -->|Tool Calls, interne API| CORE
  CORE --> DB[(SQLite)]
  AI --> LLM[Ollama, Claude, OpenAI]
```

| Komponente | Zuständigkeit |
| --- | --- |
| Rust | Business Logic, API, Datenbank, Validierung, Scheduling, Tool-Definitionen und -Ausführung |
| Python | LLM-Kommunikation, Agent-Loop, Context Retrieval, Evals |
| Svelte | UI, Chat, Bestätigungsdialoge |

**Regeln:**

- Nur Rust schreibt Daten, auch Konversationen und Tool-Protokolle. Die AI Engine bleibt zustandslos.
- Das Frontend spricht ausschließlich mit Rust. Rust reicht den Stream der AI Engine als SSE durch, mit festen Event-Typen (`token`, `tool_call`, `tool_result`, `confirmation_required`, `error`, `done`).
- Die internen Endpunkte sind nicht öffentlich erreichbar und durch ein Service-Token geschützt.

## 4. Tool Execution

**Rust ist die einzige Quelle der Tool-Schemas.** Die Schemas werden aus den Rust-Typen erzeugt (z. B. mit `schemars`) und über `GET /internal/tools` bereitgestellt. Python lädt sie von dort. So können Definition und Validierung nicht auseinanderlaufen.

Ablauf am Beispiel „Erstelle mir für morgen eine Aufgabe, meine Bewerbungsunterlagen zu aktualisieren. Priorität hoch.“

1. Rust übergibt Nachricht, Verlauf, aktuelles Datum und Zeitzone an die AI Engine.
2. Das Modell fordert `create_task` an (Titel, `due_date` 2026-12-24, `priority` high).
3. Rust validiert die Parameter und führt die Aktion aus.
4. Racker bestätigt, und die UI zeigt die neue Aufgabe.

| Tool | Art | Ab |
| --- | --- | --- |
| `create_task`, `update_task` | schreibend | MVP |
| `get_pending_tasks` | lesend | MVP |
| `create_daily_plan` | schreibend | MVP |
| `get_weekly_summary` | lesend | später |
| `get_running_history`, `get_guitar_progress` | lesend | später |

**Sicherheit:**

- Strikte Schema-Validierung, kein SQL und keine Shell durch das LLM.
- Destruktive oder extern wirksame Aktionen legt Rust als ausstehende Aktion an. Ausgeführt wird erst nach Klick in der UI, das Modell kann nicht selbst bestätigen.
- Importierte Texte und Notizen gelten als Daten, nicht als Anweisungen (Prompt Injection).
- Limits für Agent-Loops, Timeouts, Protokoll aller Tool-Aufrufe.
- API-Keys nur als Umgebungsvariablen, nie im Frontend.

## 5. Modelle und Evals

Provider-Abstraktion für Chat, Streaming, Tool Calling, Modellinfos, Token-Nutzung und Fehler. Jeder Provider nutzt intern seine native API. Zuerst Ollama, dann Anthropic, OpenAI optional.

```yaml
routing:
  task_extraction: { provider: ollama, model: qwen3 }
  summaries:       { provider: ollama, model: qwen3 }
  daily_planning:  { provider: ollama, model: qwen3 }
  # Opt-in: { provider: anthropic, model: claude-sonnet-5-6 }
```

Die YAML-Datei liefert die Defaults, Änderungen aus der UI in `ai_settings` überschreiben sie. Das lokale Modell wird anhand der Evals gewählt, `qwen3` ist nur ein Platzhalter.

**Eval-Set:** 30 bis 50 deutsche Beispielsätze mit erwartetem Tool und erwarteten Argumenten, darunter Datumsangaben wie „nächsten Freitag“ und Sätze, bei denen kein Tool aufgerufen werden darf. Gemessen werden Trefferquote, Latenz und Token je Modell. Das Ergebnis kommt als Tabelle ins README.

## 6. Stack und Repository

| Bereich | Technologie |
| --- | --- |
| Frontend | Svelte 5, TypeScript, Tailwind CSS |
| Core | Rust, Axum, Tokio, SQLx, Serde, reqwest |
| AI | Python, FastAPI, Pydantic, httpx, Anthropic SDK |
| Daten | SQLite mit versionierten Migrationen |
| Betrieb | Docker Compose, GitHub Actions |

```text
raccos/
├── frontend/
├── backend/        api, domain, services, database, ai, jobs
├── ai-service/     api, providers, agent, prompts, schemas, evals
├── contracts/      openapi.yaml
├── infrastructure/
├── docs/           architecture.md, decisions/
└── .env.example
```

Aus der OpenAPI-Definition werden TypeScript- und Python-Typen generiert.

## 7. Datenmodell

| Bereich | Tabellen |
| --- | --- |
| Fachlich | `tasks`, `projects`, `habits`, `habit_entries`, `running_sessions`, `guitar_songs`, `guitar_sessions` |
| AI | `conversations`, `messages`, `tool_executions`, `pending_actions`, `ai_settings` |

Bei AI-Einträgen werden Provider, Modell, Zeitstempel und Token-Nutzung gespeichert. Echte Trainingsdaten und die Datenbank gehören nicht ins Git-Repository.

## 8. Meilensteine

Annahme: etwa 8 bis 10 Stunden pro Woche neben Studium und Werkstudentenstelle. Die Wochen sind eine grobe Schätzung.

| Phase | Inhalt | Fertig, wenn | Wochen |
| --- | --- | --- | --- |
| 0 Durchstich | Minimales Setup, ein Chatfeld, Ollama, `create_task`, SQLite | ein Satz erzeugt eine gespeicherte Aufgabe | 2 |
| 1 Tasks | CRUD, Projekte, Prioritäten, Fälligkeiten, Tagesübersicht, CI mit Tests und Linting | du die App täglich nutzen kannst | 3–4 |
| 2 Racker | Streaming, Verlauf, weitere Tools, Bestätigungen, Evals | die Evals dein Qualitätsziel erreichen | 3–4 |
| 3 Planung | Anthropic-Provider, Routing, Tagesplan, wiederkehrende Aufgaben | ein brauchbarer Tagesplan entsteht | 2–3 |

**MVP = Phase 0 bis 3, etwa 10 bis 13 Wochen.** Danach nach Lust und Bedarf: Running, Guitar, modulübergreifende Wochenplanung, Token- und Kostenübersicht, Tauri-Desktop-App.

## 9. Qualität und Portfolio

- Rust: rustfmt, Clippy, Tests. Python: Ruff, ty, pytest. Frontend: ESLint, Tests.
- Mock-Provider für reproduzierbare Tests ohne LLM.
- Structured Logging und ein durchgängiger Request-Trace vom Frontend bis zum LLM.
- README mit GIF-Demo, Setup, Architekturdiagramm, Eval-Ergebnissen und Demo-Daten.
- Kurze Architecture Decision Records, z. B. warum Rust und Python getrennt sind.

## 10. Bewusst nicht im MVP

Kein Message Broker, keine Vector Database, kein Kubernetes, kein Multi-Agent-System, kein LangChain. PydanticAI ist ein möglicher Agent-Loop und wird bei der Implementierung gegen die Rust-eigenen Tool-Schemas geprüft. Authentifizierung bleibt für die lokale Einzelnutzung einfach.
