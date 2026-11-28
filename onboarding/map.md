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
| `docs/adr/` | The decision records and their index |
| `docs/` | Design, contracts, measurements and "how it was made" pages, as they are written |
| `tools/` | `check.py`, the checker that is run before every push, and `README.md`, which says what it checks |
| `reviews/` | The reports of the review of every week, and their index, with what the owner decided on each finding |
| `.github/workflows/` | The workflow that makes GitHub run the one command after every push |
| `obsolete/` | What is no longer used, with its index |
| `tmp/` | What is temporary in each session. It is not versioned |
