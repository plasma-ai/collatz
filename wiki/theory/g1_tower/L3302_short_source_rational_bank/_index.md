---
name: theory/g1_tower/L3302_short_source_rational_bank
desc: |
  A bounded source with nonrational ternary reduction and rational bank has cofinally cheap character rows at its original tail.
tags: []
sources: []
id: L3302
statement: |
  Let m_r=2^(2^r), f(z)=sum_(r>=0)z^m_r/(1-z^(2m_r)), and
  Phi(z)=1+(3z-2)f(z). Then Phi has bounded integral coefficients,
  nonrational reduction modulo 3, and Phi(2/3)=1 in both R and Q_2.
  For D_r=2m_r, B_r=1-z^D_r, C_r=B_r sum_(i<=r)z^m_i/(1-z^(2m_i)),
  and A_r=B_r+(3z-2)C_r, both degrees are D_r, A_(r,D_r)=-1,
  ||B_r||_1=2, and B_r Phi-A_r has order m_(r+1).
  For each 1<t<2 and all sufficiently large r these pairs belong
  to Gamma(D_r,floor(tD_r)+1), whose reduction modulo 3 has evaluation
  rank two at every nonzero auxiliary point. At 2/3 their cleared
  integer values satisfy a_r=b_r!=0. The coefficient-tail values
  are T_k=3 f_(k-1) in {0,3} for k>=1.
status: proved
tier: 0
depends_on: [L3297]
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:59:10Z
---

# theory/g1_tower/L3302_short_source_rational_bank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3302_short_source_rational_bank/_proof|_proof]]: A bounded source with nonrational ternary reduction and rational bank has cofinally cheap character rows at its original tail.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent verification or kernel warrant.

This refutes automatic rational exclusion from a short-character theorem
on a source class without its needed tail closure. The source is not a
literal reset source. The [conditional tail criterion](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/scope.md)
retains its additional hypotheses. No comparison of the whole remaining
height problem with L527 follows from this example.

**Conventions.** Gamma(D,L) consists of all integral pairs (A,B) with
degrees at most D and B Phi-A=O(z^L). Reduction means the reductions
of these integral pairs; the proof checks their full span over F_3.
The coefficient tail is T_k=sum_(i>=0)phi_(k+i)(2/3)^i in Q_2.

## How to verify

Read the proof and run the [shared finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence/_index.md)
from the repository root using its documented command. The finite calculations
check the construction and controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has a complete author argument. The remaining
[original-prefix height and H1 transfer questions](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index.md)
are outside it. No proof of L527 or certified keystone is asserted.
