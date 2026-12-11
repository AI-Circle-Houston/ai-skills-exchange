---
name: pr-description
description: Write a pull request description from the diff and linked ticket. Use when opening a PR, or when asked to describe, summarize or explain code changes for review.
---

# Pull request description

## Input
The diff (or the branch to compare against main) and the ticket or issue it addresses.

## Steps
1. Read the ticket. Note what was asked.
2. Read the diff. Note what actually changed, file by file.
3. Write the description:
   - **What:** one or two sentences.
   - **Why:** link the ticket. One sentence on the problem.
   - **How:** the approach, and anything a reviewer would not guess from the diff.
   - **Testing:** what was run and what it showed. Commands where useful.
   - **Out of scope:** anything the ticket asked for that this PR doesn't do.
4. Title: imperative, under 72 characters.

## If something is missing
If there is no linked ticket, ask for it before writing. If tests weren't run, write "Not tested" under Testing. Never claim a test passed without seeing it.

## Check before you finish
- Every changed file is accounted for in What or How.
- Anything the ticket asked for and the diff doesn't do is listed under Out of scope.
