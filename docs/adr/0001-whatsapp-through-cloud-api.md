# 0001. Talk to WhatsApp through Meta's Cloud API

- Status: proposed
- Date: 2026-11-28

## Context

The system answers persons on WhatsApp for companies (`onboarding/project.md`). It needs a way to receive their messages, voice notes and images included, and to send the answers. Each client is a company with its own WhatsApp number, and the first version runs one demo instance before there is a client. The other decisions hang on this one: it fixes how messages come in, what each answer costs and what the system needs in order to run.

The terms Cloud API, customer service window, Embedded Signup, Tech Provider, template message, WABA and webhook are in the [glossary](../../onboarding/glossary.md).

## Decision

1. The system talks to WhatsApp only through the WhatsApp Business Platform Cloud API, which Meta hosts. Messages come in by webhook, and the answers go out by calls to the API.
2. The first version uses the Meta app of the project, ChatbotDemo: its test number while the system is built, and a dedicated Irish line of its own for the demo instance, which serves the prospects in Uruguay and Spain.
3. When the first client comes, the project registers as a Tech Provider, and each client connects its own number through Embedded Signup. The client keeps its WABA and its number.
4. The assistant only answers, inside the customer service window. It starts no conversation, so the first version sends no template message.
5. Every instance gives a person a way to reach the client, such as a phone number, an email or a web page, when the person asks for it. That is the escalation path the policy asks for. It is not handing the conversation over to a human, which stays out of the first version.

## Reasons

- Cloud API is the only API that Meta offers for this: the On-Premises API was sunset on 23 October 2025 [PROVEN: https://developers.facebook.com/docs/whatsapp/on-premises/sunset, 2026-11-28].
- The app of the project already sent a message through Cloud API to a mobile, which read it [PROVEN: tried on 2026-11-23, as [docs/proof-of-concept.md](../proof-of-concept.md) describes].
- Cloud API brings the messages the first version needs, audio included, and an audio message says whether it is a voice recording [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages/audio/, 2026-11-28].
- A client onboarded through Embedded Signup owns all of its WhatsApp assets [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/overview/, updated 2026-10-29, read 2026-11-28]. That fits a product sold to companies: a client does not need the project to keep its number.
- Going direct avoids a fee per message on top of Meta's. Twilio, one of the providers in between, charges 0.005 US dollars per message, in or out [PROVEN: https://www.twilio.com/en-us/whatsapp/pricing, 2026-11-28].
- The policy allows automation when responding inside the 24-hour window, and asks for escalation paths, such as a phone number, an email or a support form [PROVEN: https://whatsappbusiness.com/policy/, last updated 2026-09-23, read 2026-11-28].
- The policy forbids sharing information from a customer chat with any other customer [PROVEN: https://whatsappbusiness.com/policy/, read 2026-11-28]. It is the check "Apart" of `onboarding/project.md`.
- Since January 2026 the terms bar "AI Providers" from the platform when the AI is the main thing offered, such as a general-purpose assistant [INFERRED: from the clause as quoted by TechCrunch on 2025-10-18, https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform, and from Meta's page of prices for AI Providers, https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers, read 2026-11-28]. This system is a service that a company runs for its own customers, with answers drawn from its own documents, so it stays outside the clause [ASSUMED: T05]. The official page of the terms does not let a program read it, so the owner reads the clause.

## Rejected alternatives

- **A provider in between, such as Twilio.** Easier to start, with its own libraries, but it adds a fee on every message, in and out, and one more company between the client and its number. It stays as the way back if the registration as a Tech Provider fails.
- **The On-Premises API.** Sunset on 23 October 2025.
- **Libraries that drive the WhatsApp app or WhatsApp Web of a phone.** They are not an API that Meta offers to businesses [INFERRED: Cloud API is the only business API left, per the sunset page]. A product sold to companies cannot rest on them.

## Costs

- Answers beyond a free tier have a price. Since 1 October 2026 Meta charges per message for service messages, the replies inside the customer service window, at the rate of utility messages in each market [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages, updated 2026-09-28, read 2026-11-28]. Each business phone number has a free tier of 1,000 delivered service messages per month [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/, updated 2026-09-30, read 2026-11-28]. A demo stays inside it. The price of the product has to carry the rest.
- Meta stopped the service messages of businesses with no payment method on file from 1 October 2026 [PROVEN: the same page]. The demo instance needs a payment method on its account [INFERRED: from the same rule].
- Real messages only reach the webhook once the app is published: until then, only the test events of the dashboard do ([docs/proof-of-concept.md](../proof-of-concept.md)).
- To register as a Tech Provider the business is verified first [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/get-started-for-tech-providers, read 2026-11-28]. That is work for the owner before the first client.
- By default a Tech Provider onboards up to 10 new clients in a rolling window of 7 days [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/overview/, read 2026-11-28]. It is enough to start.
- The address of a voice note or an image expires 5 minutes after it is asked for, and the download needs the access token [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/media, read 2026-11-28]. The system fetches each one as soon as its message arrives.
- The system needs a public HTTPS address that Meta can call for the webhook [INFERRED: messages come in by webhook]. That conditions where it runs.

## What would reverse it

- Meta decides that the system is an AI Provider, or the clause changes so that it is one.
- The registration as a Tech Provider is refused, or takes too long for the first client: then a provider in between.
- The price of the service messages makes the product too expensive in the markets of the first clients.
