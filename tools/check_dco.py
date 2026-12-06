#!/usr/bin/env python3
"""Fail when a commit in BASE..HEAD lacks a Signed-off-by line matching its author (DCO 1.1)."""
import re
import subprocess
import sys


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def main():
    if len(sys.argv) != 3:
        print("usage: check_dco.py BASE HEAD")
        return 2
    base, head = sys.argv[1], sys.argv[2]
    commits = git("rev-list", "--no-merges", f"{base}..{head}").split()
    failures = []
    for sha in commits:
        name, email, subject, body = git("show", "-s", "--format=%an%x00%ae%x00%s%x00%B", sha).split("\x00", 3)
        signoffs = re.findall(r"^Signed-off-by:\s*(.+?)\s*<([^>]+)>\s*$", body, re.MULTILINE)
        if not any(e.strip().lower() == email.strip().lower() for _, e in signoffs):
            failures.append(f"{sha[:10]} {subject} (author {name} <{email}>)")
    if failures:
        print("These commits need a Signed-off-by line matching their author (git commit -s):")
        for line in failures:
            print("  " + line)
        print("See CONTRIBUTING.md, 'Sign off your commits'.")
        return 1
    print(f"DCO: all {len(commits)} commits are signed off.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
