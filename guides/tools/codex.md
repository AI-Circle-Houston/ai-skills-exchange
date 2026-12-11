# Codex CLI

Official guide: [Build skills](https://learn.chatgpt.com/docs/build-skills) · Catalog: [openai/skills](https://github.com/openai/skills)

## Where skills live

| Scope | Folder |
|---|---|
| Repo | `.agents/skills/<name>/` in the working folder, its parents, or the repo root |
| Just you | `~/.agents/skills/<name>/` |

## Create one

```text
$skill-creator
```

It asks what the skill does, when it should trigger, and whether it needs scripts.

## Install a curated skill

```text
$skill-installer <skill-name>
```

## Use it

- Directly: `$<name>`, or `/skills` to browse.
- Or describe the task and let Codex pick it.

## Bring a skill over from Claude Code

From the repo root:

```bash
mkdir -p .agents/skills
cp -R .claude/skills/YOUR-SKILL .agents/skills/
```

Then run two fresh sessions:

1. The same request, in ordinary language. Did it pick the skill and run the check?
2. The same request with one required input removed. Did it stop and ask?

If it misses the skill, call `$YOUR-SKILL` directly. If that works, the description is the problem.
