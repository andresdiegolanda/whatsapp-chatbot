# 0004. License the repository under MIT

- Status: accepted
- Date: 2026-11-28

## Context

The repository is public on GitHub and had no license, so nobody could reuse its code. The system is meant to be offered to companies ([`onboarding/project.md`](../../onboarding/project.md)).

## Decision

The repository is under the MIT License, with the copyright of Andrés Landa, 2026. The text is in [`LICENSE`](../../LICENSE), and the badge of [`README.md`](../../README.md) says so.

## Reasons

- The owner chose it.
- The MIT License is short and widely known. It lets anyone use, copy, change, publish and sell the code, as long as the copyright notice and the license go with it, and it gives no warranty [PROVEN: https://spdx.org/licenses/MIT.html, read 2026-11-28].

## Rejected alternatives

- **No license.** Nobody may reuse the code, but a public repository with no license says nothing clear to whoever reads it.
- **A license with more conditions, such as Apache 2.0 or the GPL.** Not chosen: MIT is the simplest.

## Costs

- Anyone may reuse the code, a competitor included, in a product of its own. What is offered to clients is the running service: their instances, their knowledge bases and their data, none of which is in the repository.
- Copies already taken under MIT keep that license, even if the repository changes its license later [INFERRED: from how a license is granted with each copy, not checked with a lawyer].

## What would reverse it

- A client or an investor needs the code of the product not to be public: then that code moves to a private repository.
