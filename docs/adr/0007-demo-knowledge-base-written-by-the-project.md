# 0007. The project writes the demo knowledge base itself, from public facts

- Status: proposed
- Date: 2026-12-01

## Context

Until a first client comes, the first version is shown with a demo knowledge base: the fixtures and results of the football championships of Uruguay and Spain, as data, and one document on the same subject ([`onboarding/project.md`](../../onboarding/project.md)). The proof of concept proposed each championship with its official source, its time zone and the date of its last update ([`docs/proof-of-concept.md`](../proof-of-concept.md)). This record decides where that data and that document come from, and whether their terms allow that use.

What weighs on the choice:

- **The demo is shown to prospects.** Nobody pays for it, but it sells a product. A source that only allows personal or non-commercial use does not serve.
- **Two championships.** The Liga AUF Uruguaya, which the Uruguayan football association (AUF) organizes, and LaLiga, the first division of Spain. The first prospects are in both countries.
- **Anyone can check it.** A prospect asks a question of their own and compares the answer with what they know. A wrong or stale fixture costs more than a missing one.
- **The story of the demo.** In a copy marked as a demo, one match is moved and the question is asked again, to show what happens when a company replaces its price list. So the fixtures arrive as a file in a shared storage, as the documents of any client do.

## Decision

1. The project writes the demo knowledge base itself. It takes facts and copies no content of any site: who plays whom, when, where and with what result.
2. **Fixtures and results.** One file for each championship, with one row for each match: tournament and round, date, time with its time zone, home club, away club, result, and whether it is to be played, played or postponed. Each file names the pages where its facts were checked and the date of its last update.
3. The files are kept by hand, from what the organizers announce in public, and each round is checked against a second source. No program reads the sites of the organizers.
4. The first load takes the matches already played from two sources whose terms allow copying: openfootball for Spain and the page of RSSSF for Uruguay. The files name them.
5. **The document.** The project writes it: how each of the two championships is played in its current season, in Spanish. It covers the tournaments and rounds, the points, how ties are broken, who goes down and who qualifies for the international cups, each with the page where it was read. It is a text of the project, under the licence of the repository.
6. The demo says that it is a demo, and not a service of either organizer. It uses the names of the competitions and of the clubs only to refer to them, and no crest or logo.
7. The master copy of the demo knowledge base lives in the repository, under `demo/`. A copy goes to the shared storage of the demo, where the importer takes it like the files of any client. The match that is moved to show a change is moved in that copy, and the master stays true.

## Reasons

The data:

- openfootball publishes the matches of the first division of Spain, with a folder for the season 2026-27, under the CC0 licence, which leaves them in the public domain [PROVEN: https://github.com/openfootball/espana, read 2026-12-01]. It has nothing of Uruguay [PROVEN: https://github.com/openfootball/south-america, read 2026-12-01], and volunteers update it with no schedule [PROVEN: https://github.com/openfootball/help, read 2026-12-01]. It serves for the first load, and not to keep the file current.
- The page of RSSSF on Uruguay 2026 lists each match of the championship with its date and its score, and says that it may be copied in whole or in part if its author is acknowledged [PROVEN: https://rsssf.org/tablesu/uru2026.html, read 2026-12-01].
- What a fixture list says, such as the day and the hour of a match, is a fact. In the law of the European Union, where the project is run, a fixture list has copyright only if the selection or the arrangement of its data is the own intellectual creation of its author. The work of creating the data does not count, and the Court had already denied fixture lists the right of the makers of databases [INFERRED: from summaries of the judgment of the Court of Justice of 1 March 2012 in case C-604/10, Football Dataco and others against Yahoo, read on 2026-12-01 at https://www.scl.org/2379-judgment-in-football-fixture-copyright-case/. The judgment itself was not read]. The project copies no selection and no arrangement: it writes each fact in a table of its own.
- The site of LaLiga gives its contents for personal and non-commercial use [PROVEN: https://www.laliga.com/es-DE/informacion-legal/legal-web, read 2026-12-01]. That is why no program reads it and nothing of it is copied.
- The files are small: a round is 8 matches in Uruguay, with its 16 clubs [INFERRED: from https://www.elobservador.com.uy/futbol/que-es-la-nueva-liga-auf-uruguaya-futbol-que-anunciaron-este-miercoles-montevideo-cuando-comienza-y-quienes-la-juegan-n5981111/amp, read 2026-12-01], and about as many in Spain. Keeping them by hand is the same work that the demo shows: a company that replaces a file.
- The first version says which data each answer comes from (`onboarding/project.md`). The pages and the date in each file are what it says.

The document:

- A text that the project writes has no terms of anybody else. It is also what a client gives: a document of its own.
- The Laws of the Game do not serve as the document: their edition for 2026/27 forbids reproducing them in whole or in part without the consent of the IFAB, the body that writes them [PROVEN: https://downloads.theifab.com/downloads/reglas-de-juego-202627-paginas-dobles?l=en, read 2026-12-01].

The master copy:

- [Record 0003](0003-aws-ireland-one-server-for-the-demo.md) keeps no backups in the demo period because the data of the demo can be made again. A master copy in the repository is what makes that true.

## Rejected alternatives

- **A football data API.** API-Football covers both championships, and its free plan gives 100 requests a day [PROVEN: https://www.api-football.com/pricing, read 2026-12-01]. But its terms leave to the user the authorizations to use or publish the data, and grant no commercial rights on the competitions [PROVEN: https://www.api-football.com/terms, read 2026-12-01]. So it would not settle whether the use is allowed. Whether its free plan serves the season in play was not confirmed. It is the way back if keeping the files by hand takes too long: its paid plan starts at 19 dollars a month [PROVEN: https://www.api-football.com/news/post/how-to-get-started-with-api-football-the-complete-beginners-guide, read 2026-12-01].
- **football-data.org.** Its free tier has twelve competitions, and none of Uruguay [INFERRED: from the list on https://thestatsapi.com/blog/free-football-api-alternatives, a third party, read 2026-12-01].
- **Reading the sites of the organizers with a program.** The terms of LaLiga, cited above, do not allow that use.
- **Wikipedia as the source.** Its licence allows any use, commercial too, with attribution and under the same licence [PROVEN: https://creativecommons.org/licenses/by-sa/ and https://www.mediawiki.org/wiki/Wikimedia_APIs/Content_reuse, read 2026-12-01]. But a table copied from it would carry that licence into the files of the demo. It stays as a second source to check a round against.
- **The Laws of the Game as the document.** Their terms forbid it, as said above.

## Costs

- The files are kept by hand every week of the season. Who does it, and how long it takes, is settled in the plan of the first version [ASSUMED: T03].
- The results are not live. Each file says the date of its last update, and an answer says it too.
- A fact typed by hand can be wrong. The check of each round against a second source is the guard.
- The reading of the law here is the reading of the project, and it is the law of the European Union: the law of Uruguay was not looked at. If an organizer objects, its championship leaves the demo.
- The document is work of the project: a few pages to write, and to keep true each season.

## What would reverse it

- An organizer objects to the use of its fixtures, or offers a licence.
- Keeping the files takes more than an hour a week: then a paid data API, with its terms read again.
- A prospect needs results on the same day.
- openfootball or RSSSF change the terms under which their pages may be copied.
