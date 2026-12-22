# Golden rules

One house standard for every piece of work, old or new. Eight short skills that Claude Code
loads by itself when the task matches. They make code, documents, screens and slides come
out the same way every time, whoever asks and whichever project it is.

## The eight skills

| Skill | Loads when you | The rule in one line |
|---|---|---|
| `dev-cycle` | start any coding task | Size it, plan, build small, prove, update the code map, record |
| `python-style` | touch a `.py` file | Functions under 50 lines, full names, one idea per line, reuse first |
| `test-standard` | write tests or fix a bug | See the test fail first; test behaviour; real code over fakes |
| `debug` | meet a bug or a failing test | No fix before the cause is known; one change at a time |
| `frontend-standard` | touch a screen or a style | Project tokens and components; four states; accessibility checked |
| `docs-standard` | write any document | Pick the kind, use its template, short plain sentences |
| `ship-standard` | commit, deploy or release | Small changes, CI is the judge, no secrets, rollback written down |
| `deck-standard` | make a presentation | Titles tell the story; one idea per slide; one theme |

Only the one-line description of each skill is loaded at the start of a session.
The full text of a skill loads when it is needed.

## The standard tools

The plugin also brings the MCP servers we use everywhere, so every project gets the same ones.

| Tool | What it is for | Needs |
|---|---|---|
| `chrome-devtools` | Check a page as a first-time visitor: screenshots at each width, console, network, a speed trace, a slow network | Node 20.19 or later |

A tool is either standard for every project, here, or added for one task and removed after.
It is never set up in one project only. Each version is pinned; raise it here, for all projects at once.

## Install

You need access to this repository with your normal git sign-in.

In Claude Code, type:

```
/plugin marketplace add hemantsadhwani/golden-rules
/plugin install golden-rules@golden-rules
/reload-plugins
```

In VS Code, type `/plugins`, add the repository under Marketplaces, then install from Plugins.

To get later changes:

```
/plugin marketplace update golden-rules
```

## Use

You do not have to call anything. Start a task and the matching skill loads.
To call one by name, type for example `/golden-rules:dev-cycle`.

A small exercise still follows the cycle; the plan is just three to five lines.

## The code map

`dev-cycle` ships a script that reads a Python project and writes `docs/CODEMAP.md`:
every module, its size, what it is and what it uses. It needs only Python, no packages.

```
python plugins/golden-rules/skills/dev-cycle/scripts/code_map.py <project>                   # write the map
python plugins/golden-rules/skills/dev-cycle/scripts/code_map.py <project> --write-baseline  # accept today's sizes, once
python plugins/golden-rules/skills/dev-cycle/scripts/code_map.py <project> --check           # fail if anything got worse
```

The check fails when a function passes 50 lines or a module passes 400 lines, or when
something already over the limit grew. Old code may shrink, never grow.

## Make the rules binding

A skill is advice that Claude follows. Two checks make the rules hold even when nobody is looking:

1. Copy `plugins/golden-rules/skills/python-style/ruff-rules.toml` into the project as `ruff.toml`.
2. Run `ruff check .` and the code map `--check` in CI, on every push.

## Change a rule

The rules are ours, so they can change. Change the skill file, say why in the commit message,
and push. Do not work around a rule in one project; fix the rule for all of them.

## Where the ideas come from

The text here is our own. The ideas were taken from reading these public projects:

- Plan before code, test first, cause before fix, proof before "done": `obra/superpowers`
- Ask all open questions in one round, each with a recommended answer: `mattpocock/skills`
- Least code, change only what was asked: the Karpathy rules (`forrestchang/andrej-karpathy-skills`)
- Spec and decision-page habits, review size, release checks: `addyosmani/agent-skills`
- Terraform rules: `antonbabenko/terraform-skill`
- Workflow safety checks: `trailofbits/skills`
- Delivery check for screens: `nextlevelbuilder/ui-ux-pro-max-skill`
