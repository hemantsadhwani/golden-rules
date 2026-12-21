---
name: debug
description: How to fix a bug, a failing test or behaviour nobody expected: reproduce it, find the cause, change one thing, prove the fix. Use before proposing any fix, and at once when a first fix did not work.
---

# Debugging

The rule: no fix before the cause is known. A guess that works by luck leaves the bug in place
and adds a second change nobody understands.

## The four steps

### 1. Reproduce

- Read the whole error, top to bottom. The useful line is often not the last one.
- Find the smallest command that shows the problem every time.
- If it cannot be reproduced, say so. Add logging and gather facts; do not guess.

### 2. Find the cause

- Ask what changed last: the code, the data, a setting, a package version.
- Follow the wrong value backwards to the first place it is wrong.
- Find something similar that works. List every difference between the two.
- When several parts are involved, check the value at each boundary to see where it breaks.

### 3. One guess, one change

- Write the guess in one sentence: "It fails because X."
- Test it with the smallest change possible.
- If the guess was wrong, undo the change before trying the next one. Never stack changes.

### 4. Fix and prove

- Write a test that fails because of the bug (test-standard skill).
- Make one fix, at the cause, not where the symptom showed.
- Run the test and the whole suite. Show the output.

## When to stop

After three fixes that did not work, stop. The design is probably wrong, not the line.
Say what was tried and what was learned, and decide the next step with the person.

## Warning signs

- "Let me try this and see."
- Changing two things at once.
- A fix that makes the error go away without explaining it.
- Adding a retry, a sleep or a wider `except` to hide a failure.
- Proposing a fix before running the code.
