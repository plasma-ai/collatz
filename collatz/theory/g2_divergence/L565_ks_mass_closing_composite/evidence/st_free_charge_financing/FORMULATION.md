---
name: theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/FORMULATION
title: P-2 formulation registered before computation
desc: |
  P-2 pre-registered formulation — rounded Theta proxies, the eps-1
  non-dipping predicate, the exact post-exit chained-run convention,
  and the finite shape classifier, fixed before enumeration.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# P-2 formulation registered before computation

## Route formulation (verbatim)

> Extend the L341-style exhaustive orbit-free census (j = 10/12/14,
> exact integers, minutes of runtime) to tabulate per level (i) the
> maximum runs chained by a returned non-dipping beyond-threshold window
> and (ii) the gap-weighted count Sigma_g g W_j(g) over gap >
> Theta_eps(j), against the 0.66j display and the 2^j/j^3 shape.

## Sharpening forced by the filed G4 gap

The route itself says the exact `Theta_eps` is not pinned. Therefore this probe cannot honestly test the exact class. It tests both filed rounded proxies:

- slope proxy A: `10000*g > 6637*j`;
- ceiling proxy B: `g > ceil(6637*j/10000)`.

It records both separately; any obstruction is to the displayed proxy instantiation, not automatically to the unpinned exact-Theta mint.

Use epsilon=1, the assembly value named by L341, and call a returned window non-dipping when every strict-interior odd point stays at least `2^m`, `m=j-ceil(4 log2 j)`. For j in {10,12,14}, m<0, so this filter is vacuous; the output records that rather than pretending a nontrivial dip test.

A “run chained after the exit” is sharpened to the exact count of maximal constant-dyadic-block segments among the `g` post-exit odd points, including the first-return point and excluding the exit point. This is the natural exact object bounded definitionally by `g`; the report also records `g`, so REVIEW can reject this convention without losing the census.

For each proxy and j define `S_j = sum g` over qualifying windows and the exact normalized coefficient `Q_j=S_j*j^3/2^j`. The pre-registered classifier is:

1. `DISPLAY-HOLDS` if at every j the chained-run display `runs <= 0.66j+1` holds by exact cross-multiplication and `Q_14 <= Q_12 <= Q_10` for both proxies (finite shape-consistency, not a proof of big-O).
2. `DISPLAY-FAILS-AT-j` if a chained-run witness violates `runs <= 0.66j+1`, or if `Q_j` increases at two consecutive sampled transitions for either proxy; report the first offending j and witness/statistic.
3. `INCONCLUSIVE` otherwise.

The coefficient-1 inequality `S_j <= 2^j/j^3` is printed but is not used as a falsifier, because the route asks for an asymptotic shape and gives no constant. All enumeration, thresholds, ratios, pins, and return tests use integers/Fractions. Domain is exhaustive over every odd exit in B_j for j=10,12,14, with a 100,000 Syracuse-step cap per candidate and a 300-second whole-run guard; a hit on either guard is `INCONCLUSIVE` on the largest complete prefix.
