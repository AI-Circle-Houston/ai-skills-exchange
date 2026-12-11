# Claude (claude.ai, desktop, mobile)

Official guides: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)

## Turn skills on

Skills need code execution. Look in **Settings → Capabilities** for code execution and file creation, then open **Customize → Skills** to see Anthropic's example skills and your own.

On Team and Enterprise plans, an owner may need to enable skills for the organization first.

## Create one

**Ask Claude.** Claude has a built-in skill creator. Paste the prompt from [Write your first skill](../02-write-your-first-skill.md) and ask it to package the result as a downloadable ZIP.

**Upload one.** Customize → Skills → add → upload a ZIP.

The ZIP must contain the skill **folder**, not just the file:

```text
weekly-recap.zip
└── weekly-recap/
    └── SKILL.md
```

If `SKILL.md` sits at the top of the ZIP, Claude won't recognize it. Use the ready-made ZIPs in [`downloads/`](../../downloads/), or run `python3 scripts/package_skill.py <folder>`.

**Limit:** Claude.ai allows descriptions up to **200 characters**.

## Use it

Ask for the task in your own words. Claude picks the skill when your request matches its description.

## Share it

Custom skills are private to your account. On Team and Enterprise plans you can share a skill from Customize → Skills, or an owner can provision skills for everyone.

## Same skill in Claude Code

Skills you add on claude.ai can sync to Claude Code. See [Claude Code](claude-code.md).
