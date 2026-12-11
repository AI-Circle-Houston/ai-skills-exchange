# One skill, every tool

All the tools below read the same `SKILL.md`. What differs is how you get the folder into each one.

| Tool | How to add a skill | Notes |
|---|---|---|
| Claude (claude.ai, desktop) | Upload a **ZIP of the skill folder** | The ZIP must contain the folder, not just the file: `weekly-recap.zip` → `weekly-recap/SKILL.md`. Description up to 200 characters. |
| ChatGPT | Plugins → Skills → Create → Upload from your computer | ChatGPT scans uploads before they're available. |
| Gemini app | Customize → Skills; upload the skill **folder** | Web and Mac app only. Folder name must match the skill name. Unzip first: .zip is not a supported file type. |
| Claude Code | Copy the folder to `.claude/skills/` (project) or `~/.claude/skills/` (personal) | |
| Codex CLI | Copy the folder to `.agents/skills/` (project) or `~/.agents/skills/` (personal) | |
| Gemini CLI | Copy the folder to `.gemini/skills/` or `.agents/skills/` | `gemini skills link <path>` links a folder of skills. |

## Ready-made ZIPs

Every skill in [`examples/`](../examples/) has a ZIP in [`downloads/`](../downloads/), packaged the way Claude expects. The same ZIP works for ChatGPT uploads. For Gemini, unzip it and upload the folder.

To package your own:

```bash
python3 scripts/package_skill.py path/to/your-skill      # writes downloads/your-skill.zip
```

## One folder for Claude Code, Codex and Gemini CLI

Gemini CLI and Codex both read `.agents/skills/`. Claude Code reads `.claude/skills/`. To share one copy in a project, keep skills in `.agents/skills/` and symlink:

```bash
mkdir -p .claude
ln -s ../.agents/skills .claude/skills
```

## Fields to avoid if you want portability

Stick to `name`, `description`, and optionally `license`, `compatibility` and `metadata`. Tool-specific fields can make another tool reject the upload.
