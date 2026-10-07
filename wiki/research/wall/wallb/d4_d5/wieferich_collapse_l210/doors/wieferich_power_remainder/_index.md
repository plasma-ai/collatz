---
name: research/wall/wallb/d4_d5/wieferich_collapse_l210/doors/wieferich_power_remainder
desc: |
  Open door: the confined gap terrain above the decided cells --
  q = p^k (p Wieferich) at r >= 3 when k = 2 and at every r when
  k >= 3, where ord_{p^4}(2) = d p^2 resumes the level lift with
  base p^2. The closure is L251's stabilization theorem
  (attain-or-empty at all (p^k, r) at both known primes, the
  known-primes fence staying); the unfenced statement -- all
  Wieferich primes, ever -- stays open behind the external search
  bound.
tags: []
sources: []
status: open
created: 2026-07-24T03:35:00Z
updated: 2026-10-07T21:15:27Z
---

# research/wall/wallb/d4_d5/wieferich_collapse_l210/doors/wieferich_power_remainder

[[research/wall/wallb/d4_d5/wieferich_collapse_l210/doors/_index|..]]

***

**The remainder.** Corollary P confines the door's gap terrain
among odd prime powers to q = p^k, k >= 2, p Wieferich; the W4
sweep decides the first confined cells (k = 2, r = 2): three
attain, one is empty. What remains is the lift -- r >= 3 at k = 2,
and every k >= 3. The structure is favorable: the order resumes
growing above the stall (ord_{p^4}(2) = d p^2, machine-verified in
this claim's evidence), so the lift machinery of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]] applies
with base level p^2, and the structural expectation is
attain-or-empty throughout.

**The closure.** The stabilization theorem (Theorem S) of
[[theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/_index|L251]]
settles the remainder: attain-or-empty holds at ALL (p^k, r), k >= 2,
r >= 1, at both known Wieferich primes -- no gap cell opens
anywhere in the confined terrain. The known-primes fence stays in
force there as here.

**What keeps the door open.** Two fences outlive the closure: the
KNOWN-primes fence (p in {1093, 3511} are the only Wieferich primes
known, none other below 2^64 -- an external search bound consumed
as a fence only; a new Wieferich prime would re-open the cell
decisions, though W1-W3 and Theorem W apply to it immediately), and
W4's super-Wieferich exclusion (nu_p(2^{p-1} - 1) = 2 exactly,
machine-checked at both known primes; a super-Wieferich prime would
stall the level-2 sweep the same way the primes stall level 1). A
fence-bounded "no gap found" is a fence datum, never a
non-existence theorem: the unfenced statement -- no gap cell at any
Wieferich prime power, ever -- is what this door still asks.
