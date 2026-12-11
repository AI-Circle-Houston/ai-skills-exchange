# AI Skills Exchange

AI Circle Houston's playbook and exchange for AI skills. Learn to turn a task you repeat into a reusable skill in Claude, ChatGPT, Gemini, Claude Code and Codex. Browse working examples, find popular skills, and share your own with the circle.

**Start here:** [Interactive handout](https://ai-circle-houston.github.io/ai-skills-exchange/handout/) · [Guides](guides/) · [Example skills](examples/) · [Popular skills](popular-skills.md) · [Submit a skill](community/)

---

## What a skill is

A prompt asks once. A skill packages a method you can apply to a fresh input.

A skill is a folder with one required file, `SKILL.md`:

```text
weekly-recap/
├── SKILL.md        required: name, description, instructions
├── references/     optional: templates, examples, policies
└── scripts/        optional: code the agent can run
```

```markdown
---
name: weekly-recap
description: Write the weekly community recap from rough session notes. Use when someone asks for this week's recap or summary post.
---

1. One line on the topic.
2. What we built, one line each.
3. Links.
4. Next week's topic.

If a link or next week's topic is missing, write [NEED: what is missing]. Never guess.
Check: readable on a phone, every link works.
```

The same `SKILL.md` format works in Claude, ChatGPT, Gemini, Claude Code, Codex and Gemini CLI. It's an [open standard](https://agentskills.io/specification), so you write a skill once and carry it between tools.

## Build your first skill in four steps

1. **Pick a task you repeat.** Something you do often enough to know a good result when you see one.
2. **Write down five things:** the task, the input, your method, the exception you always have to explain, and what you check first.
3. **Give it to the skill creator** in your tool (prompt in [guides/02-write-your-first-skill.md](guides/02-write-your-first-skill.md)).
4. **Test it on fresh work** in a new chat, without naming the skill. ([How to test](guides/03-test-a-skill.md))

## Where skills live in each tool

| Tool | Create | Where it's stored | Use it |
|---|---|---|---|
| [Claude](guides/tools/claude.md) | Ask Claude, or Customize → Skills | Upload a ZIP of the skill folder | Automatic, or `/` in some surfaces |
| [ChatGPT](guides/tools/chatgpt.md) | Plugins → Skills → Create | Upload from your computer | Automatic, or `@` to pick one |
| [Gemini](guides/tools/gemini.md) | Customize → Skills → Create | Upload the skill folder (web, Mac) | Automatic, or `/` then the name |
| [Claude Code](guides/tools/claude-code.md) | `/skill-creator` | `.claude/skills/<name>/` | `/<name>` or automatic |
| [Codex](guides/tools/codex.md) | `$skill-creator` | `.agents/skills/<name>/` | `$<name>` or automatic |
| [Gemini CLI](guides/tools/gemini-cli.md) | Ask for a new skill | `.gemini/skills/<name>/` or `.agents/skills/<name>/` | Automatic, `/skills` to list |

Menus move often. Each tool guide links to the official docs.

**Gemini users:** Gems are being replaced by skills. For personal accounts, Gems became read-only on November 17, 2026 and are removed on December 17, 2026. See [guides/tools/gemini.md](guides/tools/gemini.md).

## What's in this repo

| Folder | What's there |
|---|---|
| [`handout/`](handout/) | The Week 32 interactive handout. Fill in your task and it writes your prompts. |
| [`guides/`](guides/) | How skills work, how to write and test one, and a guide per tool. |
| [`examples/`](examples/) | Ready-to-use skills for business and coding work. Each has a ZIP in [`downloads/`](downloads/). |
| [`templates/`](templates/) | A blank skill to copy. |
| [`popular-skills.md`](popular-skills.md) | Where to find well-known skills and skill collections. |
| [`community/`](community/) | Skills shared by the circle, and how to add yours. |
| [`sessions/`](sessions/) | Session notes, starting with Week 32. |

## Share a skill with the circle

Two ways, whichever is easier:

- **No GitHub experience:** open a [Submit a skill issue](https://github.com/AI-Circle-Houston/ai-skills-exchange/issues/new?template=submit-a-skill.yml) and paste your SKILL.md. A maintainer adds it.
- **Comfortable with GitHub:** add a folder under `community/skills/` and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

Recommending someone else's skill? Use the [Recommend a skill](https://github.com/AI-Circle-Houston/ai-skills-exchange/issues/new?template=recommend-a-skill.yml) form.

## Before you install anyone's skill

A skill can contain instructions and code that an agent will follow. Read the `SKILL.md` and anything in `scripts/` before you install it, the same way you'd read a script before running it. Don't put passwords, API keys or private data in a skill you share.

---

Made by [AI Circle Houston](https://github.com/AI-Circle-Houston), a weekly meetup at the Ion for people building with AI. Licensed under [MIT](LICENSE).
