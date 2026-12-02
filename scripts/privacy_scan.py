#!/usr/bin/env python3
"""Block personal data from entering this repository.

Checks text against two lists:
  - built-in patterns: home-directory paths and email addresses
    (GitHub noreply and example domains are allowed)
  - a private denylist kept outside the repo, one string per line
    (default ~/.config/job-nightshift/denylist.txt, or $JOB_NIGHTSHIFT_DENYLIST)

Modes:
  (default)  scan lines added in the staged diff; used by the pre-commit hook
  --all      scan every tracked file; used in CI, where no denylist exists

Exit 0 when clean, 1 when something matched, 2 on setup errors.
Matches are reported by file and line, never by the matched text.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_DENYLIST = Path.home() / ".config" / "job-nightshift" / "denylist.txt"
HOME_PATH = re.compile(r"/(?:Users|home)/(?!<|\$|\{)[A-Za-z0-9._-]+")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
ALLOWED_EMAIL_DOMAINS = ("users.noreply.github.com", "example.com", "example.org", "anthropic.com")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def load_denylist(required):
    path = Path(os.environ.get("JOB_NIGHTSHIFT_DENYLIST", DEFAULT_DENYLIST)).expanduser()
    if not path.exists():
        if required:
            print(f"privacy_scan: denylist not found at {path}; create it before committing.")
            sys.exit(2)
        print("privacy_scan: no denylist here; running built-in patterns only.")
        return []
    lines = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return [line.lower() for line in lines if line and not line.startswith("#")]


def staged_lines():
    """Yield (file, line number, text) for every line added in the staged diff."""
    current, number = None, 0
    for line in git("diff", "--cached", "-U0", "--no-color").splitlines():
        if line.startswith("+++ "):
            current = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            number = int(re.search(r"\+(\d+)", line).group(1)) - 1
        elif line.startswith("+") and current:
            number += 1
            yield current, number, line[1:]


def tracked_lines():
    for name in git("ls-files").splitlines():
        try:
            text = Path(name).read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            yield name, number, line


def problems(line, denylist):
    found = []
    if HOME_PATH.search(line):
        found.append("home-directory path")
    for match in EMAIL.finditer(line):
        if not match.group(0).lower().endswith(ALLOWED_EMAIL_DOMAINS):
            found.append("email address")
            break
    lowered = line.lower()
    if any(term in lowered for term in denylist):
        found.append("denylisted term")
    return found


def main():
    scan_all = "--all" in sys.argv[1:]
    denylist = load_denylist(required=not scan_all)
    lines = tracked_lines() if scan_all else staged_lines()
    hits = 0
    for name, number, text in lines:
        if name == "scripts/privacy_scan.py":
            continue  # holds the patterns themselves
        for kind in problems(text, denylist):
            print(f"{name}:{number}: {kind}")
            hits += 1
    if hits:
        print(f"privacy_scan: {hits} problem(s); remove them before committing.")
        return 1
    print("privacy_scan: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
