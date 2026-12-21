---
name: dev-cycle
description: The working cycle for any coding task, from a ten-line exercise to a feature: size it, plan before code, build in small steps, prove it works, update the code map, record what changed. Use at the start of every task that writes or changes code, including study exercises and small fixes.
---

# The dev cycle

Six steps, the same every time. Only their size changes with the task.
The cycle exists because the usual failure is not bad code. It is code built on a wrong guess.

## Step 0. Size the task

| Size | What it is | Plan | Record |
|---|---|---|---|
| Exercise | One file, one idea, under an hour | 3 to 5 lines in the chat | 3 lines in the chat |
| Feature | Several files, or a new module | A plan file, approved before code | Plan file updated, docs updated |
| Risky | Touches production, data, sign-in, money, infrastructure or a public interface | A plan file plus a decision page | The same, plus a rollback line |

Say the size out loud before starting. If unsure between two sizes, take the larger.

## Step 1. Understand

- Read `docs/CODEMAP.md` and the code near the change before asking anything.
- Facts come from the code. Decisions come from the person.
- Ask every open question in one numbered round. Give a recommended answer with each one.
- State each assumption in one line. Never fill a gap silently.
- If the request can be read two ways, show both. Do not pick one quietly.

## Step 2. Plan

A plan answers five things. For an exercise, one line each is enough.

1. **Goal.** One sentence: what will be true when this is done.
2. **Changes.** The files to add or change.
3. **Reuse.** The existing function or module this builds on. If nothing fits, say "nothing fits".
4. **Proof.** The exact command that will show it works.
5. **Out of scope.** What this task will not touch.

Rules for plans:

- No placeholder lines such as "handle edge cases" or "to be decided".
- For a feature, save the plan as `docs/plans/YYYY-MM-DD-<name>.md` (template in the docs-standard skill).
- For a feature or a risky task, stop here and wait for a yes. Building includes installing packages.
- For an exercise, show the plan and carry on.

## Step 3. Build

- One small step at a time. Each step ends with something that can be run.
- Where there is one right answer, write the test first (test-standard skill).
- Write the least code that reaches the goal. No extra options, no handling for cases that cannot happen.
- Change only what the task needs. If you see an unrelated problem, mention it; do not fix it.
- Keep a clean-up of old code separate from new behaviour. Do one, then the other.

## Step 4. Prove

- Run the proof command now, in full. Read the output and the exit code.
- Claim only what the output shows. A passing linter does not prove the tests pass.
- Do not write "should work" or "probably". Either it ran, or say "not run yet".
- Say where it ran: a laptop, CI, or the deployed system.

## Step 5. Update the code map

Run the map script after the code changes:

```
python "${CLAUDE_SKILL_DIR}/scripts/code_map.py" <project root> --check
```

- It rewrites `docs/CODEMAP.md`: every module, its size, what it is and what it uses.
- With `--check` it fails when a function passes 50 lines or a module passes 400 lines, or when an old offender grew.
- If it fails, split the function before finishing. Do not raise the limit.
- A project that starts with long functions runs `--write-baseline` once. After that they may shrink, never grow.

## Step 6. Record

Three lines, in the chat for an exercise, in the plan file for a feature:

- **What changed.** In plain words.
- **Why.** The reason, not a repeat of the change.
- **Proof.** The command and its result.

For a feature, update the README or decision page in the same change (docs-standard skill).

## When this does not apply

Questions, reading and explaining code, and one-word fixes such as a typo.
