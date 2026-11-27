---
name: theory/g2_divergence/L4700_square_band_seed_irrationality
title: Irrational sources for square bands with arbitrary middle swaps
desc: Every infinite tape in the specified slow-depth square-band family has an irrational two-adic source; a backward ternary carry valuation prevents small macro forms from vanishing.
tags: []
sources: []
id: L4700
statement: >-
  For j>=0 let D_j=8+floor(sqrt(j)). Let e_D be the largest positive integer
  congruent to 2 modulo 6 such that 3^(6D+8)/2^(7D+13+e_D)>=4/3.
  At stage j concatenate four blocks 1^d0, with depths either
  (D_j,D_j+2,D_j+1,D_j+3) or (D_j,D_j+1,D_j+2,D_j+3), then
  (110)^(D_j+1), then 0^e_(D_j). The choice of middle order is independent
  at every stage. For every resulting infinite binary tape, the unique
  two-adic source under T(x)=x/2 for even x and (3x+1)/2 for odd x is
  irrational. In particular its least nonnegative source residues do not
  stabilize at any ordinary nonnegative integer. The conclusion concerns
  exactly this grammar, not all formal H2 or divergent positive tapes.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:58:52Z
updated: 2026-10-28T13:51:21Z
---

# Irrational sources for square bands with arbitrary middle swaps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4700_square_band_seed_irrationality/_proof|_proof]]: Small binary-kernel vectors have a ternary nonvanishing certificate at each depth transition, and their binary precision outruns the height of one fixed rational source.

[[theory/g2_divergence/L4700_square_band_seed_irrationality/canonical_period|canonical_period]]: An alternative proof for the constant-choice subfamily uses the first mismatch with a whole-stage periodic continuation and pays the entire original prefix.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0. No
independent examination or Lean warrant is asserted. The finite computations
check identities and examples; the infinite conclusion rests on the
[proof](_proof.md). L528 remains open.

**Scope.** The grammar is the one used in
[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_index|L4902's failure of three specified primitive banks]].
That claim supplies the comparison, not a premise of the proof here: the
grammar, multipliers and new forms are re-derived. Thus failure of those
three banks does not imply failure of all original-source carry forms.
The general divergence problem is framed by the
[[theory/g2_divergence/_index|g2 divergence chapter]].

**Verification record.** The full argument is author-recorded. Its local
valuation selector, middle-swap difference, same-source divisibility and
signed/quinary controls have
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|re-runnable exact finite evidence with declared domains]].
There are no unexamined external theorems in the proof.

## Roadmap

The stated family is excluded at author standing. The
[[theory/g2_divergence/L4700_square_band_seed_irrationality/canonical_period|whole-period argument]]
gives a separate proof for the constant-choice subfamily, retaining the
first mismatch and the full original prefix price. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|general seed-residue construction]]
retains a separate open height and nonvanishing problem for arbitrary actual
shallow returns. Neither H2 nor real divergence has been shown to force the
square-band grammar or its boundary valuation.
