---
name: theory/models_computation/L7971_characteristic_relative_return_exclusion
desc: |
  L7971: Exact cyclic carry kernels exclude relative triple returns
  for four characteristic blocks, and all powers of three of them.
tags: []
sources: []
id: L7971
statement: |
  Define A(x)=2x/3 on integers divisible by 3 and
  B(x)=floor((4x+1)/3) on all integers. Put s_0=0,
  s_j=bit_length(3^j) for j>0, and c_j=s_(j+1)-s_j.
  Let W_q be the word c_1,...,c_q, interpreting 1 as A and 2 as B.
  For q in {41,53,306,665}, no three ordinary positive integer
  paths through W_q have distinct initial values x<x+u<x+v
  and terminal values y<y+u<y+v with the same offsets 0<u<v.
  For q in {41,53,306} this holds with W_q replaced by W_q^r
  for every integer r>=1. Consequently no bounded relative triple
  path follows the infinite periodic driver W_q W_q ... for these
  three q. No conclusion is asserted for the infinite critical driver.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:19:50Z
updated: 2026-10-28T00:20:46Z
---

# theory/models_computation/L7971_characteristic_relative_return_exclusion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7971_characteristic_relative_return_exclusion/_proof|_proof]]: Reduce relative returns to compatible correction codes and enumerate
their cyclic integer carries with a derived finite bound.

***

**Standing.** Author-recorded computational proof, tier 0. The
[[theory/models_computation/L7971_characteristic_relative_return_exclusion/_proof|proof]]
reduces all possible relative returns to complete finite carry searches.
Their bounds are derived, rather than chosen as endpoint cutoffs. The
[[research/record_depth_duality/evidence/_index|executable evidence]]
recomputes the kernels and the whole boundary graphs using exact arithmetic.
No independent review or kernel formalization is claimed.

The word starts after the initial letter of the anchored critical driver.
The [[research/record_depth_duality/annular_cycles/characteristic_composition|characteristic phase]]
must be retained when using it. The smaller blocks of lengths 5 and 12
do have relative triple returns and remain in the evidence as controls.

## Roadmap

The [[research/record_depth_duality/annular_cycles/carry_kernels|open carry interface]]
retains unequal endpoint gaps. No diameter-dependent bound for arbitrary
transients, or for the actual nonperiodic mixture of characteristic blocks,
follows from this fixed-return theorem. The logarithmic depth, wide-path
coverage and coefficient-three FAST inputs remain open.
