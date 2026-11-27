---
name: theory/g0_cycles/L2564_original_rank_envelope/_proof
desc: "An exact finite bound contains every target of lower original primitive rank without assuming a bound on transients."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2564_original_rank_envelope/_proof

***

The [[theory/g0_cycles/L2558_finite_return_root_graph/_index|exact return-root maximum L2558]] applies at each rotation of an actual r-cycle. Hence every phase of that cycle is at most H_r. A cycle of rank below (K,M) either has r<K and lies below H_r<=B, or has r=K and maximum strictly below M<=B. This proves the covering assertion, including shorter targets with larger maximum than their source.

At each actual step, an odd denominator can only lose factors. A finite initial collection whose denominators divide q stays on the common odd q-grid while positive. That grid has finitely many points at most B. Follow each actual edge until the path exits (0,B], meets an already classified path, or repeats a state. A repetition certifies an actual primitive cycle by taking the segment from its first occurrence to its first repetition. Check every edge and the seam, reject fixed points, and accept only the rank comparison against the original source. This finite procedure does not replace the source by a repetition and does not infer period from a chosen prefix length.

A path that leaves the interval can later return. The covering theorem is about target cycles, not their basins, so the finite procedure is not a complete test for unrestricted reachability from a seed. Nor does it imply that any selected source center belongs to a useful basin. These are the remaining supplier obligations.

For multiplier three, b>0 and B>b, an escape from x<=B to T(x)>B must have exponent one: exponent at least two gives T(x)<=(3B+b)/4<B. Thus an escape requires 3x+b>2B. This locates the exit strip, but does not prove that source-derived seeds avoid it.

The original rank guard is essential. A 48-cycle with conductor 233 and maximum 1117/233 lies below the eight-phase source maximum 4741/233 but has higher rank. Under ordinary forcing 59, a period-eleven cycle with maximum 139 lies below the period-six source maximum 559. Conversely a seed from that period-eleven source reaches the six-cycle with maximum 1399, which has lower rank despite its larger height. The [[research/g0_cycles/higher_support_literal_descent/source_completion/controls|literal controls]] preserve every row. The procedure is defined for the signed and multiplier-five controls as well, and asserts no uniform success for any of them.
