---
name: theory/g0_cycles/L2104_zero_height_reference_bound
desc: "A compact 325-step zero-height witness refutes the reference-at-one return bound while its ordinary integer lift decreases."
tags: []
sources: []
id: L2104
statement: |
  For every n>=1, nonnegative integer H_0,...,H_n with H_0,H_n>0,
  positive integer alpha_i and beta_i=alpha_i+H_(i+1)-H_i,
  and integers U_i odd when H_i>0 and even when H_i=0, suppose
  2^alpha_i U_(i+1)=3U_i-(2^H_i-1), alpha_(n-1)>H_(n-1),
  U_0=r>0, U_n=-s<0, 0<3r<2^H_0-1, and 0<3s<2^H_n-1.
  Put A=sum alpha_i, nu=3^n/2^(A+H_n-H_0), and
  eta=(3^n r+rho(alpha))/2^(A+H_n).
  Then nu+eta<1, even when intermediate H_i vanish.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2104_zero_height_reference_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2104_zero_height_reference_bound/_refutation|_refutation]]: A compact 325-step zero-height witness refutes the reference-at-one return bound while its ordinary integer lift decreases. Argument and limits.

[[theory/g0_cycles/L2104_zero_height_reference_bound/evidence/_index|evidence/]]: Exact finite checks and scope for L2104.

***

The [refutation](_refutation.md) gives the exact hypotheses and scope.
The [[research/g0_cycles/coupled_height_excursions/_index|coupled excursion argument]] uses this result at its indicated link.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2104_zero_height_reference_bound/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates finite checks from the mathematical argument.

## Roadmap

The scoped universal assertion is false.
Selection and global closure of a shorter positive integer target remain open in the linked research argument.
