# 0002. Build the system in Java, with Spring Boot and Spring AI

- Status: accepted
- Date: 2026-11-28

## Context

The system receives webhooks, keeps the state of each conversation in a database, searches the knowledge base of a client, and calls a model to answer, to transcribe voice notes and to read images ([`onboarding/project.md`](../../onboarding/project.md), record 0001). The proof of concept proposed Python with FastAPI ([`docs/proof-of-concept.md`](../proof-of-concept.md)), but wrote no code. The owner knows Java and Spring well, and set Java with Spring AI as the starting point of the stack. Where the system runs, its database and the provider of the model are later records.

The terms embedding and ETL are in the [glossary](../../onboarding/glossary.md).

## Decision

1. The system is written in Java 21, on Spring Boot 4 and Spring AI 2.0, the stable line of Spring AI.
2. It is built with Maven.
3. The models are reached through the portable API of Spring AI, so that the provider can change without rewriting the system.
4. If the documents of the clients need better parsing than the readers of Spring AI give, a parser runs as a separate service and the system calls it. Docling, an open-source document parser, is the first candidate.
5. The one command stays a Python program, as [`onboarding/how-we-work.md`](../../onboarding/how-we-work.md) asks: it runs the checker and calls Maven for the tests.

## Reasons

- Spring AI 2.0.0 reached general availability on 12 June 2026, designed for Spring Boot 4.0 and 4.1 and Spring Framework 7.0 [PROVEN: https://spring.io/blog/2026/06/12/spring-ai-2-0-0-GA-available-now/, read 2026-11-28]. Version 2.0.1 followed on 21 August 2026 [PROVEN: https://spring.io/blog/2026/08/21/spring-ai-2-0-1-available-now, read 2026-11-28].
- Spring AI 2.0 is developed with Java 21 [PROVEN: https://spring.io/blog/2025/12/11/spring-ai-2-0-0-M1-available-now/, read 2026-11-28], so the system uses the same version.
- Its portable API covers chat, audio transcription and embedding models across providers [PROVEN: https://docs.spring.io/spring-ai/reference/2.0-SNAPSHOT/api/index.html, read 2026-11-28], and a user message can carry an image [PROVEN: https://docs.spring.io/spring-ai/reference/2.1/api/multimodality.html, read 2026-11-28]. That covers the answers, the voice notes and the images, and keeps the provider open.
- It supports PostgreSQL with PGVector among its vector stores, brings an ETL framework to load documents, and has utilities to evaluate answers against hallucination [PROVEN: https://docs.spring.io/spring-ai/reference/2.1/, read 2026-11-28]. The last one serves the check "Nothing made up" of `onboarding/project.md`.
- The design of a conversation in `docs/proof-of-concept.md` saves the state and the answer to send in one database transaction. Spring manages transactions on PostgreSQL as a matter of course [INFERRED: from the transaction support of Spring Framework, not tried in this project].
- The owner knows Java and Spring well. A system that its owner reads at a glance is built and reviewed faster.

## Rejected alternatives

- **Python with FastAPI, as the proof of concept proposed.** Python is ahead in parsing documents: Docling, the strongest open-source parser found, is a Python and TypeScript library [PROVEN: https://www.thoughtworks.com/en-ca/radar/languages-and-frameworks/docling, April 2026, read 2026-11-28]. That advantage does not need the whole system in Python, because Docling also runs as a service that other programs call [INFERRED: from the index of its repository, https://github.com/docling-project/docling, which lists Docling Serve]. The owner works slower in Python, and the proof of concept wrote no code, so nothing is lost.
- **TypeScript with Node.** No advantage over Java for this system, and the owner knows it less.
- **LangChain4j instead of Spring AI.** Another Java library for models. Spring AI belongs to the same family as Spring Boot, which the rest of the system uses.

## Costs

- Spring AI 2.0 needs Spring Boot 4. Examples written for Spring Boot 3 and Spring AI 1.x do not apply as they are.
- Two languages live in the repository: Java for the system, Python for the one command and the checker. Whoever works here needs a JDK and Python.
- A Java service takes longer to start and more memory than a small Python one. That weighs if the system runs as a function started for each request, and it is weighed in the record of where it runs [ASSUMED: T02].
- If a parser service is needed, it is one more piece to run.

## What would reverse it

- The documents of the first clients need parsing that only Python gives well, and a separate service is not enough.
- Spring AI stops covering what the system needs: transcription, images, or the model that is chosen.
