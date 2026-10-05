---
name: research/g0_cycles/conditional_cycle_length_floor_l4/doors/hardened_cor29_rerun
desc: |
  Door (open): discharge the program-reliance leg of L4 by a hardened
  re-execution of Hercher's Corollary-29 computation -- race-free,
  exact or outward-rounded arithmetic. No cheap certificate exists
  (the proof object is the whole pruning tree); the run is bounded
  above by the published five-week single-machine scale and is
  embarrassingly parallel.
tags: []
sources: []
status: open
created: 2026-07-23T17:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/conditional_cycle_length_floor_l4/doors/hardened_cor29_rerun

[[research/g0_cycles/conditional_cycle_length_floor_l4/doors/_index|..]]

***

**Status: open.**

**The question.** L4's conclusion K > 1.375·10^11 rests on Corollary
29's computation, whose published program is defective as a certifier:
a shared-variable race on the holdout count (one-sided-unsound — a
real holdout can be masked by interleaving) and prune decisions in
uncontrolled double-precision arithmetic (no directed rounding). Can
the program-reliance leg be discharged independently?

**Why a replay is not enough.** There is no cheap certificate: the
proof object is the entire (near-deterministic) pruning tree, and a
stored log adds nothing a checker would not recompute. Mechanical
replay of the published binary reproduces the defects along with the
answer.

**The honest path.** A hardened re-execution: exact integer or
outward-rounded interval arithmetic in every prune decision, race-free
accounting of holdouts. The work is bounded above by the published
five-week single-machine scale and is embarrassingly parallel; floor
monotonicity makes a 2^71-floor run a strict sub-computation of the
published 1536·2^60 run. A two-tier partial-certificate design is
available (a phase-1 leaf list plus hardened per-subtree
attestations), which would let independent parties re-check subtrees
separately.

**What it buys.** A green hardened run removes leg (ii) of L4's
conditionality: the conclusion would then be conditional on the
Barina floor alone, and every downstream consumer of K > 1.375·10^11
could drop the program-reliance provenance note.
