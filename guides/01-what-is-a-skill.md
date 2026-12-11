# What is a skill?

A prompt asks once. A skill packages a method you can apply to a fresh input.

You already have methods: how you write the weekly update, how you answer a customer complaint, how you review a pull request. A skill writes that method down once so an AI tool can follow it every time, without you re-explaining it.

## The three parts

| Part | What it contains | What it gives the tool |
|---|---|---|
| 1. Name and description | The task, in the words people use to ask for it | When to use the skill |
| 2. Instructions in `SKILL.md` | Your method | Steps, exceptions and output |
| 3. Optional files | Anything extra | Examples, references or checks |

## How a tool uses it

Tools load skills in layers, so a skill costs almost nothing until it's needed:

1. **At the start**, the tool reads only each skill's name and description.
2. **When your request matches a description**, it reads the full `SKILL.md`.
3. **Only if the instructions point to them**, it opens files in `references/` or runs code in `scripts/`.

That's why the description matters most. If it doesn't sound like the way people actually ask, the tool never opens the skill.

## Skill or something else?

| You want | Use |
|---|---|
| A repeatable method for one kind of task | A skill |
| Rules that apply to every task in a project | A project instructions file (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`) |
| Access to an outside app or data | A connector or MCP server |
| Something that pursues a goal and picks its own next steps | An agent, which can use skills along the way ([guide 4](04-skill-agent-person.md)) |

## The format is shared

Skills follow the [Agent Skills open standard](https://agentskills.io/specification), first published by Anthropic and now used by Claude, ChatGPT, Codex, Gemini, Gemini CLI and many other tools. A skill you write for one works in the others, with small packaging differences covered in [guide 5](05-portability.md).
