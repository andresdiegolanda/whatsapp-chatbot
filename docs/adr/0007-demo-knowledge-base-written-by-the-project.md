# 0007. The project writes the demo knowledge base itself, from public facts

- Status: accepted
- Date: 2026-12-02

## Context

Until a first client comes, the first version is shown with a demo knowledge base on a subject that anyone can check ([`onboarding/project.md`](../../onboarding/project.md)). The proof of concept proposed football: the fixtures of the championships of Uruguay and Spain, as data, and one document ([`docs/proof-of-concept.md`](../proof-of-concept.md)). A first form of this record kept that subject. It asked for one file for each championship, kept by hand every week of the season, and it rested on a reading of the law on the fixture lists of two organizers.

The subject changes. The demo is about the procedures that a person carries out with the State (trámites, in Spanish), such as renewing an identity document, and about the public holidays, in Uruguay and in Spain. This record decides what the demo knowledge base holds, where it comes from, and whether the terms of its sources allow that use.

What weighs on the choice:

- **The demo is shown to prospects.** Nobody pays for it, but it sells a product. A source that only allows personal or non-commercial use does not serve.
- **Two countries.** The first prospects are in Uruguay and in Spain. A person of either country has to find something of their own in the demo.
- **Anyone can check it.** Most adults have renewed an identity document, and know when the next holiday is. A prospect asks a question of their own and compares the answer with what they know.
- **It looks like the product.** An office that answers people from its own documents is what a client buys.
- **The story of the demo.** In a copy marked as a demo, one fact is changed and the question is asked again, to show what happens when a company replaces its price list. So the demo knowledge base arrives as files in a shared storage, as the documents of any client do.
- **Data and documents.** The design searches a table and the documents in two different ways (`docs/proof-of-concept.md`), and the demo has to show both. Where [record 0003](0003-aws-ireland-one-server-for-the-demo.md) says fixtures, it means the data of the demo.

## Decision

1. The project writes the demo knowledge base itself, in Spanish. It takes facts from official publications, and copies no text, no design and no logo of any site.
2. **The documents.** One text for each procedure and each country. The first list is the same five in both countries: the identity document, the passport, the driving licence, the birth certificate and the certificate of criminal record. Each text says what the procedure is for, who can ask for it, what to bring, what it costs, where and how it is done, and how long it takes. It names the official page where its facts were read and the date they were checked. The list can change without a new record.
3. **Uruguay.** The facts come from the catalogue of procedures and services of the State, which AGESIC, the agency of the State for digital government, publishes as open data. Each text names the provider, the licence and the dataset, and says that its wording is the project's own, as the licence asks.
4. **Spain.** The facts come from the page of the body that runs each procedure, and from administracion.gob.es, the general access point of the State. Each text names its source, and the date of the last update of the page when the page gives one. The legal notice of a site is read before a text is written from it. A procedure whose site does not allow the use is replaced by another.
5. **The data.** One file of public holidays for each country, with one row for each holiday in each territory: the date, the name, the country, the territory and the kind of holiday. Each file names the publication where its rows were checked and the date of its last update.
   - Spain: the national holidays and those of each autonomous community, from the list that the Dirección General de Trabajo publishes each autumn in the BOE, the official gazette, for the year after. The two local holidays of each town stay out, and the demo says so.
   - Uruguay: the national holidays, from the laws that set them, as the Ministry of Labour explains them. The State publishes the rule, and not the calendar of each year. So the project works out the date of each holiday from the rule, and checks it against a second source.
6. Each text and each row says its country. The demo asks a person once which country they ask about, and keeps the answer with the conversation. From then on it answers on that country, with vos for Uruguay and with tú for Spain.
7. The demo says that it is a demo, and not a service of either State. Each answer gives the official page and the date it was checked, and tells the person to confirm there before acting on it. The demo uses no coat of arms and no logo.
8. The master copy of the demo knowledge base lives in the repository, under `demo/`. A copy goes to the shared storage of the demo, where the importer takes it like the files of any client. The fact that is changed to show a change, such as the cost of a procedure or the date of a holiday, is changed in that copy, and the master stays true.

## Reasons

The subject:

- Football asked for work every week of the season, and its use rested on a reading of the law that an organizer could contest. The procedures of the State change a few times a year, and both States publish them under terms that allow reuse.
- A procedure is a document with a cost in it. Changing that cost in the copy of the demo is the story of the price list, told with something that looks like a price list.

Uruguay:

- The catalogue of procedures and services of the State is an open dataset of AGESIC. For each procedure published on gub.uy it holds the description, the body in charge, where it is done, what has to be brought and what it costs. It covers the central administration, the autonomous entities, the decentralized services and the departmental governments. It is updated every day, and its licence is the open data licence of Uruguay [PROVEN: https://catalogodatos.gub.uy/dataset/agesic-guia-de-tramites, read 2026-12-01].
- That licence, in its version 0.1, allows commercial use, and allows copying, adapting and transforming the data and building them into products. Every use has to name the provider, the licence and the dataset, and say what was changed [PROVEN: https://www.gub.uy/agencia-gobierno-electronico-sociedad-informacion-conocimiento/sites/agencia-gobierno-electronico-sociedad-informacion-conocimiento/files/documentos/publicaciones/licencia_de_datos_abiertos_0.pdf, read 2026-12-01].
- The terms of the site gub.uy say that its information is public unless it says otherwise, and say nothing on copying its pages [PROVEN: https://www.gub.uy/terminos-condiciones-uso, read 2026-12-01]. That is why the facts are taken from the dataset, and not from the pages.

Spain:

- No open dataset of the procedures of the State was found. The State keeps its catalogue in a system called SIA, and shows it through a search of procedures on administracion.gob.es. The page that describes it offers no download [PROVEN: https://administracion.gob.es/espanaadmon/sia, read 2026-12-01].
- The legal notice of administracion.gob.es forbids copying its contents without naming their origin or asking for leave. It says that its information comes from public sources and is only informative [PROVEN: https://administracion.gob.es/avisolegal, read 2026-12-01]. So naming the origin is enough.
- The legal notice of the Ministry of the Interior says the same, and adds the general conditions of the State for reuse. They allow commercial and non-commercial purposes. The meaning must not be changed, the source and the date of the last update are named, and nothing may suggest that the ministry takes part in the reuse or backs it [PROVEN: https://www.interior.gob.es/opencms/en/aviso-legal/, read 2026-12-01]. Those conditions are the standard notice of the State under Royal Decree 1495/2011 [PROVEN: https://datos.gob.es/es/aviso-legal, read 2026-12-01].
- The site of the DGT, the traffic authority, allows a use that is not private if the copy is faithful and names the DGT. Whoever sells something that holds its information has to tell the buyer that it is free on that site [PROVEN: https://sede.dgt.gob.es/en/contenido/derechos-sobre-la-propiedad-intelectual/index.html, read 2026-12-01]. The demo is free, and its texts name their source.
- Which body runs each procedure of the first list, and what the notice of its site says, is confirmed when its text is written [ASSUMED: T03]. The three notices above are those that were read.

The texts are the project's own:

- The terms above allow more than the demo takes. Writing the texts anew is still chosen: ten texts with one shape and one plain voice, and nothing of the design of a site carried over. It is also what a client gives: a document of its own.

The data:

- A holiday is a date in a place. A question such as the next holiday in a territory is a query on a table, filtered and sorted, which is the other way of searching that the design has. The table stands for the price list or the timetable of a client.
- In Spain, the list of the holidays of 2027, national and of each autonomous community, is the resolution of the Dirección General de Trabajo of 8 October 2026, in the BOE of 13 October 2026 [INFERRED: from the copy of the resolution on the site of the INAP, a public institute, which leaves out its annex, https://laadministracionaldia.inap.es/noticia.asp?id=1270086, read 2026-12-01. The page of the BOE itself was not read].
- The BOE allows the reuse of its documents for commercial and non-commercial purposes. The source is named with a link to its site, a work based on its data says so, and the meaning must not be changed [PROVEN: https://www.boe.es/informacion/aviso_legal, read 2026-12-01].
- In Uruguay, the page of the Ministry of Labour names the laws, the holidays with a fixed date, and the rule that moves the others to a Monday. It gives no calendar of any year, and it was last updated in 2008 [PROVEN: https://www.gub.uy/ministerio-trabajo-seguridad-social/institucional/derecho-laboral-uruguayo/feriados, read 2026-12-01]. No official list of the holidays of one year was found for Uruguay, in a short search.
- The two files are small, and they change once a year.

The country:

- Both countries have a passport and a driving licence. An answer that mixes the two is wrong for everyone. One question, asked once and remembered, settles it, and it shows the memory of the first version at work.

The master copy:

- [Record 0003](0003-aws-ireland-one-server-for-the-demo.md) keeps no backups in the demo period because the data of the demo can be made again. A master copy in the repository is what makes that true.

## Rejected alternatives

- **Football, as the first form of this record proposed.** The site of LaLiga gives its contents for personal and non-commercial use [PROVEN: https://www.laliga.com/es-DE/informacion-legal/legal-web, read 2026-12-01], so the files had to be written by hand from public announcements, every week of the season. openfootball publishes the matches of Spain under the CC0 licence [PROVEN: https://github.com/openfootball/espana, read 2026-12-01] and has nothing of Uruguay [PROVEN: https://github.com/openfootball/south-america, read 2026-12-01]. A data API such as API-Football leaves to the user the authorizations to use or publish the data [PROVEN: https://www.api-football.com/terms, read 2026-12-01].
- **The history of the World Cups.** It keeps football with no weekly work, but it is further from what a client buys. Its sources were not looked at beyond a first search.
- **The pages of gub.uy or of a ministry, copied as they are.** The demo would carry texts of many voices. The terms of gub.uy say nothing on copying its pages, as said above.
- **Wikipedia in Spanish.** Its licence allows any use, commercial too, with attribution and under the same licence [PROVEN: https://creativecommons.org/licenses/by-sa/ and https://www.mediawiki.org/wiki/Wikimedia_APIs/Content_reuse, read 2026-12-01]. A text copied from it would carry that licence into the files of the demo.
- **Documents only, with no table.** The demo would not show the search of data, which stands for the price list of a client. It is the way to take if the two files of holidays prove more work than they are worth.
- **Other subjects.** The prices of the supermarket, the most common names and the classics of literature were weighed. Each had terms that were not checked, no equivalent in one of the two countries, or no answer that a person can check from memory.

## Costs

- Ten texts to write, and to check again. A procedure changes when its cost or its requirements change, and nobody tells the project. Who checks the texts, and how often, is settled in the plan of the first version [ASSUMED: T03].
- A person may act on an answer, and go to an office with the wrong paper or the wrong amount. Point 7 is the guard, and it is not a strong one: the demo is not a source for a procedure, and it says so.
- A text of the project can say something that its source does not. The conditions of Spain forbid changing the meaning. Each text is checked against its page before it goes in.
- A notice that was not read yet can refuse the use. Then its procedure is replaced.
- The holidays of Uruguay are worked out by the project, with no official calendar of the year to check against. The second source is the guard.
- The local holidays of Spain are not in the demo, so a question on the holidays of one town can get an answer that is not whole. The demo says what it does not hold.
- The question on the country is one more turn before the first answer.
- The terms were read by the project, and not by a lawyer.

## What would reverse it

- A body of either State objects to the use, or changes its terms.
- Keeping the texts true takes more than an hour a month: then fewer procedures.
- The two files of holidays prove more work than they show: then the demo is documents only.
- A prospect asks for a demo on its own trade: then a second demo knowledge base, with its own record.
- The first client comes, and its own documents take the place of the demo.
