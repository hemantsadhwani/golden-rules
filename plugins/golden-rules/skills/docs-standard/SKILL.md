---
name: docs-standard
description: House rules for written work so every document has the same shape and plain wording: research notes, plans, decision pages (ADRs), READMEs, runbooks and explainer pages. Use when writing or changing any document, or when a code change makes a document out of date.
---

# Documents

Every document answers one question for one reader. Pick the kind first; the kind gives the shape.

## The kinds

| Kind | Answers | Lives in | Template |
|---|---|---|---|
| Research note | What did we find out, and what follows? | `docs/research/` | [research.md](templates/research.md) |
| Plan | What will we build, and how will we prove it? | `docs/plans/` | [plan.md](templates/plan.md) |
| Decision page (ADR) | What did we choose, and why not the other way? | `docs/adr/` | [adr.md](templates/adr.md) |
| README | What is this, and how do I run it? | project root | [readme.md](templates/readme.md) |
| Runbook | What do I do when X happens? | `docs/runbooks/` | Steps to type, in order |
| Explainer page | How does this idea work? | where the course or site keeps pages | One idea per page |

Name files `YYYY-MM-DD-<short-name>.md` for research and plans, and `NNNN-<short-name>.md` for decisions.

## Wording

1. **Short sentences.** Aim for under 15 words. One idea each.
2. **Plain words.** Every special term is explained once, in one line, where it first appears.
3. **The answer first.** The first lines say the conclusion. Detail follows.
4. **A picture before the bullets** when the subject has parts and arrows. Four to eight boxes.
5. **Numbers are exact and have a source.** "43 seconds on the live system", not "fast".
6. **No claim without proof.** If it was not run, write "not run yet".
7. **Nothing true is lost.** Exact rules and measured numbers go in a folded part at the end.

## Rules

8. **Docs change with the code.** A change that makes a document wrong fixes the document in the same change.
9. **A decision page is for a choice that is costly to undo.** Small choices stay in the plan.
10. **Never delete an old decision.** Write a new one and mark the old one "replaced by NNNN".
11. **Use the project's own words.** If the code says "review", the document does not say "audit".
12. **A plan or a research note holds no file-by-file code.** It says what and why; the code says how.
13. **Ideas for later go under "Not now"**, so they stop leaking into the current work.
14. **One home per fact.** Link to it from other pages; do not repeat it.

## Check before saving

- Can a newcomer read the top part in two minutes?
- Is every special term explained?
- Does each claim have a file, a command or a measured number behind it?
- Is anything in another document now out of date?
