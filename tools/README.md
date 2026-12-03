# Tools

## `check.py`, the checker

One Python program that reads the whole repository and says whether it keeps the rules that a program can check. It is how the rule "One command" is kept: what a program can check, a program checks.

- It only reads. It changes no file, and it needs no network.
- It uses only what Python brings: there is nothing to install.
- It asks git which files belong to the repository, so it needs git, and the folder has to be a repository.
- It came with Project Boot 1.2.0, the method this project was started with, and it is the same file in every project of the method. It knows the names of a project in English and of one in Rioplatense Spanish.

```sh
python tools/check.py
```

On some systems the command is `python3`. It can be run from any folder: it finds the repository from the place of its own file. It ends in one of two ways:

| What it prints | Exit code | What it means |
|---|---|---|
| `All good: 15 files checked, 4 cards in the backlog.` | 0 | There is nothing to fix |
| One line for each problem, and at the end `3 problems.` | 1 | Each line names the file, and for a long dash the line too |

### What it does, step by step

```mermaid
flowchart TD
    G[Ask git for every file:<br/>versioned, or new<br/>and not ignored] --> E[Read each one as UTF-8]
    E --> S[Nothing sensitive or<br/>temporary is versioned]
    S --> D[No long dashes]
    D --> L[Markdown links lead to<br/>something in the repository]
    L --> B[The backlog keeps its rules]
    B --> N[Every card named<br/>in a document exists]
    N --> M[Every assumption<br/>names its card]
    M --> I[Every decision record<br/>is in its index]
    I --> P[No product of an<br/>assistant is named]
    P --> V[Every report of a review<br/>is in its index]
    V --> Z{Any problem?}
    Z -- Yes --> X[One line for each,<br/>and exit code 1]
    Z -- No --> Y[All good,<br/>and exit code 0]
```

It does not stop at the first problem: it goes through every check and lists everything it found.

| Check | It fails when | A line it prints |
|---|---|---|
| Encoding | A text file is not UTF-8. A binary file is skipped | `docs/note.md: it is in UTF-16; save it as UTF-8` |
| Nothing sensitive or temporary | `.env`, a `.env.` file or anything under `tmp/` is versioned. A file that ends in `.example` is allowed | `.env: it is versioned and should not be` |
| Long dashes (the rule "One language and one style") | A file has an em dash, an en dash or a horizontal bar | `docs/x.md:1: long dash` |
| Links | A relative link in a Markdown file leads to nothing that is in the repository. Capitals count, and a file that git ignores is not in the repository | `docs/x.md: the link to gone.md leads to nothing that is in the repository` |
| The backlog | A card breaks one of the rules below | `BACKLOG.md: T06 depends on T05, which is not done` |
| Cards that are named | A Markdown file names a card that is not in the backlog | `CHANGELOG.md: it names T55, which is not in the backlog` |
| Assumptions | A Markdown file has an assumption that does not name the card that verifies it. It is written `[ASSUMED: T12]` | `docs/x.md: an assumption does not name the card that verifies it: [ASSUMED]` |
| Decision records | A record has no row in the index of its folder, or two records have the same number | `docs/adr/0002-b.md: it has no row in the index of docs/adr/README.md` |
| Roles, not products | A file or a folder is named after a product of an AI assistant, or one of the pages of the method names one: `AGENTS.md`, the onboarding folder, the backlog, the page of the reviews and this page. An adapter is allowed: a file at the root with that name and one line, which points to `AGENTS.md` | `notes/<product>/: it is named after a product of an assistant` |
| Reviews | A report under `reviews/` has no row in the index of that folder | `reviews/2026-01-08.md: it has no row in the index of reviews/README.md` |

### The rules of the backlog

- A card is under one of the five columns. A column that is misspelt is an error.
- A card has a type that exists, and an owner.
- A card under "Done" has no box left unticked, and as many ticked boxes under `Stages:` as its type asks for: four for a Document or a Decision, three for a Component or a Tool. A ticked list does not stand in for the stages.
- A card under "Ready" or "In progress" has every card it depends on under "Done". A range is read whole, written `T05 to T07` or `T05-T07`, and `T05 a T07` in Spanish.
- A card under "Blocked" depends on at least one card that is not done.
- A card under "Waiting" says what it waits for, in its `Waiting for` field, and since when, in its `Since` field, as a date written YYYY-MM-DD.
- One card is in progress at a time.
- No card appears twice.

### What it leaves alone

- **Blocks of code and spans of code.** Examples go there: a card or a link inside a block fenced with backticks or with tildes is not checked.
- **Outside links.** A link with a scheme, such as `https:` or `mailto:`, is not followed.
- **Material written by others.** A project can list folders in `tools/imported.txt`, one on each line. Their files keep their long dashes, and their links are not checked. The project starts with no such file.
- **What is earlier than an adoption.** A repository that existed before it adopted the method can list files and folders in `tools/before-adoption.txt`, one on each line. For what the list names, three rules are left off: the long dashes, the links and the assumption that names its card. Every other rule holds. The list only gets shorter: the checker fails when a line names nothing, or names something that already passes, and its last line says how many files the list covers. A project that starts with the method has no such file.

### What it does not check

It is not a proof that the repository is right. These are left to whoever reads again:

- Whether a diagram can be drawn.
- Whether an outside link answers.
- The names of the stages of a card: it counts the ticked boxes, and it does not read what they say.
- The grades of evidence, the style beyond long dashes, and whether a fact is written in more than one place.
- A product named in another document. A project whose own system uses a model names it in its design and in its code. The names the checker looks for are written in the checker, and a product that is not there passes.
- What a report of a review says, and whether each finding has its decision.

### What it prints, on Windows

What it prints is UTF-8 on every system, so a file name with an accent is the same bytes everywhere. Its own messages have no accents: only the name of a file can bring one.

Windows PowerShell 5.1 reads what a program prints with the encoding of its console, which is not UTF-8 unless it is told so. When the answer of the checker is captured there, into a variable or through a pipe, a file name with an accent comes out with the accent broken. The line still names the right file. This line, run once in that window, mends it:

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
```

[PROVEN: tried in Project Boot, where this checker comes from, on Windows 11 with Windows PowerShell 5.1 and Python 3.14, on 2026-11-22, with a file whose name has an accent and the answer captured into a variable]

## The tools of the pages

Four programs generate the two pages of the project, the kanban and the architecture board ([record 0005](../docs/adr/0005-architecture-board-and-kanban.md)). They only read the repository, they use only what Python brings, and what they write is not versioned.

| Program | What it does | It reads | It writes |
|---|---|---|---|
| `backlog_md.py` | Reads the backlog for the others: the note at the top, the tables of columns, types and owners, and every card | `BACKLOG.md`, and the name of the project in `README.md` | Nothing |
| `kanban.py` | Checks that each card links to the records it names, and generates the kanban | `BACKLOG.md`, `kanban/template.html` and the names of the files in `docs/adr/` | `kanban/index.html` |
| `architecture_board.py` | Checks the model of the system and generates the architecture board | `docs/architecture-board/system.json`, its `template.html` and `BACKLOG.md` | `docs/architecture-board/index.html` |
| `build_site.py` | Builds the whole site: a home page, the two pages and the symbols of the project | The same sources, and `docs/brand/` | `tmp/site/`, or the folder it is given |

```sh
python tools/kanban.py
python tools/architecture_board.py
python tools/build_site.py
```

Each one ends with `Done:` and code 0, or names every problem, writes nothing and ends with code 1. Generating twice gives the same files: nothing in them depends on the date or on the machine.

```mermaid
flowchart LR
    B[BACKLOG.md] --> R[backlog_md.py]
    R --> K[kanban.py]
    R --> A[architecture_board.py]
    M[system.json] --> A
    K --> S[build_site.py]
    A --> S
    S --> P[The site:<br/>home, kanban and board]
```

### What `kanban.py` checks

A card links to every document it refers to ([`onboarding/how-we-work.md`](../onboarding/how-we-work.md), under "The architecture board and the kanban"). `kanban.py` checks the part of that rule a program can check: the decision records.

| Check | A line it prints |
|---|---|
| A card that names a decision record by its number has a link to the file of that record, in its `Detail` field or in its text | `BACKLOG.md: T02 names record 0003 and has no link to docs/adr/0003-aws-ireland-one-server-for-the-demo.md` |
| A record that a card names exists | `BACKLOG.md: T02 names record 0009, which is not in docs/adr/` |

It reads "record 0003", "records 0001 and 0002" and "records 0001 to 0003". It does not notice a document that is named in another way and not linked. For those, the page helps: a path in backticks that is in the repository is shown as a link.

### What `architecture_board.py` checks

It fails when one of these does not hold. Each line it prints names the object or the arrow.

| Check | A line it prints |
|---|---|
| Every object and every arrow has its fields, a known kind and a known state, and an id of its own | `the object webhook has no 'why'` |
| No two objects share a cell of the grid | `the objects person and webhook are in the same cell (0, 1)` |
| What is designed cites a card of the backlog that exists and is not done | `the object webhook is designed and cites no card that builds it` |
| What is implemented cites its code, or a document when it is outside the system | `the object webhook is implemented and cites no code` |
| An implemented arrow joins two implemented objects | `the arrow cloud-api>webhook is implemented, but one of its ends is designed` |
| Every path that is cited exists in the repository | `the object webhook cites docs/gone.md, which is not in the repository` |
| Every stop of a scenario and every object of the history exists | `stop 2 of the scenario question is at nowhere, which does not exist` |
| The date of the model is the date of the last entry of its history | `'updated' is 2026-12-01, and the last entry of the history is of 2026-12-02` |

It does not check the texts, the scenarios, or whether the code does what an arrow says: those are read again by hand in every change. How the model is written is in [`docs/architecture-board/README.md`](../docs/architecture-board/README.md).

### The tests

```sh
python tools/tests/test_boards.py
```

`tools/tests/test_boards.py` tries the four programs: it reads a sample backlog and the backlog of this repository, changes the model one thing at a time and expects the problem of each check, and generates the three pages. A check that is switched off is noticed. It ends with `OK`.

[PROVEN: run on 2026-12-01 with Python 3.13 on Linux and Python 3.14 on Windows 11, 16 cases, all passing. Both pages were opened as local files in Chrome for Testing 153, with no error in the console]

## When it is run

Whoever is working runs it, a person or an AI assistant, and GitHub runs it again after every push to `main`, with the workflow in `.github/workflows/check.yml`. That run writes nothing to the repository: a failed one shows beside the commit, and GitHub tells the owner. A repository that cannot run workflows takes that file out and says so here. The repository starts with no hook.

```mermaid
flowchart TD
    W[Write the document,<br/>the record or the code] --> R[Read it again]
    R --> U[Bring the changelog<br/>and the backlog up to date]
    U --> C[python tools/check.py]
    C --> Q{All good?}
    Q -- "No: it names each problem" --> F[Fix what each line names]
    F --> C
    Q -- Yes --> A{Are commit and push<br/>authorized for the task?}
    A -- Yes --> P[Commit and push]
    A -- No --> H[Hand over and ask for them]
```

- **Before every push.** What is pushed is what it passed on.
- **Before a card is closed, and before anything is handed over,** once the changelog and the backlog are up to date.
- **After every change to `BACKLOG.md`.** Most of its rules are about the backlog, and a card moved by hand is the easiest thing to get wrong.
- **Before a version,** from a new clone on a second machine.
- **After a change of the model of the board, of the backlog or of a template,** `python tools/build_site.py` is run too, and `python tools/tests/test_boards.py` when a tool or a template changed. GitHub runs both again after every push to `main`, with the workflow in `.github/workflows/publish.yml`, and then publishes the site.

When it fails, what each line names is fixed and it is run again. A push does not go out with it failing.

The project has a system since slice 1. So what is run at each of these moments is the one command, `python tools/one.py`, which runs the checker first.

## `one.py`, the one command

```sh
python tools/one.py
```

It runs the checker, then `board_code.py`, then the tests of the system with Maven, and it ends with `All good` or with code 1. The tests start the whole service from nothing on an empty database, so they need Java 21, Maven and Docker running. Without one of them it says which, and fails. On Windows it makes Maven trust the certificates that Windows trusts: a machine whose antivirus reads the HTTPS traffic cannot download a library otherwise.

## `board_code.py`, the board against the code

It fails when the architecture board and the code disagree. A part of the service is the package of the same name under `src/main/java/com/adlanda/chatbot/`, and a table whose object is `db/NAME` is the table `NAME` that a migration creates. Each one is implemented on the board when, and only when, the code has it. A package or a table that the board does not know is a problem too. It does not check whether the code does what an arrow says: that is still read by hand. Its tests are in `tools/tests/test_board_code.py`.
