---
name: theory/g1_tower/L3319_odd_unit_head_obstruction
desc: |
  A positive quadratic-support series matches clock-one valuations and two
  dyadic banks, but confines every sufficiently small head to an evaluation kernel.
tags: []
sources: []
id: L3319
statement: |
  Put xi=2/3 and p_j=j(j+13)/2. There are positive odd integers
  u_j<2^(j+10) such that Phi(Z)=sum_(j>=0)2^j u_j Z^p_j has
  real radius one, Phi_R(xi)<2048, Phi_2(1)=-1 and Phi_2(xi)=-27.
  Phi is not rational over Q. Its coefficient at p_j has exact
  dyadic order j, but its finite ordinary cumulative sums are not
  the literal clock-one powers: u_0=741 rather than one.
  For every integer D>=256 put L=ceil(9D/5), K=2D+2-L and
  m=floor(D/32). If B=H+T is integral, deg H<m, ord T>=K,
  deg B<=D, max_i |B_i|<=2^(D/32), and A=[B Phi]_(<=D)
  satisfies B Phi-A=O(Z^L), then H(2/3)=0.
  Here ord(0)=infinity. No literal Collatz word or divergent
  positive integer orbit is asserted by this construction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:50:25Z
updated: 2026-10-28T05:05:42Z
---

# theory/g1_tower/L3319_odd_unit_head_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3319_odd_unit_head_obstruction/_proof|_proof]]: Coupled residuals construct two exact dyadic values; a finite head cone
and ordinary integer size force small legal heads to vanish at two thirds.

[[theory/g1_tower/L3319_odd_unit_head_obstruction/evidence/_index|evidence/]]: Exact checks of both residual recurrences, the coefficient and positive-head
bounds, the forced literal recurrence, and the original cyclic roots.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
constructs the series recursively and proves the uniform degree threshold.
The [exact finite evidence](evidence/_index.md) checks both residual
identities, the coefficient and cone bounds, and the original cyclic roots.
No independent verification or whole-pillar solution is claimed.

**Role.** The [positive-head supplier](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/finite_positive_heads.md)
cannot obtain a small head outside its evaluation kernel from coefficient
positivity, quadratic support, clock-one valuations, real convergence and
the dyadic value at one alone. The countermodel has all those properties
and retains the ordinary bank (Z^3 Phi)_2(xi)=-8. Every nonroot form
at that bank still obeys the ordinary integer divisor bound.

The missing literal identity is the finite, ordinary equality
1+sum_(i<j)c_i=2^G_j together with c_j=(2^g_j-1)2^G_j.
Matching the limiting dyadic value at one does not supply that equality.
Thus this result does not refute a supplier using the actual coupled
support and clock coefficients, and does not settle L527.

## Roadmap

The stated countermodel and head confinement are closed at author standing.
A directional height estimate using the exact finite cumulative powers
remains open for the literal source.
