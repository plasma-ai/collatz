---
name: theory/g0_cycles/L2604_constant_forcing_clearings
desc: Primitive integer constant-forcing solutions on one fixed affine word are its reduced unit numerator vector.
tags: []
sources: []
id: L2604
statement: |
  Let A be the cyclic matrix (Av)_i=2^e_i*v_(i+1)-m*v_i, where
  m>=3 is odd and e_i>=1. Suppose A*y=1 has a positive rational solution
  y=z/q with q>0, z integral and gcd(q,z_0,...,z_(K-1))=1.
  Every positive integer vector Y and positive integer c satisfying
  A*Y=c*1 is uniquely Y=k*z, c=k*q for a positive integer k, and
  gcd(c,Y_0,...,Y_(K-1))=k. If gcd(q,M)=1, the additional congruence
  c=1 modulo M is equivalent to k=q^(-1) modulo M; every such clearing
  has the same residues modulo M and actual order as z/q.
  For M=12d and distinct odd z, all sufficiently large admissible k
  have nonnegative original rank-floor tails above baseline three.
  Primitivity of the joint integer source means k=1, hence c=q and
  q=1 modulo M.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:07Z
---

# theory/g0_cycles/L2604_constant_forcing_clearings

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2604_constant_forcing_clearings/_proof|_proof]]: Primitive integer constant-forcing solutions on one fixed affine word are its reduced unit numerator vector.

***

The [proof](_proof.md) gives the exact argument and its scope.

**Standing.** Complete author-recorded proof, tier 0. No independent
review, formal verification or weaker-keystone ruling is claimed.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|Exact executable evidence]] checks the retained
identities and witnesses; its finite tests do not replace the symbolic argument.

## Roadmap

The classification is complete. It removes an unsupported divisor
inference in the central repair, but leaves the unit case q=1 intact.
Its primitive specialization is tested against the explicit refutation
[[theory/g0_cycles/L2605_primitive_central_exclusion/_index|L2605]].
