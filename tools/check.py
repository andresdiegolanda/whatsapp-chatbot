#!/usr/bin/env python3
"""Checks the documents of the repository. If something does not hold, it says where and ends with code 1."""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

# The answer is written in UTF-8 on every system, so a file name with an accent is the same bytes everywhere.
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
BACKLOG = next((ROOT / n for n in ("BACKLOG.md", "tablero.md") if (ROOT / n).exists()), None)
RECORDS = next((ROOT / n for n in ("docs/adr", "adrs") if (ROOT / n).is_dir()), None)
REVIEWS = next((n for n in ("reviews", "revisiones") if (ROOT / n).is_dir()), None)
# The products of AI assistants. A project names roles, and this is the one file that holds these names.
PRODUCTS = ("claude", "anthropic", "chatgpt", "openai", "codex", "gemini", "copilot")
# The pages of the method in a project: they name the builder and the reviewer, and no product.
PAGES = ("AGENTS.md", "BACKLOG.md", "tablero.md", "onboarding/", "arranque/", "reviews/README.md", "revisiones/README.md",
         "tools/README.md", "herramientas/README.md")
BLOCKED, READY, IN_PROGRESS, WAITING, DONE = ({"Blocked", "Pendiente"}, {"Ready", "Para empezar"},
                                              {"In progress", "En curso"}, {"Waiting", "Esperando"}, {"Done", "Hecho"})
COLUMNS = BLOCKED | READY | IN_PROGRESS | WAITING | DONE
# How many ticked stages each type asks for to be done. The "how it was made" page is optional: that is why Component asks for three.
STAGES = {"Document": 4, "Documento": 4, "Decision": 4, "ADR": 4, "Component": 3, "Componente": 3,
          "Tool": 3, "Herramienta": 3, "Check": 0, "Verificación": 0, "Management": 0, "Gestión": 0}
BLOCKS = {"Stages:": "stages", "Etapas:": "stages", "List:": "list", "Lista:": "list", "Log:": "log", "Registro:": "log"}
DASHES = {chr(0x2014), chr(0x2013), chr(0x2015)}
TEXT = {".md", ".txt", ".py", ".sh", ".ps1", ".json", ".yml", ".yaml", ".toml", ".html", ".css", ".js", ".mjs", ".ts",
        ".java", ".xml", ".sql", ".csv"}
errors = []


def git(*args):
    try:
        output = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT, capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        sys.exit("Could not list the repository: git is needed, and this folder has to be a repository (git init).")
    return [n for n in output.decode("utf-8").split("\0") if n]


def without_code(text):
    """Takes out the blocks (with ``` or with ~~~) and the spans of code: examples go there, and they are not checked."""
    lines, fence = [], None
    for line in text.splitlines():
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence is None and mark:
            fence = mark.group(1)[0] * 3
        elif fence and mark and line.strip().startswith(fence) and not line.strip().strip("`~"):
            fence = None
        elif fence is None:
            lines.append(re.sub(r"`[^`\n]*`", "", line))
    return "\n".join(lines)


def ids(text):
    """The cards a text names, with its ranges opened: 'T05 to T07', 'T05 a T07' or 'T05-T07'."""
    opened = lambda m: ", ".join(f"T{i:02d}" for i in range(int(m.group(1)), int(m.group(2)) + 1))
    return re.findall(r"T\d+", re.sub(r"T(\d+)(?: (?:to|a) |-)T(\d+)", opened, text))


def field(card, *names):
    return next((card["fields"][n] for n in names if n in card["fields"]), "")


# Every file of the repository, versioned or about to be, with its name as it is.
names = git("ls-files", "-z", "-co", "--exclude-standard")
versioned = set(git("ls-files", "-z"))
known = set(names) | {p.as_posix() for n in names for p in Path(n).parents}
# Optional: the folders that hold material written by others, one per line.
listing = next((ROOT / n for n in ("tools/imported.txt", "herramientas/importado.txt") if (ROOT / n).exists()), None)
imported = tuple(l.strip() for l in listing.read_text(encoding="utf-8").splitlines() if l.strip()) if listing else ()
# Optional: what is earlier than the adoption of the method, one file or one folder on each line (record 0011).
BEFORE = next((n for n in ("tools/before-adoption.txt", "herramientas/antes-de-la-adopcion.txt") if (ROOT / n).exists()), None)
before = [l.strip() for l in (ROOT / BEFORE).read_text(encoding="utf-8").splitlines() if l.strip()] if BEFORE else []
excused = set()  # the lines of that list that leave a problem out


def covers(line, name):
    return name == line.rstrip("/") or name.startswith(line.rstrip("/") + "/")


def written(name, problem):
    """A problem in how a file is written: it is a problem unless the file is earlier than the adoption."""
    lines = [line for line in before if covers(line, name)]
    excused.update(lines)
    if not lines:
        errors.append(problem)


texts = {}
for name in names:
    try:
        raw = (ROOT / name).read_bytes()
    except OSError:
        continue  # deleted, or the folder of another repository
    try:
        texts[name] = raw.decode("utf-8")
    except UnicodeDecodeError:  # a binary file is skipped; a text file in another encoding is an error
        if Path(name).suffix.lower() in TEXT:
            other = "UTF-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "another encoding"
            errors.append(f"{name}: it is in {other}; save it as UTF-8")

# 0. What is sensitive and what is temporary are not versioned.
for name in sorted(versioned):
    if re.search(r"(^|/)\.env(\.|$)", name) and not re.search(r"\.(example|ejemplo)$", name) or name.startswith("tmp/"):
        errors.append(f"{name}: it is versioned and should not be")

# 1. No long dashes, except in material written by others.
for name, text in texts.items():
    if not name.startswith(imported):
        for number, line in enumerate(text.splitlines(), 1):
            if DASHES & set(line):
                written(name, f"{name}:{number}: long dash")

# 2. The relative links of the Markdown files lead to something that is in the repository, with the same capitals.
markdown = {n: without_code(t) for n, t in texts.items() if n.endswith(".md") and not n.startswith(imported)}
for name, text in markdown.items():
    targets = re.findall(r"\]\(\s*(<[^>\n]*>|[^)\s]+)", text) + re.findall(r"(?m)^\s*\[[^\]]+\]:\s*(\S+)", text)
    for target in targets:
        path = unquote(target.strip("<>").split("#")[0])
        if not path or re.match(r"[a-z][a-z0-9+.-]*:", path):
            continue
        base = Path(".") if path.startswith("/") else Path(name).parent
        parts = []
        for part in (base / path.lstrip("/")).parts:
            parts = parts[:-1] if part == ".." else parts + [part]
        if "/".join(parts) not in known | {""}:
            written(name, f"{name}: the link to {target} leads to nothing that is in the repository")

# 3. The backlog keeps its rules.
cards = {}
if BACKLOG is None:
    errors.append("the backlog is missing: BACKLOG.md or tablero.md")
elif BACKLOG.name in markdown:
    column = current = None
    for line in markdown[BACKLOG.name].splitlines():
        title = re.match(r"### (T\d+)\b", line)
        if line.startswith("## "):
            column, current = line[3:].strip(), None
        elif title:
            current = title.group(1)
            if current in cards:
                errors.append(f"{BACKLOG.name}: {current} appears twice")
            cards[current] = {"column": column, "fields": {}, "open": 0, "stages": 0, "block": None}
        elif line.startswith("### "):
            current = None
        elif current:
            card = cards[current]
            card["block"] = BLOCKS.get(line.strip(), card["block"])
            pair = re.match(r"- ([^:\[]+): (.*)", line)
            if pair:
                card["fields"][pair.group(1)] = pair.group(2)
            card["open"] += line.startswith("- [ ]")
            # Only the boxes under "Stages:" count as stages: a ticked list does not stand in for them.
            card["stages"] += card["block"] == "stages" and line.lower().startswith("- [x]")
    done = lambda n: cards.get(n, {}).get("column") in DONE
    for number, card in cards.items():
        at, kind = card["column"], field(card, "Type", "Tipo")
        depends = ids(field(card, "Depends on", "Depende de"))
        if at not in COLUMNS:
            errors.append(f"{BACKLOG.name}: {number} is under '{at}', which is not a column")
        if kind not in STAGES:
            errors.append(f"{BACKLOG.name}: {number} has no type, or the type '{kind}' does not exist")
        if not field(card, "Owner", "Dueño"):
            errors.append(f"{BACKLOG.name}: {number} has no owner")
        if at in DONE and (card["open"] or card["stages"] < STAGES.get(kind, 0)):
            errors.append(f"{BACKLOG.name}: {number} is done and has stages missing or boxes left unticked")
        if at in READY | IN_PROGRESS:
            errors.extend(f"{BACKLOG.name}: {number} depends on {o}, which is not done" for o in depends if not done(o))
        if at in BLOCKED and all(done(o) for o in depends):
            errors.append(f"{BACKLOG.name}: {number} is blocked and depends on nothing that is not done")
        if at in WAITING and not field(card, "Waiting for", "Espera a"):
            errors.append(f"{BACKLOG.name}: {number} is waiting and does not say for whom or for what")
        if at in WAITING and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", field(card, "Since", "Desde")):
            errors.append(f"{BACKLOG.name}: {number} is waiting and does not say since when, as YYYY-MM-DD")
    in_progress = sorted(n for n, c in cards.items() if c["column"] in IN_PROGRESS)
    if len(in_progress) > 1:
        errors.append(f"{BACKLOG.name}: more than one card is in progress: {', '.join(in_progress)}")

# 4. Every card named in a document exists.
if cards:
    for name, text in markdown.items():
        for named in sorted(set(re.findall(r"\bT\d{2,}\b", text)) - set(cards)):
            errors.append(f"{name}: it names {named}, which is not in the backlog")

# 5. An assumption names the card that verifies it. Rule 4 then checks that the card exists.
for name, text in markdown.items():
    for tag in re.findall(r"\[ASSUMED[^\]\n]*\]?", text):
        if not re.match(r"\[ASSUMED: T\d{2,}\b", tag):
            written(name, f"{name}: an assumption does not name the card that verifies it: {tag}")

# 6. Every decision record has a number of its own and its row in the index.
if RECORDS is not None:
    folder = RECORDS.relative_to(ROOT).as_posix()
    index, seen = texts.get(f"{folder}/README.md", ""), set()
    for record in sorted(RECORDS.glob("[0-9][0-9][0-9][0-9]-*.md")):
        number = record.name[:4]
        if number in seen:
            errors.append(f"{folder}/{record.name}: another record has the number {number}")
        seen.add(number)
        if not re.search(rf"(?m)^\|\s*\[?{number}\b", index):
            errors.append(f"{folder}/{record.name}: it has no row in the index of {folder}/README.md")

# 7. No file or folder is named after a product of an assistant, and no page of the method names one.
named_after = set()
for name in names:
    parts = Path(name).parts
    if not (ROOT / name).exists():  # deleted, and the deletion is not staged yet
        continue
    for depth, part in enumerate(parts, 1):
        if part.split(".")[0].lower() in PRODUCTS and not name.startswith(imported):
            lines = [l for l in texts.get(name, "").splitlines() if l.strip()]
            adapter = len(parts) == 1 and len(lines) == 1 and "AGENTS.md" in lines[0]
            if not adapter:
                named_after.add("/".join(parts[:depth]) + ("/" if depth < len(parts) else ""))
            break
errors.extend(f"{path}: it is named after a product of an assistant" for path in sorted(named_after))
for name, text in markdown.items():
    if name in PAGES or name.startswith(tuple(p for p in PAGES if p.endswith("/"))):
        found = sorted({m.group(0) for m in re.finditer(rf"(?i)\b(?:{'|'.join(PRODUCTS)})\b", text)}, key=str.lower)
        if found:
            errors.append(f"{name}: it names a product of an assistant: {', '.join(found)}")

# 8. Every report of a review has its row in the index.
if REVIEWS is not None:
    index = texts.get(f"{REVIEWS}/README.md", "")
    for name in sorted(names):
        report = name[len(REVIEWS) + 1:] if name.startswith(REVIEWS + "/") else ""
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}[^/]*\.md", report) and not re.search(rf"(?m)^\|.*\]\({re.escape(report)}\)", index):
            errors.append(f"{name}: it has no row in the index of {REVIEWS}/README.md")

# 9. The list of what is earlier than the adoption names only what is there and what needs it, so it only gets shorter.
for line in before:
    if not any(covers(line, name) for name in names):
        errors.append(f"{BEFORE}: {line} is not in the repository")
    elif line not in excused:
        errors.append(f"{BEFORE}: {line} keeps the rules of writing, and it has to leave the list")
earlier = sum(any(covers(line, name) for line in before) for name in names)
listed = f"{earlier} file{'s' if earlier != 1 else ''} earlier than the adoption" if BEFORE else ""

for error in errors:
    print(error)
if errors:
    print(f"{len(errors)} problem{'s' if len(errors) > 1 else ''}." + (f" {listed[0].upper()}{listed[1:]}." if listed else ""))
else:
    print(f"All good: {len(texts)} files checked, {len(cards)} cards in the backlog" + (f", {listed}." if listed else "."))
sys.exit(1 if errors else 0)
