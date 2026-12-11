#!/usr/bin/env python3
"""Profile a CSV file using only the standard library.

Usage: python3 profile_csv.py data.csv
"""
import csv
import sys
from collections import Counter


def kind(values):
    nums = 0
    for v in values:
        try:
            float(v.replace(",", ""))
            nums += 1
        except ValueError:
            pass
    if values and nums == len(values):
        return "number"
    if nums:
        return "mixed"
    return "text"


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        cols = reader.fieldnames or []
    print(f"rows: {len(rows)}")
    print(f"columns: {len(cols)}")
    for c in cols:
        vals = [(r.get(c) or "").strip() for r in rows]
        filled = [v for v in vals if v]
        k = kind(filled)
        line = f"- {c}: {k}, blanks={len(vals) - len(filled)}, distinct={len(set(filled))}"
        if k == "number":
            nums = [float(v.replace(",", "")) for v in filled]
            line += f", min={min(nums):g}, max={max(nums):g}"
        elif filled:
            top = ", ".join(f"{v} ({n})" for v, n in Counter(filled).most_common(3))
            line += f", top: {top}"
        print(line)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: profile_csv.py <file.csv>")
    main(sys.argv[1])
