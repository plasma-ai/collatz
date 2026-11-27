---
name: theory/g0_cycles/L2506_two_doubling_canonicalization
desc: >-
  L2506: positive entry forcings with exponents one or two reach the greatest stable representative after at most two doublings.
tags: []
sources: []
id: L2506
statement: >-
  Let K>=2, epsilon_i in {1,2}, p_i=2^epsilon_i and
  D=product_i p_i-3^K>0. Let (Mx)_i=p_i*x_(i+1)-3*x_i cyclically,
  f be integral with every f_i>=1, and sigma be legal column stabilization.
  For every integer s>=3, M^(-1)sigma(s*f) is the greatest stable
  representative of s*M^(-1)f+Z^K. In particular h_t=sigma(2^t*f)
  is canonical for every t>=2. The dyadic threshold two is sharp,
  even for a normalized primitive literal unit source of minimum at least three.
status: proved
tier: 0
depends_on: [L2494]
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:23Z
---

# theory/g0_cycles/L2506_two_doubling_canonicalization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2506_two_doubling_canonicalization/_proof|_proof]]: Argument and exact scope for L2506.

***

The [proof](_proof.md) supplies a uniform transient bound for the
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|stabilization construction]].
A stable representative means z with integral Mz and 0<=Mz<p
coordinatewise. Canonical means greatest among all such representatives
in the specified coset, not just among those below the starting quotient.
It depends on M and the full residue vector, not only the denominator.


**Standing.** Author-recorded, tier 0; no independent verification is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|exact evidence contract]] supplies the retained witnesses, full command and finite scope. Computation does not prove an unstated uniform bound.

## Roadmap

No mathematical gap remains in this stated result. The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|whole-target sketch]] retains its open strict supplier.
