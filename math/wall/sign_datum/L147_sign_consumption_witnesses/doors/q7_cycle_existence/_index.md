---
name: wall/sign_datum/L147_sign_consumption_witnesses/doors/q7_cycle_existence
desc: |
  Open door: does M_{7,-1} have any integral cycle? The cycle
  schema S_cyc's swap flip at q = 7 needs one to exist; the side
  law only constrains the side of cycles that exist. The r = 1
  case is provably empty, bounded scans find none, and if
  M_{7,-1} is cycle-free then S_cyc is vacuously true and
  swap-invariant at q = 7. The certified consumption set for
  S_cyc stays {3, 5} until a witness or an emptiness proof lands.
tags: []
sources: []
status: open
created: 2026-07-23T20:30:00Z
updated: 2026-07-23T20:30:00Z
---

# wall/sign_datum/L147_sign_consumption_witnesses/doors/q7_cycle_existence

[[wall/sign_datum/L147_sign_consumption_witnesses/doors/_index|..]]

***

**Status: open.**

**The problem.** The cycle schema S_cyc consumes the datum at a
given q only if M_{q,-1} actually has a cycle (which the side law
(c) then forces to the minus side, falsifying S_cyc there). At
q = 3 and q = 5 explicit cycles witness the flip. At q = 7 no
M_{7,-1}-cycle is known: the r = 1 case is provably empty (the
cycle identity with one odd step reads x_0 (2^E - 7) = -1, which
has no positive solution), and bounded scans -- every seed up to
the documented bound, iterated with a drop-below-seed stopping rule
and a step cap -- detect none.

**The vacuity fence.** If M_{7,-1} is cycle-free, S_cyc is
vacuously TRUE there and swap-INVARIANT at q = 7: the schema would
consume the datum at q in {3, 5} but not at 7, and the consumption
set's q-dependence would itself be a (curious) structural fact.
This is why the claim certifies S_cyc's flip only at {3, 5} and
carries the window schema W for general-q variance -- W's flip is
uniform because its failure chain exists at every q.

**What closing it takes.** Either a cycle of M_{7,-1} (a search
witness: any r >= 2 solution of x_0 (2^E - 7^r) = -rho with rho
the word-determined channel value -- the tower identity of L176 is
the natural search frame), or a cycle-emptiness proof for M_{7,-1}
(which would be a strong result: 7n - 1 cycle-emptiness is open in
the classical literature). Either outcome is progress: a cycle
extends S_cyc's certified set past {3, 5}; emptiness makes the
vacuity fence a theorem and sharpens the consumption criterion's
per-q texture.
