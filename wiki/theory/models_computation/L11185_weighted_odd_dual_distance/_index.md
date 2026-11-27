---
name: theory/models_computation/L11185_weighted_odd_dual_distance
title: "The odd lattice minimum and its full weighted dual distance"
desc: "A Gaussian transference bound retains the row-space metric needed by the source odd-coset problem."
tags: []
sources: []
id: L11185
statement: |
  Let L be a Euclidean lattice of rank k>=1, let eta belong to L*
  and have nonzero reduction modulo 2 on L, and put
  epsilon=dist(eta/2,L*). The shortest vector x with <eta,x> odd
  has Euclidean norm between 1/(2epsilon) and k/epsilon.
  In particular, if A is a rational matrix,
  Gamma=ker(A) intersect Z^N, W is a positive diagonal matrix,
  and lambda -> lambda_j is
  nonzero modulo 2 on Gamma, put
  D=min_(z in e_j+2Z^N) min_x ||W^(-1)(z-A^T x)||_2.
  Then D>0 and the odd Euclidean minimum in W Gamma lies between 1/D
  and 2k/D, where k=rank(Gamma).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:25:38Z
---

# The odd lattice minimum and its full weighted dual distance

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11185_weighted_odd_dual_distance/_proof|_proof]]: Poisson summation bounds an odd coset using the distance to its shifted dual lattice.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the Gaussian estimate, rather than importing a transference constant.
The matrix A is rational, and the inner minimum is over real row
coefficients; L* is the dual in L's real span.

**Application.** Substituting the kernel, weights and index j=n from
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the quadratic source's nonempty odd coset]]
turns a lower bound for D into
[[theory/models_computation/L11182_quadratic_odd_coset_height/_index|the open uniform odd-height bound]],
up to polynomial factors. The weighted infinity and Euclidean norms
differ by at most sqrt(N). No estimate for that source's D is proved.

**How to verify.** Read the proof. On a diagonal lattice with parity
on one coordinate of spacing a, epsilon=1/(2a) and the lower
bound is exactly a. A numerical Gaussian sum is not needed.

## Roadmap

The transference inequality is closed at author standing. The full
row-space distance for the source is open; diagonal flag sizes and
one scalar residue do not determine it.
