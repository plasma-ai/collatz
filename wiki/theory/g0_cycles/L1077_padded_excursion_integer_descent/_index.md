---
name: theory/g0_cycles/L1077_padded_excursion_integer_descent
desc: "An explicit padded height-three excursion assembles into a literal half-length fold with full integer transfer and no nontrivial lift of one."
tags: []
sources: []
id: L1077
statement: |
  Let u>=1,z>=2 be integers and B any finite positive exponent
  word, possibly empty. Put P=(u,4,1,z,B,7), Q=(u+1,3,1,z,B,1),
  w=PQ, v=(u,3,3,z-1,B,4), t=5+length(B), and a=sum(v).
  If D=2^a-3^t>0, the rational source cycle satisfies
  (x_0+8x_t)/9=rho(v)/D, where x_j=rho(sigma^j w)/(2^(2a)-3^(2t)).
  The word w is primitive. If its values are positive integers, v is
  a literal positive odd integer cycle of primitive odd period at most t.
  If the target passes through one, the source is trivial. Consequently
  a nontrivial source of this form cannot have globally least odd period.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1077_padded_excursion_integer_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_proof|_proof]]: An explicit padded height-three excursion assembles into a literal half-length fold with full integer transfer and no nontrivial lift of one. Argument and scope.

[[theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence/_index|evidence/]]: Exact evidence for L1077, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
