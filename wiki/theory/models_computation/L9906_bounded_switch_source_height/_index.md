---
name: theory/models_computation/L9906_bounded_switch_source_height
title: "A fixed switch bound forces linear source height"
desc: "Nondegenerate S-unit normalization gives an ineffective height law for GE_bin runs with bounded switch count."
tags: []
sources: []
id: "L9906"
statement: "For every integer R>=0 and real c<(14-log_2(243))/3, there is a constant C>=0 such that every positive-integer chain t_0,...,t_j with j>=1, 128t_(i+1)=243t_i-d_i and d_i in {8,9}, and at most R indices 1<=i<j with d_i!=d_(i-1), satisfies bitlen(t_0)>=c*j-C. The constant may depend on R and c and is not made effective."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:57:18Z
---

# A fixed switch bound forces linear source height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9906_bounded_switch_source_height/_proof|_proof]]: Endpoint dominance proves nondegeneracy; primitive normalization and Evertse finiteness give the stated slope.

***

**Statement.** For every integer R>=0 and real c<(14-log_2(243))/3, there is a constant C>=0 such that every positive-integer chain t_0,...,t_j with j>=1, 128t_(i+1)=243t_i-d_i and d_i in {8,9}, and at most R indices 1<=i<j with d_i!=d_(i-1), satisfies bitlen(t_0)>=c*j-C. The constant may depend on R and c and is not made effective.

**Standing.** Author-recorded, tier 0, using the published integer
finiteness theorem specified in the [proof](_proof.md). There is no
independent examination or Lean construction. The constant depends on
the fixed switch bound; the result does not exclude arbitrary aperiodic
positive-integer GE_bin itineraries.

**External premise.**
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's Corollary 1 supplies finiteness of primitive nondegenerate tuples with small non-S product]].
The source statement is imported, not re-proved here.

**Construction consequence.**
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/switch_arithmetic|The switch arithmetic identifies the missing uniformity]]
and the distinct integer clock whose global lower bound remains open.

**How to verify.** Read the proof and the cited source interface. Run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py --part switch_words`
from the repository root. Its finite checks replay identities, native
guards and counterexamples; they do not prove the imported theorem or
compute its ineffective constant.

## Roadmap

The stated fixed-switch estimate is closed at author standing. A bound
uniform as the switch count grows remains a separate open obligation.
