---
name: theory/g0_cycles/L7925_adjacent_unit_strip_collapse
desc: "A cyclic strip of adjacent positive integers that is total under literal unit phase maps contains a periodic row."
tags: []
sources: []
id: L7925
statement: |
  Let t>=1, alpha_i>=1 and n_i>=1 be integers with indices modulo t,
  and put a=sum alpha_i and F_i(x)=(3x+2^nu_2(x))/2^alpha_i for x>0.
  Suppose both F_i(n_i) and F_i(n_i+1) are integers in
  {n_(i+1),n_(i+1)+1} for every i. Then there is a positive integer
  periodic row B_i in {n_i,n_i+1} with F_i(B_i)=B_(i+1).
  After division by its common power of two, its canonical heights lie
  in {0,1,2}; its odd cores form a literal positive unit cycle represented
  by a positive t-word of exponent total a. If a<2t this cycle avoids 1,
  and the given strip contains a coalescing edge.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# theory/g0_cycles/L7925_adjacent_unit_strip_collapse

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_proof|_proof]]: A cyclic strip of adjacent positive integers that is total under literal unit phase maps contains a periodic row.

***

The [proof](_proof.md) classifies total adjacent edges. A reversing edge
cannot be followed by any total adjacent edge, so a cyclic strip induces
a nondecreasing map on two points and has a fixed point.

**Standing.** Complete author-recorded proof, tier 0. This is a conditional
consumer. No such strip has been supplied from every ordinary unit source,
and its canonical height restriction is not claimed complete.

**How to verify.** Read the proof. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|finite evidence]]
tests the local classification and named controls; the proof is not an
extrapolation from those tests.

## Roadmap

The local consumer is proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding|source-conditioned unit rounding argument]]
still needs a detached cyclic strip or another compatible integer rounding
from both closed ordinary unit modes. This theorem alone does not settle
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|the half-target supplier]].
