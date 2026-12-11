# Write your first skill

## Step 1: Write down your task

Answer as if you were teaching a new teammate. The question that starts it: **if someone did this for you tomorrow, what would you check first?**

| Field | Your answer |
|---|---|
| **Task** (what people ask for) | |
| **How people ask** (their actual words) | |
| **Input** (what you start with) | |
| **Method** (the steps you follow) | |
| **Exception** (the case you always have to explain) | |
| **What to do then** | |
| **Acceptance check** (what you check first) | |

**Example**

| Field | Answer |
|---|---|
| Task | Write the weekly AI Circle recap for WhatsApp |
| How people ask | "write this week's recap" |
| Input | Rough session notes |
| Method | One line on the topic, what we built, links, next week |
| Exception | A link or next week's topic is missing |
| What to do then | Write [NEED: what is missing] instead of guessing |
| Acceptance check | Readable on a phone without scrolling twice; every link works |

The [interactive handout](https://ai-circle-houston.github.io/ai-skills-exchange/handout/) has this worksheet and fills in the prompt below as you type.

## Step 2: Give the skill creator this prompt

Every tool has a built-in skill creator (see the [tool guides](tools/)). Paste this with your answers filled in:

```text
Help me turn [task] into a reusable skill. People ask for it by saying [request].
I start with [input] and follow [steps]. When [exception] happens, do [action].
I accept the result when [check]. Ask about anything unclear, then show me the
instructions and help me save the skill.
```

**Before you save,** read the instructions it wrote. Find your exception. If it's missing or wrong, fix that line.

## Or write it by hand

```markdown
---
name: your-skill
description: Does [task]. Use when someone asks for [the words they use].
---

## Steps
1. ...
2. ...

## If something is missing
If [required input] is missing, ask for it. Don't guess.

## Check before you finish
- [acceptance check]
```

A blank copy is in [templates/skill-template](../templates/skill-template/SKILL.md).

## Rules that keep a skill portable

- **`name`:** lowercase letters, numbers and single hyphens, up to 64 characters. It must match the folder name: `weekly-recap/SKILL.md` has `name: weekly-recap`.
- **`description`:** say what it does **and when to use it**, in the words people actually use. Keep it **under 200 characters** if you want to upload it to Claude.ai. The standard allows 1024; Claude.ai allows 200.
- **Instructions:** numbered steps, one exception rule, one check. Keep `SKILL.md` under 500 lines. Move long material into `references/`.
- **No secrets:** no passwords, API keys or private customer data.

## Description: good and bad

| Weak | Strong |
|---|---|
| Helps with recaps. | Write the weekly community recap from rough session notes. Use when someone asks for this week's recap or summary post. |
| PR helper. | Write a pull request description from the diff and linked ticket. Use when opening a PR or asked to describe changes. |

The strong versions name the input, the output and the trigger words.
