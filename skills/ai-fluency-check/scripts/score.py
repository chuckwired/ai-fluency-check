#!/usr/bin/env python3
"""Compute 4D scores from the behaviour table in a report. Usage: score.py REPORT.md"""
import re
import sys

DIMENSIONS = {"DEL": ("Delegation", 7), "DES": ("Description", 8),
              "DSC": ("Discernment", 5), "DIL": ("Diligence", 4)}
ROW = re.compile(r"^\|\s*((?:DEL|DES|DSC|DIL)-\d)\s*\|\s*([a-z-]+)\s*\|\s*([a-z-]+)\s*\|", re.M)


def score(text):
    rows = {i: (mark, strength) for i, mark, strength in ROW.findall(text)}
    if len(rows) != 24:
        raise ValueError(f"expected 24 behaviour rows, found {len(rows)}")
    result, pooled, total = {}, 0, 0
    for prefix, (name, size) in DIMENSIONS.items():
        points = assessed = 0
        for ident, (mark, strength) in rows.items():
            if not ident.startswith(prefix) or mark == "no-opportunity":
                continue
            assessed += 1
            if mark == "not-seen":
                continue
            if strength not in ("solid", "partial") or (mark == "self-reported" and strength == "solid"):
                raise ValueError(f"{ident}: bad strength '{strength}' for {mark}")
            points += 2 if strength == "solid" else 1
        enough = assessed * 2 >= size
        result[name] = (int(100 * points / (2 * assessed) + 0.5) if enough else None, assessed, size)
        pooled, total = pooled + points, total + assessed
    complete = all(v[0] is not None for v in result.values())
    result["Overall"] = (int(100 * pooled / (2 * total) + 0.5) if complete else None, total, 24)
    return result


if __name__ == "__main__":
    for name, (value, assessed, size) in score(open(sys.argv[1], encoding="utf-8").read()).items():
        shown = "not enough evidence" if value is None else f"{value}% {'█' * round(value / 10)}{'░' * (10 - round(value / 10))}"
        print(f"{name:12} {shown}  ({assessed} of {size})")
