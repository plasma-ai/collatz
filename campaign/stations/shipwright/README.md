# shipwright

Build a faithful kernel construction of an independently examined mathematical
argument, with the generators, certificates, exact prechecks, and evaluator
optimization it needs; a mixed Python and Lean product is one node. Choose
engineer when the deliverable is a specified computational instrument or
execution, and crew or scout for an evolving mathematical attack, including
early Lean discovery when their commission allows it.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on WORK, INTEGRATE, and RESOLVE; adjust it
under the commission, for example with `--set 'work_timeout="4h"'`. A
shipwright commission names the argument, the independent assessment that
covers it with its scope, the promised kernel scope, reachable inputs, and the
completion condition; readiness is examination of the actual argument, not a
`tier >= 1` cell.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable max, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-WORK.md` | Astra, fresh thread | work_timeout | core | always | |
| `steps/03-MANAGE.md` | Astra, node session | node | optional | children exist, are permitted by the launch grant, or returns are pending | `--exclude=steps/03-MANAGE.md` |
| `steps/04-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Astra, fresh thread | node | optional | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is kept for that concern | `--exclude=steps/06-RESOLVE.md` |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

Keep CHALLENGE and RESOLVE together or exclude both. PLAN's advice belongs to
WORK and accepted child returns to INTEGRATE, so neither alone needs RESOLVE.
MANAGE follows WORK at the node ceiling and owns the children's commissions,
launch, census, supervision, and dispositions; MANAGE kept requires INTEGRATE
kept, and a positive child grant with MANAGE excluded is an error.
WORK validates or establishes correspondence and performs the final author
fidelity, dependency, standing, evidence, build, and axiom checks on every path.
INTEGRATE admits only returns settled and committed at its start; a later
arrival has no guaranteed seat and needs an explicit next owner.

The node ceiling is the preset `step_timeout = "2h"` or its launch override
`--step-timeout`; substantive step frontmatter uses `work_timeout` instead.
At the defaults, the core sums to 2 + 6 + 2 = **10h** and the full superset to
2 + 2 + 6 + 2 + 6 + 2 + 6 + 2 = **28h**. These are possible ceiling sums, not
expected runtimes; the run and iteration limits still cap them. Size the actual
commission for its retained steps, resources, and delivery work.

## Step guidance

The default for every optional step is out. Keep one only when its Keep when
is answered yes by a sentence of the commission, and copy that sentence into
the commission's Composition bullet; otherwise append its flag. Each entry
says what the step buys that no other step returns, when to keep it, the sign
that it is dead weight and who does the duty instead, and its price at the
6h work and 2h node defaults. Read `campaign/guides/children.md` first.

**`steps/00-PREPARE.md`**

Core, no flag. Price: one Astra step at the node ceiling every iteration. It
reads the checkpoint and takes early settled returns; its only lever is
`--step-timeout`.

**`steps/01-PLAN.md`**

- **Buys:** Fable's advice on the representation and the missing formal bridges
  when the commission cannot name them.
- **Keep when:** the next useful move is not already clear
- **Drop when:** the commission states the move; a kept PLAN restates it at one
  paid turn. Several candidate moves are cheaper as one exploration child each.
- **Price:** one Fable max step at the node ceiling every iteration.

**`steps/02-WORK.md`**

Core, no flag. Price: one Astra step at the work ceiling every iteration.
Levers: `--set 'work_timeout="..."'` and `--effort=high` for a bounded child.

**`steps/03-MANAGE.md`**

- **Buys:** the children's commissions, launch, census, and dispositions outside
  WORK's ceiling.
- **Keep when:** children exist, are permitted by the launch grant, or returns
  are pending
- **Drop when:** no child is granted; a kept MANAGE then censuses nothing at one
  paid step.
- **Price:** one Astra step at the node ceiling every iteration; kept only with
  INTEGRATE, and the cap reserves the children's spend.

**`steps/04-INTEGRATE.md`**

- **Buys:** composition of settled child returns with this node's argument and
  the affected checks.
- **Keep when:** children exist, are permitted, or returns are pending
- **Drop when:** no child is granted and no return pending; a kept INTEGRATE
  ends at once yet costs its start. PREPARE takes settled returns without it.
- **Price:** one Astra step at the work ceiling every iteration; paired with
  MANAGE.

**`steps/05-CHALLENGE.md`**

- **Buys:** a fresh Astra thread's test of a named correspondence or coverage
  concern.
- **Keep when:** the commission names a consequential concern on a load-bearing
  result worth another perspective
- **Drop when:** the correspondence is supplied and nothing builds on the
  construction yet; WORK's own fidelity, build, and axiom checks cover it.
- **Price:** a fresh Astra thread at the node ceiling plus RESOLVE each
  iteration.

**`steps/06-RESOLVE.md`**

- **Buys:** adjudication of CHALLENGE's findings and the repair they call for.
- **Keep when:** CHALLENGE is kept for that concern
- **Drop when:** CHALLENGE is dropped; WORK owns the repairs and checks. PLAN
  advice or intake alone never needs it.
- **Price:** one Astra step at the work ceiling every iteration; paired with
  CHALLENGE.

**`steps/07-COMMIT.md`**

Core, no flag. Price: one Astra step at the node ceiling every iteration. It
freezes the checked candidate and, when authorized, commits.

## Routing

The preset runs Codex `gpt-6-astra` at `max` in a continuous node with
`sync: false` and zero child allowances; Astra owns every substantive step.
PLAN pins Claude `claude-fable-5-1` at `max` in its frontmatter. CHALLENGE is
Astra in a fresh thread (`detached: true`) with the short reading list in its
own step. Never override the node agent at launch: it would fold PLAN into the
owner's session. `--model` and `--effort` at launch move only the Astra steps,
and a bounded commission may launch with `--effort=high`.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

Each recipe names a commission shape and the exact flags appended to the
authorized `fractal node init` command. Each recipe's prose names every kept
optional step and the fact that keeps it.

**Independently examined supplied argument.** The supplied correspondence and
formal interfaces apply to the actual argument, the next construction move is
clear, and there are no children or named concern. WORK validates the supplied
correspondence and checks the finished construction. PREPARE, WORK, COMMIT;
default ceiling sum **10h** (2 + 6 + 2).

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Examined argument with open correspondence.** Its formal interfaces are still
unclear, so PLAN advises on the representation and missing bridges from the
current artifacts. WORK establishes and validates correspondence before
encoding. No children or consequential concern are named. PREPARE, PLAN, WORK,
COMMIT; default ceiling sum **12h** (2 + 2 + 6 + 2). If the next move is already
clear, also append `--exclude=steps/01-PLAN.md` and use the 10h core.

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Generator and kernel construction with a named fidelity concern.** One owner
builds the generators, proves evaluator equivalence, retains exact inputs, and
reconciles finite Python and kernel coverage with the independently examined
argument. The encoding choice remains open, so PLAN advises; CHALLENGE tests
the coverage reduction named in the commission. With a concern that must be
settled before expensive construction, WORK produces the reviewable
correspondence and bounded construction, and RESOLVE completes the authorized
work once warranted. No children are permitted. PREPARE, PLAN, WORK, CHALLENGE,
RESOLVE, COMMIT; default ceiling sum **20h** (2 + 2 + 6 + 2 + 6 + 2).

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md
```

**Kernel construction with separable child lemmas.** The next construction move
is clear, bounded children have disjoint lemma ownership and authorized
resources, and no consequential concern calls for CHALLENGE. Supply supervision
and intake resources under [commissioning](../../guides/commissioning.md);
raise the preset's zero child ceilings to match the actual grant before launch.
WORK names the children and composes PREPARE's early returns, MANAGE
commissions and supervises them, and INTEGRATE composes eligible later returns
and checks the resulting kernel product. PREPARE, WORK, MANAGE, INTEGRATE,
COMMIT; default ceiling sum **18h** (2 + 6 + 2 + 6 + 2).

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

If the mixed generator/kernel commission also warrants those children, keep
MANAGE and INTEGRATE as well as its advice and named challenge: keep the
authorized child ceilings above and append no exclusion flags.
Every keep test then holds, and the full superset's default ceiling sum is
**28h** (2 + 2 + 6 + 2 + 6 + 2 + 6 + 2).

## Launch notes

The commit hook runs the Lean legs unless a valid validated-tree receipt covers
the prospective `lean/` tree, so a fresh worktree with no receipt runs them on
its first commit even when `lean/` is untouched; on a cold cache
`lean/scripts/gate.sh` refuses before any build with the `lake exe cache get`
remedy and never compiles mathlib.
`scripts/setup.sh` fetches the mathlib cache when no compiled root object is
present; setting `clone_dirs=lean/.lake` on the root node clones the launch
checkout's cache at node creation instead, which is faster and needs no
network.
