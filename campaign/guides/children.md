---
name: children
desc: |
  Compose the smallest child that does the job: write its return first, decide
  child or not, choose its shape, station, steps, flags, and cap; every kept
  step pays for itself.
tags: []
sources: []
created: 2026-09-23T00:00:00Z
updated: 2026-09-23T00:00:00Z
---

# children

***

Read this page before naming, composing, or launching a child; then the child
station's [README](../stations/README.md), and [[commissioning]] for the
commission text and the flags. This page commissions nothing.

## The constraint

A campaign is a constrained optimization: a fixed cap, and one objective,
decisive mathematical progress. Every step a child carries runs every iteration
at its station's rate up to its ceiling. A step is bought only for what it
returns that no retained step returns. The default for every optional module is
out. A kept module needs one sentence of the commission that keeps it, recorded
in the commission's Composition bullet. No sentence, no step.

Lean has the same shape. Every child's commission states whether the child may
write under `lean/` or run `lake` or `lean`, and silence means it may not. Under
the captain guide, [[captain]] "Lean and memory" decides which children may, and
only a shipwright's commission says yes.

## Write the return first

One sentence: "This child returns X to Y, accepted when Z." X is the product, Y
its reader, Z the acceptance test. No sentence, no child. The main step writes
the sentence when it names a child; MANAGE composes the child from it.

## Child or not

A child costs at least three paid steps, the parent's MANAGE and INTEGRATE time,
and a reserved share of the cap. Ask first whether the main step can return X in
its next interval. Commission a child when X needs its own worktree, cap, or
iterations, or when several X must run at once.

## Two shapes

**Exploration child.** One idea per child, several children in parallel: the
core steps only, `--max-iters=1`, a small cap, a disjoint product, a zero child
grant, and the acceptance test "a short written account of what the idea gives,
its evidence, and the next discriminating question". It ends by design: MANAGE's
disposition is "ended by design, account taken", never a re-arm. INTEGRATE reads
the accounts and the parent chooses the route. This is the normal way to explore
several ideas at once.

**Sustained child.** Several iterations, an editable sketch or a specified
deliverable, and only the optional modules its return needs. Choose it when X
needs the child to build on its own earlier iterations.

## Station, then steps

1. Choose the station by X with the [[stations]] table.
2. Start from the core. Open the station README's Step guidance and answer each
   optional step's Keep when from the commission text. Copy the keeping sentence
   into the Composition bullet, or append the step's `--exclude=` flag.
3. Form meets function. A child commissioned only to attack carries neither
   MANAGE nor INTEGRATE. A child that may itself have children carries both and
   a positive child grant. An admiral child always carries MANAGE.
4. Verification (CHALLENGE and RESOLVE, a Surveyor, Lean) is bought for a result
   that is load-bearing, about to be built on, or contested: never per child,
   and never on an exploration child. Until then the standing stays
   author-recorded and the attack continues ([[principles]]).
5. PLAN is bought when the commission cannot state the next move and names the
   question the advice must answer. Several candidate moves are cheaper as one
   exploration child each.

## Flags and cap

Copy the literal `--exclude` list from the README recipe whose return matches X.
Set `--max-iters` to the iterations X needs, `--max-cost` for the kept steps at
the station's recorded rate ([[captain]] "Spend rules"), zero child caps unless
the child manages, and `--set 'work_timeout="..."'` with `--effort=high` for a
bounded child. A one-iteration child takes no child grant. Copy the memory share
from your own commission into the child's, in GiB; `share_check.sh` reads it
before the launch ([[captain]] "Lean and memory").

## Record and render

Write one checkpoint line per child: the return sentence, the station, the kept
optional steps with their keeping sentences, the iterations, and the cap. Render
without starting, check the deployed `steps/` inventory against that line, run
`fractal node diff`, run `bash campaign/scripts/ops/share_check.sh <share GiB>`
and, when it passes, launch under [[commissioning]] and supervise under
[[operations]].
