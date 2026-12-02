# 0009. Keep of each person only what the assistant needs, for a year of silence at most, and delete it when the person asks

- Status: proposed
- Date: 2026-12-02

## Context

The first version remembers each person who writes: the history of their conversations and the facts they shared ([`onboarding/project.md`](../../onboarding/project.md)). That memory is personal data. The project is run from Ireland, so the law that binds it is the data protection regulation of the European Union, for the persons of Uruguay and of Spain alike ([record 0006](0006-models-through-amazon-bedrock.md)). This record decides what is kept about a person, for how long, how a person asks to be forgotten, and what a person is told.

What weighs on the choice:

- **The memory is the product.** An assistant that knows who writes again is what a client buys. Keeping nothing is not an answer.
- **The regulation gives principles and no numbers.** Data are kept only if the purpose needs them, and no longer than it needs them.
- **A person may tell anything.** Nobody can stop a person from writing about their health or their documents to a number on WhatsApp.
- **No page of its own.** A person has only the conversation. What they are told, and what they can ask, happens there.
- **Two periods.** In the demo period the project has no client, and answers for the data itself. With a client, the client answers for the data of its customers, and the project works for it.

## Decision

1. **Who answers for the data.** With a client, the client is the controller of the data of the persons who write to it, and the project is its processor. In the demo period the project is the controller.
2. **What is kept** of a person, for each client apart:
   - the identifiers that Meta gives for them, which are an identifier of the person for that business and, when Meta sends it, their phone number, and the name of their WhatsApp profile;
   - the messages of their conversations, those that came in and those that went out, with their times and their delivery statuses;
   - the facts they shared, as short notes, such as the country they ask about.
3. **What is not kept.** An image is read once, turned into text, and not kept. The data of the special categories of the regulation, such as health, beliefs, political opinions or origin, and the numbers of documents, cards and accounts, are never written as facts, even when a person tells them. They stay only in the messages, until those are deleted.
4. **For how long.** Everything of a person is deleted when twelve months pass without a message from them. The period is a setting of each client, fixed in its agreement, and it can be shorter. In the demo it is three months.
5. **How a person asks to be forgotten.** The person asks in their own words. The assistant says what will be deleted and asks for one fixed word, BORRAR. When the word arrives, the code, and not a model, deletes at once everything of point 2 for that person and that client, and says so. After that the person is new to the assistant. What stays is a count of deletions by day, with no identifier, and the identifiers of their last messages, with no text, for the days in which Meta can deliver a message again.
6. **How a person asks what is kept.** The person asks, and the assistant answers with the facts it keeps of them and the date of the oldest message it keeps. A person who says that a fact is wrong gets it corrected.
7. **What a person is told.** The first answer to a new person says, in a few lines: that an automated assistant answers; on behalf of whom; that it remembers the conversation to answer better, and for how long; the word that deletes it; and where the privacy notice is. The assistant says it again whenever it is asked.
8. **Who reads it.** The memory lives in the database of [record 0003](0003-aws-ireland-one-server-for-the-demo.md), in Ireland, and goes to the models of record 0006, which do not keep it. The logs carry identifiers, and no text of a message. A human reads a conversation only to look into a wrong answer or a complaint.
9. **When a client leaves.** Everything of its persons is deleted within 30 days, after it is handed to the client if the client asks for it.
10. **Before a first client**, the agreement on the data is signed. It fixes the period, names the processors that the project uses, and says how the project helps with the requests of the persons and deletes at the end.

## Reasons

What is kept:

- The regulation asks that data be limited to what the purpose needs [INFERRED: from Article 5(1)(c) of Regulation (EU) 2016/679, read in the copy at https://gdpr-info.eu/art-5-gdpr/ on 2026-12-02. The page of EUR-Lex does not let a program read the text of the regulation, so every article cited here was read in that copy]. The three things of point 2 are what the assistant uses to know a person again and to go on from where they were.
- With each message, Meta gives the name of the profile of the person, an identifier of the person for that business, and the phone number when it is available [INFERRED: from excerpts of the reference of the webhook, https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages, read 2026-12-02]. So the identifier, and not the number, is what a person is known by.
- The regulation forbids processing the special categories of data, unless a condition is met, such as the explicit consent of the person [INFERRED: from Article 9 of the regulation, https://gdpr-info.eu/art-9-gdpr/, read 2026-12-02]. The first version has no way to ask for that consent. Keeping those data out of the facts is what it can do.

For how long:

- Data are kept no longer than their purpose needs, and the controller has to be able to show it [INFERRED: from Article 5(1)(e) and 5(2) of the regulation, at the address above]. The regulation gives no number. Twelve months is long enough to know again a customer who writes a few times a year, and it is a number that a client can explain. It is a choice of the project, and each client can shorten it.
- A prospect who tries the demo is a prospect for weeks. Three months is enough for the demo to know them again in a second meeting.

Being forgotten:

- A person has the right to have their data erased by the controller, without undue delay, when the data are no longer needed or when the person withdraws the consent on which they were kept [INFERRED: from Article 17(1) of the regulation, https://gdpr-info.eu/art-17-gdpr/, read 2026-12-02]. The controller has one month to say what it did with a request [INFERRED: from Article 12(3) of the regulation, https://gdpr-info.eu/art-12-gdpr/, read 2026-12-02]. A deletion in the conversation, at once, is well inside that.
- The fixed word and the code are there because a deletion cannot rest on how a model reads a message. The model only notices that the person wants it and asks for the word.
- A processor has to help the controller with the requests of the persons [INFERRED: from Article 28(3)(e) of the regulation, https://gdpr-info.eu/art-28-gdpr/, read 2026-12-02]. Points 5 and 6 are that help, built in.

What a person is told:

- When data are taken from a person, the person is told at that time who the controller is, what the data are for, how long they are kept and which rights they have [INFERRED: from Article 13 of the regulation, https://gdpr-info.eu/art-13-gdpr/, read 2026-12-02]. In a conversation, that time is the first answer. The few lines of point 7 carry the short form, and the privacy notice the whole.
- Since 2 August 2026, the law of the European Union on artificial intelligence asks that a person be clearly told when they are talking with an AI system [INFERRED: from an excerpt of the news of the European Commission of that day, https://commission.europa.eu/news-and-media/news/safer-and-more-transparent-ai-2026-08-02_en, read 2026-12-02]. The first line of point 7 does it.

The client and the project:

- A processor works on the documented instructions of the controller, under a contract that says what is processed and for how long, which other processors it uses with the leave of the controller, and that the data are deleted or returned at the end [INFERRED: from Article 28(2) and 28(3) of the regulation, at the address above]. Points 9 and 10 follow it. That a client is the controller and the project its processor is the reading of the project.

## Rejected alternatives

- **Keeping nothing between conversations.** It would need no period and no deletion. It is not the product: the check "Memory" of `onboarding/project.md` asks the assistant to use what a person told it before.
- **Keeping everything until a person asks.** It is the simplest to build. The regulation asks for a period, as said above.
- **Two periods, a short one for the messages and a long one for the facts.** It keeps the raw words less time. It also asks for a summary of each old conversation and for two clocks. One clock is kept, and this is the first thing to change if a client asks for less.
- **Letting the model decide when to delete.** A person who asked to be forgotten and was not understood would stay in the database. The fixed word is the guard.
- **Asking for consent before the first answer.** A person who writes a question wants an answer, and the first version has no screen. The legal ground is left to the controller, as the costs say.

## Costs

- The legal ground on which the memory is kept is chosen by the controller: by each client for its persons, and by the project for the demo. This record does not choose it. The privacy notice of the demo has to say it [ASSUMED: T03].
- The agreement of point 10 and the privacy notice of the demo are not written yet [ASSUMED: T03].
- Data of the special categories stay in the messages for up to the period, even if they are kept out of the facts. A client whose trade is about such data, such as a clinic, needs a decision of its own.
- Keeping those data out of the facts rests on a model, which can miss one. The check of the first version has to try it [ASSUMED: T03].
- A fact that a model wrote can be wrong. Point 6 lets the person see it and correct it.
- The system does not know the age of who writes.
- With the managed setup of record 0003, the database has backups: a deleted person stays in them until they expire. The agreement has to say for how long.
- The first answer is longer, by the lines of point 7.
- This is the reading of the project, and not of a lawyer. Whether a data protection impact assessment is needed, and the place of Meta among the processors, were not looked at.

## What would reverse it

- A lawyer or a data protection authority reads the roles or the period in another way.
- A client asks for another period, or for the messages to be kept less time than the facts.
- A client handles data of the special categories.
- A person who asked to be forgotten is found in the database.
- Meta changes the identifiers that it gives for a person.
