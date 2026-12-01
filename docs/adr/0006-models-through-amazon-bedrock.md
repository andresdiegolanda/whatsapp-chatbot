# 0006. Reach the models through Amazon Bedrock, with the data inside the European Union

- Status: proposed
- Date: 2026-12-01

## Context

In its first version the system calls models for three things ([`onboarding/project.md`](../../onboarding/project.md), [record 0002](0002-java-spring-boot-spring-ai.md)): to understand a question and word its answer, to read an image, and to make the embeddings of the documents. Voice notes are left for a later version. Record 0002 reaches the models through the portable API of Spring AI, so that the provider can change. Which provider is the subject of this record.

What weighs on the choice:

- **The data of the persons.** A question and an image are personal data. [Record 0003](0003-aws-ireland-one-server-for-the-demo.md) keeps them in the European Union. The provider of the models has to do the same, and must not train its models on them. The rule comes from Europe, and not from the country of each client: the project is run from Ireland, so the data protection law of the European Union binds what it does with the data of every person, also of those who write to a client in Uruguay [INFERRED: from Article 3(1) of the regulation, which covers a processor established in the Union wherever the processing takes place, as read in https://edpb.europa.eu/sites/edpb/files/files/file1/edpb_guidelines_3_2018_territorial_scope_en.pdf on 2026-12-01. That the project counts as established in Ireland is the reading of the project].
- **One more provider.** Record 0003 turned down a database outside the AWS account because it added a provider that holds the personal data. The same weighs here.
- **Spanish.** The first version answers in Spanish, with vos in Uruguay and tú in Spain.
- **Two countries.** The first prospects are in Uruguay and in Spain. The place where the models run has to be allowed for the data of a client of either country.
- **The cost of a demo.** No client pays yet.
- **Spring AI 2.0.** What it does not reach, the system has to write itself.

[Record 0001](0001-whatsapp-through-cloud-api.md) rests on card T05, the clause on AI providers of the terms of WhatsApp. This record does not change that.

## Decision

1. The models are reached through Amazon Bedrock, the service of AWS that gives models of several companies through one API. The calls go out from the AWS account of the project, in its region Europe (Ireland).
2. Every call is served in Ireland or, with the European routing of Bedrock, in a region of the European Union. Global routing is never used, and a model that only has global routing is not used.
3. The account is set to zero data retention, so that Bedrock refuses any model that keeps the requests.
4. The model that answers and reads images is a setting, and the checks of [`onboarding/project.md`](../../onboarding/project.md) decide which one it is. It starts as Amazon Nova 2 Lite. When the 50 questions of the check exist, they are run on three candidates: Amazon Nova 2 Lite, Claude Haiku 5.5 and Claude Sonnet 5.5. The cheapest that passes the checks stays.
5. The embeddings start with Amazon Titan Text Embeddings V2, served in Ireland.
6. The service calls AWS with an access key that can only call these models. It is one of the secrets of point 5 of record 0003.
7. Voice notes are not in the first version, so this record does not decide how they are transcribed. What was found is at the end of "Reasons", for the record that decides it.

## Reasons

Where the data goes:

- Bedrock serves a call in one of three ways. In-Region: the request never leaves the region. Geographic: it goes to a region inside one geography, such as the European Union, and the data stays there. Global: it goes to any region in the world, for when there is no rule on where the data may be [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html, read 2026-12-01].
- Bedrock does not store or log the prompts and the answers, does not use them to train the models of AWS, and does not give them to third parties. The companies that make the models have no access to the accounts where their models run [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html, read 2026-12-01].
- A few models are an exception: for the models of OpenAI and for Claude Fable 5, 5.1 and 5.2, Bedrock keeps traffic for up to 30 days to detect abuse [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/abuse-detection.html, read 2026-12-01]. With the account set to zero data retention, Bedrock blocks a call to a model that requires retention [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html, read 2026-12-01]. None of the models of this record is on that list.
- One place in the European Union serves the clients of both countries. For a client in Spain, the data never leaves the European Union. For a client in Uruguay, sending it to Ireland is an international transfer: the law of Uruguay forbids transfers to countries without adequate protection, and its regulator counts the members of the European Union among the adequate ones [PROVEN: https://www.gub.uy/unidad-reguladora-control-datos-personales/institucional/normativa/resolucion-n-23021, read 2026-12-01]. In the other direction, the European Commission holds that Uruguay protects personal data adequately, and confirmed it in January 2024 [PROVEN: https://www.gub.uy/unidad-reguladora-control-datos-personales/comunicacion/noticias/comision-europea-ratifica-nivel-adecuado-uruguay-para-proteccion-datos-0, read 2026-12-01].
- Global routing could serve a request in a country that is on neither list. For a client in Uruguay that is one more reason for point 2 [INFERRED: from the two pages above and from what global routing is].
- The calls, the database and the secrets stay in one AWS account, with one bill, and the owner knows AWS.

The model that answers:

- Amazon Nova 2 Lite has European routing, under the id `eu.amazon.nova-2-lite-v1:0`. It takes text, images and video, and it has no end-of-life date. AWS describes it as its cost-efficient model for customer support and document processing [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-lite.html, read 2026-12-01]. It is a model of AWS itself, at a middle price: that is why the system starts with it.
- Claude Haiku 5.5 and Claude Sonnet 5.5 have European routing too, under the ids `eu.anthropic.claude-haiku-5-5` and `eu.anthropic.claude-sonnet-5-5` [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html and https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html, read 2026-12-01]. One is cheaper than Nova 2 Lite and the other dearer (see "Costs"), so the three cover the range.
- Which of them answers well in the Spanish of Uruguay and of Spain is not known before it is measured [ASSUMED: T03]. The check of 50 questions measures it, and the three are tried by changing one setting, because Spring AI reaches all the chat models of Bedrock through one API, with tool calling and images [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/chat/bedrock-converse.html, read 2026-12-01].

The embeddings:

- Amazon Titan Text Embeddings V2 is served in Ireland [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-supported.html, read 2026-12-01], and only in-Region: it has no geographic or global routing [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-titan-text-embeddings-v2.html, read 2026-12-01].
- It was trained on more than 100 languages, and gives vectors of 256, 512 or 1,024 numbers [PROVEN: https://aws.amazon.com/about-aws/whats-new/2024/04/amazon-titan-text-embeddings-v2-amazon-bedrock, read 2026-12-01].
- Spring AI 2.0 brings the embedding models of Bedrock, Titan and Cohere, and takes the credentials of AWS from an access key or from the usual places of AWS [PROVEN: https://docs.spring.io/spring-ai/reference/2.0/api/bedrock.html, read 2026-12-01].

Voice notes, for later. Nothing is decided on them here. This is what was found, for the record that decides it:

- The transcription API of Spring AI has two providers, OpenAI and Azure OpenAI [PROVEN: https://docs.spring.io/spring-ai/reference/api/audio.html, read 2026-12-01]. With any other, the system implements its `TranscriptionModel` interface itself [INFERRED: from the interface on https://docs.spring.io/spring-ai/reference/2.0/api/audio/transcriptions.html; no such class is written yet].
- Amazon Transcribe works in Ireland, on files and on a stream [PROVEN: https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html, read 2026-12-01]. It has the Spanish of Spain, `es-ES`, and the Spanish of the United States, `es-US`, in both ways [PROVEN: https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html, read 2026-12-01]. On a stream it takes audio in OGG with the Opus codec [PROVEN: https://docs.aws.amazon.com/transcribe/latest/dg/doc-history.html, read 2026-12-01].
- By default Amazon Transcribe stores the voice it processes and uses it to improve the service [PROVEN: https://docs.aws.amazon.com/transcribe/latest/dg/opt-out.html, read 2026-12-01], and AWS may store that content in another region. An opt-out policy of AWS Organizations stops it, and the copies already stored are deleted [PROVEN: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html, read 2026-12-01]. The opt-out would have to come before the voice note of any person.
- Amazon Transcribe bills by the second, with a minimum of 15 seconds for each request [PROVEN: https://aws.amazon.com/transcribe/pricing/, read 2026-12-01].
- Voxtral, a speech model of Mistral, is served in Ireland on Bedrock, under the data rules of Bedrock. Its card marks it as legacy, with its end of life on 30 March 2027 [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-voxtral-small-24b-2507.html, read 2026-12-01].

## Rejected alternatives

- **The API of OpenAI, with data residency in Europe.** Spring AI covers every use with it, transcription included. But residency in Europe is only for the organizations that its sales team makes eligible, and it costs 10% more for the recent models [PROVEN: https://developers.openai.com/api/docs/guides/data-residency, read 2026-12-01]. It is also one more provider that holds the personal data, with a bill of its own.
- **Mistral AI, a French company.** Its API is served from Europe [PROVEN: https://www.mistral.ai/products/la-plateforme, read 2026-12-01], and its pay-per-use plan is out of training by default [PROVEN: https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training, read 2026-12-01]. Spring AI reaches its chat models with text, images and audio [PROVEN: https://docs.spring.io/spring-ai/reference/2.0-SNAPSHOT/api/chat/comparison.html, read 2026-12-01]. Today it would be one more provider and one more bill. It is the way back if Bedrock falls short, or if a client asks for a European provider.
- **Google, through its API or its cloud.** One model takes text, images and audio through Spring AI [PROVEN: the same comparison page]. It is a second cloud, which record 0003 already turned down.
- **Global routing on Bedrock.** It is the only routing of the newest models, and for some it is cheaper. But the request can be served anywhere in the world [PROVEN: the page of the routing options, cited above].
- **A model that runs on the server of the demo.** The server has 4 GB of memory and no graphics processor [INFERRED: from the plan of record 0003].

## Costs

- The models are paid by use, with no fixed cost. Their price is per million tokens: a token is the unit in which a model counts the text it reads and the text it writes.
- The figures below are estimates [INFERRED: from pages of third parties read on 2026-12-01. The price page of AWS, https://aws.amazon.com/bedrock/pricing/, did not give these figures to a program]. The first bill gives the real ones [ASSUMED: T03].
  - Amazon Nova 2 Lite, with European routing: about 0.37 dollars per million tokens read and 3.16 per million written. A thousand answers a month, each one reading about 3,000 tokens and writing about 300, come to about 2 dollars.
  - Claude Haiku 5.5, with European routing: about 0.11 and 0.55 dollars. The same thousand answers come to about 50 cents.
  - Claude Sonnet 5.5, with European routing: about 2.20 and 11 dollars. The same thousand answers come to about 10 dollars.
  - Amazon Titan Text Embeddings V2: about 0.02 dollars per million tokens.
- The access to Claude Haiku 5.5 and to Claude Sonnet 5.5 has to be asked for in the console of AWS before they are tried [PROVEN: https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock, read 2026-12-01].
- Amazon Titan Text Embeddings V2 is optimized for English, with support for other languages [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/titan-embedding-models.html, read 2026-12-01]. If the search in Spanish falls short, Cohere Embed Multilingual, also served in Ireland [PROVEN: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-cohere-embed-multilingual.html, read 2026-12-01], takes its place, and every passage is embedded again.
- A new model can come out with global routing only. The system does without it until it has European routing.
- The system depends more on AWS. The portable API of Spring AI keeps the model that answers and the embeddings easy to move.

## What would reverse it

- No model with European routing passes the checks of `onboarding/project.md`.
- A client requires a European provider, or a provider of its own.
- A client requires its data inside its own country. For Uruguay that is not possible on AWS: its regions in Latin America are in Brazil, in Mexico and, opening now, in Chile [PROVEN: https://www.aboutamazon.com/news/aws/aws-south-america-chile-region-launch, read 2026-12-01].
- AWS changes what Bedrock does with the data.
- The first bill is far above the estimate.
- Spring AI stops reaching Bedrock.
