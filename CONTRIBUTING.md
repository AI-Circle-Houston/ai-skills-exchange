# Contributing

This repo is for the AI Circle Houston community. Contributions are welcome from anyone.

## Share a skill

### The easy way: open an issue

Use the [Submit a skill](https://github.com/AI-Circle-Houston/ai-skills-exchange/issues/new?template=submit-a-skill.yml) form. Paste your SKILL.md, say what it's for and where you tested it. A maintainer adds it to `community/skills/` with credit.

### The GitHub way: open a pull request

1. Fork the repo.
2. Copy [`templates/skill-template`](templates/skill-template/) to `community/skills/<your-skill-name>/`.
3. Write your `SKILL.md`. The folder name and `name:` must match.
4. Run the checks:
   ```bash
   python3 scripts/validate_skills.py community/skills/<your-skill-name>
   python3 scripts/package_skill.py community/skills/<your-skill-name>
   ```
   The second command writes `downloads/<your-skill-name>.zip`. Commit it too.
5. Add a row to the table in [`community/README.md`](community/README.md).
6. Open a pull request. The template has a short checklist.

## What makes a good submission

- **A real task you repeat.** Not a demo of what AI can do.
- **A description in the words people use** to ask for the task.
- **One exception rule**: what to do when the usual input is missing or odd.
- **One check**: how you'd know the output is good.
- **Tested in a fresh chat** without naming the skill.

## What we won't merge

- Skills with secrets, private data or real customer names.
- Scripts that download and run code from the internet, or send data somewhere without saying so.
- Skills that exist mainly to promote a product.

## Recommend someone else's skill

Use the [Recommend a skill](https://github.com/AI-Circle-Houston/ai-skills-exchange/issues/new?template=recommend-a-skill.yml) form. Good picks go into [popular-skills.md](popular-skills.md).

## Fix a guide

If a menu moved or a link broke, open a pull request or an issue. Tool interfaces change often, so this matters.
