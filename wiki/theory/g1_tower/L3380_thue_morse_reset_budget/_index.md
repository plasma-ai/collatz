---
name: theory/g1_tower/L3380_thue_morse_reset_budget
desc: |
  An explicit auxiliary polynomial gives a uniform rational-approximation
  bound for a Thue-Morse product and a height budget for its reset blocks.
tags: []
sources: []
id: L3380
statement: |
  Put t_j=s_2(j) mod 2 and let F(z)=product_(j>=0)(1-z^(2^j)) be a
  formal integer power series.
  For an integer d>=2 put A=2d+3 and z_d=2^A/3^(2d+1). If r is rational and
  H(r)=max(|u|,v) for its reduced expression u/v with v>0, then
  v2(F(z_d)-r)<=15 log2 H(r)+12A; in particular F(z_d) is irrational.
  For an integer n>=1 and either choice e_j=d+t_j or e_j=d+1-t_j,
  0<=j<2^n, let Phi be the chronological composition of
  f_e(Y)=3^e(Y+1)/2^(e+1), and put K=(2d+3)2^(n-1).
  For every rational Y with Phi(Y) in Z_2,
  K<15 log2 H(Y)+97d+134.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:30:00Z
updated: 2026-10-26T10:38:23Z
---

# theory/g1_tower/L3380_thue_morse_reset_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3380_thue_morse_reset_budget/_proof|_proof]]: A concrete polynomial with residual -8z^11, its Mahler iterates,
complete rational height accounting, and paired reset composition.

[[theory/g1_tower/L3380_thue_morse_reset_budget/evidence/_index|evidence/]]: Exact auxiliary-series, valuation, common-denominator, paired-reset,
finite-realizer and cyclic-control checks for the uniform block budget.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
and includes the auxiliary polynomial, rational height, exact block map,
and nonvanishing argument. The [finite checks](evidence/_index.md)
recompute its algebra. No independent verification is asserted.

**Purpose.** This supplies arithmetic compression of a block whose depth
word need not repeat a shorter block. It is different from
[[theory/g1_tower/L3160_repeated_reset_compression/_index|compression by
literal repeated reset blocks]]: the paired substitution creates a
functional equation and a fixed nonlinear auxiliary polynomial.
[[theory/g1_tower/L3381_slow_cube_free_h1_exclusion/_index|The slow
cube-free H1 exclusion]] uses the uniformity in d and a rational backward
extension whose height remains charged to one original integer.

The statement does not bound the actual-chain loss U on arbitrary words.
It does not exclude the three-reset staircase or prove L527. No claim of
novelty for Mahler's method or for Thue-Morse products is made.

**Source comparison.** The
[[../library/wang_xu_2006_padic_transcendence_measures_mahler/_index|held
Mahler measure theorem]] permits a first-order functional equation but
has constants depending on the evaluation point. It is context, not a
premise. The proof here gives the particular uniform constants directly;
neither that source nor Evertse's theorem is imported.

**Integrality and controls.** The finite bound assumes that its rational
endpoint is 2-adically integral. It charges the height of its original
rational starting point, including its denominator. Its integer-orbit
application cannot replace that start by a new small seed. Periodic
cycle words are outside the Thue-Morse block hypothesis. The proof also
shows explicitly why the chosen polynomial's numerical inequality does
not transfer uniformly to multiplier 5.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|whole-target
dimension-loss sketch]] keeps the source gap and the block-coverage gap
separate. The displayed bound is proved at author standing. A whole-L527 use needs
an arithmetic compression mechanism for arbitrary cofinal H1 segments,
including those without these substitution blocks.
