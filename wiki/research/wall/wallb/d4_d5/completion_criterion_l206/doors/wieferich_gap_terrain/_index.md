---
name: research/wall/wallb/d4_d5/completion_criterion_l206/doors/wieferich_gap_terrain
desc: |
  Open door: the hunted gap object g_q(r; c) after Theorem D's
  confinement -- it can live only over Wieferich-type bases
  (w_p >= 2). Decided at the two known 2-Wieferich primes by L210
  (collapse at p, sweep-restored attainment at p^2, no gap
  exhibited); the remaining prime-power cells over both close at
  L251, and the known-primes fence carries the closure to every
  p < 2^64. Open exactly as far as unknown Wieferich primes are.
tags: []
sources: []
status: open
created: 2026-07-24T03:00:00Z
updated: 2026-10-07T21:14:56Z
---

# research/wall/wallb/d4_d5/completion_criterion_l206/doors/wieferich_gap_terrain

[[research/wall/wallb/d4_d5/completion_criterion_l206/doors/_index|..]]

***

**The object.** A gap cell: a tuple (q, r, c) whose INTO-1 inventory
is nonempty while its rho-infimum strictly exceeds the blind bar --
g_q(r; c) in (0, infinity). Theorem D empties the hunt at every
non-Wieferich odd prime power: each cell there is bar-attained or
inventory-empty, and at empty cells the gap value is undefined by
the inventory discipline. What remains is exactly the Wieferich
terrain w_p >= 2.

**What is decided.** At the two known 2-Wieferich primes, 1093 and
3511, [[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]]
decides the prime cells (depth collapse: attain-or-empty again) and
the four square cells at depth 2 (three sweep-restored attainments,
one emptiness) -- no gap cell appears. The remaining cells over
p^k, k >= 2 are closed by
[[theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/_index|L251]]'s
stabilization theorem:
attain-or-empty at every (p^k, r) for both known primes. These
decisions are theorems at 1093 and 3511; their reach beyond those
two primes rests on the external known-primes fence: no third
2-Wieferich prime is known (none below 2^64), so the closure covers
every odd prime power with p < 2^64, and that bound is consumed as
a fence, never as a non-existence theorem.

**Why the door stays open.** The confinement is a theorem; the
emptiness of the confined region is not. A new Wieferich prime
would reopen concrete undecided cells, and no argument on this page
or its siblings excludes a gap cell over such a base. The door
closes only with a proof covering all Wieferich-type bases at once
or a theorem bounding them away.
