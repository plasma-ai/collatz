---
name: research/wall/sign_datum/sign_consumption_witnesses_l147/doors/q7_cycle_existence
desc: |
  Open door: does M_{7,-1} have any integral cycle? The cycle
  schema S_cyc's swap flip at q = 7 needs one to exist; the side
  law only constrains the side of cycles that exist. The r = 1
  case is provably empty, bounded scans find none, L207(ii) closes
  the anchor at all lengths (the open question is anchor-free
  cycles), and if M_{7,-1} is cycle-free then S_cyc is vacuously
  true and swap-invariant at q = 7. The card certifies S_cyc's flip
  at {3, 5}; the cycle through 1 witnesses it at every q = 2^k + 1,
  but q = 7 is off that fiber and stays unwitnessed unless a cycle
  lands; emptiness would make q = 7 vacuous.
tags: []
sources: []
status: open
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T22:36:57Z
---

# research/wall/sign_datum/sign_consumption_witnesses_l147/doors/q7_cycle_existence

[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/_index|..]]

***

**Status: open.**

**The problem.** The cycle schema S_cyc consumes the datum at a
given q only if M_{q,-1} actually has a cycle (which the side law
(c) then forces to the minus side, falsifying S_cyc there). At
q = 3 and q = 5 explicit cycles witness the flip; the same cycle
through 1 (1 -> q - 1 = 2^k -> ... -> 1, with 2^k < q) witnesses it
at every q = 2^k + 1, a fiber L147's statement does not list and
q = 7 is not on. At q = 7 no
M_{7,-1}-cycle is known: the r = 1 case is provably empty (the
cycle identity with one odd step reads x_0 (2^E - 7) = -1, which
has no positive solution), and bounded scans -- every seed up to
the documented bound, iterated with a drop-below-seed stopping rule
and a step cap -- detect none.

**The anchor is closed at every length.**
[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|L207]](ii) records a
complete, fence-free proof that the (7, -1) INTO-1 inventory is empty
at every r >= 1: the final step of any chain into 1 reads
7 v_{r-1} - 1 = 2^e, forcing 2^e == 6 mod 7 against the period-3
cycle {2, 4, 1} of 2 mod 7. In this door's convention no backward
M_{7,-1}-chain roots at v_0 = 1, and a cycle through 1 read backward
from 1 would be one -- so no integral cycle of M_{7,-1} passes
through 1 at any length. That strengthens this door's fence datum
beyond the r = 1 emptiness and the bounded scans, and reduces the
open question to anchor-free cycles: a witness, if one exists, has
r >= 2 and avoids the value 1.

**The vacuity fence.** If M_{7,-1} is cycle-free, S_cyc is
vacuously TRUE there and swap-INVARIANT at q = 7: the schema would
consume the datum at q in {3, 5} but not at 7, and the consumption
set's q-dependence would itself be a (curious) structural fact.
This is why the claim certifies S_cyc's flip only at witnessed q
(it lists {3, 5}; the fiber q = 2^k + 1 is witnessed the same way)
and carries the window schema W for general-q variance -- W's flip
is uniform because its failure chain exists at every q.

**What closing it takes.** Either a cycle of M_{7,-1} (a search
witness: any r >= 2 solution of x_0 (2^E - 7^r) = -rho with rho
the word-determined channel value -- a q = 7 analogue of L176's
q = 3 tower identity is the natural search frame), or a cycle-emptiness proof for M_{7,-1}
(which would be a strong result: 7n - 1 cycle-emptiness is open in
the classical literature). Either outcome is progress: a cycle
extends S_cyc's witnessed set to q = 7; emptiness makes the
vacuity fence a theorem and sharpens the consumption criterion's
per-q texture.
