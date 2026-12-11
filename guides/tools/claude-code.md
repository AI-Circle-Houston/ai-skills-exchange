# Claude Code

Official guide: [Agent skills in Claude Code](https://code.claude.com/docs/en/skills)

## Where skills live

| Scope | Folder |
|---|---|
| This project (commit it so your team gets it) | `.claude/skills/<name>/SKILL.md` |
| Just you, every project | `~/.claude/skills/<name>/SKILL.md` |
| From a plugin | Installed with the plugin |

## Create one

With Anthropic's Skill Creator available, run:

```text
/skill-creator
```

Then describe the task. A prompt that works:

```text
Create a project skill for [coding task]. It comes up when [when]. Use [project files].
Follow [method]. If [required input] is missing, ask for it. Verify the result by [check].
Save under .claude/skills/[name]/SKILL.md and include any required supporting files.
```

Open the SKILL.md it wrote. Confirm the stopping condition says what to do when input is missing.

## Use it

- Run it directly: `/<name>`
- Or describe the task normally and let Claude Code pick it.

## Install skills from others

Copy a skill folder into `.claude/skills/`, or install a plugin that bundles skills. Anthropic's examples are at [anthropics/skills](https://github.com/anthropics/skills). Read any skill, especially its `scripts/`, before installing.

## Test it in another agent

See [Codex](codex.md). Copy the same folder to `.agents/skills/` and run the same request.
