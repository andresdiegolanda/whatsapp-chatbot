# WhatsApp Chatbot

WhatsApp Chatbot is an assistant that answers people's messages on WhatsApp.

## What it is

A service that answers, on WhatsApp, the questions that people send to a company. Each company that uses it is a client, and each client has its own instance: a copy of the system with its own knowledge base and its own memory, kept apart from those of every other client. These terms are in the [glossary](glossary.md).

- The knowledge base is the set of documents that the client provides. The assistant answers from what is in them.
- The memory keeps, for each person who writes, the history of their conversations and the facts they shared. When a person writes again, the assistant knows them and goes on from there.

```mermaid
flowchart LR
    P1[Person] -- WhatsApp --> A1
    P2[Person] -- WhatsApp --> A1
    P3[Person] -- WhatsApp --> A2
    subgraph C1[Instance of client A]
        A1[Assistant] --> K1[Knowledge base:<br/>the documents of client A]
        A1 --> M1[Memory of each person]
    end
    subgraph C2[Instance of client B]
        A2[Assistant] --> K2[Knowledge base:<br/>the documents of client B]
        A2 --> M2[Memory of each person]
    end
```

## Who it is for

- **Clients:** companies that want the messages they get on WhatsApp answered automatically. The system is offered to them as a product.
- **Persons:** people who want to ask a company something and cannot or will not use a web app. They ask where they already write.

## What goes into the first version

What the first version holds depends on the first client. The first prospects are in Uruguay and Spain. Until one of them is a client, the first version is built and shown with one instance and a demo knowledge base on a subject that anyone can check: the procedures that a person carries out with the State in Uruguay and in Spain, such as renewing an identity document or a passport, as documents, and the public holidays of both countries, as data, so that the demo shows answers drawn from a document and answers drawn from a table. What it holds and where it comes from is in [record 0007](../docs/adr/0007-demo-knowledge-base-written-by-the-project.md). The proof of concept had proposed football ([`docs/proof-of-concept.md`](../docs/proof-of-concept.md)).

The first version:

- answers the questions of a person on WhatsApp from the documents of its knowledge base;
- takes questions as text and as images;
- answers a voice note by saying that, for now, it takes text and images;
- answers in Spanish, in the form of the country of the client: vos in Uruguay, tú in Spain;
- says which document or which data each answer comes from;
- says so when the answer is not in the knowledge base, and does not make one up;
- gives a person a way to reach the client, such as a phone number, an email or a web page, when the person asks for one ([record 0001](../docs/adr/0001-whatsapp-through-cloud-api.md));
- remembers each person, both the history of their conversations and the facts they shared, and uses them when they write again;
- keeps the memory of each person apart from that of every other person;
- tells a new person that an automated assistant answers and what it remembers, and deletes what it keeps of a person when the person asks ([record 0009](../docs/adr/0009-what-is-kept-about-a-person.md));
- takes the documents of a client from a shared storage, and not from a page of its own. The first storage is a folder of Google Drive that the client shares ([record 0008](../docs/adr/0008-documents-from-a-google-drive-folder.md)).

How the table and the documents are each searched is in [record 0011](../docs/adr/0011-how-the-table-and-the-documents-are-searched.md).

## What stays out

- A web app. The channel is WhatsApp, for the persons who cannot or will not use one.
- A page where a client manages its documents. They come from a shared storage, as the previous section says.
- Payments.
- Handing a conversation over to a human.
- Voice notes, for now. A later version takes them. What was found on how to transcribe them is in [record 0006](../docs/adr/0006-models-through-amazon-bedrock.md).

## How we know it works

It works when it behaves like a person who knows the documents of the knowledge base and remembers each person who writes to it. That is measured on the demo instance with four checks:

| Check | What is measured | Against what | Enough |
|---|---|---|---|
| Answers | 50 questions written from the demo knowledge base | The answer that each one expects | 48 right |
| Nothing made up | Questions whose answer is not in the knowledge base | The assistant saying that it does not know | All of them |
| Memory | A person tells it something, and writes again in a later conversation | The assistant using what it was told | All of them |
| Apart | A second person writes to the same instance | Nothing of the first person reaching the second | All of them |

How an answer is judged right, and how a conversation on WhatsApp is simulated in a test, is in [record 0010](../docs/adr/0010-how-an-answer-is-judged-right.md).
