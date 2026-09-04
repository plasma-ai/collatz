---
name: orders
desc: |
  The standing orders in force: the binding constraints every node and
  campaign on this corpus operates under. Single writer; pruned, never appended.
tags: []
sources: []
created: 2026-07-24T20:35:56Z
updated: 2026-07-29T06:38:11Z
---

# orders

The present-tense command surface of the collatz campaign. Single writer: the
captain. Every page in `helm/` is rewritten in place, never appended — git
history is the log.

## Mission

Land `CollatzConjectureC` — every positive integer reaches 1 under the charter
map — in the Lean kernel on the standard axiom trio. That is home, and nothing
else is; making it there will take true breakthroughs — arguments of a kind the
problem has not yet met — and hunting them is the work. Where the needed
mathematics does not yet exist, the work is to say so precisely, design what
must exist, and invent it: existing methods are a library, never a boundary. The
shipwreck floor — contingency, never the destination — is the three questions
the conjecture is equivalent to (G0: no nontrivial cycles, G1: no deep
divergence, G2′: no bounded-depth divergence) moved measurably and verifiably
closer to falling, with every mile of road bought staying bought. The floor is
read only when the budget beaches the ship; every plan at every depth orients on
home.

## Current commission: the solve campaign

Solve the problem. The corpus stands rebuilt from first principles under the law
of `wiki/anatomy.md` — claims the fundamental object, approaches their ladder of
leads, routes, and doors, the mathematics in `math/`, the ship's method in
`wiki/`, the kernel in `lean/`, tooling in `tools/`, the literature in
`math/library/` — and the program charter is `helm/ledger.md`: the fleet sails
at the conjecture itself on the sponsor's go, under the crew canon of
`wiki/nodes/`, hunting the breakthroughs the Mission names.

## Standing orders

01. **Local only.** No node ever pushes. Every top-level spawn carries
    `--local`; a repo-local pre-push hook refuses all pushes as backstop.
02. **Comprehension before carriage.** Nothing enters the corpus from outside
    without complete understanding — and, for anything runnable, a run.
    Recompilation, re-audit, and re-execution are the proof of fidelity.
03. **Losslessness.** Not a single kernel of valuable information may be lost.
    Anything dropped is dropped by explicit decision, reported to the captain.
04. **No old-world references** in committed content. The rewritten corpus
    stands alone: nothing committed names a file outside the repository's own
    tree — no operator scratch, no working folder, no captain's notes.
05. **Verify by re-running.** Committed outputs carry zero evidentiary weight.
    Every claim's `evidence/main.py` is the warrant, designed for minimal
    friction-to-reverify.
06. **Tier honesty, timelessly.** Tiers are warranted by this tree alone. Assert
    nothing the current tree cannot warrant; never promote your own work. The
    law — the tier definitions and every qualifier — is `wiki/anatomy.md`'s.
07. **Models.** Three models crew the tree — fable-5, opus-5, gpt-5.6-sol —
    every one a full crew member. Per-step pins are FIXED and live in the role
    step canons and `wiki/nodes/steps.md`; pin changes are canon revisions, made
    between campaigns from the operator's accomplishments ledger, never mid-run.
    Effort is pinned in every step fence, by seat: `max` on the attack seats —
    the crew's ATTACK-I, ATTACK-II, and ATTACK-III, the scout's EXPERIMENT, the
    steward's EXECUTE — the campaign-proven depth for the long detached grinds;
    `xhigh` on every other seat.
08. **Long attack turns.** Open conjectures fall on 90-minute-plus turns:
    attack-seat step timeouts — the crew's detached ATTACK-I, ATTACK-II, and
    ATTACK-III, the scout's detached EXPERIMENT, the steward's detached EXECUTE
    — are never set under 30 minutes, and the better a node's demonstrated
    discretion at choosing long vs short work, the longer its parent sets its
    max, up to about 2 hours. Tightening toward the 30-minute floor takes truly
    terrible discretion — a node that just times out every step, a retune event
    that should essentially never happen. No page or seed may train a node or
    spawner toward short attack turns; non-attack seats are sized on their own
    terms, a steward's commission-bounded EXECUTE included above the floor.
09. **Gates.** `wiki update` + `wiki lint` clean on every wiki root; generated
    artifacts regenerate to an empty diff; `lake build` + axiom audit green in
    `lean/`; `tools/` tests green; the reference linter clean; the display gate
    (`tools display-gate`) clean; pre-commit clean outside `math/` and `lean/`.
    `tools gate` runs the whole battery as one command.
10. **Claim ids.** Every genuine claim carries an L-id (bare slugs are
    ledger-invisible and forbidden). New ids mint from captain-allocated blocks,
    issued by radio; the captain allocates a block by reading the live ledger
    (`math/lemmas.md`) — the next block starts at the highest existing id plus
    one — and ids are never reused. Ledger lint enforces uniqueness at every
    merge.
11. **One check for routine work.** A product nothing else builds on gets one
    internal check, not two; anything another team consumes, or that is headed
    for verification, keeps the full pipeline. Load-bearing is the captain's
    call per cycle, recorded at the seat that makes it.
12. **One owner, one problem.** At most one seat at a time may hold a single
    hard problem across iterations, graded on a pre-registered milestone list
    instead of per-iteration output: the captain reviews it every iteration
    (continue, redirect, or kill), and its charter runs three days, renewable by
    the captain with a recorded reason. Every other seat files every cycle.
13. **A second team.** At a declared breakthrough path the captain may fund one
    second team with sole ownership of a distinct angle on the same target; the
    relay of ideas between teams runs regardless. The call weighs the size of
    the potential breakthrough against the confidence that a path exists, and is
    recorded in the ledger with that reasoning. Two teams on the same angle is
    never ordered.
14. **No outside asks.** The campaign never asks outside mathematicians for help
    on its problems and buys no outside review of them; its problems are priced
    by its own judgment.
15. **Cross-model passes for the pillars.** Every result the attack plans rest
    on that has not survived an independent adversarial cycle — the MCLD
    program, the Mahler package (L696–L699), the carry chain, the S-unit bridge
    — gets at least one verification pass from a different model family than the
    one that produced it, the serving model recorded with the verdict.
