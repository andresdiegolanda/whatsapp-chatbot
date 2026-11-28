# Proof of concept of November 2026

Before this repository existed, a first session tried the channel and sketched a design. This page keeps what it proved, what it found and what it proposed. The personal data and the identifiers of the accounts stay out of the repository (the rule "Nothing sensitive"): the system will read the identifiers from its `.env`. What this page proposes is input for the records under [`docs/adr/`](adr/README.md), not a decision.

## What it proved

Tried on 2026-11-23 in the Meta app of the project, ChatbotDemo [PROVEN: tried in the dashboard of the app, as described here]:

- The app was created with the WhatsApp use case, and Meta gave it a test number.
- A mobile of the owner was added as a test recipient, with the code that WhatsApp sent to it. The dashboard took up to five test recipients.
- With a temporary token from the dashboard, a sample template message was sent once. Meta marked it as sent, and the test webhooks showed it as read.

That proves sending, delivery and reading from the dashboard of Meta. No message has reached a server of the project yet: receiving a question and answering it is still to be built.

## What it found

Seen in the dashboard of the app on 2026-11-23 [PROVEN: seen there, as described]:

- The profile of the test number cannot be edited. Its visible name is "Test Number".
- The dashboard warned that an unpublished app only receives, on its webhook, the test events sent from the dashboard. Real messages need the app published, and then a test from end to end with a phone.
- The token of the dashboard is temporary. Production needs the token of a system user, kept as a secret of the service.

From the documentation of Meta [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/create-webhook-endpoint/, read 2026-11-28]:

- Meta checks the webhook with a GET request that carries `hub.verify_token`, a string that the project chooses, and `hub.challenge`, which the webhook sends back.
- Each notification carries `X-Hub-Signature-256`: an HMAC-SHA256 of its body, with the App Secret as the key. A notification whose hash does not match is invalid.
- A failed delivery is retried a few more times over the next 7 days, so the same notification can arrive more than once, and the server removes the duplicates.

## What it proposed

### The demo

Football, because a prospect can ask questions of their own and check the answers: the fixtures of the championships of Uruguay and Spain, each with its official source, its time zone and the date of its last update. In a copy marked as a demo, one match is moved and the question is asked again. The new time shows in seconds what happens when a company replaces its price list. A first "Hola" gets back the question of which championship.

### The pilot with a prospect

A private folder for the prospect, one document of theirs, three real questions, and the sources shown with the answers. Then a file is replaced and another one retired, to check that old versions leave the answers.

### Testing the business

About 100 anonymized questions of one company, sorted into those that its documents answer, those that need a clarification, and those that need live data or a person. What is measured: wrong answers, conversations resolved and time saved.

### The design of a conversation

```mermaid
flowchart TD
    U[Person on WhatsApp] <-->|Question and answer| META[Cloud API of Meta]
    META -->|Message or status| API[HTTPS webhook]
    API -->|New message, without duplicates| IN[(Incoming queue)]
    API -->|Sent, delivered or read| TRACK[(Delivery statuses)]
    IN --> BOT[Handler, one conversation at a time]
    BOT <-->|Context and history| MEM[(State of the conversation)]
    BOT <-->|Intent and wording| AI[Model, through an API]
    BOT --> SEARCH[Search inside the client]
    SEARCH <-->|Questions on the calendar| FIX[(Fixtures and results)]
    SEARCH <-->|Questions on documents| VEC[(Current documents and their embeddings)]
    BOT -->|Answer saved with the new state| OUT[(Outgoing queue)]
    OUT --> SEND[Sender]
    SEND --> META
    FOLDER[Folder of the client] --> ING[Importer of new, changed and removed files]
    ING --> FIX
    ING --> VEC
```

- The client is found by the Phone Number ID that received the message. A conversation is that client, that number and the WhatsApp user. What a person chose, such as the championship, belongs to the conversation and never opens another client.
- Each incoming message is kept under the ID that Meta gave it. When a notification arrives twice, the second finds the first and is not answered again.
- The messages of one conversation are handled in order, so that two quick messages do not step on each other.
- The new state of a conversation and the answer it has to send are saved in one transaction. A sender takes the answer from there and records its ID and its statuses. After a restart nothing is lost, and a send whose result is uncertain is reconciled before it is tried again.
- The notifications of delivery and reading are kept apart from the questions: a "read" updates an earlier answer and never starts a new one.
- A question on the calendar is a query on the fixtures, filtered and sorted. A question on a document is a search among the passages of the current documents of the client. The client is fixed before the search.

### The stack it proposed

Python with FastAPI, PostgreSQL with vector search on Supabase, and a model through an API. It is weighed in [record 0002](adr/0002-java-spring-boot-spring-ai.md).
