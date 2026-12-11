# Gemini (app and web)

Official guides: [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919) · [Google blog: skills in Gemini](https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/) · [Workspace admin timeline](https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/about-the-transition-to-skills)

## Gems are becoming skills

| Account | What happens |
|---|---|
| Personal (18+) | Gems became read-only and moved to skills on **November 17, 2026**. Gems are **removed on December 17, 2026**. |
| Workspace business, enterprise, non-profit | March 2027 |
| Workspace education | June 2027 |

Google migrates remaining Gems to draft skills automatically. Files that don't transfer must be downloaded by hand before your Gems go away. Check the official page for your account type; dates can shift.

## Create one

1. Go to [gemini.google.com](https://gemini.google.com).
2. In the sidebar, click **Customize**, then **Skills**. (If you don't see Customize, click **More** first.)
3. Click **Create**, then **Create manually**.
4. Enter a name, description and instructions, then click **Create**.

Or paste the prompt from [Write your first skill](../02-write-your-first-skill.md) into a chat and ask Gemini to turn it into a skill.

## Upload one from another tool

1. Unzip the skill. You need a **folder** whose name matches the skill name, lowercase with hyphens (for example `weekly-recap`).
2. On the Skills page, upload the folder.

Uploading is available on the Gemini web app and the Mac app. Archives like `.zip` aren't a supported file type inside a skill.

## Download one

Next to a skill, **More options → Download** gives you a ZIP containing `SKILL.md`. That file works in the other tools in this repo.

## Use it

Type `/` and the skill name in any chat. (Google says this will change to `@`.) Gemini can also apply a skill automatically when it fits.

## Limits worth knowing

- Up to 100 MB of files per skill, and up to 100 active skills.
- Most Gem-only tools (Canvas, Deep Research, video and music creation, Guided Learning) don't work inside skills. Connected apps like Workspace do.
- Skills don't sync between the Gemini app and Workspace apps.

## Moving a Gem by hand

A Gem's instructions map straight onto a skill:

| Gem | Skill |
|---|---|
| Name | `name` (lowercase, hyphens) |
| What it's for | `description`: what it does and when to use it |
| Instructions | The body of `SKILL.md` |
| Knowledge files | Files in the skill folder, referenced from `SKILL.md` |

Rewrite the description in the words you'd use to ask for the task. A Gem was a separate chatbot you opened on purpose; a skill gets picked up in any chat, so the description has to trigger it.
