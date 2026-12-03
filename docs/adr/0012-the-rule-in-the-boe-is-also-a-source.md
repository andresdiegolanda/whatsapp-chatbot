# 0012. For a procedure of Spain, its rule in the BOE is also a source

- Status: proposed
- Date: 2026-12-03

## Context

[Record 0007](0007-demo-knowledge-base-written-by-the-project.md) takes the facts of each procedure of Spain from the page of the body that runs it and from administracion.gob.es, and replaces a procedure whose site does not allow the use (its point 4). When the texts of Spain were written (card T19 of [`BACKLOG.md`](../../BACKLOG.md), [`demo/README.md`](../../demo/README.md)), the two best known procedures of the list did not fit that rule:

- The identity document (DNI) and the passport are run by the Dirección General de la Policía, of the Ministry of the Interior [PROVEN: article 5 of Royal Decree 255/2025, https://www.boe.es/buscar/act.php?id=BOE-A-2025-6601, and article 3 of Royal Decree 896/2003, https://www.boe.es/buscar/act.php?id=BOE-A-2003-13978, read 2026-12-03].
- The portal of the police on the DNI allows only private use. Any other use, copy or transformation of its contents needs its express leave [PROVEN: https://www.dnielectronico.es/PortalDNIe/PRF1_Cons02.action?pag=REF_750&id_menu=0, read 2026-12-03].
- The site of the ministry allows reuse (record 0007), and its `robots.txt` lets a program in, and keeps out by name the crawlers that gather pages to train models [PROVEN: https://www.interior.gob.es/robots.txt, read 2026-12-03]. But it answers 403, forbidden, to a program that asks for the pages of the two procedures [PROVEN: requests of 2026-12-03 to https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/tramites-y-gestiones/dni/ and to https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/tramites-y-gestiones/pasaporte/].
- administracion.gob.es gives the validity of the passport and what to do when either document is lost. It does not give what to bring or what it costs [PROVEN: https://administracion.gob.es/pag_Home/Tu-espacio-europeo/derechos-obligaciones/ciudadanos/viajes/documentos/pasaportes-caducados.html and https://administracion.gob.es/tu-espacio-europeo/derechos-obligaciones/ciudadanos/viajes/documentos/pasaportes-perdidos, read 2026-12-03].

The rules of both procedures are public law. The BOE, the official gazette, publishes each one as a consolidated text, with every later change worked in.

## Decision

1. For a procedure of Spain, the consolidated text of its rule in the BOE is a source, with the same standing as the page of the body that runs it. This adds to point 4 of record 0007, and changes nothing else of it.
2. The texts of the DNI and of the passport are written from their decrees and laws in the BOE and from administracion.gob.es. Each names the page of the ministry as the official page of the procedure, where the person confirms before acting.
3. When a site refuses a program, the project does not read it in another way: not with a browser that a program drives, and not from a copy that a third party keeps. The owner can read the page as any person does, and check a text against it.

## Reasons

- The BOE allows the reuse of its documents for commercial and non-commercial purposes, with the source named and the meaning kept (record 0007). Its `robots.txt` leaves open to programs the consolidated texts and its open data API [PROVEN: https://www.boe.es/robots.txt, read 2026-12-03].
- A decree is the rule itself: who must appear, what to bring, how long the document is valid, how long the office has to issue it.
- The cost of both documents is set by law: 12 euros for the DNI and 30 euros for the passport, with no end date [PROVEN: article 86 of Law 6/2018, https://www.boe.es/buscar/act.php?id=BOE-A-2018-9268, read 2026-12-03 through the open data API of the BOE].
- A refusal by a site is an answer. Going around it would set the project against a body whose procedure it shows to prospects.

## Rejected alternatives

- **Replace the DNI and the passport, by point 4 of record 0007 alone.** The site of the ministry does allow the use: what fails is the reading. The demo of Spain would lose the two procedures that everyone knows.
- **Read the pages of the ministry with the browser of the owner, driven by the assistant.** It goes around a refusal.
- **Write from the portal of the police.** Its legal notice forbids it.
- **The pages of banks and newspapers that explain both procedures.** They are not official, and their terms were not read.

## Costs

- A decree says the rule, and not the practice. It does not say how the fee is paid at the office, what an office asks beyond the rule, or how long the wait for an appointment is. The two texts say less than the page of the ministry does.
- That no later law changed the fee of the passport is not proven [INFERRED: article 86 of Law 6/2018 has one version in the consolidated text, read 2026-12-03, and a later law on the fee was not looked for]. The fee of the DNI is in the consolidated text of its own law, last changed on 2018-07-04 [PROVEN: article 6 of Law 84/1978, https://www.boe.es/buscar/act.php?id=BOE-A-1979-867, read 2026-12-03]. The owner confirms both on the page of the ministry (card T21).
- One more kind of source to keep true. A decree changes, and nobody tells the project.

## What would reverse it

- The ministry opens its pages to programs: then the two texts are checked against them, and point 4 of record 0007 is enough.
- The police or the ministry give leave to use their pages.
- A body objects to the use.
