---
name: changelog-from-commits
description: Write release notes or a changelog entry from git commits since the last tag. Use when asked for release notes, a changelog, or what changed since the last release.
---

# Changelog from commits

## Input
A git repository. Optional: the previous tag or version to compare from.

## Steps
1. Find the last tag: `git describe --tags --abbrev=0`. If there is none, ask which commit to start from.
2. List commits since then: `git log <tag>..HEAD --oneline --no-merges`.
3. Group them under **Added**, **Changed**, **Fixed**, **Removed**. Skip chores, formatting and CI-only commits.
4. Rewrite each line for a user, not a developer: what they can now do or what stopped breaking.
5. Put breaking changes first, under **Breaking**, with what users must do.

## Rules
- One line per change. Merge commits that describe the same change.
- Don't invent changes. If a commit message is unclear, list it under **Unclear** for a person to check.

## Check before you finish
- Every included line maps to at least one commit.
- Anything breaking says what the user has to do.
