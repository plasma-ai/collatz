---
name: theory/g2_divergence/L4784_positive_gain_rational_sign
title: Positive two-adic gain and the sign of rational targets
desc: Unbounded precision minus positive rational height characterizes the two-adic integers that are not negative rationals.
tags: []
sources: []
id: L4784
statement: |
  For alpha in Z_2 and integer T>=0 let G_T(alpha) be the maximum,
  over integers p>=0 and q>=1, of min(T,v_2(q alpha-p))-log_2 max(p,q),
  with v_2(0)=infinity. This maximum exists. Then
  sup_T G_T(alpha)=infinity if and only if alpha is not a negative
  rational. If alpha=-A/B with positive integers A,B, every such pair
  satisfies v_2(q alpha-p)-log_2 max(p,q)<=log_2(A+B)-v_2(B).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T10:26:06Z
---

# Positive two-adic gain and the sign of rational targets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4784_positive_gain_rational_sign/_proof|_proof]]: Positive integer numerators bound negative rational targets; reduced lattices provide positive approximants for irrational targets.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. There is no
independent examination or Lean warrant. The proof uses elementary
two-dimensional lattice reduction and integer positivity.

The sign restriction is essential. A negative rational is represented
exactly by a signed approximant, but every nonnegative approximant
pays its positive numerator. There is no uniform T/2 growth rate in
the assertion for irrational targets.

The [proof](_proof.md) gives the complete argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/_index|source-lattice analysis explains why the arbitrary-future gain hypothesis is an equivalent restricted exclusion target]];
this classification does not rule out constructing approximants from
additional code structure. In particular it does not invalidate
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|L4783's explicit Thue-Morse supplier]].

## Roadmap

The stated characterization is proved at author standing. Effective
gain from a prescribed code, separation at the first boundary, and
arbitrary ordinary-source coverage are additional obligations.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/evidence/_index|exact gain, guard and lattice evidence]].
Its finite gain witnesses are lower bounds, not computed maxima.
