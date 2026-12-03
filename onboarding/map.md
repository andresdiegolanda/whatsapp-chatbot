# Map

What is in each folder of the repository.

| Where | What |
|---|---|
| `README.md` | What the project is, and its rules |
| `LICENSE` | The MIT License of the repository ([record 0004](../docs/adr/0004-mit-license.md)) |
| `AGENTS.md` | The instructions for an AI assistant, and which page each role reads next. The same text is pasted where an assistant reads its instructions at the start of every session |
| `onboarding/` | What a new session reads, in the order of its `README.md` |
| `BACKLOG.md` | Everything pending, in cards with their owner. Its note is the state of the project |
| `CHANGELOG.md` | What changed, with the link to the reason |
| `docs/brand/` | The official symbols of the project, their colours and where each version goes |
| `docs/architecture-board/` | The architecture board: the model of the system in `system.json`, its template, and how it is read and changed. Its page is generated and not versioned |
| `kanban/` | The kanban: its template, and how it is read. Its page is generated from `BACKLOG.md` and not versioned |
| `docs/adr/` | The decision records and their index |
| `docs/` | Design, contracts, measurements and "how it was made" pages, as they are written |
| `demo/` | The demo knowledge base: the texts and the files that the demo answers from, written by the project in Spanish |
| `pom.xml`, `src/` | The service: its code under `src/main/`, its tests under `src/test/`, and what Maven builds it with |
| `tools/` | `one.py`, the one command that is run before every push; `check.py`, the checker of the documents; `board_code.py`, which compares the architecture board with the code; the tools that generate the kanban, the architecture board and the site, with their tests; and `README.md`, which says what each one does |
| `reviews/` | The reports of the review of every week, and their index, with what the owner decided on each finding |
| `.github/workflows/` | Two workflows that GitHub runs after every push: `check.yml` runs the one command, and `publish.yml` builds and publishes the pages |
| `obsolete/` | What is no longer used, with its index |
| `tmp/` | What is temporary in each session. It is not versioned |
