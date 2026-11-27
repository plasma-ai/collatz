---
name: theory/spine_potential/paid_excursion/L9027_native_dual_height_product
desc: "The complete native dual height product has a positive floor, including an x+1 floor on the restricted GE language."
tags: []
sources: []
id: L9027
statement: |
  For a positive integer shortcut-three orbit x_u with coefficients
  lambda_u=3^o_u/2^u, suppose Gamma_u=(x_u+1)/lambda_u has a finite
  limit Gamma. Put theta_u=Gamma lambda_u-x_u, a_u=2^u x_u,
  b_u=3^o_u, and normalize |p|_p=1/p. Then theta_u>=2^v2(x_u).
  After the first odd input, 3 does not divide x_u and
  |a_u-Gamma b_u| |b_u| |a_u|_2 |b_u|_2 |a_u|_3 |b_u|_3
  =theta_u/(2^v2(x_u)3^v3(x_u))>=1.
  Replacing a_u by 2^u(x_u+1) gives the exact product
  (theta_u-1)/(2^v2(x_u+1)3^v3(x_u+1)). On any hypothetical
  infinite positive native concatenation of 1101110 and 1110110,
  this shifted product lies in [17/115,43/115] at every normalized
  block boundary after the first completed block.
status: proved
tier: 0
depends_on: [L9020]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:03:05Z
---

# theory/spine_potential/paid_excursion/L9027_native_dual_height_product

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9027_native_dual_height_product/_proof|_proof]]: Author proof of L9027 with its precise domain and controls.

[[theory/spine_potential/paid_excursion/L9027_native_dual_height_product/evidence/_index|evidence/]]: Exact finite tests supporting L9027, with the infinite scope left to its proof.

***

This result is author-recorded. It establishes only its stated
conditional conclusion or countermodel, with no independent verification
and no proof of L529. Read [the full argument](_proof.md).

**Dependency role.** [[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020 supplies the native GE normalization and residues used in the shifted floor]].

## Verification

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9027_native_dual_height_product/evidence/main.py`.
The [evidence scope](evidence/_index.md) distinguishes the finite tests
from the all-horizon argument.

## Roadmap

The stated proposition has an author proof. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|arithmetic continuation analysis retains the unresolved source price and ordinary tail]].
