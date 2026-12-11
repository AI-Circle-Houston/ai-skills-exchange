# Notes for agents maintaining this repo

This repo is AI Circle Houston's playbook and exchange for AI skills. Most readers are not developers. Write plainly.

## Layout

- `examples/<name>/SKILL.md`: maintained example skills.
- `community/skills/<name>/SKILL.md`: skills submitted by the community.
- `downloads/<name>.zip`: one ZIP per skill, generated. Never edit by hand.
- `guides/`: how-to docs. `guides/tools/` has one page per tool.
- `handout/index.html`: the Week 32 interactive handout, served by GitHub Pages.

## Adding a skill submitted through an issue

1. Create `community/skills/<name>/SKILL.md` from the issue's SKILL.md. Keep the author's wording.
2. Fix only what the checks require: `name` matches the folder, description under 200 characters.
3. Remove anything that looks like a secret, personal data or a real customer name, and say so in the PR.
4. Run `python3 scripts/validate_skills.py` and `python3 scripts/package_skill.py --all`.
5. Add a row to the table in `community/README.md`, crediting the submitter as they asked.
6. Open a PR that says `Closes #<issue>`.

## Rules

- Every skill: description says what it does and when to use it; a missing-input rule; a check.
- No em dashes in prose.
- Tool menus change. When editing a tool guide, link the official doc and don't state plan availability from memory.
