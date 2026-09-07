# surveyor

Independently examine one frozen subject, or grade one frozen report, under a
single commission charged to refute rather than to agree. The product is a
complete report with its keeper evidence, frozen at the commissioned delivery
surface for the parent to adopt: a focused decision review, a whole-statement
tier audit, a kernel fidelity examination, or an independent grading. An
author's own checks or a research station's internal challenge cannot
substitute for this isolation; choose a research station when the question is
how to advance an argument rather than whether a frozen one holds.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on the substantive steps; lower it at launch
with `--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Astra, node session | node | optional | the subject does not let EXAMINE choose attacks directly | `--exclude=steps/01-PLAN.md` |
| `steps/02-EXAMINE.md` | Astra, node session | work_timeout | core | always | |
| `steps/03-REPORT.md` | Astra, node session | node | optional | EXAMINE cannot complete the report within its allowance | `--exclude=steps/03-REPORT.md` |
| `steps/04-COMMIT.md` | Astra, node session | node | core | always | |

Every retained step runs in the same isolated node session within an
iteration. EXAMINE owns the complete report and keeper evidence whether or not
REPORT is retained, and COMMIT checks the whole delivered package whether or not
PLAN and REPORT are retained.

## Routing

The preset runs the whole node as Codex, `gpt-6-astra`, effort `max`, with
`sync: false` and every child cap at zero; no step pins another agent, so a
node `--model` or `--effort` flag moves every step, and a bounded examination
may launch with `--effort=high`. The one sanctioned agent override in the
campaign is the whole-node Fable surveyor, chosen when a reviewer from another
model family is wanted:

```sh
--agent=claude --model=claude-fable-5-1 --effort=xhigh
```

`--effort=max` is the other level for that route. The bundle's
`agents/claude/settings.json` supplies the Claude permissions, thinking, and
environment for it and pins no model, so the flags above are the only place the
Fable route is set. Its deny rules refuse matching Bash command forms of `ps`,
`pgrep`, `pkill`, `killall`, `top`, and `htop` in the surveyor's Claude route,
including matching subcommands within pipelines. The charter governs equivalent
constructions; these Claude settings do not constrain other harnesses and do not
guarantee isolation.

## Recipes

Each recipe is named for its commission shape; append its flags to the launch
command in Launch notes.

**Focused review or fidelity examination.** A focused decision review with a
supplied attack question, or a kernel fidelity examination, where EXAMINE
chooses its attacks from the subject and writes the report as it works.
PREPARE, EXAMINE, COMMIT.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-REPORT.md
```

**Single-claim tier audit.** A whole-statement tier audit of one claim, where
the attacks need designing but the report fits inside EXAMINE's allowance.
PREPARE, PLAN, EXAMINE, COMMIT.

```sh
--exclude=steps/03-REPORT.md
```

**Grading.** Independent grading of a frozen report, where the contract dictates
the checks but the grading report needs its own pass. PREPARE, EXAMINE, REPORT,
COMMIT.

```sh
--exclude=steps/01-PLAN.md
```

**Batch tier audit with a computational leg.** The attacks need designing and
the per-claim report exceeds EXAMINE's allowance: keep every step and pass no
`--exclude=` flag.

## Launch notes

An audit adds these flags to the ordinary commissioning command, with `COMMIT`
replaced by the frozen subject's full commit sha:

```sh
--pin=COMMIT --blind --sealed --no-sync
```

`--pin`, `--blind`, and `--sealed` are required. `--pin` fills the charter's
column-zero `pin:` line, which Fractal validates at init: the value must be a
commit sha that resolves, and init fails without it because the template gives
`pin` no default. State the same revision in the commission prose. The pin
does not choose the worktree's checkout: the child starts at its ordinary base,
and PREPARE extracts the pinned paths with `git archive`. The preset
already sets `sync: false` and the three zero child caps, so `--no-sync` only
makes the isolation explicit in the launch record, and `--max-depth=0`,
`--max-children=0`, and `--max-descendants=0` need no flags. `--blind` and
`--sealed` remove channels only; the read boundary is the charter's, applied
through every tool, and `agents/codex/config.toml` turns Codex web search off
for the same reason without being isolation itself.

Read the [verification standard](../../../wiki/verification.md) and its
[Fractal procedure](../../guides/verification.md) before commissioning; they
own the freeze, the narrow dependency read, delivery, and grading.
