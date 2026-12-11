---
name: csv-quick-summary
description: Profile a CSV file and summarize its columns, gaps and notable values. Use when someone shares a CSV or spreadsheet export and asks what's in it or for a quick summary.
---

# CSV quick summary

## Input
A CSV file.

## Steps
1. Run the profiler: `python3 scripts/profile_csv.py <file.csv>`. It prints row count, and for each column: type, blanks, distinct values, and min/max or top values.
2. From that output, write:
   - **What this file is:** one sentence, based on the column names.
   - **Size:** rows and columns.
   - **Columns worth knowing:** up to six, with what they hold.
   - **Data quality:** columns with blanks, mixed types or suspicious values.
   - **Questions this data could answer:** three.

## Rules
- Report numbers from the profiler output, not estimates.
- If the script can't run, say so and summarize only what you can read directly. Mark those numbers as approximate.

## Check before you finish
- The row count matches the profiler.
- Every data-quality claim points to a column.
