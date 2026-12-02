# 0011. Search the documents by meaning, and the tables by a query that the code builds

- Status: proposed
- Date: 2026-12-02

## Context

A knowledge base holds two kinds of things. The documents of a client are text. A spreadsheet, such as a price list or the public holidays of the demo, is a table ([record 0007](0007-demo-knowledge-base-written-by-the-project.md), [record 0008](0008-documents-from-a-google-drive-folder.md)). The proof of concept already saw that they are not searched the same way: a question on the calendar is a query, filtered and sorted, and a question on a document is a search among passages ([`docs/proof-of-concept.md`](../proof-of-concept.md)). This record decides how each is searched.

What weighs on the choice:

- **One client never reaches what belongs to another.** The client is fixed before any search.
- **The model that answers may be a small one.** The cheapest model that passes the check stays ([record 0006](0006-models-through-amazon-bedrock.md)). The design cannot rest on a model that always does the right thing by itself.
- **A table is asked for the next, the cheapest, the ones between two dates.** That is filtering and sorting, which a search by meaning does not do.
- **A client changes a file and nothing else.** Nobody writes code when a client adds a spreadsheet.
- **An answer names its sources, and says so when there is nothing to answer from** ([record 0010](0010-how-an-answer-is-judged-right.md)).
- **Two countries in one demo.** A person who asks about Spain must not get a passage about Uruguay.

## Decision

1. **Two kinds of file.** A spreadsheet is a table. Every other file is a document.
2. **A document is searched by meaning.**
   - The importer cuts it into passages at its headings, and cuts again any passage over about 800 tokens. Each passage carries the name of its document and its headings.
   - Each passage gets an embedding of 1,024 numbers from the model of record 0006, and is kept in PostgreSQL with pgvector, through the vector store of Spring AI.
   - For every question, the code looks for the passages of that client that are closest in meaning: at most five, and only those over a floor of likeness. The code does it, and not the model.
   - A question that follows another, such as "and how much is it?", is first written again as a whole question, with the last messages in view, by one call to a model.
3. **A table is searched by a query that the code builds.**
   - Each spreadsheet becomes a table of the client. Its first row names the columns, and the importer works out the type of each one: text, number or date. The rows are kept as they are, with those names.
   - The model is told which tables the client has, with their columns. It has one tool: it asks for rows of one table, with conditions on its columns, an order and a limit.
   - The code checks what the model asked against the columns of the table, and builds the query with parameters. The model never writes SQL. At most 20 rows come back, with the number of rows that match in all.
4. **The client is fixed by the code**, from the number that received the message. It travels beside the tool, where the model neither sees it nor sets it.
5. **A label can split a knowledge base.** In the demo it is the country: the name of each file of a text starts with it, and each row has it in a column. Once a person has said their country, both searches keep to it.
6. **When nothing is found**, no passage over the floor and no row, the model is told not to answer from what it knows, and the answer is of the kind that says the knowledge base does not hold it.
7. **The sources travel with what was found.** Each passage goes to the model with its document and its heading, and each row with its table. The answer names them, and the service keeps them with it, as record 0010 asks.
8. **The numbers are settings.** The size of a passage, the five passages, the floor and the 20 rows start as said here, and the cases of record 0010 set them.
9. The first version has no search by words beside the search by meaning, and no second model that puts the passages in order.

## Reasons

Documents:

- The vector store of Spring AI for pgvector keeps, with each passage, data about it in JSON, and a search takes a question, a number of results, a floor of likeness and a filter on those data. Its index is HNSW unless told otherwise, and it takes the size of the embeddings from the model [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/vectordbs/pgvector.html, read 2026-12-02]. The filter is how a search keeps to one client and one country.
- Spring AI reads Markdown, PDF and other formats. Its Markdown reader keeps the headings as data of each piece, and its splitter cuts by tokens, 800 unless told otherwise [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/etl-pipeline.html, read 2026-12-02]. A Google document arrives as Markdown (record 0008), so its headings are there to cut at.
- Spring AI searches for each question and adds what it finds to what the model gets. The filter can be set for each request, and when nothing is found the model is told not to answer. It also turns a question that follows another into a whole one, with a call to a model [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/retrieval-augmented-generation.html, read 2026-12-02]. Points 2 and 6 use what is already there.
- The embeddings of record 0006 were trained on more than 100 languages and come in 256, 512 or 1,024 numbers. The largest is taken: the knowledge base of a client is small, and the room it takes does not matter.
- The search of documents is done by the code on every question, and not left to the model as a tool, because a model can skip a tool: the documentation of Spring AI warns that a poor description makes a model skip a tool or misuse it [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/tools.html, read 2026-12-02]. A small model that forgets to search would answer from what it knows.

Tables:

- "The next holiday in Galicia" is a filter on a place and on a date, and an order. Only something that understands the question can turn it into that, so here the model has to take part.
- With a tool, the model decides to call it and with which values, and the application runs it. The model never reaches what is behind the tool. The application can also hand the tool data, such as which client it is, that the model neither sees nor sets [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/tools.html, read 2026-12-02]. Points 3 and 4 are that. The models of record 0006 are called with tools through Spring AI, as that record found.
- One tool for any table, and rows kept as they come, mean that a new spreadsheet of a client needs no code and no change to the database.
- The number of rows that match lets the assistant answer "how many", and say that there are more than the 20 it got.

The label:

- Record 0007 asks the demo to ask a person once which country they ask about. A filter on the country, in both searches, is what makes the answer keep to it. The name of the file carries it because record 0008 takes only the files directly in the folder.

## Rejected alternatives

- **The rows of a table as passages, with one search for everything.** It is the least to build. A search by meaning finds rows that look like the question, and cannot give the next one by date or the cheapest.
- **The model writes the SQL.** It can ask anything of a table. One wrong query could read the rows of another client or change data, and every query would have to be checked before it runs.
- **A tool written for each table.** A tool for the holidays would be exact. The price list of a client would then wait for someone to write its tool.
- **The documents as a tool too, with the model deciding when to search.** It saves a search when the question needs none. A small model that skips the tool answers with nothing behind it, as said above.
- **A search by words beside the search by meaning.** It finds an exact name or a code that a search by meaning can miss. The vector store of Spring AI does not bring it [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/vectordbs/pgvector.html, read 2026-12-02], so it would be written by hand. It is the first thing to add if the cases ask for it.

## Costs

- A question that follows another costs one more call to a model, and its time.
- The starting numbers are not measured. The floor matters most: too high, and the assistant says that it does not know what it has; too low, and it answers from a passage that is not about the question [ASSUMED: T03].
- The type of a column is worked out from what the cells hold. A date or an amount written the Spanish way, such as 12/10/2027 or 1.200,50, has to be read right, and a column that mixes kinds stays text [ASSUMED: T03].
- The model can ask for a column that does not exist. The code refuses, and the model tries again or says that it could not.
- A document with no headings is cut by size alone, and a passage can end in the middle of an idea.
- A search by meaning can miss an exact word, such as the number of a form.
- Changing the model of the embeddings, or their size, means making every embedding again and creating its table again [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/vectordbs/pgvector.html, read 2026-12-02].
- The pages read are those of version 2.0 of Spring AI. One of them names 2.1.0 as the current stable release, and [record 0002](0002-java-spring-boot-spring-ai.md) names 2.0. Which one the first slice uses is settled in the plan [ASSUMED: T03].

## What would reverse it

- Cases with an exact name or a code fail: then a search by words is added.
- The model that stays does not call the tool well: then the code decides, from the question, whether a table is asked.
- A client needs sums, or rows of two tables together: then the tool grows, or that client gets a tool of its own.
- A client brings so many documents that the search slows down or loses passages.
- A better way to cut documents shows in the cases.
