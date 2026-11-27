---
name: theory/g0_cycles/L1073_hankel_conductor_prime_image
desc: "At a cancelled conductor prime the Hankel image forces target divisibility; valuation one makes this condition sufficient locally."
tags: []
sources: []
id: L1073
statement: |
  Use the matrix H, word w and D of L1072. Let ell be a prime
  dividing D and rho(w), and put lambda_k=3^(t-1-k), 0<=k<t.
  Then lambda^T H=0 modulo ell. If H u=(2^V_k) has an ell-integral
  solution, ell divides rho(v), where v_k=V_(k+1)-V_k.
  If det H is nonzero and its ell-adic valuation is one, the unique
  rational solution is ell-integral if and only if ell divides rho(v).
status: proved
tier: 0
depends_on: [L1072]
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1073_hankel_conductor_prime_image

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1073_hankel_conductor_prime_image/_proof|_proof]]: At a cancelled conductor prime the Hankel image forces target divisibility; valuation one makes this condition sufficient locally. Argument and scope.

[[theory/g0_cycles/L1073_hankel_conductor_prime_image/evidence/_index|evidence/]]: Exact evidence for L1073, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1073_hankel_conductor_prime_image/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
