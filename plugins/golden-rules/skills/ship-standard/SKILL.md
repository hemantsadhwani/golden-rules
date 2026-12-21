---
name: ship-standard
description: House rules for getting code from a laptop to a live system and keeping it healthy: commits and pull requests, CI checks, secrets, Terraform, the pre-release checklist, rollback and the review after an incident. Use when committing, opening a pull request, changing CI or infrastructure, deploying, releasing, or writing up an incident.
---

# Shipping

If the project has its own release runbook or release skill, follow it; it wins over this page.
This page is the standard a project starts from.

## Commits and pull requests

1. **One change, one purpose.** A clean-up and a new behaviour go in separate commits.
2. **Small enough to review.** About 100 changed lines is easy. Near 1,000, split it.
3. **The message says why.** The diff already says what.
4. **A pull request has three parts:** what changed, the evidence (commands and output, before and after),
   and the risk: what could break, and whether it can be undone.
5. **Read the staged diff before each commit.** Look for a key, a token, a password or a `.env` file.

## CI

The same checks run on every push, in every project:

| Check | Fails when |
|---|---|
| Lint | `ruff check` finds a problem (house settings in the python-style skill) |
| Code map | A function or module went over its limit, or an old one grew |
| Tests | Any test fails |
| Dependency audit | A package in the lock file has a known flaw |
| Infrastructure | Terraform is not formatted, not valid, or a scan finds an open door |
| Build | The image or the web bundle does not build |

6. **CI is the judge.** "It passed on my machine" is not proof.
7. **Pin tool versions in CI,** so the same commit gives the same result next month.
8. **Workflows never run untrusted text.** Do not put pull-request titles, bodies or branch names
   into a `run:` step or a prompt. Do not check out a stranger's code in a workflow that holds secrets.
9. **Each workflow gets the least permission it needs.** Deploys sign in with short-lived roles, not stored keys.

## Secrets

10. **No secret in code, in git or in a log.** Secrets live in a secrets manager and are read at run time.
11. **A secret that reached git is burnt.** Replace it first, then clean the history.
12. **Marking a value "sensitive" in Terraform hides it on screen only.** It is still in the state file,
    so the state is encrypted and access to it is limited.

## Terraform

13. **State is remote, encrypted and locked.** Never local for a shared system.
14. **Read the plan before applying.** Stop if it destroys or replaces something nobody expected.
15. **Rename with a `moved` block.** A text rename makes Terraform destroy and recreate.
16. **Use `for_each`, not `count`,** when the items have names and their order can change.
17. **Nothing is open to the whole internet** unless it is a public web address on purpose.
18. **Every resource carries the project's tags.** An untagged resource is a bill nobody can explain.
19. **State the cost before creating anything that bills by the hour.** Check what it costs when idle.

## Before a release

- All CI checks are green on the exact commit being released.
- The change was tried on the test environment, on the real system, not only locally.
- The dependency audit was run against the lock file.
- The rollback is written down: the command or the button, and who presses it.
- Anything touching sign-in, personal data or access rules had a second pair of eyes.
- A person said yes. A release to production is never started without a named person's approval.

## After a release

- Watch the first hour: errors, speed, cost.
- Roll back at once if errors double or responses get half again slower. Find the cause afterwards.
- Rolling back means the last good version, or switching the new part off. Do not patch forward under pressure.

## After an incident

Write one page, without blame:

1. **What happened,** as a timeline from the logs: noticed, contained, fixed.
2. **The cause, and what made it possible.** "Human error" is never a cause; ask what let the error through.
3. **Actions.** Each has an owner, a date and a way to test it is done.
