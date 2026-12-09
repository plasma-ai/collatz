---
name: theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect
desc: "A qualified linear-height bound for P/Q paths gives an effective defect-count bound for literal P/Q/R cycles and excludes exactly one R return."
tags: []
sources: []
id: L2910
statement: |
  Put b=2^H and J_H={h in Z:b<=h<2b, h=3 mod4, 3h+1>=4b}.
  Use literal first returns of the ordinary odd 3x+1 map between
  these holes, with every intermediate odd state below 4b.
  Let P=(1,2), Q=(1,1,3), R=(1,3,1) be the physical exponent words;
  for P and Q the intermediate states are in [2b,4b).
  Conditional on L328's explicitly qualified effective inequality,
  every path of P/Q returns has at most 2 ceil(H/3)+1 edges, for
  every integer H>=0. A primitive ordinary cycle using only P,Q,R,
  with r R returns, N return edges, and K physical odd steps, would
  have r>=1 and satisfy
  N<=r(2 ceil(H/3)+2), K<=r(2H+10),
  K<r(26+(143/5)log_2 K) and K<128r log_2(4r).
  No such cycle has r=1. These conclusions require no rank-rotation
  hypothesis on the full P/Q/R cycle and no computational period floor.
status: proved
tier: 0
depends_on: [L328, L2280]
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/_proof|_proof]]: Short homogeneous contexts have only linearly many possibilities, ordinary spacing forbids repetition, and a complete finite remainder excludes one exceptional R return.

[[theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/evidence/_index|evidence/]]: Exact low-height strip counts, infinite-tail constants, long ordinary paths, the complete one-R word remainder, and a literal obstruction to forgetting Q/R decorations.

***

**Standing and dependencies.** Author-recorded, tier 0. The proof consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
logarithm estimate]], including its published-source, proof-unverified
qualification, and [[theory/g0_cycles/L2280_short_dyadic_return_exclusion/_index|L2280's
source-free P/Q cycle exclusion]] at author standing. No Hercher bound,
unprinted asymptotic threshold, independent review, or Lean result is used.

The path bound controls the cost of eliminating P/Q forest paths in the
[[research/g0_cycles/dyadic_hole_lifting/_index|complete dyadic boundary]].
The one-R conclusion extends that elimination to a uniformly specified
closed family. The number of R returns is not bounded uniformly, and
other physical return words remain outside the P/Q/R alphabet. Thus
this is neither a proof of L526 nor a claimed weaker keystone.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/evidence/main.py
```

## Roadmap

The stated P/Q path dwell bound and single-R exclusion are closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Bounding multiple R returns and covering physical return words beyond the P/Q/R alphabet in [[research/g0_cycles/dyadic_hole_lifting/_index|the dyadic-hole lifting sketch]] remain open.
