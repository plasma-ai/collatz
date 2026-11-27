---
name: theory/g1_tower/L3910_negative_pair_bank_contraction
desc: A negative-offset two-run bank gives guarded source contraction and repairs a core-seven family at arbitrarily large depths.
tags: []
sources: []
id: L3910
statement: |
  For D,E>=1 let w=1^D0 1^E0 and a=100 1^D00 1^(E-1)0.
  In shifted shortcut coordinates, F_a(8Y-2)=F_w(Y), with equal
  odd counts and |a|=|w|+3. Every positive integer n realizing w
  and satisfying n=546 mod 729 has the positive smaller source
  u=(512n-345)/729 and T^(D+E+11)(u)=T^(D+E+2)(n),
  with donor word 1^6 a. For every E>=3 there are arbitrarily large
  D for which n=7*2^D-1 realizes 1^D0 1^E0 1 and satisfies that guard.
  Thus both adjoining run depths can be arbitrarily large in this
  family of finite ordinary sources.
status: proved
tier: 0
depends_on: [L3903]
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:10:57Z
---

# theory/g1_tower/L3910_negative_pair_bank_contraction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3910_negative_pair_bank_contraction/_proof|_proof]]: Proof with exact source, conductor and scope qualifications.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not been independently reviewed or formally verified.

The conductor guard is essential. These arithmetic progressions do not force a paid head on an arbitrary fixed H1 source. The positive-seed obstruction and the admissible seed-seven zero remain intact.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/_index|changing-head construction]] explains the role in
the source-descent sketch. Its [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/evidence/_index|executable evidence]]
checks finite identities and certificates. The written argument, not a
finite scan, supports any unbounded quantifier.

## Roadmap

The stated proposition is closed at author standing. Admission of a paid
head for every hypothetical fixed H1 source remains open.
