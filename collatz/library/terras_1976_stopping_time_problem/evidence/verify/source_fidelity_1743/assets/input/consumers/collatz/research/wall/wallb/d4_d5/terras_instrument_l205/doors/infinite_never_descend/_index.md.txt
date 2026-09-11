---
name: research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend
desc: |
  Open door: the infinite-time never-descend set at q in {5, 9} --
  does {n : no T_5-iterate is ever below n} have positive lower
  density? The uniform finite-k cap D_k < 87/100 does not decide it:
  increasing unions of density-<= c sets need not keep upper density
  <= c below density 1. The finite-k form carries the full kill
  force either way.
tags: []
sources: []
status: open
created: 2026-07-24T03:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend

[[research/wall/wallb/d4_d5/terras_instrument_l205/doors/_index|..]]

***

Open: a refinement the claim deliberately does not assert, recorded so
the boundary between what is proved and what is plausible stays sharp.

**The question.** At q = 5 (and q = 9), does the infinite-time
never-descend set {n : T_5^j(n) >= n for all j >= 1} have positive
lower natural density?

**Why the proved cap does not decide it.** The claim proves the
descend-by-k sets have exact densities D_k <= (1 + (983/1000)^18)/2 <
87/100 uniformly in k. The never-descend set is the complement of the
increasing union of the descend-by-k sets, and the union's density is
NOT forced to stay <= 87/100 in the limit: each descend-by-k set is a
finite union of residue classes, but an increasing union of sets of
density <= c can have upper density exceeding c when c < 1 -- only
density-1 limits transfer for free. (That transfer at density 1 is
exactly why the q = 3 constructive Terras re-derivation on the claim
page is clean.)

**What opening it would take.** A tail argument beyond optional
stopping at finite horizons: either uniform equicontinuity of the
class structure across k (so the limit density exists and inherits the
cap -- the natural candidate is the exact DP's class refinement, whose
per-level structure is fully explicit), or a direct construction of a
positive-density family of provably never-descending n (the walk
minorant suggests where: words whose running 30 o_j - 13 j stays
>= 0 forever describe a positive-probability event of the iid walk,
but converting walk probability to integer density at infinite horizon
is precisely the missing exchange). Either direction would sharpen the
K1 kill from "no vanishing-budget schedule" to a structural
positive-density obstruction; nothing in the door-4 verdict depends on
it.
