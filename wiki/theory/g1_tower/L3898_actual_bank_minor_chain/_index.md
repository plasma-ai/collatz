---
name: theory/g1_tower/L3898_actual_bank_minor_chain
desc: The unchanged integer bank gives a chain of complete specialized minor gcds determining the contact image index, root slope and value spacing.
tags: []
sources: []
id: L3898
statement: |
  In the actual-orbit setting of L3897 put N=2n, n<=H<N,
  r=N-H-1, T(q)=(Y+f(q))/(2-aq)=sum_j t_j q^j,
  F=(f_(k-l))_(H+1<=k<N,0<=l<=H),
  Tmat=(t_(k-l))_(H<=k<N,0<=l<=H), and
  w=(2^l*a^(H-l))_(0<=l<=H). If delta_j is the positive gcd
  of all j by j minors of a rank-j matrix, delta_0=1, put
  g_F=delta_r(F), g_T=delta_(r+1)(Tmat), and
  g_ST=delta_(r+2)([w;Tmat]). Then t_j=2^(J_j-1)Y_j
  is an integer divisible by 2^J_j, where Y_j is the chart bank
  at the odd endpoint before odd step j. Moreover g_F|g_T|g_ST.
  The raw integer image index is 2^N*g_ST/g_F, its bank-value
  gcd is 2^N*g_T/g_F, and its primitive root slope is g_ST/g_T.
  Complete odd saturation removes the odd parts of these quantities:
  its determinant, value gcd and positive root slope are respectively
  2^(N+v2(g_ST)-v2(g_F)), 2^(N+v2(g_T)-v2(g_F)), and
  2^(v2(g_ST)-v2(g_T)). In particular v2(g_T/g_F)>=J_(N-H-1).
  At H=n one has g_ST=|h_n|. If D_l is (-1)^l times the
  determinant of Tmat with column l omitted and P=sum_l D_l q^l,
  then a^n P(2/a)=(-1)^(n(n+1)/2)h_n and
  [Pf]_(<=n)(2/a)=-Y P(2/a); P/g_T is a primitive integer
  generator of the bank-root polynomial line. These are complete
  integer gcd identities, not asymptotic size or multiplicity estimates.
status: proved
tier: 0
depends_on: [L3897]
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# theory/g1_tower/L3898_actual_bank_minor_chain

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3898_actual_bank_minor_chain/_proof|_proof]]: Actual endpoint integrality, primitive adjacent differences and Smith reduction compute the complete root and value content.

***

Author-recorded, tier 0. The [proof](_proof.md) uses unimodular row
completion and Smith reduction, retaining all specialized minors.
[[theory/g1_tower/L3897_variable_degree_contact/_index|L3897 supplies the full contact rank, complete image and actual-bank precision]].

The [shared exact evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence/_index.md)
independently compares Smith divisors with full integral image gcds,
including the transverse odd factor 11 at seed 6171, n=8.
These finite checks confer no independent verification tier.

## Roadmap

The complete divisor identities are proved. Their joint size with the
real quotient metric is the open input in
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/block_metric|the block-metric comparison]].
