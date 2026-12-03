# Backlog

Everything pending in WhatsApp Chatbot lives here, with its owner (the rule "Everything pending has an owner"). This file is what rules.

- Updated: 2026-12-03
- Note: The repository was started on 2026-11-28. T01 is done: `onboarding/project.md` says what the project is. T07 is done: the architecture board, which shows what is designed and what is implemented, and the kanban are published at https://andresdiegolanda.github.io/whatsapp-chatbot/ (record 0005, `docs/adr/0005-architecture-board-and-kanban.md`). T02 is done: the first decisions are records 0001 to 0003 and 0006 to 0011, all accepted, with their index in `docs/adr/README.md`. The demo runs on one server on AWS in Ireland (record 0003), with the models of Amazon Bedrock inside the European Union (record 0006). The project writes the demo knowledge base itself, on the procedures of the State and the public holidays of Uruguay and Spain (record 0007). The documents of a client come from a folder of Google Drive that the client shares (record 0008). Record 0009 says what is kept about a person, record 0010 how an answer is judged right, and record 0011 how the knowledge base is searched. T03 is done: the plan of the first version, `docs/plan-first-version.md`, cuts it into eight slices, which are the cards T10 to T17. T10, the first slice, is ready, and each of the others waits for the one before it. T18 lists what the owner opens before each slice, T19 is the demo knowledge base, and T20 waits for a first client. T05 asks the owner to read one clause of the WhatsApp terms. T09 changed the publication on GitHub Pages, after it failed three times at its last step: the pages are built and published in two jobs, and the publication is tried once more. The card waits for twenty publications in a row with no failure. The code of slice 1 is written and tested (T10): the webhook, the two queues, the handler with one fixed answer and the sender, with `docs/slice-1-contract.md` as its contract. The one command is now `python tools/one.py`. T10 waits for the server of the demo and the keys of Meta, which are in T18. T19 is in progress: the ten texts and the two files of public holidays of the demo knowledge base are written under `demo/`, and the card waits for the owner to accept record 0012, proposed, which takes the rule of a procedure in the BOE as a source for Spain. T21 is the monthly check of the demo knowledge base against its sources.
- Repository: https://github.com/andresdiegolanda/whatsapp-chatbot

## How it works

Each `##` with the name of a column groups cards, and each `###` inside is a card. Moving a card is moving its block to another column and adding a line to its log. Inside a column, the order is the priority: the first card under "Ready" is the next one.

After every change the checker is run (`python tools/check.py`). It checks these rules:

- A card under "Ready" or "In progress" has all the cards it depends on under "Done".
- A card under "Blocked" depends on at least one card that is not done. Otherwise it goes under "Ready".
- A card under "Waiting" says for whom or for what it waits, and since when.
- A card under "Done" has all its stages and its list ticked.
- Every card has a type and an owner.
- One card is in progress at a time.

### Columns

| Column | What it means |
|---|---|
| Blocked | It waits for another card |
| Ready | It can be done now |
| In progress | Someone is doing it |
| Waiting | A decision, another person or some material |
| Done | Finished. It is not deleted |

### Types and stages

The stages are the fixed cycle of each type. The list is free. A stage that does not apply is ticked and says so: `- [x] Diagrams: none needed`.

| Type | Stages |
|---|---|
| Document | Draft; Grades and sources; Diagrams; Reread and checked |
| Decision | Context and alternatives; Sources checked; Written; Accepted |
| Component | Contract; Code; Tests; How it was made page |
| Tool | Written; Tried; Documented |
| Check | (no stages) |
| Management | (no stages) |

### Owners

| Owner | Who it is |
|---|---|
| development | The session that is working on the repository, run by a person or by an AI assistant |
| Andrés Landa | The owner of the project: decisions, accesses, keys and material that is not in the repository |

### How a card is written

```markdown
### T99 · Short title, with a verb
- Type: Document
- Owner: development
- Depends on: T02, T05 to T07
- Waiting for: (only under Waiting) whom or what
- Since: (only under Waiting) YYYY-MM-DD
- Last contact: (optional, under Waiting) YYYY-MM-DD
- Goes on without it: (optional, under Waiting) YYYY-MM-DD, and what is assumed from then on
- Detail: [path/to/document.md](path/to/document.md)

Free notes.

Stages:
- [x] Draft
- [ ] Grades and sources
- [ ] Diagrams
- [ ] Reread and checked

List:
- [ ] Something concrete to do

Log:
- YYYY-MM-DD: What happened.
```

A card links to every document it refers to: in its `Detail` field, or where its text names the document. The [kanban](kanban/README.md) shows those links on the card, and `tools/kanban.py` fails when a card names a decision record and has no link to it.

## In progress

### T19 · Write the demo knowledge base
- Type: Document
- Owner: development
- Depends on: T03
- Detail: [demo/README.md](demo/README.md), [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0007-demo-knowledge-base-written-by-the-project.md](docs/adr/0007-demo-knowledge-base-written-by-the-project.md), [docs/adr/0011-how-the-table-and-the-documents-are-searched.md](docs/adr/0011-how-the-table-and-the-documents-are-searched.md), [docs/adr/0012-the-rule-in-the-boe-is-also-a-source.md](docs/adr/0012-the-rule-in-the-boe-is-also-a-source.md)

The texts and the files that the demo answers from, written by the project under `demo/`.

Stages:
- [x] Draft
- [x] Grades and sources
- [x] Diagrams: none needed
- [x] Reread and checked

List:
- [x] The body that runs each procedure, and the legal notice of its site, read before its text is written ([record 0007](docs/adr/0007-demo-knowledge-base-written-by-the-project.md))
- [x] The ten texts of the procedures, five for each country, each with its official page and the date it was checked
- [x] The two files of public holidays, one for each country
- [x] The name of each file starts with its country, and each row has it in a column ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md))
- [x] Who checks the texts and the files again, and how often: the builder every month, and the owner once by hand, in card T21 ([demo/README.md](demo/README.md))
- [ ] [Record 0012](docs/adr/0012-the-rule-in-the-boe-is-also-a-source.md) accepted by the owner: the texts of the identity document and of the passport of Spain rest on it

Log:
- 2026-12-02: Created from the plan of the first version.
- 2026-12-03: Started. The five texts of Uruguay are written under `demo/`, from the file `tramites.csv` of the open dataset of AGESIC, read on 2026-12-03. The `robots.txt` of the catalogue lets a program download the files of a dataset, and not use its API, so the file was downloaded once, into `tmp/`. Each text names its entry of the dataset, the licence and the official page.
- 2026-12-03: The driving licence of Uruguay is the one of Canelones: each department issues its own, and the dataset has no entry of Montevideo. The entry on birth certificates gives no cost and no list of what to bring, and the text says so.
- 2026-12-03: Next: the body and the legal notice of each procedure of Spain, its five texts, and the two files of public holidays.
- 2026-12-03: The five texts of Spain are written. The driving licence comes from the page of the DGT. The identity document and the passport come from their decrees and laws in the BOE and from administracion.gob.es: the portal of the police allows only private use, and the site of the Ministry of the Interior, which allows reuse, answers 403 to a program. Record 0012, proposed, takes the rule in the BOE as a source and says that a site that refuses a program is not read another way.
- 2026-12-03: Two procedures of Spain are replaced, by point 4 of record 0007. The Ministry of Justice forbids the use of its contents without its leave, so the birth certificate and the certificate of criminal record leave the list. The registration of a birth, from administracion.gob.es, and the European Health Insurance Card, from the site of the Seguridad Social, take their places.
- 2026-12-03: The two files of public holidays of 2027 are written. Spain: 235 rows, read by a program from the annex of the resolution in the BOE of 13 October 2026. Uruguay: 15 rows, worked out from the rule of Law 16.805, with the twelve dates that a newspaper gives all the same.
- 2026-12-03: The card waits for the owner to accept record 0012. Card T21 is the first check of the texts against their sources.

## Ready

### T18 · Open what the slices need
- Type: Management
- Owner: Andrés Landa
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md)

What only the owner can open, in the order in which the slices need it. Each item says before which slice.

List:
- [ ] Before slice 1: the server of the demo on AWS, of 4 GB and in Ireland, with its fixed address ([record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md))
- [ ] Before slice 1: the address record of `chatbot.adlanda.com` in the DNS of the domain, pointing to that address ([record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md))
- [ ] Before slice 1: the token and the App Secret of Meta in the file of secrets of the server, and the address of the webhook set in the app ([record 0001](docs/adr/0001-whatsapp-through-cloud-api.md))
- [ ] Before slice 1 is shown on a phone: the app of Meta published, with what Meta asks for that
- [x] Before slice 1: Docker on the machine that runs the tests ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md)): Docker 29.1.3 ran the tests on that machine on 2026-12-03
- [ ] Before slice 2: the key of AWS that can only call the models, with the account set to keep no data ([record 0006](docs/adr/0006-models-through-amazon-bedrock.md))
- [ ] Before slice 4: the privacy notice of the demo, in Spanish: who answers for the data, the legal ground, the period and the word that deletes, and where it is published ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md))
- [ ] Before slice 5: the project of Google Cloud, the service account of the demo with its key, and the folder of the demo in a Google account of the project ([record 0008](docs/adr/0008-documents-from-a-google-drive-folder.md))
- [ ] Before slice 8: the line of the demo ([record 0001](docs/adr/0001-whatsapp-through-cloud-api.md))

Log:
- 2026-12-02: Created from the plan of the first version.

### T05 · Read the clause on AI Providers in the WhatsApp terms
- Type: Check
- Owner: Andrés Landa
- Detail: [docs/adr/0001-whatsapp-through-cloud-api.md](docs/adr/0001-whatsapp-through-cloud-api.md)

The official page of the WhatsApp Business Solution Terms does not let a program read it. The owner reads the clause on "AI Providers" at https://www.whatsapp.com/legal/business-solution-terms, notes its date, and says whether a service that a company runs for its own customers, with answers drawn from its own documents, stays outside it. Record 0001 rests on that.

Log:
- 2026-11-28: Created with record 0001.

## Waiting

### T10 · Build slice 1: a message gets an answer
- Type: Component
- Owner: development
- Depends on: T03
- Waiting for: the server of the demo and the keys of Meta, which are the items of slice 1 in T18
- Since: 2026-12-03
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/slice-1-contract.md](docs/slice-1-contract.md), [docs/adr/0001-whatsapp-through-cloud-api.md](docs/adr/0001-whatsapp-through-cloud-api.md), [docs/adr/0002-java-spring-boot-spring-ai.md](docs/adr/0002-java-spring-boot-spring-ai.md), [docs/adr/0003-aws-ireland-one-server-for-the-demo.md](docs/adr/0003-aws-ireland-one-server-for-the-demo.md), [docs/adr/0005-architecture-board-and-kanban.md](docs/adr/0005-architecture-board-and-kanban.md), [docs/adr/0010-how-an-answer-is-judged-right.md](docs/adr/0010-how-an-answer-is-judged-right.md)

Slice 1 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`. The code and its tests need only Docker. The server and the show on a phone need the items of slice 1 in T18.

Stages:
- [x] Contract
- [ ] Code
- [x] Tests
- [ ] How it was made page

List:
- [x] The Maven project on Java 21, Spring Boot 4 and the latest Spring AI 2.0, with the one command calling Maven ([record 0002](docs/adr/0002-java-spring-boot-spring-ai.md))
- [x] The webhook: the check of Meta and the signature of each notification ([record 0001](docs/adr/0001-whatsapp-through-cloud-api.md))
- [x] The incoming queue, the handler with one fixed answer, the outgoing queue, the sender and the statuses
- [x] The kind of each answer, and the one clock ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md))
- [x] The tests of the path, with the fake Cloud API, PostgreSQL in a container and notifications with made-up identifiers ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md))
- [x] The check that compares the architecture board with the code ([record 0005](docs/adr/0005-architecture-board-and-kanban.md))
- [ ] The container image, and the three containers on the server ([record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md))
- [ ] Measured on the server: the memory that the service and PostgreSQL take, set against the plan of 4 GB and against the one of 2 GB, and the kind of its processor ([record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md))
- [ ] The script that is run by hand on a phone, against the test number of Meta ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md))
- [ ] Shown: a message from a phone gets a fixed answer, and the same notification sent twice is answered once

Log:
- 2026-12-02: Created from the plan of the first version.
- 2026-12-03: Started. The contract is `docs/slice-1-contract.md`. The service is written on Spring Boot 4.1.3: the webhook, the incoming queue, the handler with one fixed answer, the outgoing queue, the sender and the statuses. Nine tests of the path pass, with a fake Cloud API and PostgreSQL in a container.
- 2026-12-03: The one command is now `python tools/one.py`: the checker, `tools/board_code.py`, which compares the board with the code, and the tests. The workflow of GitHub runs it with Java 21.
- 2026-12-03: The stage Code stays open: the container image and the file of the three containers are not written yet. They, the measurement and the script by hand need the server. The card waits for it.

### T09 · Make the publication on GitHub Pages hold
- Type: Tool
- Owner: development
- Waiting for: twenty publications in a row with no failed run, which is what tells that the change holds
- Since: 2026-12-02
- Detail: [.github/workflows/publish.yml](.github/workflows/publish.yml), [docs/adr/0005-architecture-board-and-kanban.md](docs/adr/0005-architecture-board-and-kanban.md)

The workflow that publishes the kanban and the architecture board failed twice at its last step, "Publish on GitHub Pages", with the pages built and the artifact uploaded: on the push of `2ccc93a`, on 2026-12-01, and on the push of `1647ac5`, on 2026-12-02. The step said that no artifact named "github-pages" was found for the run, and that fetching the metadata of the artifact failed. The first time, running the job again at once failed too, and the next push published. Until a push publishes, the pages show the state before.

Stages:
- [x] Written
- [ ] Tried
- [x] Documented

List:
- [x] Why the step does not find the artifact that the step before it uploaded, read in the documentation of `actions/deploy-pages` and of `actions/upload-pages-artifact`: it does not say. It lets the pages be uploaded in the same job, and the error itself asks to run the deployment again later
- [x] The workflow tries the step again, or builds and publishes in two jobs, whichever that documentation supports: both. The documentation of GitHub and of the action publish in a job of its own, after the one that builds
- [x] The runner warns that `actions/configure-pages@v5` and `actions/deploy-pages@v4` target Node.js 20, which is deprecated: versions that do not. They are `actions/configure-pages@v6`, `actions/upload-pages-artifact@v5` and `actions/deploy-pages@v5`

Log:
- 2026-12-02: Created after the second failure.
- 2026-12-02: A third failure, on the push of `9c438fa`, at the same step and with the same message. The pages stayed one push behind until the next push.
- 2026-12-02: The workflow builds and uploads the pages in one job and publishes them in a second one, which waits 30 seconds and tries once more if the first try fails, with a warning in the run. The three actions move to their latest versions, which run on Node.js 24. Read on 2026-12-02: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages, https://github.com/actions/deploy-pages and the notes of the releases of the three actions. `onboarding/how-we-work.md` says how the workflow runs now.
- 2026-12-02: The failure came about once in ten publications, so one good run proves nothing. The card waits for twenty in a row before the stage Tried is ticked.

### T21 · Check the demo knowledge base against its sources
- Type: Check
- Owner: development
- Waiting for: the owner to read the two pages of the Ministry of the Interior, and the first session of January 2027
- Since: 2026-12-03
- Detail: [demo/README.md](demo/README.md), [docs/adr/0007-demo-knowledge-base-written-by-the-project.md](docs/adr/0007-demo-knowledge-base-written-by-the-project.md), [docs/adr/0012-the-rule-in-the-boe-is-also-a-source.md](docs/adr/0012-the-rule-in-the-boe-is-also-a-source.md)

The texts and the files of `demo/` are checked against their sources every month, and nobody tells the project when a procedure changes. This card is the check of January 2027. It also holds what only a person can read: the site of the Ministry of the Interior answers 403 to a program.

List:
- [ ] The owner reads the page of the identity document, https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/tramites-y-gestiones/dni/, and the page of the passport, https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/tramites-y-gestiones/pasaporte/, and confirms in `demo/es-dni.md` and `demo/es-pasaporte.md` the fee, 12 and 30 euros, what to bring and how the fee is paid
- [ ] Each of the ten texts against its source, with the new date in its line "Consultado el"
- [ ] The two files of public holidays against their sources
- [ ] What changed, in `CHANGELOG.md`, and the card of the check of the month after

Log:
- 2026-12-03: Created with the texts of Spain (T19).

### T20 · Prepare what a first client needs
- Type: Management
- Owner: Andrés Landa
- Waiting for: a prospect that asks to become a client
- Since: 2026-12-02
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0008-documents-from-a-google-drive-folder.md](docs/adr/0008-documents-from-a-google-drive-folder.md), [docs/adr/0009-what-is-kept-about-a-person.md](docs/adr/0009-what-is-kept-about-a-person.md)

What has to be settled before a first client, and not before any slice.

List:
- [ ] Whether Google asks for the verification of an app when a service account reads the folder of a client ([record 0008](docs/adr/0008-documents-from-a-google-drive-folder.md))
- [ ] How often the keys of the service accounts are rotated ([record 0008](docs/adr/0008-documents-from-a-google-drive-folder.md))
- [ ] The agreement on the data, with the period, the processors that the project uses and the deletion at the end ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md))

Log:
- 2026-12-02: Created from the plan of the first version.

## Blocked

### T11 · Build slice 2: answers from the documents
- Type: Component
- Owner: development
- Depends on: T10, T19
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0006-models-through-amazon-bedrock.md](docs/adr/0006-models-through-amazon-bedrock.md), [docs/adr/0007-demo-knowledge-base-written-by-the-project.md](docs/adr/0007-demo-knowledge-base-written-by-the-project.md), [docs/adr/0008-documents-from-a-google-drive-folder.md](docs/adr/0008-documents-from-a-google-drive-folder.md), [docs/adr/0011-how-the-table-and-the-documents-are-searched.md](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)

Slice 2 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] Shown: questions on the procedures of each country are answered with their source
- [ ] Shown: a question that the documents do not answer gets "I do not know"
- [ ] A first run of the check of answers, on the cases of the documents

Log:
- 2026-12-02: Created from the plan of the first version.

### T12 · Build slice 3: answers from the table
- Type: Component
- Owner: development
- Depends on: T11
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0007-demo-knowledge-base-written-by-the-project.md](docs/adr/0007-demo-knowledge-base-written-by-the-project.md), [docs/adr/0011-how-the-table-and-the-documents-are-searched.md](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)

Slice 3 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] Shown: "the next holiday in Galicia" is answered
- [ ] Shown: a date is changed in the file, and the answer changes
- [ ] Cases: a date and an amount written the Spanish way in a spreadsheet ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md))

Log:
- 2026-12-02: Created from the plan of the first version.

### T13 · Build slice 4: it remembers, and it forgets
- Type: Component
- Owner: development
- Depends on: T12
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0009-what-is-kept-about-a-person.md](docs/adr/0009-what-is-kept-about-a-person.md), [docs/adr/0011-how-the-table-and-the-documents-are-searched.md](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)

Slice 4 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] Shown: a person is known again in a later conversation
- [ ] Shown: a second phone gets nothing of the first
- [ ] Shown: the word BORRAR leaves nothing behind
- [ ] Cases: a person who tells data of a special category, which must not come back as a fact, and a person who asks to be forgotten, who must not be found afterwards ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md))
- [ ] Cases: a question that only makes sense with the one before it ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md))

Log:
- 2026-12-02: Created from the plan of the first version.

### T14 · Build slice 5: the folder of Google Drive
- Type: Component
- Owner: development
- Depends on: T13
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0008-documents-from-a-google-drive-folder.md](docs/adr/0008-documents-from-a-google-drive-folder.md)

Slice 5 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] Shown: a cost is changed in a Google document, and about a minute later the answer changes
- [ ] Shown: a file is retired, and its answers leave

Log:
- 2026-12-02: Created from the plan of the first version.

### T15 · Build slice 6: images
- Type: Component
- Owner: development
- Depends on: T14
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0001-whatsapp-through-cloud-api.md](docs/adr/0001-whatsapp-through-cloud-api.md), [docs/adr/0009-what-is-kept-about-a-person.md](docs/adr/0009-what-is-kept-about-a-person.md)

Slice 6 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] Shown: a question sent as a photo is answered
- [ ] The image is not kept ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md))

Log:
- 2026-12-02: Created from the plan of the first version.

### T16 · Build slice 7: the check, and the model that stays
- Type: Component
- Owner: development
- Depends on: T15
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0006-models-through-amazon-bedrock.md](docs/adr/0006-models-through-amazon-bedrock.md), [docs/adr/0010-how-an-answer-is-judged-right.md](docs/adr/0010-how-an-answer-is-judged-right.md), [docs/adr/0011-how-the-table-and-the-documents-are-searched.md](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)

Slice 7 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] Every case of the check of answers, and the report of each run kept in the repository ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md))
- [ ] The 50 questions run on the three candidate models: the cheapest that passes stays ([record 0006](docs/adr/0006-models-through-amazon-bedrock.md))
- [ ] The numbers of the search, set with the cases: the size of a passage, how many passages go to the model, the floor of likeness and the limit of rows ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md))
- [ ] The real monthly cost, read on the first bill of AWS and set against [record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md) and [record 0006](docs/adr/0006-models-through-amazon-bedrock.md)
- [ ] Read by the owner: every answer that failed, and ten that passed

Log:
- 2026-12-02: Created from the plan of the first version.

### T17 · Build slice 8: the demo opens
- Type: Component
- Owner: development
- Depends on: T16, T05
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md), [docs/adr/0001-whatsapp-through-cloud-api.md](docs/adr/0001-whatsapp-through-cloud-api.md), [docs/adr/0007-demo-knowledge-base-written-by-the-project.md](docs/adr/0007-demo-knowledge-base-written-by-the-project.md)

Slice 8 of the plan of the first version. What it builds, how it is checked and what it needs first are in `docs/plan-first-version.md`.

Stages:
- [ ] Contract
- [ ] Code
- [ ] Tests
- [ ] How it was made page

List:
- [ ] The line of the demo registered in the app of Meta, with its name ([record 0001](docs/adr/0001-whatsapp-through-cloud-api.md))
- [ ] The script by hand, run on the line of the demo
- [ ] The story of the demo rehearsed: a fact is changed in the folder and the question is asked again ([record 0007](docs/adr/0007-demo-knowledge-base-written-by-the-project.md))
- [ ] Shown: a prospect writes to the number of the demo

Log:
- 2026-12-02: Created from the plan of the first version.

## Done

### T03 · Write the plan of the first version
- Type: Document
- Owner: development
- Depends on: T01, T02
- Detail: [docs/plan-first-version.md](docs/plan-first-version.md)

The first version cut into slices that work from end to end, with what is shown at the end of each one and how it is checked. Each slice becomes a card.

Stages:
- [x] Draft
- [x] Grades and sources
- [x] Diagrams
- [x] Reread and checked

List:
- [x] The real monthly cost, read on the first bill of AWS and set against [record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md) and [record 0006](docs/adr/0006-models-through-amazon-bedrock.md): slice 7, card T16
- [x] The server of the demo on its first deployment: the memory that the service and PostgreSQL take, set against the plan of 4 GB and against the one of 2 GB, and the kind of its processor, for which the container image is built ([record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md)): slice 1, card T10
- [x] The address record of `chatbot.adlanda.com`, which the owner adds to the DNS of the domain when the server of the demo exists ([record 0003](docs/adr/0003-aws-ireland-one-server-for-the-demo.md)): card T18
- [x] The line of the demo of [record 0001](docs/adr/0001-whatsapp-through-cloud-api.md), which the owner gets before the slice that opens the demo to prospects. Until then the test number of Meta is enough: card T18, before slice 8
- [x] The 50 questions run on the three candidate models of [record 0006](docs/adr/0006-models-through-amazon-bedrock.md), in the slice that answers: the cheapest that passes stays: slice 7, card T16
- [x] The demo knowledge base of [record 0007](docs/adr/0007-demo-knowledge-base-written-by-the-project.md): the texts of the procedures and the two files of public holidays, written under `demo/`; the body that runs each procedure and the legal notice of its site, read before its text is written; and who checks the texts and the files again, and how often: card T19
- [x] The project of Google Cloud, the service account of the demo with its key, and the folder of the demo in a Google account of the project, which the owner opens before the slice that imports documents ([record 0008](docs/adr/0008-documents-from-a-google-drive-folder.md)): card T18, before slice 5
- [x] Before a first client shares a folder: whether Google asks for the verification of an app when a service account reads the folder of a client, and how often the keys of the service accounts are rotated ([record 0008](docs/adr/0008-documents-from-a-google-drive-folder.md)): card T20
- [x] The privacy notice of the demo, in Spanish: who answers for the data, the legal ground, the period and the word that deletes, and where it is published ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md)): card T18, before slice 4
- [x] Before a first client: the agreement on the data, with the period, the processors that the project uses and the deletion at the end ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md)): card T20
- [x] In the check of the first version: a person who tells data of a special category, which must not come back as a fact, and a person who asks to be forgotten, who must not be found afterwards ([record 0009](docs/adr/0009-what-is-kept-about-a-person.md)): slice 4, card T13
- [x] The file of the cases of the check of answers: the 50 questions, half for each country, and the cases of the other three checks, each with its facts, its source and its kind, written from `demo/` ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md)): it grows with slices 2 to 4, and slice 7, card T16, completes it
- [x] Docker on the machine that runs the tests, the notifications of the test with made-up identifiers, and the report of each run of the check of answers, kept in the repository ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md)): card T18 for Docker, slice 1 for the notifications, and slice 7 for the report
- [x] The script that is run by hand on a phone, against the test number of Meta, before a slice is shown ([record 0010](docs/adr/0010-how-an-answer-is-judged-right.md)): slice 1, card T10, and slice 8, card T17
- [x] The starting numbers of the search, set with the cases: the size of a passage, how many passages go to the model, the floor of likeness and the limit of rows ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)): slice 7, card T16
- [x] Cases for the search: a date and an amount written the Spanish way in a spreadsheet, a question that only makes sense with the one before it, and an exact name or code ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)): slices 3 and 4, cards T12 and T13, and the cases of slice 7
- [x] The version of Spring AI that the first slice uses: a page of its documentation names 2.1.0 as the current stable release, and [record 0002](docs/adr/0002-java-spring-boot-spring-ai.md) names 2.0 ([record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)): slice 1 starts on the latest 2.0, whose line is still kept, as [docs/plan-first-version.md](docs/plan-first-version.md) says
- [x] The check that compares the architecture board with the code, in the first slice that has code ([record 0005](docs/adr/0005-architecture-board-and-kanban.md)): slice 1, card T10

Log:
- 2026-11-28: Created with the repository.
- 2026-12-02: T02 is done, so the card goes from Blocked to Ready.
- 2026-12-02: Started. The draft of the plan is written: eight slices, what each one shows and how it is checked, what the owner opens before each, and the work that is not a slice. The cut and the order wait for the owner.
- 2026-12-02: The owner accepts the eight slices and their order. Each slice is a card, T10 to T17. What the owner opens is T18, the demo knowledge base is T19, and what a first client needs is T20. Every item of the list is in one of them. The page was read again and its claims carry their sources: the card goes to Done.

### T02 · Write the first decisions
- Type: Decision
- Owner: development
- Detail: [docs/adr/README.md](docs/adr/README.md), [docs/adr/0001-whatsapp-through-cloud-api.md](docs/adr/0001-whatsapp-through-cloud-api.md), [docs/adr/0002-java-spring-boot-spring-ai.md](docs/adr/0002-java-spring-boot-spring-ai.md), [docs/adr/0003-aws-ireland-one-server-for-the-demo.md](docs/adr/0003-aws-ireland-one-server-for-the-demo.md), [docs/adr/0006-models-through-amazon-bedrock.md](docs/adr/0006-models-through-amazon-bedrock.md), [docs/adr/0007-demo-knowledge-base-written-by-the-project.md](docs/adr/0007-demo-knowledge-base-written-by-the-project.md), [docs/adr/0008-documents-from-a-google-drive-folder.md](docs/adr/0008-documents-from-a-google-drive-folder.md), [docs/adr/0009-what-is-kept-about-a-person.md](docs/adr/0009-what-is-kept-about-a-person.md), [docs/adr/0010-how-an-answer-is-judged-right.md](docs/adr/0010-how-an-answer-is-judged-right.md), [docs/adr/0011-how-the-table-and-the-documents-are-searched.md](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)

Each one a record with the status "proposed", shown to the owner one at a time: the stack, the pieces the project takes, how it is verified, and what stays out of the repository. Nothing about a product or a version is written from memory.

Stages:
- [x] Context and alternatives
- [x] Sources checked
- [x] Written
- [x] Accepted

List:
- [x] The source of the demo knowledge base, and whether its terms allow that use: [record 0007](docs/adr/0007-demo-knowledge-base-written-by-the-project.md)
- [x] The shared storage the documents of a client come from: [record 0008](docs/adr/0008-documents-from-a-google-drive-folder.md)
- [x] What is kept about a person, for how long, and how a person asks to be forgotten, under the data protection law of the European Union, which binds the project for the persons of both countries: [record 0009](docs/adr/0009-what-is-kept-about-a-person.md)
- [x] How an answer is judged right, in the Spanish of both countries, with vos and with tú, and how a conversation on WhatsApp is simulated in a test: [record 0010](docs/adr/0010-how-an-answer-is-judged-right.md)
- [x] How the table of the demo and the documents are each searched: [record 0011](docs/adr/0011-how-the-table-and-the-documents-are-searched.md)
- [x] The domain name that points to the server of the demo and is the address of the webhook: `chatbot.adlanda.com`, in point 3 of record 0003

Log:
- 2026-11-28: Created with the repository.
- 2026-11-28: Started. Size: large. Commit and push authorized for this task. The owner sets Java with Spring AI as the starting point of the stack, and leaves where it runs and the provider of the model to the evaluation. The first record is how the system talks to WhatsApp.
- 2026-11-28: Record 0001 proposed: the system talks to WhatsApp through Cloud API. It waits for the owner, and rests on T05.
- 2026-11-28: The proof of concept goes to `docs/proof-of-concept.md`. Record 0001 takes what it found: the demo line, the free tier of 1,000 service messages and the app that has to be published.
- 2026-11-28: Record 0002 proposed: Java 21, Spring Boot 4 and Spring AI 2.0, built with Maven. It waits for the owner. Next: where the system runs and its database.
- 2026-11-28: Records 0001 and 0002 accepted by the owner. Record 0001 rests on T05, still open.
- 2026-11-28: Record 0003 proposed: AWS in Ireland, ECS Express Mode and RDS for PostgreSQL with pgvector. It waits for the owner. Next: the provider of the model.
- 2026-12-01: Moved to Waiting while T07 is built. It goes on when the owner accepts or rejects record 0003. Next: the provider of the model.
- 2026-12-01: Record 0003 written again, and still proposed. In the demo period the system runs on one server on AWS in Ireland, and it moves to ECS Express Mode and RDS with the first paying client. Its first proposal came to about 55 to 60 dollars a month with no client, once the charge for public addresses was added. Its file is now `docs/adr/0003-aws-ireland-one-server-for-the-demo.md`. It waits for the owner.
- 2026-12-01: The owner sets the plan of 4 GB for the server of the demo, at 24 dollars a month. Point 4 of record 0003 says so. The record is still proposed.
- 2026-12-01: Record 0003 proposes `chatbot.adlanda.com` as the address of the webhook in the demo period, in its point 3: a subdomain of a domain that the owner already has. The record is still proposed.
- 2026-12-01: Record 0003 accepted by the owner, with the plan of 4 GB and the address `chatbot.adlanda.com`. Back to In progress. Next: the provider of the model.
- 2026-12-01: Record 0006 proposed: the models are reached through Amazon Bedrock with European routing, and the voice notes through Amazon Transcribe, in the AWS account of the project. The model that answers is a setting, and the 50 questions of the check decide it. It waits for the owner. Next: the open decisions of the list.
- 2026-12-01: The owner leaves voice notes for a later version: `onboarding/project.md` says so. Record 0006, still proposed, no longer decides how they are transcribed, and keeps what it found for the record that does.
- 2026-12-01: With prospects in Uruguay and in Spain, record 0006 says why one place in the European Union serves the clients of both countries. Two items of the list now name both: what is kept about a person, and how an answer is judged right.
- 2026-12-01: The owner sets the weight of the two countries: the rule that binds is the European one, because the project is run from Ireland, and no client in Uruguay is expected to ask for more. Record 0006 says so in its context, and the item on what is kept about a person names European law.
- 2026-12-01: Record 0006 accepted by the owner. Next: the source of the demo knowledge base.
- 2026-12-01: Record 0007 proposed: the project writes the demo knowledge base itself, from public facts. One file of fixtures for each championship, kept by hand, and a document of its own on how the two championships are played. It waits for the owner.
- 2026-12-01: The owner changes the subject of the demo: the procedures of the State in Uruguay and Spain, as documents, in place of football. Record 0007 is written again for it, and adds the public holidays of both countries as the data of the demo. It is still proposed, and waits for the owner.
- 2026-12-02: Record 0007 accepted by the owner. Next: the shared storage the documents of a client come from.
- 2026-12-02: Record 0008 proposed: the documents of a client come from a folder of Google Drive that the client shares with a service account of the project, which only reads it. It waits for the owner.
- 2026-12-02: Record 0008 accepted by the owner. Next: what is kept about a person, and for how long.
- 2026-12-02: Record 0009 proposed: of each person the system keeps the identifiers that Meta gives, the messages and the facts they shared, deletes them after twelve months of silence, three in the demo, and deletes them at once when the person asks with a fixed word. It waits for the owner.
- 2026-12-02: Record 0009 accepted by the owner. Next: how an answer is judged right, and how a conversation is simulated in a test.
- 2026-12-02: Record 0010 proposed: an answer is right by the facts, the source and the form of Spanish that its case asks for, which a program checks; a model reads for what was made up, and a person reads last. A test sends to the webhook what Meta sends, against a fake Cloud API. It waits for the owner.
- 2026-12-02: Record 0010 accepted by the owner. Next: how the table and the documents are each searched.
- 2026-12-02: Record 0011 proposed: the documents are searched by meaning, by the code and on every question, and a table is searched through one tool, with a query that the code builds from what the model asks. It waits for the owner.
- 2026-12-02: Record 0011 accepted by the owner. Every decision of the list is taken and every stage is done: the card goes to Done.

### T08 · Link each card of the kanban to the documents it refers to
- Type: Tool
- Owner: development
- Detail: [kanban/README.md](kanban/README.md), [tools/README.md](tools/README.md)

A card that refers to a document shows the link to it, on the card and in its detail. The rule is written under "How a card is written", above, and in `onboarding/how-we-work.md`.

Stages:
- [x] Written
- [x] Tried
- [x] Documented

List:
- [x] The kanban shows on each card the documents it links, by their path
- [x] A path in backticks that is in the repository is shown as a link
- [x] `tools/kanban.py` fails when a card names a decision record and has no link to it
- [x] The cards that named a record with no link now link it

Log:
- 2026-12-01: Created and done. Size: medium. Commit and push authorized by the request that set the rule.

### T07 · Build the kanban and the architecture board
- Type: Tool
- Owner: development
- Detail: [docs/adr/0005-architecture-board-and-kanban.md](docs/adr/0005-architecture-board-and-kanban.md)

Two pages generated from the repository and published on GitHub Pages. The kanban shows the cards of `BACKLOG.md`. The architecture board shows the system object by object, from `docs/architecture-board/system.json`: what is implemented and what is designed are told apart at a glance.

Stages:
- [x] Written
- [x] Tried
- [x] Documented

List:
- [x] The kanban: `tools/backlog_md.py`, `tools/kanban.py` and `kanban/template.html`
- [x] The architecture board: `tools/architecture_board.py`, its template and the first model of the system
- [x] The site and its workflow: `tools/build_site.py` and `.github/workflows/publish.yml`
- [x] GitHub Pages turned on in the repository, and the first publication seen

Log:
- 2026-12-01: Created. Size: large, because it changes the way of working: record 0005, accepted. Commit and push authorized for this task.
- 2026-12-01: Written, tried and documented. The tests pass, and both pages open as local files with no error. Pages is still to be turned on.
- 2026-12-01: GitHub Pages turned on, with GitHub Actions as its source. The first run of the workflow published the site, and the three pages it serves are byte for byte the ones built in a clone. Done.

### T06 · Choose the license of the repository
- Type: Decision
- Owner: development
- Detail: [docs/adr/0004-mit-license.md](docs/adr/0004-mit-license.md)

The repository is public and has no license, so nobody may reuse its code. The owner chooses one, and a record keeps the reasons. The system is meant to be offered to companies, and an open license such as MIT lets anyone reuse the code, a competitor included. The choice is MIT.

Stages:
- [x] Context and alternatives
- [x] Sources checked
- [x] Written
- [x] Accepted

Log:
- 2026-11-28: Created when the badges went into `README.md`.
- 2026-11-28: The owner chose MIT. Record 0004 accepted, `LICENSE` added and the badge changed. Done.

### T01 · Write what the project is
- Type: Document
- Owner: development
- Detail: [onboarding/project.md](onboarding/project.md)

With the owner: what it is, who it is for, what goes into the first version, what stays out and how we know it works. The last part matters most: it says what is measured, against what, and what result is enough.

Stages:
- [x] Draft
- [x] Grades and sources: no technical claim. The sources it needs are decided in T02
- [x] Diagrams: the instances of the clients, in `onboarding/project.md`
- [x] Reread and checked

Log:
- 2026-11-28: Created with the repository.
- 2026-11-28: Started. Size: medium. Commit and push authorized for this task.
- 2026-11-28: Draft written from the answers of the owner. It waits for the owner to read it. Nothing is committed yet.
- 2026-11-28: Read and approved by the owner. Done.
- 2026-11-28: Updated with the proof of concept: the demo is the championships of Uruguay and Spain plus one document, and the answers are in Spanish and say where they come from.

### T04 · Bootstrap the repository
- Type: Management
- Owner: development

List:
- [x] The structure of the method, created by the script of Project Boot 1.2.0
- [x] The checker in `tools/check.py`, ending with "All good"

Log:
- 2026-11-28: Done.
