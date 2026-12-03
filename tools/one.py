#!/usr/bin/env python3
"""The one command. It proves everything that a program can prove here, and ends with "All good" or with code 1.

It runs, in this order:
  1. the checker of the documents (tools/check.py);
  2. the check of the architecture board against the code (tools/board_code.py);
  3. the tests of the system, with Maven. They start the whole service from nothing, on an empty database.

The tests need Java 21, Maven and Docker running: PostgreSQL runs in a container. When one of them is missing,
this program says which and ends with code 1, because then it has proved nothing about the system.
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"


def step(title, command, env=None):
    """Runs one step and gives back its code and what it printed."""
    print(f"== {title}", flush=True)
    done = subprocess.run(command, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return done.returncode, done.stdout.decode("utf-8", errors="replace")


def stop(message):
    print(message)
    return 1


def main():
    code, said = step("The checker", [sys.executable, str(TOOLS / "check.py")])
    print(said.rstrip())
    if code:
        return 1

    code, said = step("The board against the code", [sys.executable, str(TOOLS / "board_code.py")])
    print(said.rstrip())
    if code:
        return 1

    print("== The tests of the system", flush=True)
    maven = shutil.which("mvn")
    if not maven:
        return stop("Maven is not on this machine: the tests of the system were not run.")
    docker = shutil.which("docker")
    if not docker or subprocess.run([docker, "info"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        return stop("Docker is not running on this machine: the tests of the system were not run.")
    env = dict(os.environ)
    if os.name == "nt" and "javax.net.ssl.trustStore" not in env.get("MAVEN_OPTS", ""):
        # On Windows, Maven trusts the certificates that Windows trusts. Without this, a machine whose
        # antivirus reads the HTTPS traffic cannot download a single library: Java has its own list.
        env["MAVEN_OPTS"] = (env.get("MAVEN_OPTS", "") + " -Djavax.net.ssl.trustStoreType=Windows-ROOT").strip()
    done = subprocess.run([maven, "-B", "-ntp", "verify"], cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    said = done.stdout.decode("utf-8", errors="replace")
    totals = re.findall(r"Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)\s*$", said, re.MULTILINE)
    if done.returncode or not totals:
        print("\n".join(said.rstrip().splitlines()[-80:]))
        return stop("The tests of the system did not pass.")
    run, failures, errors, skipped = (int(n) for n in totals[-1])
    print(f"{run} tests run, {failures} failures, {errors} errors, {skipped} skipped.")
    if failures or errors or not run:
        return stop("The tests of the system did not pass.")

    print("All good: the documents, the board against the code, and the tests of the system.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
