<img src="docs/brand/symbol-main.svg" alt="The symbol of WhatsApp Chatbot" width="96">

# WhatsApp Chatbot

[![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![AI: builder and reviewer](https://img.shields.io/badge/AI-builder%20and%20reviewer-c0392b)](onboarding/how-we-work.md)
[![channel: WhatsApp Cloud API](https://img.shields.io/badge/channel-WhatsApp%20Cloud%20API-1f4fae)](docs/adr/0001-whatsapp-through-cloud-api.md)
[![status: under construction](https://img.shields.io/badge/status-under%20construction-yellow)](BACKLOG.md)
[![language: English](https://img.shields.io/badge/language-English-lightgrey)](onboarding/how-we-work.md)

WhatsApp Chatbot is an assistant that answers people's messages on WhatsApp.

## The boards

Two pages are generated from this repository and published after every push to `main`:

- [The architecture board](https://andresdiegolanda.github.io/whatsapp-chatbot/docs/architecture-board/): the system object by object, with what is implemented in a solid line and what is designed in dashed violet.
- [The kanban](https://andresdiegolanda.github.io/whatsapp-chatbot/kanban/): everything pending, card by card.

## Where to start

If you are new here, person or assistant, read the [`onboarding/`](onboarding/README.md) folder. It is enough to understand the project and to start working.

## State

The state of the project is the note at the top of the [backlog](BACKLOG.md), and nowhere else. What changed is in the [CHANGELOG](CHANGELOG.md).

## The rules of the project

A rule has a name and no number. It is cited by its name, in quotes: the rule "Nothing is deleted".

- **Documentation first.** Before the code come the onboarding folder, the design and the plan. The code follows the documents, and the documents are corrected when the code teaches something.
- **Grades of evidence.** Every technical claim carries its grade: PROVEN with its source, INFERRED, or ASSUMED with the card that verifies it. Nothing about a product, an API or a source is written from memory.
- **Decisions are records.** Every significant decision is a record under [`docs/adr/`](docs/adr/README.md): the decision, its reasons, the alternatives that were rejected, what it costs and what would reverse it.
- **Every change goes to the changelog.** A short entry in the [CHANGELOG](CHANGELOG.md): what changed, where, and the link to the document that holds the reason.
- **Diagrams.** A diagram goes where a drawing explains better than words, in Mermaid inside the Markdown. What is generated from a source is never edited by hand.
- **How it was made.** Every component has its page: what it does, why it exists, how it was built, what was tried, what failed and what was changed.
- **One language and one style.** English, in plain words and short sentences, with no long dashes in any file. A technical term is explained the first time it appears, or it is in the [glossary](onboarding/glossary.md).
- **Everything pending has an owner.** It lives in the [backlog](BACKLOG.md). Views are generated from that file.
- **Nothing is deleted.** What is no longer used moves to [`obsolete/`](obsolete/README.md).
- **The repository is the only handoff.** A new session starts from [`onboarding/`](onboarding/README.md) and needs nothing else.
- **Nothing sensitive.** Keys, personal data and material of other projects stay out of the repository.
- **Read again.** After every write, the file is read again and the change is checked.
- **One place per fact.** A figure, a value or a decision lives in one document, and the others link to it.
- **Temporary goes in `tmp/`.** That folder is not versioned.
- **One command.** What a program can check, a program checks: one command proves everything, and it is run before every push. GitHub runs it again after the push.
- **A review every week.** A reviewer that did not build what it reads looks for what is wrong, with no list to follow, and leaves a report of at most seven findings. The owner decides each one.
- **The board is the system.** The [architecture board](docs/architecture-board/README.md) shows the system as it is: every change of the system is made on it in the same change, and a request cites its objects. The [kanban](kanban/README.md) shows the backlog, read only.
- **Roles, not products.** An AI assistant is named by what it does here, the builder or the reviewer, and no page of the method names the product behind it.

How each rule is followed in a session is in [`onboarding/how-we-work.md`](onboarding/how-we-work.md).
