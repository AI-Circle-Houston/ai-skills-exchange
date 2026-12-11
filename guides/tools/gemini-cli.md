# Gemini CLI

Official guides: [Agent Skills](https://geminicli.com/docs/cli/skills/) · [Get started](https://geminicli.com/docs/cli/tutorials/skills-getting-started/) · [Creating skills](https://geminicli.com/docs/cli/creating-skills/)

## Where skills live

| Scope | Folder |
|---|---|
| This project | `.gemini/skills/<name>/` or `.agents/skills/<name>/` |
| Just you | `~/.gemini/skills/<name>/` or `~/.agents/skills/<name>/` |

Because Gemini CLI also reads `.agents/skills/`, a skill you set up for Codex works here without copying.

## Create one

Ask in a session:

```text
Create a new skill called [name] that [task].
```

Then open `.gemini/skills/<name>/SKILL.md` and check it.

## Manage skills

| Command | What it does |
|---|---|
| `/skills` | List skills in a session |
| `gemini skills list` | List from the terminal |
| `gemini skills link <path>` | Link a folder of skills for local development |

Gemini CLI asks permission before it activates a skill and loads its full instructions.
