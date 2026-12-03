# The demo knowledge base

The texts and the files that the demo answers from. The project writes them itself, in Spanish, from official publications ([record 0007](../docs/adr/0007-demo-knowledge-base-written-by-the-project.md)). This folder is the master copy: a copy goes to the shared storage of the demo, and the fact that is changed to show a change is changed in that copy. Its card is T19 of [`BACKLOG.md`](../BACKLOG.md).

The demo is not a service of either State. Each text says so, names the official page where its facts were read and the date, and tells the reader to confirm there before acting.

## How a file is named

The name of each file starts with its country: `uy-` for Uruguay and `es-` for Spain ([record 0011](../docs/adr/0011-how-the-table-and-the-documents-are-searched.md)). A text is a Markdown file, cut by its headings. A table is a CSV file, with the country in a column. Each text says its country in a line under its title.

## Uruguay

The facts of the five texts come from the open dataset "Trámites y servicios", the catalogue of procedures and services of the State, which AGESIC publishes under the Licencia de Datos Abiertos - Uruguay: <https://catalogodatos.gub.uy/dataset/agesic-guia-de-tramites>. The file `tramites.csv` of the dataset was read on 2026-12-03. The wording is the project's own: each text sums up one entry of the dataset and does not reproduce it, and it leaves out what the demo does not need.

| File | Entry of the dataset | Body | Entry updated |
|---|---|---|---|
| `uy-documento-de-identidad.md` | Documento Nacional de Identidad - Renovación - Personas ciudadanas naturales uruguayas | Dirección Nacional de Identificación Civil | 2026-04-14 |
| `uy-pasaporte.md` | Solicitud de pasaporte - Renovación - Personas ciudadanas naturales uruguayas | Dirección Nacional de Identificación Civil | 2026-11-23 |
| `uy-permiso-de-conducir.md` | Renovación de permiso de conducir - Canelones - Categoría: A - G1 - G2 | Dirección General de Tránsito, Intendencia de Canelones | 2026-09-15 |
| `uy-partida-de-nacimiento.md` | Solicitud de partidas | Dirección Nacional del Registro de Estado Civil | 2026-11-05 |
| `uy-antecedentes-judiciales.md` | Certificado de antecedentes judiciales | Dirección Nacional de Policía Científica | 2026-07-27 |

Two things that the dataset does not give:

- The driving licence is issued by each department, and the dataset has no entry of Montevideo. The text is the one of Canelones, and says so.
- The entry on birth certificates gives neither the cost nor what to bring for a certificate from before 2022. The text says so and points to the official page.

## Spain

The facts of the five texts come from the page of the body that runs each procedure, from administracion.gob.es, the general access point of the State, and from the rule of the procedure in the BOE, the official gazette ([record 0007](../docs/adr/0007-demo-knowledge-base-written-by-the-project.md), [record 0012](../docs/adr/0012-the-rule-in-the-boe-is-also-a-source.md)). The legal notice and the `robots.txt` of each site were read before its text was written. The wording is the project's own. All were read on 2026-12-03.

| File | Procedure | Body that runs it | Where its facts were read |
|---|---|---|---|
| `es-dni.md` | Renewal of the identity document (DNI) | Dirección General de la Policía, Ministry of the Interior | BOE: Royal Decree 255/2025, Law 84/1978, Law 48/2015 and the resolution of 3 February 2017. administracion.gob.es: "Pasaportes perdidos o robados", updated on 2026-11-27 |
| `es-pasaporte.md` | Issue and renewal of the passport | Dirección General de la Policía, Ministry of the Interior | BOE: Royal Decree 896/2003, Law 6/2018, Law 48/2015 and the resolution of 3 February 2017. administracion.gob.es: "Pasaportes caducados" and "Pasaportes perdidos o robados", updated on 2026-11-27 |
| `es-permiso-de-conducir.md` | Renewal of the driving licence | Dirección General de Tráfico (DGT) | The page of the procedure on sede.dgt.gob.es, which gives no date of update |
| `es-inscripcion-de-nacimiento.md` | Registration of a birth in the Registro Civil | Ministry of the Presidency, Justice and Relations with the Courts | administracion.gob.es: "Inscripción de nacimiento en el Registro Civil español", updated on 2026-11-27 |
| `es-tarjeta-sanitaria-europea.md` | European Health Insurance Card | Seguridad Social | The page of the card on www.seg-social.es, which gives no date of update. Its note to print is of 2025-06-11 |

What each site allows:

- **BOE.** Reuse for commercial and non-commercial purposes, with the source named and the meaning kept (record 0007). Its `robots.txt` leaves open to programs the consolidated texts, the text of a resolution and its open data API [PROVEN: https://www.boe.es/robots.txt, read 2026-12-03]. The consolidated texts were read through that API.
- **administracion.gob.es.** Copying with the origin named (record 0007). Its `robots.txt` closes its search and its PDF files to programs, and asks them for one request a minute [PROVEN: https://administracion.gob.es/robots.txt, read 2026-12-03].
- **DGT.** A faithful copy that names the DGT (record 0007). Its `robots.txt` closes its private areas, and not the pages of the procedures [PROVEN: https://sede.dgt.gob.es/robots.txt, read 2026-12-03]. The text says that the information is free on that site.
- **Seguridad Social.** The information of www.seg-social.es can be reused for commercial and non-commercial purposes. Its meaning is kept, and the source and the date of the last update are named [PROVEN: https://www.seg-social.es/wps/portal/wss/internet/AvisoLegal, read 2026-12-03]. Its magazine forbids the commercial use of its contents, so nothing was taken from it [PROVEN: https://revista.seg-social.es/-/como-obtener-la-tarjeta-sanitaria-europea, read 2026-12-03].

What was found, and what was done:

- **The identity document and the passport.** The portal of the police allows only private use [PROVEN: https://www.dnielectronico.es/PortalDNIe/PRF1_Cons02.action?pag=REF_750&id_menu=0, read 2026-12-03]. The site of the ministry allows reuse, and answers 403 to a program that asks for the pages of the two procedures [PROVEN: requests of 2026-12-03 to https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/tramites-y-gestiones/dni/ and to the page of the passport beside it]. So both texts are written from their rules in the BOE and from administracion.gob.es, which record 0012 proposes. They say less than the page of the ministry: not how the fee is paid at the office, and not what an office asks beyond the rule.
- **The two fees.** The identity document costs 12 euros [PROVEN: article 6 of Law 84/1978 in its consolidated text, last changed on 2018-07-04, https://www.boe.es/buscar/act.php?id=BOE-A-1979-867, read 2026-12-03]. The passport costs 30 euros [INFERRED: from article 86 of Law 6/2018, which set both fees with no end date, https://www.boe.es/buscar/act.php?id=BOE-A-2018-9268, read 2026-12-03. A later law on that fee was not looked for]. In card T21 of [`BACKLOG.md`](../BACKLOG.md) the owner confirms both on the page of the ministry.
- **The birth certificate and the certificate of criminal record.** The Ministry of Justice forbids the use of its contents without its leave, private use apart [PROVEN: https://www.mjusticia.gob.es/es/aviso-legal, read 2026-12-03], and its page on the birth certificate is closed to programs. By point 4 of record 0007 both leave the list of Spain. Their places are taken by the registration of a birth, from administracion.gob.es, and by the European Health Insurance Card.
- **The registration of a birth.** The page gives neither the cost nor how long it takes, and the text says so.

## The public holidays

Two CSV files for the year 2027, with one row for each holiday in each territory:

| Column | What it holds |
|---|---|
| `pais` | Uruguay or España |
| `territorio` | In Spain, the autonomous community or city. In Uruguay, "todo el país" |
| `zona` | Empty when the holiday is of the whole territory. Otherwise the island or the area that has it |
| `fecha` | The day on which the holiday is observed, as YYYY-MM-DD |
| `dia` | The day of the week |
| `nombre` | The name of the holiday |
| `tipo` | In Spain: nacional, autonómico or insular. In Uruguay: no laborable or laborable |
| `nota` | What a reader needs beyond the row, such as a holiday that is observed on another day |
| `fuente` | The publication where the row was checked |
| `actualizado` | The date of that publication, or of its last update |
| `consultado` | The date on which it was read |

**`es-festivos.csv`**, 235 rows. The national holidays and those of the seventeen autonomous communities and of Ceuta and Melilla, from the annex of the resolution of the Dirección General de Trabajo of 8 October 2026, in the BOE of 13 October 2026 [PROVEN: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254, read 2026-12-03]. A program read the table of the annex: each mark of the table is a row, and the names are those of the annex. The two notes of the annex are rows too: the holiday of each island of the Canaries, and the holiday of Arán in Catalonia. The two local holidays of each town are not in the file.

**`uy-feriados.csv`**, 15 rows. The State publishes the rule, and not the calendar of the year. The five paid holidays, the holidays that are never moved and the rule that moves the others to a Monday are on the page of the Ministry of Labour, which shows the date 2008-05-11 [PROVEN: https://www.gub.uy/ministerio-trabajo-seguridad-social/institucional/derecho-laboral-uruguayo/feriados, read 2026-12-03], and in Law 16.805 [PROVEN: https://www.impo.com.uy/bases/leyes/16805-1996, read 2026-12-03]. The project worked out the dates of 2027: Carnival and the Semana de Turismo from the date of Easter, 28 March, and the three holidays that the rule can move, 19 April, 18 May and 12 October. The second source is a newspaper. Its list of the holidays of 2027 gives twelve of the fifteen dates, and all twelve are the same [PROVEN: https://www.elobservador.com.uy/nacional/feriados-2027-uruguay-cuando-caen-carnaval-semana-turismo-y-los-cinco-feriados-no-laborables-n6062425, of 2026-11-09, read 2026-12-03]. The other three, 6 January, 19 June and 2 November, have a fixed date.

Two things that the page of the ministry does not give:

- The names of the holidays. They are those of two lists that were read [INFERRED: from the newspaper above and from https://www.jibble.io/es/recursos/calendario-feriados-uruguay, read 2026-12-03].
- Which days of the Semana de Turismo count as holidays. The file has its Thursday and its Friday, which the newspaper gives as the days kept by custom, and both rows say in `nota` that the week runs from Monday to Sunday [INFERRED: from the newspaper above].

## Who checks again, and how often

- **Every month.** In the first session of each month the builder reads each source again and compares it with its text or its file. It writes the new date in the line "Consultado el" of the text, or in the column `consultado` of the file, and what changed in [`CHANGELOG.md`](../CHANGELOG.md). The card of the next check is T21 of [`BACKLOG.md`](../BACKLOG.md). When it is closed, the card of the month after is opened.
- **Every year.** The BOE publishes the holidays of the next year in October. In the check of November the builder writes both files again, for the new year.
- **Once, by hand.** The owner reads the pages of the identity document and of the passport of the Ministry of the Interior, which a program cannot read, and confirms the two texts. It is in T21.
- If the check takes more than an hour a month, the list of procedures gets shorter (record 0007).
