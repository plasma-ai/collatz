---
name: theory/g1_tower/L10460_literal_cap_obstruction_and_repairs
title: A literal fixed-cap obstruction and two fully paid repairs
desc: One finite unit prefix has no cap-two long-contact kernel, but admits exact paid heads at cap four and at the shorter normal contact.
id: L10460
statement: |
  Let S=(0,6,10,20,23,28,35,38,50,53,63,72,82,93,100,105) and F(z,u)=sum_(i=0..15) u^i z^(S_i). For Q_1,...,Q_4 in Z[z,u] with z-degree at most 46 and u-degree at most 2, the equations [z^l]sum Q_j F^j=0 for 48<=l<112 force every Q_j=0. The expanded matrix has 758 rows, 564 columns and rank 564 modulo 3. With u-degree at most 4, there is a vector satisfying the same equations whose head at z^47,u=2 is a ternary unit, with paid norm sum |q_(j,a,b)|2^b=1477031 and specialized norm 890383. At contact 94 and u-degree at most 2, such a head has paid norm 267502 and specialized norm 156342. Under z->z^D, n=48D, N=112D and degree bounds deg_z Q_j<=n-2, deg_u Q_j<=2, every head at degree n-1 vanishes, for every integer D>=1; other residue classes may have kernels. Both undilated paid witnesses are realized by the same positive exit x_0=582508896072274126537727430285749369726 through their complete finite words.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# A literal fixed-cap obstruction and two fully paid repairs

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10460_literal_cap_obstruction_and_repairs/_proof|_proof]]: Full modular rank proves the obstruction, literal witness replay proves the repairs, and a residue-class decomposition proves all dilations.

***

This is an author-recorded finite obstruction and constructive repair,
not a refutation of L527 or of cofinal cap-two availability along one word.
Its [_proof.md](_proof.md) states the exact computation and the dilation
argument. The coefficient witnesses and full matrix reconstruction are in
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/_index|the optimization-safe evidence]].

Run `uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py`
from the repository root. All claimed ranks, norms, equations and actual
source identities are recomputed, rather than read from saved verdicts.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|selected-price sketch]]
explains why the successful repairs remain finite upper bounds.

## Roadmap

The stated obstruction, dilation and witness repairs are proved at tier 0.
An affordable lift at unbounded same orders remains open.
