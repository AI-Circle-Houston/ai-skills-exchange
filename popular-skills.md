# Popular skills and where to find them

A starting map, not an endorsement. **Read any skill before you install it**, especially anything in `scripts/`. Skills can tell an agent to run code and reach the internet.

Recommend one for this list with the [Recommend a skill](https://github.com/AI-Circle-Houston/ai-skills-exchange/issues/new?template=recommend-a-skill.yml) form.

## Official collections

| Collection | What's in it | Works in |
|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's examples: Word, Excel, PowerPoint and PDF files, design, MCP server building, and `skill-creator` | Claude, Claude Code; most work anywhere |
| [openai/skills](https://github.com/openai/skills) | OpenAI's curated catalog for Codex. Install with `$skill-installer <name>` | Codex, ChatGPT |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Vercel's skills for React, Next.js and web design | Coding agents |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | GitHub's community collection of prompts, agents and skills | Copilot and other coding agents |
| [Gemini CLI skills docs](https://geminicli.com/docs/cli/skills/) | How Gemini CLI finds and runs skills | Gemini CLI |

## Community collections (coding)

| Collection | What it's for |
|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | A full development method as skills: brainstorm, plan, test-driven development, review |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Engineering skills across define, plan, build and verify |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Everyday engineering skills from a working setup |

## Directories and lists

| Where | What it is |
|---|---|
| [skills.sh](https://skills.sh) | Vercel's directory and leaderboard of skills by popularity and installs |
| [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) | Curated list of skills used by real teams |
| [agentskills.io](https://agentskills.io) | The open standard: spec, quickstart, and which tools support it |

## Install from the command line

The open-source [skills CLI](https://github.com/vercel-labs/skills) installs skills from any GitHub repo into many coding agents (needs Node.js):

```bash
npx skills add anthropics/skills --list          # see what's in a repo
npx skills add anthropics/skills --skill pdf     # install one
```

## For chat tools

Most collections above are folders on GitHub. To use one in Claude, ChatGPT or Gemini:

1. Download the skill folder (or the repo as a ZIP and pull out the folder).
2. Zip the **folder** for Claude or ChatGPT. Upload the **folder** for Gemini.
3. Follow your [tool guide](guides/tools/).

Anthropic's built-in skills (Word, Excel, PowerPoint, PDF) are already available in Claude under Customize → Skills. You don't need to upload them.
