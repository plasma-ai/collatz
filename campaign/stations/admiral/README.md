# admiral

Own a commissioned research program: its strategy, exact contribution
interfaces, contributor obligations, and combined mathematical result. The
admiral does decisive mathematics itself and resolves contributors' questions
as part of that responsibility. Choose it when directing and reconciling the
program is the main assignment, including a childless program decision or
interface repair. Use crew for one sustained attack, including its supporting
probes, and scout for a research direction or source investigation. Child count
does not determine the role or grant authority.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on WORK, INTEGRATE, and RESOLVE; adjust it
under the commission, for example with `--set 'work_timeout="4h"'`. Name the
combined target, its scope, contributor interfaces and obligations, reachable
inputs, actual authority and resources, and completion condition.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable max, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-WORK.md` | Astra, node session | work_timeout | core | always | |
| `steps/03-MANAGE.md` | Astra, node session | node | core | always | |
| `steps/04-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Opus 5.5 max, Claude session | node | optional | the commission names a consequential inference or fidelity concern worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is kept for that concern | `--exclude=steps/06-RESOLVE.md` |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

PREPARE, WORK, MANAGE, and COMMIT are core. Keep CHALLENGE and RESOLVE together
or exclude both. WORK owns PLAN's advice, early intake, the mathematical work
and its interpretation; MANAGE follows WORK at the node ceiling and owns the
children's commissions, launch, census, supervision, and dispositions, and
answers contributors' questions; INTEGRATE owns eligible later returns, so
advice or intake alone does not require RESOLVE. INTEGRATE selects only returns
settled and committed at its start and ends promptly when none is eligible.
Unfinished composition and later arrivals need an explicit next owner.

The node ceiling is the preset `step_timeout = "2h"` or its launch override
`--step-timeout`; substantive step frontmatter uses `work_timeout` instead.
At the defaults, the core sums to 2 + 6 + 2 + 2 = **12h** and the full superset
to 2 + 2 + 6 + 2 + 6 + 2 + 6 + 2 = **28h**. These are possible ceiling sums, not
expected runtimes; run and iteration limits still cap them. Size the actual
commission for its retained steps, resources, and delivery work.

## Routing

The node preset is Codex, `gpt-6-astra`, `max`, continuous, `sync: false`,
with zero child ceilings until the authorized launch flags raise them. PLAN
pins `agent: claude`, `model: claude-fable-5-1`, and `effort: max`, and
CHALLENGE pins `agent: claude`, `model: claude-opus-5-5`, and `effort: max`, in
their frontmatter. The pinned Claude steps share one continuous Claude session
per iteration: the harness passes the model on every launch and resumes the
session for continuous steps, so the model switches per step. Astra owns the
substantive work in its separate node session. Never override
the node agent: `--agent=claude` would run the owner steps on Claude and merge
owner and adviser into one session. A bounded node may launch with
`--effort=high`, which changes only the Astra steps; a node `--model` override
likewise leaves the pinned steps unchanged.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

Each recipe names a commission shape and lists the exact flags appended to the
authorized `fractal node init` command. Child grants below permit at most two
direct leaf children, with disjoint products and resources for supervision,
intake, and delivery explicitly supplied by the commission.

**Fleet with an open route choice.** The program's decomposition remains open,
two children are authorized, and the commission names a consequential concern:
whether the proposed implication joining their products reaches the combined
target under compatible hypotheses. PLAN advises on the next work; CHALLENGE
tests that interface and RESOLVE acts on its findings. Every keep test holds;
there are no exclusion flags. PREPARE, PLAN, WORK, MANAGE, INTEGRATE,
CHALLENGE, RESOLVE, COMMIT; default ceiling sum **28h**
(2 + 2 + 6 + 2 + 6 + 2 + 6 + 2).

```sh
--max-depth=1 --max-children=2 --max-descendants=2
```

**Fleet with open strategy and no named concern.** Two children are authorized,
but the next useful allocation of work across the program's interfaces is
unclear, so PLAN advises. No consequential concern calls for CHALLENGE.
PREPARE, PLAN, WORK, MANAGE, INTEGRATE, COMMIT; default ceiling sum **20h**
(2 + 2 + 6 + 2 + 6 + 2).

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Fleet with a settled route.** Two children are authorized, the next useful
move is clear, and no consequential concern is named. WORK owns the program's
mathematics and early intake; MANAGE commissions and supervises the children;
INTEGRATE composes eligible later returns. PREPARE, WORK, MANAGE, INTEGRATE,
COMMIT; default ceiling sum **18h** (2 + 6 + 2 + 6 + 2).

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Parallel exploration of several ideas.** The program has several ideas to
explore at once before it commits to one, and the commission explicitly grants
one leaf child per idea, with disjoint products and intake resources; the next
move is clear, and no consequential concern is named. WORK names one idea per
child; MANAGE launches one child per idea for a single iteration, each with
`--max-iters=1` and a small `--max-cost`, and disposes each as ended by design,
account taken, never a re-arm; INTEGRATE takes the accounts and the admiral
chooses the route. Each child keeps only PREPARE, WORK, and COMMIT, and its
acceptance test is a short written account of what the idea gives, its
evidence, and the next discriminating question, not a landing. PREPARE, WORK,
MANAGE, INTEGRATE, COMMIT; default ceiling sum **18h** (2 + 6 + 2 + 6 + 2). For
N ideas the grant is `--max-depth=1 --max-children=N --max-descendants=N`, N
within the two-child maximum above; the flags below grant two:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Childless strategic decision.** The commission assigns the program's combined
strategy and interfaces across supplied contributions; it permits no children
and has no pending returns. Which decomposition preserves the combined target
remains open, so PLAN advises. The named consequential concern is whether a
proposed shared premise supports both contributions without changing their
hypotheses. CHALLENGE tests that composition and RESOLVE follows through.
MANAGE stays as core and answers contributors' questions. PREPARE, PLAN, WORK,
MANAGE, CHALLENGE, RESOLVE, COMMIT; default ceiling sum **22h**
(2 + 2 + 6 + 2 + 2 + 6 + 2). Program responsibility is the reason for admiral
here.

```sh
--exclude=steps/04-INTEGRATE.md
```

**Childless interface repair.** The commission assigns repair of the interface
between supplied program contributions and reconciliation of the combined
argument and contributor obligations. The next move is clear; there are no
children, pending returns, or named concern. PREPARE, WORK, MANAGE, COMMIT;
default ceiling sum **12h** (2 + 6 + 2 + 2). An ordinary bounded lemma repair
belongs with crew; this assignment owns the program's integrated result.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

## Launch notes

A fresh node worktree has no `lean/.lake`. `scripts/setup.sh` fetches the
mathlib cache when no compiled root object is present, which can take a long
time before the first step; set `clone_dirs=lean/.lake` on the root node so
children start with the cache in place. The commit hook's Lean leg fails fast on
a cold cache: `lean/scripts/gate.sh` refuses before any build rather than
compiling mathlib.
