# The demo knowledge base

The texts and the files that the demo answers from. The project writes them itself, in Spanish, from official publications ([record 0007](../docs/adr/0007-demo-knowledge-base-written-by-the-project.md)). This folder is the master copy: a copy goes to the shared storage of the demo, and the fact that is changed to show a change is changed in that copy. Its card is T19 of [`BACKLOG.md`](../BACKLOG.md).

The demo is not a service of either State. Each text says so, names the official page where its facts were read and the date, and tells the reader to confirm there before acting.

## How a file is named

The name of each file starts with its country: `uy-` for Uruguay and `es-` for Spain ([record 0011](../docs/adr/0011-how-the-table-and-the-documents-are-searched.md)). A text is a Markdown file, cut by its headings. A table is a CSV file, with the country in a column.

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

## Spain, and the public holidays

Not written yet. They are the rest of T19.
