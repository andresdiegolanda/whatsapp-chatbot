# Glossary

The technical terms of the project. One is added the first time it comes up in a document.

| Term | What it means here |
|---|---|
| ADR | Architecture decision record: one file under `docs/adr/` per significant decision, with its reasons, the alternatives, the costs and what would reverse it |
| Backlog | `BACKLOG.md`: everything pending, in cards. It is what rules over what is pending |
| Card | One pending thing in the backlog, with its type, its owner, its stages and its log |
| Checker | `tools/check.py`: the program that checks what a program can check, and fails when something does not hold |
| Client | A company that uses WhatsApp Chatbot to answer the messages it gets on WhatsApp. It provides the documents of its knowledge base |
| Grade of evidence | PROVEN, INFERRED or ASSUMED: how far a technical claim was verified |
| Handoff | What one session leaves for the next. Here it is the repository, and nothing else |
| Instance | One copy of the system for one client, with its own knowledge base and its own memory, kept apart from those of every other client |
| Knowledge base | The documents that a client provides. The assistant answers from what is in them |
| Memory | What the system keeps of each person: the history of their conversations and the facts they shared |
| One command | The one program that proves everything a program can prove here. It is run before every push |
| Owner | Who decides in the project, and whose the keys and the accesses are |
| Person | Someone who writes to a client on WhatsApp. Not the client, which is the company |
| Session | One stretch of work by a person or an AI assistant, with no memory of the ones before |
| Slice | A part of a version that works from end to end and can be shown |
