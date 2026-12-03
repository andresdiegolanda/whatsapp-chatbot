# Glossary

The technical terms of the project. One is added the first time it comes up in a document.

| Term | What it means here |
|---|---|
| ADR | Architecture decision record: one file under `docs/adr/` per significant decision, with its reasons, the alternatives, the costs and what would reverse it |
| Architecture board | The page that shows the system object by object, with what is implemented in a solid line and what is designed in dashed violet. It is generated from `docs/architecture-board/system.json` |
| Backlog | `BACKLOG.md`: everything pending, in cards. It is what rules over what is pending |
| Card | One pending thing in the backlog, with its type, its owner, its stages and its log |
| Case | One entry of the check of answers: what a person writes, and what the answer must hold to be right ([record 0010](../docs/adr/0010-how-an-answer-is-judged-right.md)) |
| Checker | `tools/check.py`: the program that checks what a program can check, and fails when something does not hold |
| Client | A company that uses WhatsApp Chatbot to answer the messages it gets on WhatsApp. It provides the documents of its knowledge base |
| Cloud API | The API of the WhatsApp Business Platform that Meta hosts. Through it a business gets the messages of its WhatsApp number by webhook and sends its replies |
| Controller | Who decides why and how the personal data of the persons are used, and answers for them. With a client, the client. In the demo period, the project ([record 0009](../docs/adr/0009-what-is-kept-about-a-person.md)) |
| Customer service window | The 24 hours after the last message of a person to a business. Inside it the business can answer with any message, not only a template |
| Demo period | The time until a first client pays. In it the whole system runs on one server ([record 0003](../docs/adr/0003-aws-ireland-one-server-for-the-demo.md)) |
| Embedded Signup | The flow of Meta through which a client connects its WhatsApp number to the app of a Tech Provider. The client keeps its WABA and its number |
| Embedding | A list of numbers that stands for the meaning of a text. Texts with close meanings have close embeddings, and the search of a knowledge base compares them |
| ETL | Extract, transform and load: the steps that read documents, cut them into passages and store them with their embeddings for the search |
| Fixture | The calendar of the matches of a championship, with their results |
| GitHub Pages | The service of GitHub that publishes a site built from a repository. Here it publishes the architecture board and the kanban |
| Grade of evidence | PROVEN, INFERRED or ASSUMED: how far a technical claim was verified |
| Handoff | What one session leaves for the next. Here it is the repository, and nothing else |
| Instance | One copy of the system for one client, with its own knowledge base and its own memory, kept apart from those of every other client |
| Kanban | The page that shows the cards of the backlog in columns. It is generated from `BACKLOG.md` and is read only |
| Knowledge base | The documents that a client provides. The assistant answers from what is in them |
| Managed setup | The system on services that AWS looks after: the service on ECS Express Mode and the database on RDS. It starts with the first paying client ([record 0003](../docs/adr/0003-aws-ireland-one-server-for-the-demo.md)) |
| Memory | What the system keeps of each person: the history of their conversations and the facts they shared |
| One command | `tools/one.py`: the one program that proves everything a program can prove here, which is the documents, the board against the code and the tests of the system. It is run before every push |
| Owner | Who decides in the project, and whose the keys and the accesses are |
| Passage | A piece of a document, small enough to be compared by meaning with a question and to be given to a model ([record 0011](../docs/adr/0011-how-the-table-and-the-documents-are-searched.md)) |
| Person | Someone who writes to a client on WhatsApp. Not the client, which is the company |
| Phone Number ID | The identifier that Meta gives to each business number. The system finds the client by the one that received the message |
| Procedure | What a person does with the State to get a document or a right, such as renewing an identity document. In Spanish, trámite. The demo knowledge base is about them ([record 0007](../docs/adr/0007-demo-knowledge-base-written-by-the-project.md)) |
| Processor | Who handles personal data for a controller, on its instructions. The project, for each client ([record 0009](../docs/adr/0009-what-is-kept-about-a-person.md)) |
| Scenario | A path through the system told stop by stop, in the architecture board |
| Service account | An account of Google Cloud that stands for a program, and not for a person. A client shares the folder of its documents with one ([record 0008](../docs/adr/0008-documents-from-a-google-drive-folder.md)) |
| Session | One stretch of work by a person or an AI assistant, with no memory of the ones before |
| Slice | A part of a version that works from end to end and can be shown |
| Tech Provider | A company registered with Meta to run the WhatsApp Business Platform for other businesses, through its own app |
| Template message | A message that Meta approves beforehand. It is the only kind that a business can send outside the customer service window |
| Tool | A function of the system that a model can ask to be run, with the values it gives. The system runs it, and the model never reaches what is behind it ([record 0011](../docs/adr/0011-how-the-table-and-the-documents-are-searched.md)) |
| WABA | WhatsApp Business Account: the account of a business on the WhatsApp Business Platform, which holds its numbers |
| Webhook | An HTTP call that a service makes to another system when something happens. Here, one for each message that arrives |
