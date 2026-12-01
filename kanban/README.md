# The kanban

The cards of [`BACKLOG.md`](../BACKLOG.md) in columns, on one page. It is read only: `BACKLOG.md` is what rules, and a card is changed there ([record 0005](../docs/adr/0005-architecture-board-and-kanban.md)).

It is not the [architecture board](../docs/architecture-board/README.md): the kanban shows what is pending, and the architecture board shows the system.

It is published at <https://andresdiegolanda.github.io/whatsapp-chatbot/kanban/>, and published again after every push to `main` by `.github/workflows/publish.yml`.

| File | What it is | Edited by hand? |
|---|---|---|
| [`kanban/template.html`](template.html) | How the page looks and how it is used. | Yes |
| `kanban/index.html` | The page, generated from `BACKLOG.md` with `python tools/kanban.py`. It is not versioned. It opens in any browser. | No |

## How it is read

- The five columns are those of the backlog, from Blocked to Done, each with what it means. Inside a column, the order is the priority.
- A card shows its number, its type, its stages as a bar, its list, its owner and the cards it still needs.
- **A card shows the documents it refers to,** each as a link named by its path: those of its `Detail` field, and those its fields, its notes, its stages and its list link. A click on one opens the document and not the card.
- A click opens the card: its fields, what it depends on, its stages, its list, its notes, the documents it refers to and its log. In its texts, a link is a link, and a path in backticks that is in the repository is a link too.
- The address of an open card ends in its number, for example `index.html#T02`: it can be shared.
- The buttons at the top show the cards of one owner.

## How it is changed

A card is changed in `BACKLOG.md`. Then `python tools/kanban.py` generates the page again. It fails when the backlog cannot be read.

**A card links to every document it refers to** ([`onboarding/how-we-work.md`](../onboarding/how-we-work.md), under "The architecture board and the kanban"). The link goes in its `Detail` field, or where the text names the document. `tools/kanban.py` checks the part a program can check: it fails when a card names a decision record, as in "record 0003", and has no link to the file of that record. How the page looks is changed in `kanban/template.html`.

The page has nothing from outside: no fonts, no scripts and no requests to another site. It comes from the kanban of [El Parte](https://github.com/andresdiegolanda/el-parte), a project under the same license.
