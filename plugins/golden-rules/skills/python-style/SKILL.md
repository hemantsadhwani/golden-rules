---
name: python-style
description: House rules for Python that a person can read at first sight: small functions, full names, one idea per line, reuse before writing, one place each for settings, logging and clients. Use whenever writing, changing or reviewing Python code.
paths:
  - "**/*.py"
---

# Python a person can read

Code is read far more often than it is written. Write for the reader who opens this file
in six months and has two minutes. Clever, dense code costs that reader time on every visit.

## The limits

| What | Limit | Why |
|---|---|---|
| Function | 50 lines | It fits on one screen |
| Module | 400 lines | One file, one subject |
| Parameters | 5 | More means a missing object |
| Nesting | 3 levels | Deeper code hides the main path |
| Branches in a function | 10 | More means two functions |

Old code over a limit may shrink but never grow. New code stays under.
The ruff settings that enforce this are in [ruff-rules.toml](ruff-rules.toml).

## Shape

1. **One function, one job.** If the name needs "and", split it.
2. **Functions live at the top level of a module.** Do not define routes, handlers or
   helpers inside another function. Nested functions share hidden state and cannot be tested alone.
3. **The main path reads top to bottom.** Return early on the odd cases, then do the work.
4. **A module has one subject.** When it passes 400 lines, split by subject, not by size.

## Names

5. **Full words.** `candidate`, `table_graph`, `filter_column`; not `cand`, `tg`, `fc`.
   One-letter names are for `i` and `j` in a short loop only.
6. **A name says what the thing is.** A function name says what it returns or does.
7. **No tuple as a record.** If code reads `best[2]`, make a dataclass and write `best.name`.

## One idea per line

8. **A comprehension has one `for` and at most one `if`.** Anything more becomes a loop or a named helper.
9. **No conditional inside a conditional.** `a if x else b if y else c` becomes `if / elif / else`.
10. **No assignment inside an expression.** Do not use `:=` inside a comprehension or generator.
11. **One assignment per line** unless the values belong together, such as `x, y = point`.

Before and after examples of rules 2 and 7 to 11 are in [examples.md](examples.md).

## Reuse before writing

12. **Look first.** Check the shared library and `docs/CODEMAP.md` before writing a helper.
13. **Twice means shared.** When a second place needs the same helper, move it to the shared
    library and import it from both.
14. **Never copy a file between projects.** A copy drifts, and then there are two bugs.

## One place for each thing

15. **Settings.** Read environment variables in one settings module. Other code takes values as arguments.
16. **Logging.** Use `logging`, or the project's log writer. `print` is for command-line entry points only.
17. **Clients.** Create cloud and HTTP clients in one factory, not inline where they are used.
18. **Retries.** Use the shared retry helper. Do not hand-write a backoff loop.

## Errors, types, comments

19. **Catch the exception you expect.** `except Exception` needs a logged reason or a re-raise.
20. **Type every public function.** One docstring line says what it returns.
21. **A comment says why.** The code already says what.
22. **No `# noqa` or `# type: ignore` without the reason on the same line.**

## Keep it small

23. **Write the least code that solves the task.** No options nobody asked for, no base class for one subclass.
24. **Change only the lines the task needs.** Match the style around them. Do not reformat nearby code.
25. **If 200 lines could be 50, rewrite before showing it.**

## Before finishing

- Does every new function fit on one screen?
- Would a newcomer understand each name without opening another file?
- Is any helper here already in the shared library?
- Do `ruff check` and the code map check pass?
