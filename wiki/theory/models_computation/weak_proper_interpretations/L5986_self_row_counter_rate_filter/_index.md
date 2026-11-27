---
name: theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter
desc: "A singleton zero self row and an odd minimum containing self impose a positive sum of self weights."
tags: []
sources: []
id: L5986
statement: |
  Let nonnegative finite counters evolve by constant-free floored sparse
  min/max digit maps with fixed p(1)>=0. Suppose the zero readout is
  max(0,p_0+z), z>=-1, and the odd readout is an outer-zero-floored
  minimum containing p_0+a. If W(n)=floor(log_2 n)+p_0(n) is weak on
  every actual shortcut Collatz edge n>=3, then
  z+a>=2*(theta-1)/(theta+1), theta=log_2(3), and hence z+a>=4/9.
  In particular, if z<0 and z+a<0, the actual edges
  (4^(r+1)-1)/3 -> 2^(2r+1) violate weakness for all sufficiently large r.
  For the general counter class of L5980, its necessary one-digit game
  region may use threshold 7/12 in place of 1/2.
status: proved
tier: 0
depends_on: ["L5347", "L5980"]
created: 2026-10-27T11:50:49Z
updated: 2026-11-17T00:21:39Z
---

# theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter/_proof|_proof]]: Alternating numerals and a suffix-maximum envelope force positive self drift.

***

## Meaning and dependency roles

The [proof](_proof.md) uses a scalar suffix maximum as an upper envelope.
[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|L5347]] supplies the arithmetic sandwich with expansion ratio
2*theta/(1+theta). [[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_index|L5980]] supplies the one-digit game-region
theorem at any rational threshold below theta-1. The exact integer
inequalities 3^7>2^11 and 3^12>2^19 give the displayed rational filters.

The first filter applies only when the zero readout is singleton self and
the odd minimum actually contains self. It does not restrict other supports.
The power-of-two examples are distinct starts, not one divergent orbit.

## Standing and verification

Author-recorded, tier 0. No independent whole-statement examination is
retained. The finite evidence tests the stated interfaces and exact inputs;
it does not certify the universal asymptotic argument or Collatz boundedness.
The proof and every consumed author result retain that qualification.

The general proof is noncomputational. Exact replay of the retained rational
example and its symbolic power-of-two failure is included in the
[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/_index|support-reduction evidence]].

## Roadmap

These necessary filters are imposed in the
[[research/models_computation/weak_proper_interpretations/counter_construction|counter construction's finite formulas]];
they do not provide sufficient comparison invariants, and
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]] excludes
the construction itself.
