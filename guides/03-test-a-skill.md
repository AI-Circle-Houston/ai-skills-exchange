# Test a skill on fresh work

A skill that only works in the chat where you built it isn't tested. Test it the way someone else would use it.

## The test

1. Open a **fresh chat** (or a new session in a coding tool).
2. Give it a **new input**, not the one you built with.
3. Ask in your own words. **Don't name the skill.**

Then check:

- [ ] **Did the tool select it?** Look for a skill-use indicator, if your tool shows one. No indicator means selection is unconfirmed; judge the output.
- [ ] **Did it follow the method?** Find your exception in the output.
- [ ] **Would you accept the result?** Compare it with your acceptance check.
- [ ] **Stretch:** ask for something related but outside its scope. Did the tool leave the skill alone?

## Coding tools: add a missing-input test

Run the task twice in fresh sessions:

| Test | What to look for |
|---|---|
| Complete request | It picks the skill, does the work, and runs the check |
| One required input removed | It stops and asks instead of guessing |

## If it didn't work

| What happened | Fix |
|---|---|
| The tool didn't use the skill | Call it directly to test the method. If the method works, rewrite the **description** in the words people actually use. |
| It used the skill, but the result is wrong | Revise the **steps** or add an example in `references/`. Retry on the same input. |
| It used the skill when it shouldn't have | Narrow the description. Say when **not** to use it. |
| It guessed instead of asking | Make the missing-input rule explicit: "If X is missing, ask for it. Don't guess." |

## Test across tools

The real proof is portability. Build in one tool, then upload the same skill to another and run the same input. In the Week 32 session we built in Claude, ran it in ChatGPT, then did the same from Claude Code to Codex.
