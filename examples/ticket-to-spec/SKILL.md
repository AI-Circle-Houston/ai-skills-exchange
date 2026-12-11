---
name: ticket-to-spec
description: Turn a researched ticket into a short implementation spec using the spec template. Use when a ticket is ready to build and someone asks for a spec, plan or design note.
---

# Ticket to spec

Use the template in [references/spec-template.md](references/spec-template.md). Every spec answers the same questions, so reviewers know where to look.

## Input
A ticket with its research notes: the problem, who it affects, what was learned.

## Steps
1. Read the ticket and research. If there are no research notes, stop and ask for them.
2. Fill every section of the template.
3. Under **Does not do**, list at least one thing a reader might expect but this change excludes.
4. Under **How to verify**, write steps someone other than the author can follow.
5. List assumptions you made that the ticket doesn't state.

## Rules
- Don't design beyond the ticket. Put ideas for later under Open questions.
- If the research contradicts the ticket, say so at the top and stop.

## Check before you finish
- No template section is empty.
- "How to verify" can be followed without asking the author anything.
