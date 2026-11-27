---
name: theory/g1_tower/L3438_long_constant_run_banks
desc: Arbitrary binary prefixes followed by sufficiently long constant runs give irrational slope-four banks.
tags: []
sources: []
id: L3438
statement: |
  Let b_0=0, b_j in {0,1}, B_j=sum_(i=1..j)b_i, and let
  f_b=sum_(j>=0)2^(2j^2+8j+B_j)/3^(2j^2+7j+B_j) in Q_2.
  Put alpha=log_2(3),
  G(v)=2-2alpha+(8-4alpha)v+(6-4alpha)v^2, let v_- be
  its smaller positive root, and put R_0=sqrt((1+v_-)(1+3v_-)).
  If there is a fixed R>R_0 and infinitely many integer intervals
  [p,p') on which b is constant, with p tending to infinity and
  p'/p>=R, then f_b is irrational. The constant symbols may vary
  between intervals. An eventually constant tape also gives an
  irrational f_b. Thus the corresponding reset bank rho_b=-f_b/243
  cannot be one positive integer.
status: proved
tier: 0
depends_on: [L3432, L3433]
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:42:09Z
---

# theory/g1_tower/L3438_long_constant_run_banks

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3438_long_constant_run_banks/_proof|_proof]]: Uniform prefix clearing and a nonresonant Gaussian remainder yield a quadratic gain for either symbol.

***

**Standing.** Author-recorded proof, tier 0. The
[[theory/g1_tower/L3438_long_constant_run_banks/_proof|proof]] charges
the full arbitrary prefix and treats both constant symbols. No finite
run census is used as a premise.

**Dependency roles.**
[[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_index|L3433 supplies the variable-window Gaussian construction]],
whose substitution for the second symbol is derived in the proof;
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 supplies the eventually affine case]].

**Scope and integrality.** This is a conditional irrationality theorem
about the one original bank. A hypothetical rational value produces
nonzero integer linear forms with incompatible real size and dyadic
divisibility. No long-run condition is known here for the specified
deterministic binary calibration or arbitrary H1 tapes. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/released_orders|broader arithmetic route]]
keeps that supplier open.

**Controls.** Constant-depth cycles lie outside the positive-slope
hypothesis. Changing the toll sign changes the sign of the bank and
preserves irrationality. For multiplier 5 the three coefficients of
the corresponding G are negative, so this gain argument supplies no
exclusion. Delta(s)=9(s-7)/4096 is unchanged.

## Roadmap

No gap remains in the conditional statement. Supplying its hypothesis
for a general divergent H1 orbit remains open.
