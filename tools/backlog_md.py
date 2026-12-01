#!/usr/bin/env python3
"""Reads BACKLOG.md for the pages that are generated from it.

BACKLOG.md is what rules, and tools/check.py checks its rules. This module only reads it: the note at
the top, the tables of columns, types and owners, and every card with its fields, notes, stages, list
and log. tools/kanban.py and tools/architecture_board.py build their pages from what it returns.

It reads the backlog of a project in English, as Project Boot writes it. It uses only what Python brings.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKLOG = ROOT / "BACKLOG.md"
README = ROOT / "README.md"

CARD_HEADING = re.compile(r"^### (T\d{2,}) · (.+?)\s*$")
CARD_ID = re.compile(r"\bT\d{2,}\b")
RANGE = re.compile(r"\b(T\d{2,})\s*(?:to|-)\s*(T\d{2,})\b")
FIELD = re.compile(r"^- ([^:\[]+):\s*(.*)$")
BOX = re.compile(r"^- \[( |x|X)\] (.+)$")
LOG_ENTRY = re.compile(r"^- (\d{4}-\d{2}-\d{2}): (.+)$")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

BLOCKS = {"Stages:": "stages", "List:": "list", "Log:": "log"}
NO_STAGES = "(no stages)"


def slug(text):
    """'In progress' gives 'in-progress': the id of a column or of a type."""
    return re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _tables(lines):
    """Every Markdown table outside a block of code, by the name of its first column."""
    tables, in_code, i = {}, False, 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            in_code = not in_code
        elif (not in_code and line.startswith("|") and i + 1 < len(lines)
              and re.match(r"^\|\s*:?-{3,}", lines[i + 1])):
            head = _cells(line)
            rows, i = [], i + 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(dict(zip(head, _cells(lines[i]))))
                i += 1
            tables.setdefault(head[0], rows)
            continue
        i += 1
    return tables


def dependencies(text):
    """The ids a card depends on. A range is read whole: 'T05 to T07' and 'T05-T07'."""
    found = []
    for first, last in RANGE.findall(text or ""):
        width = len(first) - 1
        found += [f"T{n:0{width}d}" for n in range(int(first[1:]), int(last[1:]) + 1)]
    found += CARD_ID.findall(RANGE.sub("", text or ""))
    return list(dict.fromkeys(found))


def links(text):
    """The Markdown links of a text, as {text, path}."""
    return [{"text": label, "path": target} for label, target in LINK.findall(text or "")]


def read(path=BACKLOG):
    """Reads the backlog. Returns (data, errors): errors are lines the pages cannot be built from."""
    path = Path(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    errors = []
    tables = _tables(lines)

    columns = [{"id": slug(r["Column"]), "name": r["Column"], "hint": r.get("What it means", "")}
               for r in tables.get("Column", [])]
    types = {}
    for r in tables.get("Type", []):
        stages = [s.strip() for s in r.get("Stages", "").split(";") if s.strip() and s.strip() != NO_STAGES]
        types[slug(r["Type"])] = {"name": r["Type"], "stages": stages}
    owners = [{"name": r["Owner"], "description": r.get("Who it is", "")} for r in tables.get("Owner", [])]
    for what, found in (("columns (Column | What it means)", columns), ("types (Type | Stages)", types),
                        ("owners (Owner | Who it is)", owners)):
        if not found:
            errors.append(f"{path.name}: the table of {what} is missing")
    column_of = {c["name"]: c["id"] for c in columns}

    meta, cards = {}, []
    column, card, block = None, None, None
    in_code, in_fields, seen_section = False, False, False
    paragraph = []

    def close_paragraph():
        if card is not None and paragraph:
            card["notes"].append(" ".join(paragraph))
        paragraph.clear()

    for number, line in enumerate(lines, start=1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("## "):
            close_paragraph()
            seen_section, card, block = True, None, None
            column = column_of.get(line[3:].strip())
            continue
        if not seen_section:
            m = FIELD.match(line)
            if m:
                meta[m.group(1).strip()] = m.group(2).strip()
            continue
        if line.startswith("### "):
            close_paragraph()
            card, block = None, None
            if column is None:
                continue
            m = CARD_HEADING.match(line)
            if not m:
                errors.append(f"{path.name}:{number}: a card starts with '### T07 · Title'")
                continue
            card = {"id": m.group(1), "title": m.group(2), "column": column, "fields": {},
                    "notes": [], "stages": [], "list": [], "log": []}
            cards.append(card)
            in_fields = True
            continue
        if card is None:
            continue
        if not line.strip():
            close_paragraph()
            in_fields = False
            continue
        if in_fields:
            m = FIELD.match(line)
            if m:
                card["fields"][m.group(1).strip()] = m.group(2).strip()
                continue
            in_fields = False
        if line.strip() in BLOCKS:
            close_paragraph()
            block = BLOCKS[line.strip()]
            continue
        if block in ("stages", "list"):
            m = BOX.match(line)
            if m:
                card[block].append({"text": m.group(2).strip(), "done": m.group(1) != " "})
                continue
        elif block == "log":
            m = LOG_ENTRY.match(line)
            if m:
                card["log"].append({"date": m.group(1), "text": m.group(2).strip()})
                continue
        block = None
        paragraph.append(line.strip())
    close_paragraph()

    order = {}
    for c in cards:
        f = c.pop("fields")
        c["type"] = slug(f.get("Type", ""))
        c["owner"] = f.get("Owner", "")
        c["dependsOn"] = f.get("Depends on", "")
        c["dependencies"] = dependencies(c["dependsOn"])
        c["waitingFor"] = f.get("Waiting for", "")
        c["since"] = f.get("Since", "")
        c["lastContact"] = f.get("Last contact", "")
        c["goesOnWithoutIt"] = f.get("Goes on without it", "")
        c["detail"] = links(f.get("Detail", ""))
        # Every document the card links to, once each: its detail first, then what its fields, its notes,
        # its stages and its list link. The kanban shows them on the card.
        linked = c["detail"] + links(" ".join([c["waitingFor"], c["goesOnWithoutIt"]] + c["notes"]
                                              + [item["text"] for item in c["stages"] + c["list"]]))
        c["documents"] = list({d["path"]: d for d in reversed(linked)}.values())[::-1]
        order[c["column"]] = order.get(c["column"], 0) + 1
        c["order"] = order[c["column"]]
        if c["type"] not in types:
            errors.append(f"{path.name}: {c['id']} has a type that is not in the table of types: {f.get('Type', '')}")

    data = {
        "meta": {"updated": meta.get("Updated", ""), "note": meta.get("Note", ""),
                 "repository": meta.get("Repository", "").rstrip("/")},
        "columns": columns, "types": types, "owners": owners, "cards": cards,
    }
    if not data["meta"]["repository"]:
        errors.append(f"{path.name}: the line '- Repository:' is missing at the top")
    return data, errors


def project(path=README):
    """The name of the project and the sentence that says what it is, as README.md opens."""
    name, sentence = "", ""
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        text = line.strip()
        if not name:
            if text.startswith("# "):
                name = text[2:].strip()
            continue
        if text and not text.startswith(("[![", "<", "#")):
            sentence = text
            break
    return name, sentence
