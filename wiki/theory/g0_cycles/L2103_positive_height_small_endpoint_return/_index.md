---
name: theory/g0_cycles/L2103_positive_height_small_endpoint_return
desc: "An invariant cone proves ordinary-value descent between small difference outputs through arbitrary positive-height dips."
tags: []
sources: []
id: L2103
statement: |
  Let n>=1, H_0,...,H_n>=1 and alpha_0,...,alpha_(n-1)>=1 be integers,
  beta_i=alpha_i+H_(i+1)-H_i>=1, and alpha_(n-1)>H_(n-1).
  Suppose U_0,...,U_n are odd integers satisfying
  2^alpha_i U_(i+1)=3U_i-(2^H_i-1), with U_0=r>0, U_n=-s<0,
  0<3r<2^H_0-1 and 0<3s<2^H_n-1.
  Put A=sum alpha_i, nu=3^n/2^(A+H_n-H_0), and
  eta=(3^n r+rho(alpha))/2^(A+H_n).
  Then nu+eta <= (3s+2^(-alpha_(n-1)))/2^H_n < 1.
  Consequently the affine light-value return Y -> nu Y+eta strictly
  decreases for every real Y>=1, in particular for every positive ordinary
  integer paired source segment with these normalized data.
  No lower bound on intermediate heights beyond H_i>=1 is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2103_positive_height_small_endpoint_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2103_positive_height_small_endpoint_return/_proof|_proof]]: An invariant cone proves ordinary-value descent between small difference outputs through arbitrary positive-height dips. Argument and limits.

[[theory/g0_cycles/L2103_positive_height_small_endpoint_return/evidence/_index|evidence/]]: Exact finite checks and scope for L2103.

***

The [proof](_proof.md) gives the exact hypotheses and scope.
The [[research/g0_cycles/coupled_height_excursions/_index|coupled excursion argument]] uses this result at its indicated link.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2103_positive_height_small_endpoint_return/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates finite checks from the mathematical argument.

## Roadmap

The scoped statement has a complete author argument.
Selection and global closure of a shorter positive integer target remain open in the linked research argument.
