# crew

Own a sustained mathematical attack and its editable proof sketch: derive,
construct, compute, and, when the commission allows it, use early Lean to
advance the argument, and replace the decomposition when the mathematics
warrants it within the assigned objective.
Choose scout for a supported research choice, obstruction, or source finding;
admiral for the combined argument and decisions of a coordinated program;
shipwright for dedicated formalization of independently examined mathematics;
and engineer for a specified computational product. Crew can scout and
coordinate bounded children when its actual attack needs them.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, adjustable under the commission with, for example,
`--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable max, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-ADVANCE.md` | Opus 5.5 max, Claude session | work_timeout | optional | an Opus 5.5 construction or derivation could open the route | `--exclude=steps/02-ADVANCE.md` |
| `steps/03-ATTACK.md` | Astra, fresh thread | work_timeout | core | always | |
| `steps/04-MANAGE.md` | Astra, node session | node | optional | children exist, are permitted by the launch grant, or returns are pending | `--exclude=steps/04-MANAGE.md` |
| `steps/05-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/05-INTEGRATE.md` |
| `steps/06-CHALLENGE.md` | Opus 5.5 max, Claude session | node | optional | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/06-CHALLENGE.md` |
| `steps/07-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is kept for that concern | `--exclude=steps/07-RESOLVE.md` |
| `steps/08-COMMIT.md` | Astra, node session | node | core | always | |

The core chain is PREPARE, ATTACK, COMMIT. Answer each optional module's test from
the commission and append its flag when the answer is no. Keep CHALLENGE and
RESOLVE together or exclude both. PLAN, ADVANCE, or intake alone does not require
RESOLVE: ATTACK consumes advice, construction, early intake, and unresolved
findings; INTEGRATE owns its selected returns and affected checks. ADVANCE may
run without PLAN or the review pair. MANAGE follows ATTACK at the node ceiling
and owns the children's commissions, launch, census, supervision, and
dispositions; MANAGE kept requires INTEGRATE kept, and a positive child grant
with MANAGE excluded is an error. INTEGRATE admits only returns settled and
committed at its start; later arrivals need an explicit authorized next owner.

The node ceiling is the preset `step_timeout = "2h"` or its actual
`--step-timeout` override. At the defaults the core sums to **10h** (one work
and two node ceilings) and the full superset to **34h** (four work and five
node ceilings). These are possible ceiling sums, not expected runtimes or
allowances to consume; run and iteration limits still apply. A step reaching
its ceiling ends the iteration's remaining steps; see
[operations](../../guides/operations.md).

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

- **Buys:** Fable's advice on the next link when the commission cannot state it.
- **Keep when:** the next useful move is not already clear
- **Drop when:** the commission states the move; a kept PLAN restates it at one
  paid turn. Several candidate moves are cheaper as one exploration child each.
- **Price:** one Fable max step at the node ceiling every iteration.

**`steps/02-ADVANCE.md`**

- **Buys:** Opus 5.5's construction or derivation at the frontier, before ATTACK.
- **Keep when:** an Opus 5.5 construction or derivation could open the route
- **Drop when:** a repair, diagnostic, or reading with a clear method; ATTACK owns
  it, and a kept ADVANCE reworks one sketch every iteration.
- **Price:** an Opus 5.5 max step at the work ceiling every iteration; the most
  expensive module.

**`steps/03-ATTACK.md`**

Core, no flag. Price: one Astra step at the work ceiling every iteration.
Levers: `--set 'work_timeout="..."'` and `--effort=high` for a bounded child.

**`steps/04-MANAGE.md`**

- **Buys:** the children's commissions, launch, census, and dispositions outside
  ATTACK's ceiling.
- **Keep when:** children exist, are permitted by the launch grant, or returns
  are pending
- **Drop when:** no child is granted; a kept MANAGE then censuses nothing at one
  paid step.
- **Price:** one Astra step at the node ceiling every iteration; kept only with
  INTEGRATE, and the cap reserves the children's spend.

**`steps/05-INTEGRATE.md`**

- **Buys:** composition of settled child returns with this node's argument and
  the affected checks.
- **Keep when:** children exist, are permitted, or returns are pending
- **Drop when:** no child is granted and no return pending; a kept INTEGRATE
  ends at once yet costs its start. PREPARE takes settled returns without it.
- **Price:** one Astra step at the work ceiling every iteration; paired with
  MANAGE.

**`steps/06-CHALLENGE.md`**

- **Buys:** Opus 5.5's test of a named inference before anything builds on it.
- **Keep when:** the commission names a consequential concern on a load-bearing
  result worth another perspective
- **Drop when:** nothing builds on the result yet; keep attacking,
  author-recorded, and buy the pair when dependence arrives.
- **Price:** an Opus 5.5 max step at the node ceiling plus RESOLVE each
  iteration.

**`steps/07-RESOLVE.md`**

- **Buys:** adjudication of CHALLENGE's findings and the repair they call for.
- **Keep when:** CHALLENGE is kept for that concern
- **Drop when:** CHALLENGE is dropped; ATTACK owns the repairs and checks. PLAN
  advice, an ADVANCE result, or intake alone never needs it.
- **Price:** one Astra step at the work ceiling every iteration; paired with
  CHALLENGE.

**`steps/08-COMMIT.md`**

Core, no flag. Price: one Astra step at the node ceiling every iteration. It
freezes the checked candidate and, when authorized, commits.

## Routing

The node preset is Codex, `gpt-6-astra`, `max`, continuous, with `sync: false`
and zero child caps. PLAN pins `claude` / `claude-fable-5-1` / `max`, and
ADVANCE and CHALLENGE pin `claude` / `claude-opus-5-5` / `max`, in step
frontmatter. The pinned Claude steps share the continuous Claude session within
an iteration: the harness passes the model on every launch and resumes the
session for continuous steps, so the model switches per step. CHALLENGE is
internal advice, including when that session constructed earlier work. Do not
override the node agent: `--agent=claude` would fold the pinned Claude steps
into the owner's session. A launch `--model` or `--effort` moves only the Astra
steps, and a bounded node may launch with `--effort=high`.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

Each recipe names a commission shape, retained steps, and exact flags appended
to the authorized `fractal node init` command. Each recipe's prose names every
kept optional step and the fact that keeps it. Unless a child grant is stated,
these are leaves with no children permitted or pending returns. Ceiling sums use
the 6h work and 2h node defaults; recalculate when either ceiling changes.

**Exploration child.** The parent explores several ideas at once and this
child owns one. It returns a short written account of what the idea gives, its
evidence, and the next discriminating question, in one iteration, with a small
cap the parent sizes and no children. No Fable turn, no Opus 5.5 construction,
no named concern. PREPARE, ATTACK, COMMIT: **10h** ceiling sum, bounded by
`--max-iters=1` and the cap.

```sh
--max-iters=1 \
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ADVANCE.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Bounded repair.** A specified task with a clear next move, no Opus 5.5 turn,
and no named concern. ATTACK repairs and checks the argument or deliverable
without inventing a sketch for a bounded task. PREPARE, ATTACK, COMMIT: **10h**.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ADVANCE.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Open next move.** The next useful link in the attack is unclear; Astra carries
the work after Fable's advice. No Opus 5.5 construction or additional review
concern is named. PREPARE, PLAN, ATTACK, COMMIT: **12h**.

```sh
--exclude=steps/02-ADVANCE.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Opus 5.5 construction with a clear next move.** An Opus 5.5 construction or
derivation could open the route, and the commission already specifies the useful
move. ATTACK adopts, repairs, or replaces the construction and checks the
resulting argument; no separate review concern is named. PREPARE, ADVANCE, ATTACK,
COMMIT: **16h**. ADVANCE requires neither PLAN nor RESOLVE.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Stuck route with an open next move.** Fable advice can identify the next
useful construction, and an Opus 5.5 derivation could open the route. ATTACK owns
the construction's follow-through; no separate review concern is named. PREPARE,
PLAN, ADVANCE, ATTACK, COMMIT: **18h**.

```sh
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Attack with bounded child probes.** The next useful move is clear and the
commission explicitly grants two disjoint bounded child probes, supervision,
and intake resources. No Opus 5.5 construction or review concern is named.
ATTACK names the probes and composes early returns; MANAGE commissions and
supervises them; INTEGRATE handles eligible later returns. PREPARE, ATTACK,
MANAGE, INTEGRATE, COMMIT: **18h**. Set the child ceilings to this actual grant:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ADVANCE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Parallel exploration of several ideas.** The commission names several ideas
to explore at once before the attack commits to one, and explicitly grants one
leaf child per idea, with disjoint products and intake resources; the next move
is clear, and no Opus 5.5 construction or review concern is named. ATTACK names
one idea per child; MANAGE launches one child per idea for a single iteration,
each with `--max-iters=1` and a small `--max-cost`, and disposes each as ended
by design, account taken, never a re-arm; INTEGRATE takes the accounts and the
parent chooses the route. Each child keeps only PREPARE, the main step, and COMMIT, and
its acceptance test is a short written account of what the idea gives, its
evidence, and the next discriminating question, not a landing. PREPARE, ATTACK,
MANAGE, INTEGRATE, COMMIT: **18h**. For N ideas the grant is
`--max-depth=1 --max-children=N --max-descendants=N`, N within the child grant
the commission states; the flags below grant two:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ADVANCE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Child probes with a named inference to challenge.** The commission explicitly
grants two disjoint bounded probes, supervision, and intake resources. The next
useful allocation is unclear, so PLAN advises. It names a consequential
inference in the combined argument, a load-bearing link the route will build
on, for internal CHALLENGE and RESOLVE; no Opus 5.5 construction is needed.
PREPARE, PLAN, ATTACK, MANAGE, INTEGRATE, CHALLENGE, RESOLVE, COMMIT: **28h**.

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/02-ADVANCE.md
```

**Named concern in a solo attack.** The next move is clear and the commission
names a consequential inference or claimed escape from an obstruction,
load-bearing for the attack, for another perspective. ATTACK produces the actual
argument; CHALLENGE tests that concern and RESOLVE owns the response. PREPARE,
ATTACK, CHALLENGE, RESOLVE, COMMIT: **18h**.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ADVANCE.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md
```
