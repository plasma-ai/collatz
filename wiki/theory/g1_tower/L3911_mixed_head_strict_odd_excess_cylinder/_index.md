---
name: theory/g1_tower/L3911_mixed_head_strict_odd_excess_cylinder
desc: A complete finite cylinder needs positive odd excess for descent and admits an explicit mixed head with excess eleven.
tags: []
sources: []
id: L3911
statement: |
  Let W=1^7 0 1^12 0^9 1^12 00, of length 43 and odd count 31.
  Every positive integer n realizing W has no smaller positive
  u with T^L(u)=T^43(n) whose length-L parity word has at most 31
  odd letters, for any L>=0. Nevertheless, for every integer R>=0,
  n=688923490960567935+1558201490605080576*R realizes W and
  u=509738126003734527+1152921504606846976*R is positive and smaller,
  with T^60(u)=T^43(n) and 42 odd steps in the donor word.
status: proved
tier: 0
depends_on: [L3904]
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:10:57Z
---

# theory/g1_tower/L3911_mixed_head_strict_odd_excess_cylinder

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3911_mixed_head_strict_odd_excess_cylinder/_proof|_proof]]: Proof with exact source, conductor and scope qualifications.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not been independently reviewed or formally verified.

The no-fewer-odd conclusion uses an exact finite state census plus an analytic bound for every larger clock price. The positive-excess family is a fully integral finite-cylinder construction, not an H1 occurrence theorem.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/_index|changing-head construction]] explains the role in
the source-descent sketch. Its [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/evidence/_index|executable evidence]]
checks finite identities and certificates. The written argument, not a
finite scan, supports any unbounded quantifier.

## Roadmap

The stated proposition is closed at author standing. Admission of a paid
head for every hypothetical fixed H1 source remains open.
