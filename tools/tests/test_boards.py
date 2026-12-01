#!/usr/bin/env python3
"""Tries the tools of the kanban and of the architecture board.

Each check of the model has a case that changes one thing and expects its problem: a check that is
switched off is noticed. It uses only what Python brings.

Use:  python tools/tests/test_boards.py
"""

import copy
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import architecture_board  # noqa: E402
import backlog_md  # noqa: E402
import build_site  # noqa: E402
import kanban  # noqa: E402

SAMPLE = """# Backlog

- Updated: 2026-01-02
- Note: A note with `code`.
- Repository: https://example.org/someone/project

## How it works

| Column | What it means |
|---|---|
| Blocked | It waits for another card |
| Ready | It can be done now |
| In progress | Someone is doing it |
| Waiting | A decision |
| Done | Finished |

| Type | Stages |
|---|---|
| Document | Draft; Reread and checked |
| Check | (no stages) |

| Owner | Who it is |
|---|---|
| development | The session |

```markdown
### T99 · An example inside a block of code
- Type: Document
```

## In progress

### T02 · Write a page
- Type: Document
- Owner: development
- Depends on: T01
- Detail: [docs/page.md](docs/page.md)

A note of the card,
on two lines.

Stages:
- [x] Draft
- [ ] Reread and checked

List:
- [ ] One thing

Log:
- 2026-01-01: Created.
- 2026-01-02: Started.

## Waiting

### T03 · Ask something
- Type: Check
- Owner: development
- Depends on: T01 to T02
- Waiting for: the owner, who reads [record 0001](docs/adr/0001-one.md)
- Since: 2026-01-02
- Detail: [docs/page.md](docs/page.md), [docs/adr/0001-one.md](docs/adr/0001-one.md)

It follows record 0001 and [another page](docs/other.md).

## Done

### T01 · Start
- Type: Check
- Owner: development

Log:
- 2026-01-01: Done.
"""


class Backlog(unittest.TestCase):
    def read(self, text=SAMPLE):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "BACKLOG.md"
            path.write_text(text, encoding="utf-8")
            return backlog_md.read(path)

    def test_reads_meta_tables_and_cards(self):
        data, errors = self.read()
        self.assertEqual(errors, [])
        self.assertEqual(data["meta"], {"updated": "2026-01-02", "note": "A note with `code`.",
                                        "repository": "https://example.org/someone/project"})
        self.assertEqual([c["id"] for c in data["columns"]], ["blocked", "ready", "in-progress", "waiting", "done"])
        self.assertEqual(data["types"]["document"]["stages"], ["Draft", "Reread and checked"])
        self.assertEqual(data["types"]["check"]["stages"], [])
        self.assertEqual([c["id"] for c in data["cards"]], ["T02", "T03", "T01"])

    def test_reads_a_card_whole(self):
        card = self.read()[0]["cards"][0]
        self.assertEqual((card["title"], card["column"], card["type"], card["owner"]),
                         ("Write a page", "in-progress", "document", "development"))
        self.assertEqual(card["dependencies"], ["T01"])
        self.assertEqual(card["detail"], [{"text": "docs/page.md", "path": "docs/page.md"}])
        self.assertEqual(card["notes"], ["A note of the card, on two lines."])
        self.assertEqual(card["stages"], [{"text": "Draft", "done": True}, {"text": "Reread and checked", "done": False}])
        self.assertEqual(card["list"], [{"text": "One thing", "done": False}])
        self.assertEqual(card["log"][-1], {"date": "2026-01-02", "text": "Started."})

    def test_reads_what_a_card_waits_for_and_a_range(self):
        card = self.read()[0]["cards"][1]
        self.assertEqual((card["waitingFor"], card["since"]), ("the owner, who reads [record 0001](docs/adr/0001-one.md)", "2026-01-02"))
        self.assertEqual(card["dependencies"], ["T01", "T02"])
        self.assertEqual(backlog_md.dependencies("T05-T07, T09"), ["T05", "T06", "T07", "T09"])

    def test_reads_the_documents_a_card_links_once_each(self):
        cards = self.read()[0]["cards"]
        self.assertEqual([d["path"] for d in cards[1]["documents"]], ["docs/page.md", "docs/adr/0001-one.md", "docs/other.md"])
        self.assertEqual([d["path"] for d in cards[0]["documents"]], ["docs/page.md"])
        self.assertEqual(cards[2]["documents"], [])

    def test_a_card_links_to_every_record_it_names(self):
        records = {"0001": "docs/adr/0001-one.md", "0002": "docs/adr/0002-two.md", "0003": "docs/adr/0003-three.md"}
        self.assertEqual(kanban.unlinked_records(self.read()[0], records), [])
        named = self.read(SAMPLE.replace("- 2026-01-02: Started.", "- 2026-01-02: Records 0001 to 0003 proposed."))[0]
        self.assertEqual(kanban.unlinked_records(named, records),
                         [f"BACKLOG.md: T02 names record {n} and has no link to {records[n]}" for n in ("0001", "0002", "0003")])
        linked = self.read(SAMPLE.replace("- [ ] One thing", "- [ ] One thing of [record 0002](docs/adr/0002-two.md#costs)")
                           .replace("on two lines.", "on two lines, after record 0002."))[0]
        self.assertEqual(kanban.unlinked_records(linked, records), [])
        self.assertTrue(any("record 0001, which is not in docs/adr/" in p for p in kanban.unlinked_records(self.read()[0], {})))
        self.assertEqual(kanban.named_records("Records 0001 and 0002; records 0004 to 0006, record 0009."),
                         ["0001", "0002", "0004", "0005", "0006", "0009"])

    def test_says_what_it_cannot_read(self):
        self.assertTrue(any("### T07" in e for e in self.read(SAMPLE.replace("### T01 · Start", "### Start"))[1]))
        self.assertTrue(any("type" in e for e in self.read(SAMPLE.replace("- Type: Check\n- Owner: development\n\nLog", "- Type: Task\n- Owner: development\n\nLog"))[1]))
        self.assertTrue(any("Repository" in e for e in self.read(SAMPLE.replace("- Repository:", "- Somewhere:"))[1]))

    def test_reads_the_backlog_of_this_repository(self):
        data, errors = backlog_md.read()
        self.assertEqual(errors, [])
        self.assertTrue(data["cards"])
        self.assertTrue(all(c["owner"] and c["type"] in data["types"] for c in data["cards"]))
        self.assertTrue(all(backlog_md.project()))


class Board(unittest.TestCase):
    def setUp(self):
        self.model = architecture_board.read_model()
        backlog, _ = backlog_md.read()
        self.cards = {c["id"]: c["column"] for c in backlog["cards"]}
        self.designed = next(n for n in self.model["nodes"] if n["state"] == "designed" and n["type"] != "external")
        self.outside = next(n for n in self.model["nodes"] if n["state"] == "implemented" and n["type"] == "external")

    def problems(self, change, cards=None):
        model = copy.deepcopy(self.model)
        nodes = {n["id"]: n for n in model["nodes"]}
        change(model, nodes)
        return architecture_board.validate(model, self.cards if cards is None else cards)

    def expect(self, text, change, cards=None):
        found = self.problems(change, cards)
        self.assertTrue(any(text in e for e in found), f"no problem with '{text}' in {found}")

    def test_the_model_of_this_repository_is_right(self):
        self.assertEqual(architecture_board.validate(self.model, self.cards), [])

    def test_what_is_designed_cites_a_card_that_is_open(self):
        d = self.designed["id"]
        self.expect("cites no card", lambda m, n: n[d].update(cards=[]))
        self.expect("not in the backlog", lambda m, n: n[d].update(cards=["T98"]))
        self.expect("every card it cites is done", lambda m, n: None, cards={c: "done" for c in self.cards})

    def test_what_is_implemented_cites_its_proof(self):
        d, o = self.designed["id"], self.outside["id"]
        self.expect("cites no code", lambda m, n: n[d].update(state="implemented"))
        self.expect("cites no document", lambda m, n: n[o].update(docs=[]))
        self.expect("not in the repository", lambda m, n: n[o].update(docs=["docs/gone.md"]))

    def test_an_implemented_arrow_joins_implemented_objects(self):
        def change(m, n):
            arrow = next(a for a in m["arrows"] if n[a["from"]]["state"] == "designed" or n[a["to"]]["state"] == "designed")
            arrow["state"] = "implemented"
        self.expect("one of its ends is designed", change)

    def test_the_shape_of_the_model(self):
        d = self.designed["id"]
        self.expect("unknown type", lambda m, n: n[d].update(type="thing"))
        self.expect("unknown state", lambda m, n: n[d].update(state="half"))
        self.expect("has no 'why'", lambda m, n: n[d].pop("why"))
        self.expect("same cell", lambda m, n: n[d].update(col=self.outside["col"], row=self.outside["row"]))
        self.expect("more than once", lambda m, n: m["nodes"].append(dict(n[d], col=50, row=50)))
        self.expect("is not an object", lambda m, n: m["arrows"][0].update(to="nowhere"))
        self.expect("has to be", lambda m, n: m["arrows"][0].update(id="one>two"))
        self.expect("unknown role", lambda m, n: m["arrows"][0].update(role="big"))

    def test_scenarios_and_history(self):
        self.expect("does not exist", lambda m, n: m["routes"][0]["steps"][0].update(at="nowhere"))
        self.expect("has no text", lambda m, n: m["routes"][0]["steps"][0].update(text=""))
        self.expect("the history of", lambda m, n: m["history"][-1]["objects"].append("nowhere"))
        self.expect("the last entry of the history", lambda m, n: m.update(updated="2000-01-01"))
        self.expect("history is empty", lambda m, n: m.update(history=[]))


class Pages(unittest.TestCase):
    def test_the_kanban_holds_every_card(self):
        html, errors = kanban.generate()
        self.assertEqual(errors, [])
        self.assertNotIn(kanban.DATA_MARK, html)
        for card in backlog_md.read()[0]["cards"]:
            self.assertIn(f'"id": "{card["id"]}"', html)
        self.assertIn("BACKLOG.md", kanban.linked_paths(backlog_md.read()[0]))
        self.assertIn('"paths": [', html)
        self.assertEqual(kanban.unlinked_records(backlog_md.read()[0], kanban.record_files()), [])

    def test_the_board_holds_every_object_and_the_cards(self):
        pages, errors = architecture_board.generate()
        self.assertEqual(errors, [])
        html = pages["index.html"]
        self.assertNotIn(architecture_board.DATA_MARK, html)
        for node in architecture_board.read_model()["nodes"]:
            self.assertIn(f'"id": "{node["id"]}"', html)
        self.assertIn('"cards": {', html)

    def test_the_site_has_its_three_pages_and_generating_twice_gives_the_same(self):
        site, errors = build_site.build()
        self.assertEqual(errors, [])
        self.assertEqual(sorted(site), ["docs/architecture-board/index.html", "index.html", "kanban/index.html"])
        self.assertEqual(site, build_site.build()[0])


if __name__ == "__main__":
    unittest.main()
