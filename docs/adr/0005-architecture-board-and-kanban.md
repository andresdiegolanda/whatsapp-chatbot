# 0005. The architecture board reflects the system, and the kanban shows the backlog

- Status: accepted
- Date: 2026-12-01

## Context

The design of the system is spread over the decision records, [`onboarding/project.md`](../../onboarding/project.md) and [`docs/proof-of-concept.md`](../proof-of-concept.md). Two things are missing:

- **No page shows the whole system.** To know who writes a table, or what a part calls, several documents have to be read. And none shows at a glance which parts are implemented and which are only designed.
- **The backlog is one long file.** [`BACKLOG.md`](../../BACKLOG.md) rules, but the state of the cards is hard to see in it.

A drawing made by hand goes out of date and nobody notices. And when a change is asked for, the part has to be named with no doubt.

The terms architecture board and kanban are in the [glossary](../../onboarding/glossary.md).

## Decision

1. **The architecture board shows the system as it is.** It is in [`docs/architecture-board/`](../architecture-board/README.md). Each part of the service, each table, each outside service and each piece of where it runs is an object, and each relation between two of them is an arrow that says what passes along it. What is implemented has a solid line. What is designed and not built is dashed and violet, with the card that builds it.
2. **Every change is made on the board in the same change.** A change of the code or of the design that touches the architecture changes `system.json` in the same commit, and adds an entry to its history. A part passes from designed to implemented in the commit that builds it.
3. **A request cites the board.** Each object and each arrow has a reference that does not change (`architecture: webhook`, `architecture: cloud-api>webhook`) and an address of its own (`index.html?object=webhook`).
4. **The source is `system.json`.** The page is generated from that file, a template and the backlog by `tools/architecture_board.py`, which checks the model before it writes anything.
5. **The kanban is a read-only view of the backlog.** `tools/kanban.py` generates it from `BACKLOG.md`, which is still what rules: a card is changed there.
6. **Neither page is edited by hand or versioned.** `.github/workflows/publish.yml` builds them after every push to `main` and publishes them on GitHub Pages, with a home page: <https://andresdiegolanda.github.io/whatsapp-chatbot/>.

```mermaid
flowchart LR
    R[A request that cites<br/>architecture: webhook] --> C[The change:<br/>code, design and system.json]
    C --> G{tools/architecture_board.py:<br/>is the model right?}
    G -- no --> C
    G -- yes --> P[Push to main]
    P --> S[The pages are built<br/>and published]
```

The board says what each part is for and how it connects. The records and the documents say why it was decided so. When a document and the board contradict each other, the wrong one is corrected in the same change.

## Reasons

- A model that a program checks does not go out of date in silence as a drawing does. The generator fails when a designed object cites no open card, when an implemented one cites no code, when an implemented arrow ends in a designed object, or when a cited path is gone. [PROVEN: `tools/tests/test_boards.py` changes one thing at a time in the model and each change gives its problem, run on 2026-12-01]
- One reference for each object leaves a request with no doubt: the same id is on the board, in its address and in the model. [INFERRED: from how the page builds both from the id]
- A static page with nothing from outside opens from any clone, and is published with no server. [PROVEN: both pages were opened as local files in Chrome for Testing 153 on 2026-12-01, with no error and no request to another site]
- The design is tried: both pages and their tools are ported from El Parte, a public project under the same license and the same copyright, where the same workflow publishes them. [PROVEN: <https://github.com/andresdiegolanda/el-parte> and <https://andresdiegolanda.github.io/el-parte/kanban/>, read on 2026-12-01]
- The rule "Everything pending has an owner" already says that views are generated from the backlog.

## Rejected alternatives

- **Only the records and the documents.** They explain, but none shows the whole system or how far it is built.
- **A diagram drawn by hand.** Nothing checks it, and it has no place for the sheet of each object or for a scenario told stop by stop.
- **A tool for modelling architecture, with its own language.** It adds a dependency and one more format, and the checks against this backlog would still have to be written. [INFERRED: from what such a tool brings, not tried here]
- **Versioning the generated pages.** What is generated is neither edited nor versioned ([`onboarding/how-we-work.md`](../../onboarding/how-we-work.md)): two copies of one fact can contradict each other.
- **A kanban where cards are edited.** The backlog would have two places to change, and one of them outside the repository.

## Costs

- Every change of the architecture adds an edit of `system.json`: the object, its cell in the grid, its texts and an entry in the history.
- Until there is code, nothing compares the board with it. The generator checks the shape of the model and what it cites in the backlog and in the repository, not whether the code does what an arrow says. That check is built with the first slice that has code, and T03 holds it.
- What the generator cannot check is read again by hand in every change: the texts of each object and the scenarios.
- The pages are public, as the repository is. Nothing sensitive goes into `system.json` or into the backlog.
- A model with a problem does not stop the checker. It stops the publication, and GitHub tells the owner.
- Two templates written by hand, about 1,300 lines of HTML and JavaScript, are now part of the repository.

## What would reverse it

- Keeping the board costs more than it helps to understand the system and to ask for changes.
- The repository becomes private and the pages cannot be public: they are still generated in a clone, and the publication is taken out.
