---
name: theory/g1_tower/L3301_slow_gap_formal_control
desc: |
  A formal H1 word has short good rows and real convergence while every fixed prime-power reduction is polynomial.
tags: []
sources: []
id: L3301
statement: |
  Let d_j=j+100 and g_j=2 lcm(1,...,m_j), where m_j is the
  largest positive integer with 2 lcm(1,...,m_j)<=sqrt(j+100).
  The formal word with successive odd and even run lengths d_j,g_j
  has H1 in the score 3d(t)-2t convention. With p_j=sum_(i=1..j)d_i
  and G_j=sum_(i<j)g_i, its reset series
  Phi(z)=sum_(j>=0)(2^g_j-1)2^G_j z^p_j converges absolutely
  at 2/3 in R. For every fixed prime p and a>=1 its reduction
  modulo p^a is a polynomial, also after fixed tail deletion and
  any permissible fixed integer content division. Its natural rows
  satisfy d_j-v3(2^g_j-1)>d_j/32, have length o(N_j), and carry
  depth mass asymptotic to N_j=sum_(i<j)(g_i+d_(i+1)); every fixed
  number of depths carries negligible mass. Also g_j=o(sum_(i<=j)d_i).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:59:10Z
---

# theory/g1_tower/L3301_slow_gap_formal_control

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3301_slow_gap_formal_control/_proof|_proof]]: A formal H1 word has short good rows and real convergence while every fixed prime-power reduction is polynomial.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent verification or kernel warrant.

This is a counterexample to inferring a fixed-prime nonrational source
from the displayed structural properties. The positive-clock bound and
real convergence do not remove it. No single positive integer is asserted
to realize the infinite word; no Collatz target is refuted.

## How to verify

Read the proof and run the [shared finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence/_index.md)
from the repository root using its documented command. The finite calculations
check the construction and controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has a complete author argument. The remaining
[original-prefix height and H1 transfer questions](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index.md)
are outside it. No proof of L527 or certified keystone is asserted.
