# The plan of the first version

What the first version is, and how it is known to work, is in [`onboarding/project.md`](../onboarding/project.md). How it is built is decided in the records of [`docs/adr/README.md`](adr/README.md). This page cuts it into slices. A slice is a part that works from end to end and can be shown. Each slice is a card of [`BACKLOG.md`](../BACKLOG.md), of the type Component: T10 to T17, in the order of the slices. The first is ready, and each of the others waits for the one before it.

## The slices

| Slice | What it adds | What is shown at the end |
|---|---|---|
| 1. A message gets an answer (T10) | The webhook, the two queues, the sender and the server of the demo | A message from a phone gets a fixed answer, which says that an automated assistant wrote it. The same notification sent twice is answered once |
| 2. Answers from the documents (T11) | The importer, the passages, the search by meaning and the model | Questions on the procedures of each country are answered with their source. A question that the documents do not answer gets "I do not know" |
| 3. Answers from the table (T12) | The spreadsheets as tables, and the tool that asks them | "The next holiday in Galicia" is answered. A date is changed in the file, and the answer changes |
| 4. It remembers, and it forgets (T13) | The persons, their facts, the first answer to a new person and the word that deletes | A person is known again in a later conversation. A second phone gets nothing of the first. The word BORRAR leaves nothing behind |
| 5. The folder of Google Drive (T14) | The first real storage, read every minute | A cost is changed in a Google document, and about a minute later the answer changes. A file is retired, and its answers leave |
| 6. Images (T15) | The media reader | A question sent as a photo is answered |
| 7. The check, and the model that stays (T16) | Every case, the judge, the report and the three candidate models | The report of the check, with the model that stays and its mark |
| 8. The demo opens (T17) | The line of the demo and what a prospect sees | A prospect writes to the number of the demo |

```mermaid
flowchart TD
    S1[1. A message gets an answer] --> S2[2. Answers from the documents]
    S2 --> S3[3. Answers from the table]
    S3 --> S4[4. It remembers, and it forgets]
    S4 --> S5[5. The folder of Google Drive]
    S5 --> S6[6. Images]
    S6 --> S7[7. The check, and the model that stays]
    S7 --> S8[8. The demo opens]
    D[The demo knowledge base<br/>and the cases] --> S2
    D --> S3
    D --> S7
    O1[The server, its address<br/>and the keys of Meta] --> S1
    O2[The key for the models] --> S2
    O3[The privacy notice] --> S4
    O4[The project of Google Cloud<br/>and the folder] --> S5
    O5[The line of the demo] --> S8
```

The boxes on the sides are what a slice needs before it starts: the first is written by the project, and the others are opened by the owner.

## Each slice

### 1. A message gets an answer

- **Builds:** the Maven project on Java 21 and Spring Boot 4 ([record 0002](adr/0002-java-spring-boot-spring-ai.md)). The webhook, with the check of Meta and the signature of each notification. The incoming queue, which knows a notification that arrives twice. The handler in its simplest form, with one fixed answer. The outgoing queue, the sender and the statuses. The kind of each answer, and the one clock ([record 0010](adr/0010-how-an-answer-is-judged-right.md)). The container image, and the three containers on the server ([record 0003](adr/0003-aws-ireland-one-server-for-the-demo.md)).
- **Checked by:** the tests of the path, with the fake Cloud API, PostgreSQL in a container and notifications with made-up identifiers, inside the one command. The script by hand on a phone. The check that compares the architecture board with the code starts here ([record 0005](adr/0005-architecture-board-and-kanban.md)).
- **Measured:** the memory that the service and PostgreSQL take on the server, and the kind of its processor.
- **Needs first:** the server and its fixed address, the address record of `chatbot.adlanda.com`, the token and the App Secret of Meta in the file of secrets, and Docker on the machine that runs the tests.
- **One thing to settle before it is shown on a phone:** the proof of concept found that an app that is not published only gets the test events of the dashboard ([`docs/proof-of-concept.md`](proof-of-concept.md)). So the app of Meta is published before this slice is shown, and what Meta asks for that is read then. If it asks for the address of a privacy notice, the notice of slice 4 is written here.

### 2. Answers from the documents

- **Builds:** the interface of the storage, with a first piece that reads a folder on disk ([record 0008](adr/0008-documents-from-a-google-drive-folder.md)). The importer: passages cut at the headings, their embeddings, and PostgreSQL with pgvector. The search by meaning, kept to one client and one country. The call to the model, which answers only from what was found, names its source and writes in the Spanish of the country ([record 0011](adr/0011-how-the-table-and-the-documents-are-searched.md), [record 0006](adr/0006-models-through-amazon-bedrock.md)). The question on the country, asked once and kept with the conversation ([record 0007](adr/0007-demo-knowledge-base-written-by-the-project.md)).
- **Checked by:** the tests of the path with a fake model, and a first run of the check of answers on the cases of the documents.
- **Needs first:** the texts of the procedures under `demo/`, and the key that can only call the models.

### 3. Answers from the table

- **Builds:** a spreadsheet read as a table, with the type of each column, and dates and amounts written the Spanish way. The one tool that asks for rows, with the client fixed by the code (record 0011).
- **Checked by:** the tests of the path, and the cases of the table.
- **Needs first:** the two files of public holidays under `demo/`.

### 4. It remembers, and it forgets

- **Builds:** what is kept of a person, and the facts as short notes, without the special categories. The last messages given to the model, and a question that follows another written again as a whole one. The first answer to a new person. The word that deletes, the answer to "what do you keep of me", and the end of the period ([record 0009](adr/0009-what-is-kept-about-a-person.md)).
- **Checked by:** the tests of the path for the deletion, the period and two persons, and the cases of memory, of persons kept apart and of record 0009.
- **Needs first:** the privacy notice of the demo, with the legal ground that the owner chooses, and the place where it is published.

### 5. The folder of Google Drive

- **Builds:** the second piece of the storage: a folder of Google Drive, read with a service account, asked every minute, with Google documents as Markdown and spreadsheets as CSV (record 0008).
- **Checked by:** tests against a fake Drive API, and by hand on the folder of the demo.
- **Needs first:** the project of Google Cloud, the service account of the demo with its key, and the folder of the demo.

### 6. Images

- **Builds:** the media reader: it fetches the image from Meta, has a model read it, and does not keep it ([record 0001](adr/0001-whatsapp-through-cloud-api.md), record 0009).
- **Checked by:** a test of the path with a fake image, and one case.

### 7. The check, and the model that stays

- **Builds:** the program that runs every case and judges it, the model that reads for what was made up, and the report kept in the repository (record 0010).
- **Does:** runs the 50 questions on the three candidates of record 0006, and the cheapest that passes stays. Sets the numbers of the search with the cases. The owner reads every answer that failed and ten that passed.
- **Measured:** the monthly cost, read on the first bill of AWS.

### 8. The demo opens

- **Does:** the line of the demo is registered in the app of Meta, with its name. The script by hand is run on it. The story of the demo is rehearsed: a fact is changed in the folder and the question is asked again.
- **Needs first:** the line that the owner gets, and the clause of the terms of WhatsApp read (card T05 of `BACKLOG.md`).

## Work that is not a slice

- **The demo knowledge base.** Ten texts of procedures and two files of public holidays, written under `demo/` from official publications, with the legal notice of each site read first (record 0007). It is the card T19, of the type Document, and it runs beside slices 1 to 3. The card also settles who checks the texts and the files again, and how often.
- **The cases.** About seventy, written from `demo/` (record 0010). They grow with the slices: those of the documents for slice 2, those of the table for slice 3, those of memory for slice 4, and all of them for slice 7. Among them are a date and an amount written the Spanish way, a question that only makes sense with the one before it, and an exact name or code ([record 0011](adr/0011-how-the-table-and-the-documents-are-searched.md)).
- **A "how it was made" page** for each slice, as its card asks.

## The version of Spring AI

Record 0002 names Spring AI 2.0. Its line is still kept: version 2.0.3 came out on 20 November 2026, the same day as version 2.1.0, and Spring Boot 4.2.0 came out the day before [PROVEN: the releases of https://github.com/spring-projects/spring-ai and of https://github.com/spring-projects/spring-boot, read through the API of GitHub on 2026-12-02]. Slice 1 starts on the latest 2.0. Moving to 2.1 is weighed when slice 2 works, with its release notes read. It would be a correction of record 0002, and not a new decision.

## What the owner opens, and when

These are the items of the card T18.

| Before slice | What |
|---|---|
| 1 | The server of the demo on AWS with its fixed address. The address record of `chatbot.adlanda.com`. The token and the App Secret of Meta, and the address of the webhook set in the app. The app of Meta published. Docker on the machine that runs the tests |
| 2 | The key of AWS that can only call the models of record 0006, with the account set to keep no data |
| 4 | The privacy notice of the demo: the legal ground, and where it is published |
| 5 | The project of Google Cloud, the service account of the demo with its key, and the folder of the demo |
| 8 | The line of the demo. The clause of the terms of WhatsApp read (T05) |

Before a first client, and not before any slice: whether Google asks for the verification of an app when a service account reads the folder of a client, how often the keys are rotated (record 0008), and the agreement on the data (record 0009). They are the card T20.

## What is not known yet

- Whether the server of 4 GB holds the service and PostgreSQL with room to spare. Slice 1 measures it.
- What Meta asks to publish the app. It is read before slice 1 is shown.
- Which model passes the check. Slice 7 measures it, and the slices before it run on the model that record 0006 starts with.
- How long each slice takes. No slice has been built yet, so this page gives no dates.
