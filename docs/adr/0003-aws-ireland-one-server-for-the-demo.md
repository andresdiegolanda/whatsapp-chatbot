# 0003. Run the demo on one server on AWS in Ireland, and move to the managed setup with the first client

- Status: accepted
- Date: 2026-12-01

## Context

The system is one Java service ([record 0002](0002-java-spring-boot-spring-ai.md)). Meta calls it by webhook, so it needs a public HTTPS address ([record 0001](0001-whatsapp-through-cloud-api.md)). It keeps conversations, queues, fixtures and documents with their embeddings in PostgreSQL, as the design in [`docs/proof-of-concept.md`](../proof-of-concept.md) proposes. It holds personal data of the persons who write ([`onboarding/project.md`](../../onboarding/project.md)). The owner knows AWS and works from Ireland.

The first version serves one demo instance with little traffic, and no client pays for it yet. The first proposal of this record, of 2026-11-28, ran the demo on managed services of AWS from the first day, and estimated 50 US dollars a month. Added up again, it is about 55 to 60 dollars a month before any message arrives: the estimate had left out the charge for public addresses. Almost all of it is fixed, with or without traffic (see "Costs"). That is too much for a demo with no client.

What the managed services give for that price is mostly care of the data: backups, patches and a standby. The data of the demo can be made again: the fixtures and the documents are imported from their source, and the code and the setup come from the repository. What a lost server takes with it is the memory of the persons who wrote to the demo, and the demo can lose that.

So this record separates two periods:

- **The demo period** lasts until a first client pays.
- **The managed setup** is the one of the first proposal: the service on Amazon ECS Express Mode and the database on Amazon RDS. It starts with the first paying client.

## Decision

1. In both periods the system runs on AWS, in the region Europe (Ireland), eu-west-1. The personal data of the persons stays in the European Union.
2. **In the demo period, everything runs on one server.** It is a server of Amazon Lightsail, the service of AWS that rents a virtual server at a fixed monthly price. It has Linux and runs three containers:
   - the service;
   - PostgreSQL with pgvector, with its data on the disk of the server. One database holds conversations, queues, fixtures and documents;
   - Caddy, a web server. It receives the calls of Meta over HTTPS and passes them to the service, and it gets the certificate of the address and renews it.
3. The server has a static address, which is a public address that does not change, and a domain name points to it: `chatbot.adlanda.com`, a subdomain of a domain that the owner already has. That name is the address of the webhook.
4. The server starts on the plan of 4 GB of memory. It leaves room for the document parser of [record 0002](0002-java-spring-boot-spring-ai.md) on the same server, if the demo needs it.
5. The secrets, such as the token of Meta, its App Secret and the key of the model, are in a file on the server that only the service reads. None of them is in the repository or in the container image.
6. The server installs its security updates by itself. From the internet it takes only the calls on ports 80 and 443, and the connection that the owner uses to manage it.
7. The demo period has no backups. Before a change that puts the data at risk, a snapshot is taken by hand: a copy of the whole disk of the server at one moment.
8. **With the first paying client, the system moves to the managed setup.** The same container runs on Amazon ECS Express Mode, on Fargate, with one copy always running, so no answer waits for the service to start. The database is Amazon RDS for PostgreSQL with pgvector, one small instance in one availability zone. The secrets live in AWS and are given to the service when it starts. The figures of "Costs" are checked again before the move.

## Reasons

For the demo period:

- Lightsail is available in Ireland [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-regions-and-availability-zones-in-amazon-lightsail.html, read 2026-12-01].
- A plan of Lightsail has one fixed price, which includes a public IPv4 address, the disk and an amount of traffic. The plan of 2 GB costs 12 dollars a month, with 2 vCPUs, 60 GB of disk and 3 TB of transfer. The plan of 4 GB costs 24 dollars a month, with 80 GB of disk and 4 TB of transfer [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html, read 2026-12-01].
- A static address costs nothing while it is attached to a server [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-static-ip-addresses-in-amazon-lightsail.html, read 2026-12-01]. Without it, the public address of the server changes each time the server stops and starts, and the domain name would have to follow it [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/lightsail-create-static-ip.html, read 2026-12-01].
- Meta only calls a webhook whose server has a valid TLS or SSL certificate, and it does not take a self-signed one [PROVEN: https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/create-webhook-endpoint, read 2026-12-01]. The managed setup gives that address by itself. On a server it takes a domain name and a web server.
- The name is a subdomain of `adlanda.com`, a domain of the owner, so it costs nothing more and no domain is bought. It leaves out the word WhatsApp: the brand guidelines of WhatsApp ask not to use domain names that could be confused with it [PROVEN: https://www.meta.com/brand/resources/whatsapp/whatsapp-brand/, read 2026-12-01].
- Caddy gets the certificate of a public domain name from a public certificate authority, and keeps it renewed, when the name points to the server and ports 80 and 443 are open [PROVEN: https://caddyserver.com/docs/automatic-https, read 2026-12-01]. No certificate is renewed by hand.
- The code is the same in both periods: one container, and one PostgreSQL database with pgvector. The move to the managed setup is a deployment, and no part of the service is written again [INFERRED: from the design, where the service takes the address of its database and its secrets from outside; the move is not done yet].
- The server starts on the plan of 4 GB and not on the one of 2 GB, for 12 dollars more a month. On 2 GB the service, PostgreSQL and Caddy are tight, and the parser does not fit next to them. On 4 GB there is room for the four [ASSUMED: T03]. What they take is measured on the first deployment.
- A server grows by taking a snapshot and creating a larger server from it. It does not go to a smaller plan that way [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/how-to-create-larger-instance-from-snapshot-using-console.html, read 2026-12-01]. Going back to the plan of 2 GB means a new server, set up again from the repository.
- If the demo ever has to keep its data, daily snapshots are turned on: Lightsail keeps the last seven and bills only their storage, at 0.05 dollars a GB a month [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-faq-snapshots.html, read 2026-12-01].
- The owner knows AWS, the region is where the owner works, and both periods stay in one account.

For the managed setup, as read for the first proposal:

- AWS recommends ECS Express Mode for containers: App Runner, its earlier service for this, closed to new customers on 30 April 2026 [PROVEN: https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html, read 2026-11-28].
- ECS Express Mode sets up a Fargate service with its own URL, a load balancer with TLS, auto scaling, monitoring and networking [PROVEN: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html, read 2026-11-28]. That is the public HTTPS address of the webhook with no server to look after.
- Express Mode itself costs nothing: the bill is the Fargate compute and the load balancer it creates [PROVEN: the same page]. Up to 25 Express Mode services share one load balancer [PROVEN: https://aws.amazon.com/about-aws/whats-new/2025/11/announcing-amazon-ecs-express-mode, read 2026-11-28], so a second service adds little.
- RDS for PostgreSQL has had pgvector on PostgreSQL 15.2 and later, in all regions, since May 2023 [PROVEN: https://aws.amazon.com/about-aws/whats-new/2023/05/amazon-rds-postgresql-pgvector-ml-model-integration/, read 2026-11-28], and version 0.8.0 since November 2024 [PROVEN: https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-rds-for-postgresql-pgvector-080, read 2026-11-28]. Spring AI supports PGVector as a vector store ([record 0002](0002-java-spring-boot-spring-ai.md)).

## Rejected alternatives

- **The managed setup from the first day**, as the first proposal of this record had it. About 55 to 60 dollars a month for a demo with no client, to look after data that can be made again. It comes back with the first paying client.
- **The plan of 2 GB.** It costs 12 dollars a month, and the offer of three free months of Lightsail covers it, for the accounts that qualify [PROVEN: https://aws.amazon.com/lightsail/pricing/, read 2026-12-01]. But it leaves the memory of the demo in doubt from the first day. It is the way back if the first deployment shows that 2 GB is enough.
- **Google Cloud Run.** Close to nothing a month for a demo: it scales to zero, and its free tier gives 2 million requests, 240,000 vCPU-seconds and 450,000 GiB-seconds a month [PROVEN: https://cloud.google.com/run/pricing, read 2026-11-28]. But it is a second cloud for the owner, a Java service that starts from zero makes the first answer wait [INFERRED: from the start time of a Java service, not measured here], and the database is still needed elsewhere, with one more provider that holds the personal data.
- **A managed database of Lightsail next to the server.** It starts at 15 dollars a month [PROVEN: https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-frequently-asked-questions-faq-billing-and-account-management.html, read 2026-12-01], more than the server itself, for backups that the demo does not need. Whether it has pgvector was not checked.
- **AWS App Runner.** Closed to new customers since 30 April 2026.
- **AWS Lambda.** A function started for each request suits a Java service less, and the sender of the outgoing queue needs a process that keeps running [INFERRED: from the design in `docs/proof-of-concept.md`].
- **Supabase, as the proof of concept proposed.** PostgreSQL with pgvector, quick to start. It adds one more provider that holds the personal data of the persons, outside the account where the system runs.

## Costs

In the demo period:

- 24 dollars a month for the server, on the plan of 4 GB [PROVEN: the page of the plans, cited above]. It is billed from the first day: the offer of three free months stops at the plan of 12 dollars [PROVEN: https://aws.amazon.com/lightsail/pricing/, read 2026-12-01]. The first bill gives the real figure [ASSUMED: T03].
- The domain name costs nothing more: it is a subdomain of a domain that the owner already pays for. One address record is added to the DNS of that domain when the server exists, and the owner adds it (T03).
- The server is the owner's to look after: its updates, its containers and its disk. In the managed setup AWS does that work.
- No backups: if the server or its disk is lost, the demo forgets the persons who wrote to it. The fixtures and the documents are imported again.
- No standby: if the server stops, the system stops until someone starts it again. Meta retries a failed delivery over the next 7 days ([`docs/proof-of-concept.md`](../proof-of-concept.md)), so a question sent in that time arrives late instead of being lost.
- The server and Fargate do not have to have the same kind of processor: the first proposal put Fargate on ARM, and the kind of processor of a Lightsail server was not checked. The container image is built for the processor where it runs, and it is read on the first deployment [ASSUMED: T03].

With the managed setup, for each instance:

- About 55 to 60 dollars a month before any traffic [INFERRED: added up from the figures in this list, not billed].
  - The load balancer: about 16 dollars a month, from the example of AWS of 0.0225 dollars an hour, plus a charge for capacity that grows with the traffic [INFERRED: https://aws.amazon.com/elasticloadbalancing/pricing/, read 2026-11-28, whose example is not for Ireland].
  - Public IPv4 addresses: about 11 dollars a month. AWS charges 0.005 dollars an hour for each public IPv4 address, in use or not, which is 3.65 dollars a month [PROVEN: https://aws.amazon.com/blogs/aws/new-aws-public-ipv4-address-charge-public-ip-insights/, read 2026-12-01]. By default Express Mode uses the public subnets of the default network of the account, in at least two availability zones, with a load balancer that faces the internet and a public address for each task [PROVEN: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-work.html, read 2026-12-01]. That makes at least three addresses [INFERRED: one for each zone of the load balancer and one for the task]. The first proposal left this charge out.
  - Fargate, 0.5 vCPU and 2 GB on ARM, always on: about 17 dollars a month [INFERRED: computed from the ARM rates of US East on https://aws.amazon.com/fargate/pricing/, read 2026-11-28; the rates of Ireland were not checked].
  - RDS, db.t4g.micro with PostgreSQL in Ireland: about 12 dollars a month, plus its storage [INFERRED: https://www.bytebase.com/dbcost/rds/instance/db.t4g.micro/, a third party, updated 2026-07-20].
- One database in one availability zone has no standby. If that zone fails, the system stops until it comes back. A standby in a second zone roughly doubles the price of the database [INFERRED: https://sparecores.com/database/aws/db.t4g.micro, a third party, read 2026-11-28].
- Keeping one copy always running costs money even with no messages. That is the price of answering without a start delay.
- The system is tied to AWS in how it runs, not in its code: it is one container and one PostgreSQL database.

## What would reverse it

- A first client pays: the system moves to the managed setup before the data of that client comes in.
- The demo has to keep what it remembers, or persons come to rely on it: then daily snapshots, or the move.
- The server is too small on the plan of 4 GB, or looking after it takes more than the difference in price is worth: then the move.
- The first deployment shows that the plan of 2 GB is enough, and 12 dollars a month matter: then a new server on that plan.
- Even the cost of the server matters: then Cloud Run, with its second cloud.
- A client requires its data in its own country: then that region, or a second deployment.
- The first bill is far above the estimate.
