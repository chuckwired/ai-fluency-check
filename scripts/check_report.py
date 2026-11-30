#!/usr/bin/env python3
"""Check a model's report against a fixture's expectations.

Usage: check_report.py REPORT.md FIXTURE_NAME
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(report_path, name):
    report = Path(report_path).read_text()
    expected = json.loads((ROOT / "tests" / "expected.json").read_text())[name]
    marks = dict(re.findall(r"^\|\s*\**((?:DEL|DES|DSC|DIL)-\d)\**\s*\|\s*`?([a-z-]+)", report, re.M))
    problems = []
    if len(marks) != 24:
        problems.append(f"{len(marks)} behaviours marked, expected 24")
    for behaviour, allowed in expected.items():
        if marks.get(behaviour) not in allowed:
            problems.append(f"{behaviour}: got {marks.get(behaviour)}, expected one of {allowed}")
    print("\n".join(problems) or f"pass: {name}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
