---
name: theory/g1_tower/L3908_equal_carry_bridge_obstruction
desc: Exact dyadic bridge equations permit compounding but forbid zero-offset transfer across deep ramp and burst spans.
tags: []
sources: []
id: L3908
statement: |
  Let F_1(Y)=3Y/2 and F_0(Y)=(Y+1)/2. Let u=g1^b start
  with zero, r>=1, and u' start with zero. An equal-odd identity
  F_(1^a u')(2^(-r')Y)=2^(-r)F_(1^D u)(Y), a>=0,
  holds exactly when |u'|=|u|+r, C_u'=C_u,
  r'=r+e(u)-e(u'), and a=D-r'. The normalized carry
  Q(u)=C_u/3^s(u) satisfies 1<=Q(u)<2^e(u) and
  Q(u)=3^r' Q(u'). Hence r'>=r+1 requires 2^e(u)>3^(r+1).
  For g=0(1^D_i 0) with every D_i>=3, Q(g)<27/11<3;
  for g=010(1^D_i 010) with every D_i>=7, Q(g)<15309/5537<3.
  In either span, no such identity has r'>=1, regardless of the
  number of factors or trailing odds b.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:10:57Z
---

# theory/g1_tower/L3908_equal_carry_bridge_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3908_equal_carry_bridge_obstruction/_proof|_proof]]: Proof with exact source, conductor and scope qualifications.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not been independently reviewed or formally verified.

This is a zero-offset, equal-odd obstruction. Nonzero offsets, mixed excess words and changing heads are outside its hypotheses.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/_index|changing-head construction]] explains the role in
the source-descent sketch. Its [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/evidence/_index|executable evidence]]
checks finite identities and certificates. The written argument, not a
finite scan, supports any unbounded quantifier.

## Roadmap

The stated proposition is closed at author standing. Admission of a paid
head for every hypothetical fixed H1 source remains open.
