# 0003. Run the system on AWS in Ireland, with ECS Express Mode and RDS for PostgreSQL

- Status: proposed
- Date: 2026-11-28

## Context

The system is one Java service ([record 0002](0002-java-spring-boot-spring-ai.md)). Meta calls it by webhook, so it needs a public HTTPS address ([record 0001](0001-whatsapp-through-cloud-api.md)). It keeps conversations, queues, fixtures and documents with their embeddings in PostgreSQL, as the design in [`docs/proof-of-concept.md`](../proof-of-concept.md) proposes. It holds personal data of the persons who write ([`onboarding/project.md`](../../onboarding/project.md)). The first version serves one demo instance with little traffic, and no client pays for it yet. The owner knows AWS and works from Ireland.

## Decision

1. The system runs on AWS, in the region Europe (Ireland), eu-west-1. The personal data of the persons stays in the European Union.
2. The service runs as one container on Amazon ECS Express Mode, on Fargate with ARM processors. Express Mode gives it the public HTTPS address that the webhook needs. In the first version one copy is always running: it never scales to zero, so no answer waits for the service to start.
3. The database is Amazon RDS for PostgreSQL, one small instance in one availability zone, with pgvector for the embeddings. One database holds conversations, queues, fixtures and documents.
4. The secrets, such as the token of Meta, its App Secret and the key of the model, live in AWS and are given to the service when it starts. None of them is in the repository.

## Reasons

- AWS recommends ECS Express Mode for containers: App Runner, its earlier service for this, closed to new customers on 30 April 2026 [PROVEN: https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html, read 2026-11-28].
- ECS Express Mode sets up a Fargate service with its own URL, a load balancer with TLS, auto scaling, monitoring and networking [PROVEN: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html, read 2026-11-28]. That is the public HTTPS address of the webhook with no server to look after.
- Express Mode itself costs nothing: the bill is the Fargate compute and the load balancer it creates [PROVEN: the same page]. Up to 25 Express Mode services share one load balancer [PROVEN: https://aws.amazon.com/about-aws/whats-new/2025/11/announcing-amazon-ecs-express-mode, read 2026-11-28], so a second service adds little.
- RDS for PostgreSQL has had pgvector on PostgreSQL 15.2 and later, in all regions, since May 2023 [PROVEN: https://aws.amazon.com/about-aws/whats-new/2023/05/amazon-rds-postgresql-pgvector-ml-model-integration/, read 2026-11-28], and version 0.8.0 since November 2024 [PROVEN: https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-rds-for-postgresql-pgvector-080, read 2026-11-28]. Spring AI supports PGVector as a vector store ([record 0002](0002-java-spring-boot-spring-ai.md)).
- The owner knows AWS, and the region is where the owner works. The system, the database and the secrets stay in one account.

## Rejected alternatives

- **Google Cloud Run.** The cheapest for a demo: it scales to zero, and its free tier gives 2 million requests, 240,000 vCPU-seconds and 450,000 GiB-seconds a month [PROVEN: https://cloud.google.com/run/pricing, read 2026-11-28]. But it is a second cloud for the owner, a Java service that starts from zero makes the first answer wait [INFERRED: from the start time of a Java service, not measured here], and the database is still needed elsewhere. It is the way back if the monthly cost of the demo matters more than having one cloud.
- **AWS App Runner.** Closed to new customers since 30 April 2026.
- **AWS Lambda.** A function started for each request suits a Java service less, and the sender of the outgoing queue needs a process that keeps running [INFERRED: from the design in `docs/proof-of-concept.md`].
- **Supabase, as the proof of concept proposed.** PostgreSQL with pgvector, quick to start. It adds one more provider that holds the personal data of the persons, outside the account where the system runs.
- **One virtual server with the container and the database.** The cheapest of all, but its backups, patches and certificates fall on the owner, for a system that holds personal data.

## Costs

- About 50 US dollars a month before any traffic [INFERRED: added up from the figures in this list, not yet billed]. The first bill gives the real figure [ASSUMED: T03].
  - The load balancer: about 22 dollars a month, from the example of AWS of 0.0225 dollars an hour plus a small charge for capacity [INFERRED: https://aws.amazon.com/elasticloadbalancing/pricing/, read 2026-11-28, whose example is not for Ireland].
  - Fargate, 0.5 vCPU and 2 GB on ARM, always on: about 17 dollars a month [INFERRED: computed from the ARM rates of US East on https://aws.amazon.com/fargate/pricing/, read 2026-11-28; the rates of Ireland were not checked].
  - RDS, db.t4g.micro with PostgreSQL in Ireland: about 12 dollars a month, plus its storage [INFERRED: https://www.bytebase.com/dbcost/rds/instance/db.t4g.micro/, a third party, updated 2026-07-20].
- One database in one availability zone has no standby. If that zone fails, the system stops until it comes back. A standby in a second zone roughly doubles the price of the database [INFERRED: https://sparecores.com/database/aws/db.t4g.micro, a third party, read 2026-11-28].
- Keeping one copy always running costs money even with no messages. That is the price of answering without a start delay.
- The system is tied to AWS in how it runs, not in its code: it is one container and one PostgreSQL database.

## What would reverse it

- The cost of the demo period matters more than one cloud: then Cloud Run.
- A client requires its data in its own country: then that region, or a second deployment.
- The first bill is far above the estimate.
