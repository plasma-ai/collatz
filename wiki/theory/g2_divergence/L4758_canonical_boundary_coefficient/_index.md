---
name: theory/g2_divergence/L4758_canonical_boundary_coefficient
title: "Canonical coefficient of a literal P5 boundary"
desc: "The first-boundary real inequality fixes the periodic coefficient as a least residue, with its full period height retained."
tags: []
sources: []
id: L4758
statement: |
  Let D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1),
  and let a literal first boundary Y have complete chronological greedy past
  u^n from its positive ordinary root R, with n>=1 and u nonempty on {2,3}.
  For data(u)=(t,o,E), define E_empty=0, E_wd=3^d*E_w+2^(T_w+d),
  t=sum(d+1), o=sum(d), Q=3^o-2^t. Put e=no and
  s=e-K_b(Y), where b(Y)=floor(log_2 Y), K_b=min{k:3^k>2^(b+1)}.
  Then there is a positive integer C with
  Q*R+E=C*2^(nt), Q*Y+E=C*3^e, and
  0<C<Q, 4 divides C, C=[E*2^(-nt)]_Q, C>Q/(6*3^s)>=Q/54.
  Here brackets mean the least nonnegative residue, and 0<=s<=2.
  Also 4<=R<2^(nt), so R is the unique positive representative below
  2^(nt) of the complete past's affine congruence. These conditions are
  necessary; they do not replace the literal greedy-past or boundary guards.
status: proved
tier: 0
depends_on: [L4100]
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T15:00:49Z
---

# Canonical coefficient of a literal P5 boundary

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4758_canonical_boundary_coefficient/_proof|_proof]]: Coprime affine denominators, a real first-crossing bound and the invariant inverse interval give the exact coefficient residue.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is asserted.

[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100 supplies the literal good-root boundary and the surplus range 0<=s<=2]].
The [proof](_proof.md) combines that real boundary inequality with the
entire ordinary past. The coefficient is a function of the same word and
repetition count; it cannot be selected independently at different cuts.

## Roadmap

The stated normal form is proved. Its application to
[[theory/g2_divergence/L4759_literal_233_boundary_exclusion/_index|the complete 233 boundary family]] excludes that family.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/periodic_classes|other canonical period classes]] retain four
unresolved progressions. Uniform separation over growing primitive words
and unrestricted H2 coverage remain open.
