# The architecture board

The system of WhatsApp Chatbot object by object, on one page: each part of the service, each table, each outside service and each piece of where it runs, with what it is, what it is for, how it connects to the others and where its code and its documents are.

**What is implemented has a solid line and the tag IMPLEMENTED. What is designed and not built is dashed and violet, with the tag DESIGNED and the card of the [backlog](../../BACKLOG.md) that builds it.** The chip at the top says how many objects are implemented.

It is published at <https://andresdiegolanda.github.io/whatsapp-chatbot/docs/architecture-board/>, and published again after every push to `main`. In a clone, `python tools/architecture_board.py` generates it in this folder, where git ignores it: it opens in any browser, with no server and no connection.

## The rule

**This board shows the architecture of the system as it is** ([record 0005](../adr/0005-architecture-board-and-kanban.md), the rule "The board is the system"):

- **Every change is made here in the same change.** A change of the code or of the design that touches the architecture (a part, a table, an arrow, something that passes from designed to implemented) changes `system.json` in the same commit, and adds an entry to its history.
- **A request cites the board.** Each object and each arrow has a reference that does not change. Its sheet shows it and copies it:

  | What is cited | How | Example |
  |---|---|---|
  | An object | `architecture: <id>` | `architecture: webhook` |
  | An arrow | `architecture: <from>><to>` | `architecture: cloud-api>webhook` |
  | An object, as a link | `index.html?object=<id>` | `index.html?object=db/incoming` |
  | A stop of a scenario | `index.html?route=<id>&step=<n>` | `index.html?route=question&step=7` |

- **The generator checks the model** every time (`python tools/architecture_board.py`). With a problem it says which, and writes nothing.

## How it is read

```mermaid
flowchart LR
    subgraph Conversation[A conversation]
        P[Person] --> M[Cloud API] --> W[Webhook] --> Q[(Queues)] --> H[Handler] --> K[Search]
    end
    Conversation --- T[What is kept]
    T --- B[The knowledge base of a client]
    B --- R[Where it runs]
```

- **Four bands.** At the top, a conversation, from left to right: the question comes in and the answer goes back. Below, the tables that are kept, how the documents of a client come in, and where the system runs.
- **The line of a box says its state:** solid, implemented; dashed and violet, designed.
- **The colour of its mark says its kind:** outside the system, part of the service, table, or where it runs. The tag COMMON marks what every part uses, with no arrows drawn to it.
- **Arrows:** dashed and violet when designed. When implemented, the colour says what passes: a WhatsApp message, a call over HTTPS, a use of another part, a write or a read of a table. A thick arrow is the main path of a message, and a thin one is auxiliary.
- **Scenarios,** on the left: a path through the system, stop by stop. While the point is on a designed object, the scene has a violet frame and says "Design, not built".
- **Cards** puts on each object the cards that touch it, and **Changes** highlights what the last change of the board touched.

The button "How to use" of the page explains the rest: sheets, the menu of the right button, the keyboard and the buttons.

## What is in this folder

| File | What it is | Edited by hand? |
|---|---|---|
| [`system.json`](system.json) | The model: bands, columns, objects, arrows, scenarios and history. It is the source. | Yes |
| [`template.html`](template.html) | How the page looks and how it is used. | Yes |
| `index.html` | The board, generated from the two above and from the backlog. It is not versioned. | No |
| `README.md` | This file. | Yes |

## How it is changed

1. Change `system.json`: the object, the arrow or the text. A new object needs an `id` that will not change, its `col` and its `row` in the grid (a free cell), and its `what` and its `why`. What is implemented cites its code in `code`; what is designed cites its card in `cards`.
2. Add an entry at the end of `history`, with the date, what changed and the ids of the objects it touched, and set `updated` to that date. The button Changes highlights them.
3. Generate the page: `python tools/architecture_board.py`. If it names a problem, correct `system.json`.
4. If the template changed, try the tools and look at the page: `python tools/tests/test_boards.py`, and then the page in a browser.

### The fields

| In | Field | What it is |
|---|---|---|
| object | `id` | The reference of the object. It is not changed: requests and links use it. |
| object | `type` | `external` (outside the system), `service` (a part of the service), `table` or `infra` (where it runs). |
| object | `state` | `implemented` or `designed`. |
| object | `col`, `row` | Its cell in the grid. Two objects do not share a cell. |
| object | `title`, `sub` | Its name, and one short line under it. |
| object | `what`, `why`, `note` | What it is, what it is for, and a note when one is needed. |
| object | `code`, `docs`, `cards` | Paths of the repository, and cards of the backlog. |
| object | `common` | Every part uses it: no arrows are drawn to it. |
| arrow | `from`, `to` | The ids of its two ends. Its `id` is `<from>><to>`. |
| arrow | `type` | `message`, `calls`, `uses`, `reads` (from the table to its reader) or `writes` (from the writer to the table). |
| arrow | `role` | `path`, the main path of a message, or `aux`. |
| arrow | `label`, `detail`, `source` | What passes along it, in short and in full, and the document it comes from. |
| scenario | `steps` | Each stop: `at` (the id of an object or of an arrow) and `text`. |
| band | `rows`, `columns` | The rows it covers, and whether it shows the titles of the columns. |

## What the generator checks, and what it does not

It checks:

- That every object and every arrow has its fields, a known kind and a known state, and an id of its own.
- That no two objects share a cell.
- That what is designed cites a card that exists and is not done: when it is built, it becomes implemented.
- That what is implemented cites its code, or a document that proves it when it is outside the system.
- That an implemented arrow joins two implemented objects.
- That every path that is cited exists in the repository.
- That every stop of a scenario and every object of the history exists, and that the date of the model is that of the last entry of its history.

It does not check, and it is read again by hand in every change: the texts of each object and of each arrow, the scenarios, and whether the code does what an arrow says. That last check is built with the first slice that has code ([record 0005](../adr/0005-architecture-board-and-kanban.md)).

The checks are in [`tools/architecture_board.py`](../../tools/architecture_board.py), and their cases in [`tools/tests/test_boards.py`](../../tools/tests/test_boards.py). The page comes from the architecture board of [El Parte](https://github.com/andresdiegolanda/el-parte), a project under the same license.
