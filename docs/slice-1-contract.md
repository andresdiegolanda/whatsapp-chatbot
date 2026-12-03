# The contract of slice 1: a message gets an answer

What the service exposes, what it keeps and what it needs once slice 1 of [`docs/plan-first-version.md`](plan-first-version.md) is built. Its card is T10 of [`BACKLOG.md`](../BACKLOG.md). The decisions behind it are in [record 0001](adr/0001-whatsapp-through-cloud-api.md), [record 0002](adr/0002-java-spring-boot-spring-ai.md), [record 0003](adr/0003-aws-ireland-one-server-for-the-demo.md) and [record 0010](adr/0010-how-an-answer-is-judged-right.md).

In slice 1 the service knows nothing yet: it answers every message with a fixed text. What it proves is the path: a notification of Meta comes in, is kept once, gets one answer, and the answer goes out once.

```mermaid
flowchart LR
    M[Cloud API of Meta] -->|notification, signed| W[Webhook]
    W -->|each message, once| I[(incoming)]
    W -->|each status| S[(statuses)]
    I -->|the next one| H[Handler]
    H -->|its answer| O[(outgoing)]
    O -->|what is ready| N[Sender]
    N -->|the text| M
    N -->|the id that Meta gave| S
```

## The webhook

One address, `/webhook`, with two uses.

| Request | What it carries | What the service answers |
|---|---|---|
| `GET /webhook` | `hub.mode=subscribe`, `hub.verify_token` and `hub.challenge` | 200 with the challenge as text, when the token is the one of the settings. 403 otherwise |
| `POST /webhook` | A notification in JSON, with the header `X-Hub-Signature-256` | 401 when the signature is missing or wrong. 400 when the body is not a notification. 200 otherwise, at once |

The signature is `sha256=` and the HMAC-SHA256 of the body, in hexadecimal, with the App Secret as the key ([`docs/proof-of-concept.md`](proof-of-concept.md)). It is checked on the bytes as they came, before anything is read.

Of a notification, the service reads this and nothing else:

- the business number that received it: `metadata.phone_number_id`;
- of each message: `id`, `from`, `from_user_id`, `timestamp`, `type` and `text.body`;
- of the person: `contacts[].wa_id`, `contacts[].user_id` and `contacts[].profile.name`;
- of each status: `id`, `status` and `timestamp`.

The answer to the person is not made inside the request. The webhook keeps the message and answers Meta, and the handler takes the message from the queue.

## What a message gets

| The message | The answer | Its kind |
|---|---|---|
| A text | The text of the setting `chatbot.fixed-answer`, which says that an automated assistant wrote it | `fixed` |
| Anything else, such as an image | The text of the setting `chatbot.not-text-answer` | `fixed` |

A status gets no answer.

## The tables

Each table has the name of its object on the [architecture board](architecture-board/README.md). They are created by `src/main/resources/db/migration/V1__queues.sql`.

**`incoming`**, one row for each message that came in.

| Column | What it holds |
|---|---|
| `meta_message_id` | The id that Meta gave to the message. It is unique: a notification that arrives twice finds the first one |
| `phone_number_id` | The business number that received it |
| `from_user_id`, `from_wa_id`, `profile_name` | The identifier of the person for that business, their phone number when Meta sends it, and the name of their profile ([record 0009](adr/0009-what-is-kept-about-a-person.md)) |
| `type`, `body` | The type of the message, and its text when it is a text |
| `sent_at`, `received_at` | When the person sent it, as Meta says, and when the service got it |
| `handled_at` | When its answer was written. Empty while it waits |

**`outgoing`**, one row for each answer.

| Column | What it holds |
|---|---|
| `incoming_id` | The message that it answers. It is unique: a message has one answer |
| `phone_number_id`, `to_wa_id`, `to_user_id` | From which number it goes, and to whom |
| `body` | The text |
| `kind`, `sources` | The kind of the answer and the sources it used (record 0010). In slice 1 the kind is `fixed`, and there are no sources |
| `state` | `ready`, `sending`, `sent`, `failed` or `uncertain` |
| `attempts`, `next_try_at`, `error` | How many times it was sent, when it is tried again, and what went wrong the last time |
| `meta_message_id` | The id that Meta gave to the answer when it took it |
| `created_at`, `sent_at` | When it was written, and when Meta took it |

**`statuses`**, one row for each status of an answer.

| Column | What it holds |
|---|---|
| `meta_message_id` | The id that Meta gave to the answer |
| `status` | `accepted`, which the sender writes when Meta takes the answer, and then what Meta reports: `sent`, `delivered`, `read` or `failed` |
| `at`, `received_at` | When it happened, as Meta says, and when the service got it |

## What the service keeps to

- **Once.** A notification that arrives twice leaves one row in `incoming`, and a message has one row in `outgoing`.
- **In order.** The messages are handled in the order in which they came.
- **Together.** The answer and the mark on its message are written in one transaction. A restart neither loses an answer nor writes it twice.
- **One copy.** In slice 1 the service runs as one copy. Two copies would keep "once" and "together", and not "in order".

## How an answer is sent

The sender calls `POST {api-base}/{api-version}/{phone_number_id}/messages`, with the token as a bearer and this body [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/text-messages, read 2026-12-03]:

```json
{"messaging_product": "whatsapp", "recipient_type": "individual", "to": "<the phone number of the person>", "type": "text", "text": {"body": "<the answer>"}}
```

| What Meta answers | What the sender does |
|---|---|
| 2xx, with the id of the message | The answer is `sent`. The id is kept, and a status `accepted` is written |
| 4xx | The answer is `failed`. Meta refused it, and it is not tried again |
| 5xx, or no connection at all | Meta did not take it. It is tried again, up to 5 times, each time after a longer wait |
| No answer in 20 seconds, or the service stopped while it was sending | The answer is `uncertain`: Meta may have taken it. It is never sent again by itself, so that a person does not get the same answer twice |

An answer that ends as `failed` or `uncertain` is written in the log. Nobody is told in another way yet.

## The settings

What is secret comes from the environment. On the server it is a file that only the service reads (record 0003). None of these has a value in the repository.

| Variable | What it is |
|---|---|
| `META_VERIFY_TOKEN` | The string that Meta sends when it checks the webhook. The project chooses it |
| `META_APP_SECRET` | The key of the signature of each notification |
| `META_TOKEN` | The token that sends messages |
| `META_API_VERSION` | The version of the Graph API, such as `v26.0`, which is the one in the documentation of Meta on 2026-12-03 |
| `META_API_BASE` | Where the Cloud API is. `https://graph.facebook.com` unless a test says otherwise |
| `DATABASE_URL`, `DATABASE_USER`, `DATABASE_PASSWORD` | Where PostgreSQL is, and who enters |

The two fixed answers, how often the queues are looked at (`chatbot.poll-ms`) and the wait before a second try (`chatbot.retry-ms`) are in `src/main/resources/application.yml`.

## What it is built on

- Java 21, Spring Boot 4.1.3, and the versions that it manages: Testcontainers 2.0.5, Flyway 12.4.0 and the PostgreSQL driver 42.7.14. Spring AI 2.0.3 is fixed in `pom.xml` and no part of slice 1 uses it yet. WireMock 3.13.2 is the fake Cloud API of the tests [PROVEN: the metadata of each of them in Maven Central, https://repo1.maven.org/maven2/, read 2026-12-03].
- PostgreSQL 17 with pgvector. The tests use the image `pgvector/pgvector:pg17`, which exists for the two kinds of processor, amd64 and arm64 [PROVEN: `docker manifest inspect pgvector/pgvector:pg17`, run on 2026-12-03].

## How it is checked

`src/test/java/com/adlanda/chatbot/PathTest.java` holds the tests of the path of record 0010. Each one sends to the webhook the notification that Meta sends, signed with the secret of the test, against a fake Cloud API and PostgreSQL in a container. Every identifier in them is made up.

1. Meta checks the webhook with the token that the project chose.
2. A notification with a bad signature, or with none, is refused, and nothing is kept.
3. A message gets the fixed answer, with the token, to the right person.
4. The same notification twice is answered once.
5. Two messages are answered in the order in which they came.
6. A status is kept, and starts no answer.
7. A message that is not text gets the answer that says so.
8. A send that Meta did not take is tried again, and the answer goes out once.
9. A send that Meta refuses is not tried again.

They are part of the one command, `python tools/one.py`. `tools/board_code.py`, which the one command runs too, fails when a part of the service or a table is in the code and not implemented on the board, or the other way round.

## What slice 1 does not do

- It does not search, call a model, remember a person or delete what it keeps. Those are the slices that follow.
- It answers by the phone number of the person. A person whose number Meta does not send gets no answer: the answer ends as `failed`. How to answer by the other identifier is read in the documentation of Meta before slice 4.
- It does not run on a server yet. The container image, the three containers and the first measurement of the server wait for what the owner opens (card T18).
- No test has moved the clock yet. The one clock is in place, and the first test that needs it is the end of the period, in slice 4.
