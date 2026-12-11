# Example skills

Ready to use. Each folder is a complete skill, and each has a ZIP in [`downloads/`](../downloads/) packaged for upload.

## Everyday and business work

| Skill | What it does | Download |
|---|---|---|
| [weekly-recap](weekly-recap/) | Rough session notes to a short group-chat recap | [ZIP](../downloads/weekly-recap.zip) |
| [meeting-action-items](meeting-action-items/) | Notes or transcript to decisions, owners and due dates | [ZIP](../downloads/meeting-action-items.zip) |
| [customer-email-reply](customer-email-reply/) | Customer email to a reply that answers every question | [ZIP](../downloads/customer-email-reply.zip) |
| [event-social-post](event-social-post/) | Event details to LinkedIn and WhatsApp posts | [ZIP](../downloads/event-social-post.zip) |
| [one-page-brief](one-page-brief/) | Notes or a long thread to a one-page decision brief | [ZIP](../downloads/one-page-brief.zip) |

## Coding

| Skill | What it does | Download |
|---|---|---|
| [pr-description](pr-description/) | Diff and ticket to a pull request description | [ZIP](../downloads/pr-description.zip) |
| [ticket-to-spec](ticket-to-spec/) | Researched ticket to a spec, using a template in `references/` | [ZIP](../downloads/ticket-to-spec.zip) |
| [changelog-from-commits](changelog-from-commits/) | Git commits since the last tag to release notes | [ZIP](../downloads/changelog-from-commits.zip) |
| [csv-quick-summary](csv-quick-summary/) | CSV file to a profile and summary, using a script in `scripts/` | [ZIP](../downloads/csv-quick-summary.zip) |

## What each example shows

Every example has the same bones, so you can copy the pattern:

- A **description** that says what it does and when to use it, under 200 characters.
- Numbered **steps**.
- A **missing-input rule**: write `[NEED: ...]` or ask, never guess.
- A **check** to run before finishing.

Two show the optional folders:

- `ticket-to-spec` keeps its template in `references/`, so `SKILL.md` stays short.
- `csv-quick-summary` runs a small Python script in `scripts/` for numbers it shouldn't estimate. It needs a tool that can run code (Claude with code execution, Claude Code, Codex, Gemini CLI).

## Make one your own

Copy the folder, rename it, change `name:` to match, and rewrite the steps for how **you** do the task. The examples are starting points; your method is the point.
