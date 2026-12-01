# CHANGELOG

Each entry says what changed, where, and links to the document that holds the reason. The newest go first.

## 2026-12-01

- A card links to every document it refers to, and the kanban shows those links on the card, by their path (T08). The rule is in [`onboarding/how-we-work.md`](onboarding/how-we-work.md), under "The architecture board and the kanban", and in [`BACKLOG.md`](BACKLOG.md), under "How a card is written". `tools/kanban.py` fails when a card names a decision record and has no link to it ([`tools/README.md`](tools/README.md)). T02 and T03, in `BACKLOG.md`, now link the records they name.
- Whatever is named from the repository comes with exactly where it is, and not with its number alone: a record with its path, a card with its file and its heading, an object of the board with its reference. The rule is in [`onboarding/how-we-work.md`](onboarding/how-we-work.md), under "How the owner is told" and under "Style". The note at the top of [`BACKLOG.md`](BACKLOG.md) now gives the path of each record it names.
- The kanban and the architecture board, two pages generated from the repository and published on GitHub Pages ([record 0005](docs/adr/0005-architecture-board-and-kanban.md), T07). The kanban shows the cards of the backlog ([`kanban/README.md`](kanban/README.md)). The architecture board shows the system object by object, with what is implemented in a solid line and what is designed in dashed violet ([`docs/architecture-board/README.md`](docs/architecture-board/README.md)): its first model has 23 objects, 3 of them implemented. Their tools and their tests are in [`tools/README.md`](tools/README.md), and the new rule, "The board is the system", in [`README.md`](README.md) and [`onboarding/how-we-work.md`](onboarding/how-we-work.md).
- T02 moves to Waiting: it goes on when record 0003 is accepted or rejected.

## 2026-11-28

- The official symbols of the project go to [`docs/brand/`](docs/brand/README.md), in a main and a simplified version, as SVG and PNG. [`README.md`](README.md) shows the main one.
- The repository is under the MIT License: [`LICENSE`](LICENSE), the badge of [`README.md`](README.md) and [record 0004](docs/adr/0004-mit-license.md) (T06).
- [`README.md`](README.md) shows five badges: license, AI, channel, status and language. The license is not chosen yet (T06).
- Record 0003, proposed: the system runs on AWS in Ireland, on ECS Express Mode, with RDS for PostgreSQL and pgvector ([docs/adr/0003-aws-ireland-ecs-express-rds.md](docs/adr/0003-aws-ireland-ecs-express-rds.md), T02). T03 gets the check of the first bill.
- `.vscode/`, the settings of the Markdown and Mermaid preview, entered the repository with the acceptance of records 0001 and 0002. Two long dashes in the comments of its stylesheet become commas, so the checker passes again.
- Records 0001 and 0002 accepted ([docs/adr/README.md](docs/adr/README.md), T02). The first version gives a person a way to reach the client when asked, as record 0001 says ([`onboarding/project.md`](onboarding/project.md)).
- In [`onboarding/project.md`](onboarding/project.md), the Spanish form of Spain is written tú, with its accent.
- Record 0002, proposed: the system is built in Java 21 with Spring Boot 4 and Spring AI 2.0, with Maven ([docs/adr/0002-java-spring-boot-spring-ai.md](docs/adr/0002-java-spring-boot-spring-ai.md), T02).
- The proof of concept of November goes to [`docs/proof-of-concept.md`](docs/proof-of-concept.md), without personal data or account identifiers. From it, [`onboarding/project.md`](onboarding/project.md) takes the demo of Uruguay and Spain, the answers in Spanish and the source of each answer, and record 0001 takes the demo line, the free tier of service messages and the app that has to be published (T02).
- Record 0001, proposed: the system talks to WhatsApp through Meta's Cloud API ([docs/adr/0001-whatsapp-through-cloud-api.md](docs/adr/0001-whatsapp-through-cloud-api.md), T02). The owner reads one clause of the WhatsApp terms (T05), and seven terms of the record go to the [glossary](onboarding/glossary.md).
- What the project is, who it is for, what goes into its first version and how we know it works: [`onboarding/project.md`](onboarding/project.md) (T01). The terms client, instance, knowledge base, memory and person go to the [glossary](onboarding/glossary.md), and T02 gets the four points it has to decide.
- The repository starts with the method: the rules in `README.md`, the `onboarding/` folder, the [backlog](BACKLOG.md) and the checker in `tools/check.py` (T04).
