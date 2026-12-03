# Reviews

Every week, and before a version or a delivery, a reviewer reads this repository and looks for what is wrong, with no list to follow (the rule "A review every week"). This page is what the reviewer reads, where its reports are listed and where it is written what the owner decided.

## If you are the reviewer

You are an AI assistant that did not build what is here, on another model than the builder's. Nobody gave you context, and none is needed: the repository is the context.

1. Read [`AGENTS.md`](../AGENTS.md) and the [onboarding folder](../onboarding/README.md), like any session.
2. Read the index below. What was rejected is not raised again, unless something changed, and then you say what.
3. Look for what is wrong. Start from the commits made since the last report, and do not stop there:
   - documents that contradict each other, or the code;
   - a claim with no evidence, or with evidence that no longer holds;
   - a state that is out of date, in the note of the backlog or in a card;
   - a rule of the [README](../README.md) that is not being kept;
   - a risk that nobody wrote down.
4. Run what you can run, starting with the one command (`python tools/one.py`, or the checker alone, `python tools/check.py`, on a machine without Docker). What you only read, you say.
5. Write one report, `reviews/YYYY-MM-DD.md`, with the date of the run, as the next section says. Change no other file and fix nothing: a finding is a proposal, and the owner decides it.
6. The report is the one thing a reviewer may commit and push without asking, alone in its commit. If you cannot write to the repository, give the report whole in your answer.

The history is read only when a finding needs it: the changelog, the logs of the cards and what is under `obsolete/`.

## How a report is written

```markdown
# Review of YYYY-MM-DD

- Read up to: the commit, with its short hash
- The one command: what it answered, or why it was not run
- Not looked at: what was left out, and why

## R01 · What is wrong, in one line
- Where: `path/to/file.md`, and the line when there is one
- Checked: how, with its grade of evidence
- Why it matters: what goes wrong if it stays
- Proposal: what to do
```

At most seven findings, the most serious first, numbered on from the last one of the index. A report with nothing found says so in one line, and still says what was read and what was not.

## The scheduled task

The owner schedules the review in the product that plays the reviewer. The task holds this sentence and nothing else, so the text of the review changes here and nowhere else:

> Read `reviews/README.md` on the branch `main` of this repository (https://github.com/andresdiegolanda/whatsapp-chatbot) and do what its section "If you are the reviewer" says. If you cannot read it, say so and stop.

## Index

One row for each finding, and one for a report with nothing found. The owner decides each finding: accepted, with the card it became; rejected, with the reason; or known, with the card that already holds it. The builder writes the decision in its row.

| Finding | Report | What is wrong | Decision | Date |
|---|---|---|---|---|
