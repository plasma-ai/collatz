---
name: research/g1_tower/consecutive_germ_empty_l378/doors/long_range_zero_law
desc: |
  Refutation-side approach: extend the zero law to long-range germ
  returns (same mantissa, other deep points between). Walled by the
  polynomial-quantum ceiling — every Diophantine floor is c/o at
  best, so counting kills cannot exclude growing-word chains; the
  face is priced at X^{-1/2}, never forbidden.
tags: []
sources: []
status: walled
created: 2026-07-23T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/consecutive_germ_empty_l378/doors/long_range_zero_law

[[research/g1_tower/consecutive_germ_empty_l378/doors/_index|..]]

***

**The approach.** L378 kills germ returns at consecutive scale. The
natural push is to kill them everywhere: show that no positive
T-orbit ever repeats a mantissa at deep points at all, closing the
entire germ face of the re-anchoring surface.

**Status: walled.** The available input on the long-range face is
Diophantine: a germ return with o odd steps pays drift
Delta > 1/(57 o) inside the continued fraction fence (see
[fenced_quantum.md](../../../../../theory/g1_tower/L378_consecutive_germ_empty/fenced_quantum.md)), and the genre cannot
do better — by the three-distance structure of the multiples of
log2(3) mod 1, no per-o floor beats c/o, so the fence already
realizes the endpoint of what bounded partial quotients can give.
(The three-distance structure invoked here has its printed base in
the Alessandri-Berthe survey on
[[../library/dynamics_symbolic|the dynamics/symbolic shelf]] —
carded as citation base; the wall judgment consumes no printed theorem
at strength.)
Summing any such floor over a chain of germ returns with word
lengths o_i growing like i^{1+eps} converges: counting arguments
built on per-return Diophantine prices can bound the *rate*
(X^{-1/2}, with explicit constants) but can never reach a zero law
against growing words. The wall is a judgment about a genre of
inputs, not a theorem naming one obstruction: any zero law on this
face must read the ledger C_W through something other than the size
of its drift — which is exactly the positional/2-adic reading the
consecutive-face theorem uses, and that reading is confined to
consecutive scale by the sandwich fact that every long-range germ
return strictly contains an interior deep re-anchoring whose
mantissa moves.

**What the wall does not block.** Sharpening the rate (better fences,
longer certified continued fraction ranges), lowering the crossover,
or a genuinely non-Diophantine reading of C_W at long range — any of
those would reopen this door; the last would be a new mechanism, not
an extension of the present ones. The priced face is consumed as it
stands: [[theory/g1_tower/L427_recycling_funnel/_index|the recycling
funnel's leg (c) rides the X^{-1/2} rate law, carrying this wall as
one of its named gaps]].
