# 0008. Take the documents of a client from a Google Drive folder that the client shares

- Status: proposed
- Date: 2026-12-02

## Context

The first version takes the documents of a client from a shared storage, and not from a page of its own ([`onboarding/project.md`](../../onboarding/project.md)). The proof of concept gave each prospect a private folder, replaced one file and retired another, and checked that the old versions left the answers ([`docs/proof-of-concept.md`](../proof-of-concept.md)). This record decides which storage comes first, and how the system reads it.

What weighs on the choice:

- **Who puts the files there.** A person of the client who is not a technician, from a computer or from a phone. Replacing a file has to be enough.
- **No page of its own.** The first version has no page where a client signs in. So a client cannot be asked to pick files, or to approve an app, on a screen of the system.
- **One client never reaches the documents of another.**
- **The clients are small companies of Uruguay and Spain.** Which storage the first one has is not known.
- **The demo is its own first client.** Its knowledge base is written under `demo/`, and a copy goes to the shared storage ([record 0007](0007-demo-knowledge-base-written-by-the-project.md)).
- **The system runs on AWS in Ireland**, and keeps its secrets in a file on the server ([record 0003](0003-aws-ireland-one-server-for-the-demo.md)).

## Decision

1. The first storage is a folder of Google Drive. The importer reaches every storage through one interface, so that another storage is one more piece and changes nothing else.
2. A client shares one folder with a service account of the project, as a reader. The system only reads. It never writes to the storage of a client, and it asks Google for read access only.
3. Each client has a service account of its own, with its own key. The key is one of the secrets of point 5 of record 0003.
4. The importer asks Google Drive about every minute what changed, and brings each new, changed or removed file into the knowledge base of that client. A file that is removed, sent to the bin or no longer shared leaves the answers.
5. The importer takes the files that are directly in the folder. A Google document is exported as Markdown. A Google spreadsheet is exported as CSV, one table for each spreadsheet. PDF, Word, text, Markdown and CSV files are taken as they are. Any other file, and any file over the limits, is left out and named in the log.
6. The system keeps no copy of the original files. It keeps the text of each one cut into passages, their embeddings, and the identifier, the name and the version of the file. The originals stay with the client.
7. In the demo period, the folder of the demo is in a Google account of the project, and the copy of `demo/` is put there by hand.
8. Before a first client shares a folder, two things are done. The project confirms with Google whether a service account that reads the folder of a client needs the verification of an app. And the agreement with the client says that its documents are sent to the models of [record 0006](0006-models-through-amazon-bedrock.md) to answer its customers.

## Reasons

The folder:

- Sharing a folder with an address, dropping a file in it and replacing it is something a person already does, on a computer or on a phone. Nothing has to be installed, and the system needs no page.
- A folder of Drive is shared with a service account as it is with a person [INFERRED: from an excerpt of the blog of Google Workspace, https://workspace.google.com/blog/developers-practitioners/dont-fear-authentication-google-drive-edition, read 2026-12-02].
- The Drive API gives the changes since a saved point, with the files that others shared with the account among them [PROVEN: https://developers.google.com/workspace/drive/api/guides/manage-changes, read 2026-12-02].
- It downloads a file as it is, and exports a Google document to another format, up to 10 MB [PROVEN: https://developers.google.com/workspace/drive/api/guides/manage-downloads, read 2026-12-02]. A Google document can be exported as Markdown or as plain text, and a spreadsheet as CSV, of its first sheet only [PROVEN: https://developers.google.com/workspace/drive/api/guides/ref-export-formats, read 2026-12-02]. Markdown keeps the headings, which help to cut the text into passages. A spreadsheet is how a client would keep a price list.
- The standard tier of the Drive API is free, with a limit of 1,000,000 units a minute for each project. Google starts to charge a higher tier on 1 April 2027 [PROVEN: https://developers.google.com/workspace/drive/api/guides/limits, read 2026-12-02]. One question a minute for each client is far below that limit.

Asking every minute:

- The notifications of Drive only say that something changed, and the changes still have to be asked for [PROVEN: https://developers.google.com/workspace/drive/api/guides/manage-changes, read 2026-12-02]. Asking every minute is the simple form, with nothing to renew.

One service account for each client:

- With one account for all, a client that named the folder of another client as its own would get answers from documents that are not its own. Google suggests one service account for each customer to avoid that kind of mistake [PROVEN: https://support.google.com/cloud/answer/13463817?hl=en, read 2026-12-02. The page says it of the data of Google Cloud]. An account that was never given the folder of another client cannot read it.

Read access, and the rules of Google:

- The scope that reads the content of files, `drive.readonly`, is a restricted one. An app that asks users for a restricted scope has to pass a verification of Google, and a security assessment if it keeps the data on its servers [PROVEN: https://developers.google.com/workspace/drive/api/guides/api-specific-auth, read 2026-12-02].
- Google lists, among the apps that need no verification, one that reads only its own data with a service account, and not the data of users [INFERRED: from an excerpt of https://support.google.com/cloud/answer/13464323, read 2026-12-02]. The folder of the demo is data of the project. Whether Google counts a folder that a client shared as data of a user is not said there. A service account shows no consent screen, so nothing asks for a verification when a folder is shared [INFERRED: from the two pages above]. That is why point 7 keeps the demo in an account of the project, and point 8 asks Google before a first client.
- The policy of Google for the data read through its Workspace APIs forbids using them to train a general model, and forbids passing them to a third party unless it is to give the service and the user agreed [PROVEN: https://developers.google.com/workspace/workspace-api-user-data-developer-policy, read 2026-12-02]. The models of record 0006 neither train on what they get nor keep it. The agreement of point 8 is the consent.

No copy of the originals:

- Record 0003 keeps no backups in the demo period because the documents are imported again from their source. The folder is that source.

## Rejected alternatives

- **A bucket of Amazon S3.** It is in the cloud of the project, with no second provider. But putting a file in a bucket asks for a permission to write on it, through the console of AWS, its command line or a program [PROVEN: https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html, read 2026-12-02]. A person of the client would need a user of AWS, or a page of the system, which the first version does not have.
- **OneDrive or SharePoint.** Microsoft Graph follows the changes of a folder too, with a permission of the app to read files [PROVEN: https://learn.microsoft.com/en-us/graph/api/driveitem-delta, read 2026-12-02]. It is the second storage to write, when a client keeps its documents there.
- **The connector of Amazon Bedrock for Google Drive.** Its setup is done by an administrator of Google Workspace [INFERRED: from excerpts of https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-googledrive-service-account-setup.html, read 2026-12-02]. A small client with plain Google accounts has none. The loading of documents is already decided in [record 0002](0002-java-spring-boot-spring-ai.md).
- **The client signs in with Google and picks its files.** It needs a page of the system, and the verification of a restricted scope with its security assessment, as said above.
- **One service account for all the clients.** One client could reach the documents of another by naming its folder, as said above.
- **The notifications of Drive.** They do not replace asking, as said above. They are the way to take if a minute proves too long.

## Costs

- A second provider, Google, with its own project, its keys and its terms. The owner opens them, and the folder of the demo [ASSUMED: T03].
- The key of a service account is a secret that does not expire by itself. Google advises a safer way to sign in where there is one, and to rotate the keys [PROVEN: https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys, read 2026-12-02]. How often they are rotated is settled in the plan of the first version [ASSUMED: T03].
- A client that does not use Google Drive waits for its storage to be written, or works in a folder that the project gives it.
- A change shows up to a minute later, plus the time that the import takes.
- Only the files directly in the folder are taken: the folders inside it are not followed in the first version.
- A Google document over 10 MB when exported is left out, and of a spreadsheet only the first sheet is read.
- Everything in the folder can be told to anyone who writes to the client. The client has to know it before it shares.
- The reading of the rules of Google on verification is the project's own, and point 8 is its guard. If Google asks for the verification, it takes about six weeks, and an assessment every year [PROVEN: https://support.google.com/cloud/answer/13463817?hl=en, read 2026-12-02].

## What would reverse it

- The first client keeps its documents in Microsoft 365, or somewhere else: then its storage is written first.
- Google asks for a verification when a service account reads the folder of a client: then the folders of the clients live in an account of the project, or in another storage.
- A minute proves too long for the demo: then the notifications of Drive.
- Clients ask for folders inside the folder, or for a page where they upload.
- Google changes the price of the Drive API for a use as small as this one.
