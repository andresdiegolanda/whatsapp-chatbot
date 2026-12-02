# 0010. Judge an answer by the facts it must hold, with a program first and a person last, and test through the door of Meta

- Status: proposed
- Date: 2026-12-02

## Context

The first version is known to work by four checks on the demo instance: 50 questions with 48 right answers, questions whose answer is not in the knowledge base, the memory of a person, and one person kept apart from another ([`onboarding/project.md`](../../onboarding/project.md)). The same 50 questions choose the model that answers ([record 0006](0006-models-through-amazon-bedrock.md)). This record decides what makes an answer right, who says so, and how a test holds a conversation on WhatsApp without a phone.

What weighs on the choice:

- **A right answer has many wordings.** Two answers with the same date can share no other word.
- **The pass mark has to mean the same every time.** 48 of 50 is compared between models and between weeks. A judge that changes its mind moves the mark.
- **Two forms of Spanish.** The demo answers with vos for Uruguay and with tú for Spain ([record 0007](0007-demo-knowledge-base-written-by-the-project.md)). An answer in the wrong form is a wrong answer.
- **Sessions have no memory.** A result that is not in the repository did not happen.
- **What breaks is often not the answer.** A message that arrives twice, a bad signature, two messages in a row: none of them is seen by asking a model a question.
- **The answers of the demo are made of facts.** A date, a cost, a place, a paper to bring. A program can look for them.

## Decision

1. **The cases are a file in the repository.** Each case has what a person writes, in one message or in several, the country, the facts that the answer must hold, those it must not hold, the source it must name, and the kind of answer that is expected. The cases are written from the master copy of the demo knowledge base, half for each country, each in the Spanish of its country, and some of each half are answered from the table.
2. **The service keeps, with each answer, its kind and its sources.** The kind says whether it answered, said that the answer is not in the knowledge base, asked the person something, or deleted. The check reads the kind and the sources there, and reads in the text only what the person sees.
3. **An answer is right when all of this holds:**
   - it holds every fact of its case, and none that the case forbids;
   - it names the source that the case expects;
   - it is in the form of its country: no form of tú for Uruguay, and no form of vos for Spain;
   - nothing in it goes beyond the passages and the rows it was given.
4. **A program judges the first three.** It looks for the facts, the source and the forms. A date or an amount is right in any of the ways of writing it that the case lists.
5. **A model reads for the fourth, and does not have the last word.** It is one of the models of record 0006, and never the one that wrote the answer. An answer that it refuses fails until a person reads it and rules.
6. **A person reads last.** Before a slice is shown, every answer that failed is read, and ten that passed, five of each country, taken at random. What the reading finds becomes a new case or a new rule of the program.
7. **The marks stay those of `onboarding/project.md`.** 48 of the 50 questions right, and every case of the other three checks. The file also holds at least ten questions whose answer is not in the knowledge base, four conversations of memory, two of persons kept apart, and the cases that [record 0009](0009-what-is-kept-about-a-person.md) asks for. Each case is asked once in a run, and a case that fails once has failed.
8. **A test enters by the door of Meta.** It sends to the webhook the same notification that Meta sends, signed with a secret of the test. A fake Cloud API, which the test starts, takes what the service sends and gives the image when it is asked for one. The service under test is the whole service, with PostgreSQL and pgvector in a container. Only its addresses and its secrets differ from the real ones.
9. **Two kinds of run.**
   - The tests of the path use a fake model with fixed answers and no network. They cover a notification that arrives twice, the order of two messages, the statuses, a bad signature, a message that is not text, the word that deletes, the end of the period, and two persons. They are part of the one command, and run on every push.
   - The check of answers uses the real models and the demo knowledge base, loaded from `demo/` through the interface of [record 0008](0008-documents-from-a-google-drive-folder.md). It is run by hand before a slice is shown, and whenever the model, its instructions or the demo knowledge base change. Its report is kept in the repository, with the date, the model and each case.
10. **Before a slice is shown to a prospect, a short script is run by hand on a phone**, against the test number of Meta. It is the one part that no simulation covers.
11. The service reads the time from one clock that a test can set, so that the end of a period of twelve months is tried in a second.

## Reasons

Facts first:

- The answers of the demo are about procedures and holidays, so each one turns on a few facts. A program finds them or does not, at no cost, and says the same on every run. That is what lets 48 of 50 be compared between the three models of record 0006.
- The first version says which document or which data each answer comes from (`onboarding/project.md`). The case names that source, so a right fact taken from the wrong place fails.
- The forms of vos and of tú that an answer uses are few and known: the pronouns and the commonest verbs. A list catches most of them, and the reading of point 6 the rest.

A model as second reader:

- An answer can hold every fact and add a sentence that no document supports. A list of facts does not see it.
- Spring AI brings evaluators that use a model as judge. One of them says whether a claim is supported by a document, to find what was made up, and its documentation advises choosing the judge apart from the model that wrote the answer [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/testing.html, read 2026-12-02]. [Record 0002](0002-java-spring-boot-spring-ai.md) already counted on them for the check "Nothing made up".
- A judge can be wrong both ways. So it can only fail an answer, and a person settles what it fails.

Kind and sources kept with the answer:

- Whether the assistant said that it does not know is hard to read in a sentence, and easy to read in a field. The service knows which of the two it did, and which passages it used.
- It also serves outside the tests: a wrong answer is looked into with its sources beside it.

The door of Meta:

- Each notification of Meta carries a signature made with the App Secret ([`docs/proof-of-concept.md`](../proof-of-concept.md)). A test that signs its own notifications tries the check of the signature, the queue, the order and the sender, and not only the model.
- WireMock is an open-source tool that stands in for an HTTP API inside a JUnit test [PROVEN: https://wiremock.org/docs/, read 2026-12-02]. It is the candidate for the fake Cloud API.
- Spring Boot starts a real service in a container for a test, and connects the application to it. It needs Docker on the machine [PROVEN: https://docs.spring.io/spring-boot/reference/testing/testcontainers.html, read 2026-12-02]. The search of passages and the two queues rest on PostgreSQL, so a stand-in for the database would test something else.
- The one command already calls Maven for the tests (point 5 of record 0002).

By hand, and in the repository:

- The check of answers calls the models of AWS. It needs a key, and it costs a few cents a run [INFERRED: from the cost of a thousand answers in record 0006]. A key of AWS does not go into the publication workflow for that.
- The report in the repository is how the next session knows which model passed, and when.

## Rejected alternatives

- **A model judges everything.** It reads any wording. But its verdict changes from run to run and from judge to judge, and the pass mark would move with it.
- **Comparing each answer with a written one, by likeness.** A right answer in other words scores low, and a wrong date in the same words scores high.
- **A person judges the 50 every time.** It is the best judge and the slowest, and a session cannot repeat it. It is kept for the sample of point 6.
- **Tests that call the handler and skip the webhook.** They are shorter to write. They miss the signature, the notification that arrives twice and the order.
- **Automated tests against the real API of Meta.** They need the test number, its token and a phone, and Meta decides when a message arrives. That is the script of point 10.
- **The check of answers on every push.** It would put a key of AWS in the workflow, and spend on changes that touch no answer.

## Costs

- The cases are work: about seventy, each with its facts, its source and its kind, and they change when `demo/` changes [ASSUMED: T03].
- A list of facts passes an answer that says them and then says something wrong. The model of point 5 and the reading of point 6 are the guards.
- The list of forms misses the rare ones, and can fail an answer that only quotes a word.
- The judge adds calls to each run, and can refuse a good answer. A person then spends time on it.
- The tests need Docker on the machine that runs them [ASSUMED: T03].
- Between two runs of the check of answers, a change can break an answer and nobody sees it.
- Asking each case once lets a model pass by luck, or fail by it.

## What would reverse it

- A case passes in one run and fails in the next with nothing changed: then each case is asked three times, and all three have to pass.
- The judge and the person disagree often: then another judge, or none.
- A client brings its own questions: they are written as cases of the same file, with its own marks.
- Meta changes the form of its notifications.
- The check of answers proves slow or dear enough to be skipped.
