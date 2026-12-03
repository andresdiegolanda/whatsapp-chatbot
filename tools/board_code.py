#!/usr/bin/env python3
"""Compares the architecture board with the code. If they disagree, it says where and ends with code 1.

The code is laid out as the board is:
  - a part of the service is an object of the type "service", and its code is the package of the same name
    under src/main/java/com/adlanda/chatbot/;
  - a table is an object whose id is db/NAME, and a migration under src/main/resources/db/migration/ creates
    the table NAME.
A part or a table is implemented on the board when, and only when, the code has it. A package or a table
that the board does not know is a problem too.

It does not check whether the code does what an arrow says: that is read by hand in every change.
"""
import json
import re
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "docs/architecture-board/system.json"
PACKAGES = ROOT / "src/main/java/com/adlanda/chatbot"
MIGRATIONS = ROOT / "src/main/resources/db/migration"
CREATES = re.compile(r"^\s*create\s+table\s+(?:if\s+not\s+exists\s+)?([a-z_][a-z0-9_]*)", re.IGNORECASE | re.MULTILINE)


def packages():
    """The packages of the service that hold code."""
    if not PACKAGES.is_dir():
        return set()
    return {p.name for p in PACKAGES.iterdir() if p.is_dir() and any(p.rglob("*.java"))}


def tables():
    """The tables that the migrations create."""
    found = set()
    if MIGRATIONS.is_dir():
        for path in sorted(MIGRATIONS.glob("*.sql")):
            found.update(name.lower() for name in CREATES.findall(path.read_text(encoding="utf-8")))
    return found


def problems():
    nodes = json.loads(MODEL.read_text(encoding="utf-8"))["nodes"]
    built_packages, built_tables = packages(), tables()
    where = MODEL.relative_to(ROOT).as_posix()
    package_path = PACKAGES.relative_to(ROOT).as_posix()
    found = []
    services, table_names = set(), set()
    for node in nodes:
        oid, implemented = node["id"], node.get("state") == "implemented"
        if node.get("type") == "service":
            services.add(oid)
            if implemented and oid not in built_packages:
                found.append(f"{where}: the object {oid} is implemented, and the code has no package {package_path}/{oid}/")
            if not implemented and oid in built_packages:
                found.append(f"{where}: the code has the package {package_path}/{oid}/, and the object {oid} is still designed")
        elif node.get("type") == "table" and oid.startswith("db/"):
            name = oid[3:]
            table_names.add(name)
            if implemented and name not in built_tables:
                found.append(f"{where}: the object {oid} is implemented, and no migration creates the table {name}")
            if not implemented and name in built_tables:
                found.append(f"{where}: a migration creates the table {name}, and the object {oid} is still designed")
    for name in sorted(built_packages - services):
        found.append(f"{package_path}/{name}/: the board has no part of the service with the id {name}")
    for name in sorted(built_tables - table_names):
        found.append(f"{MIGRATIONS.relative_to(ROOT).as_posix()}: a migration creates the table {name}, and the board has no object db/{name}")
    return found, len(built_packages), len(built_tables)


def main():
    found, parts, kept = problems()
    if found:
        print(f"The board and the code disagree: {len(found)} problems.")
        for problem in found:
            print("  " + problem)
        return 1
    print(f"The board and the code agree: {parts} parts of the service and {kept} tables are built.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
