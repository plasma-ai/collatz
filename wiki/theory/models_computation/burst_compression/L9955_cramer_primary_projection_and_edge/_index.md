---
name: theory/models_computation/burst_compression/L9955_cramer_primary_projection_and_edge
title: "Primary projection and an unbalanced edge direction"
desc: "A corrected primary factorization charges any full-rank image lattice; an exact binary edge family obstructs average-based last-direction estimates."
tags: []
sources: []
id: L9955
statement: |
  For an invertible integer n-column block J of a full-row-rank n by (2n+1) integer matrix A, put r=n+1, G=A_J^(-1)A_(Jc), S={s in Z^r:G s in Z^n}, and let e=2^a 3^b m, gcd(m,6)=1, be the least common multiple of the reduced denominators of G. Then S6=S+m Z^r=S[1/6] intersect Z^r and 2^a3^b S6 is contained in S. Every full-rank lattice L contained in S6 satisfies lambda_r(ker_Z A,infinity)<=r max(1,max|G_ij|)2^a3^b lambda_r(L,infinity).
  For the binary exponent matrix defined in the proof, the shifted origin block has a=0 and b<=2 e_max+c_J, where c_J=v3(det A_J)-2(sum e_i-mm(J))>=0. Its projected integral polynomial module is exactly its rational projected module intersected with Z[Y]^r. For the edge word 1 followed by 3n-2 zeros, n>=2, that module is Z[Y]^n direct-sum f_n Z[Y], f_n=product_(j=2)^(n-1)(1-Y^j), and S6=Z^n direct-sum m_n Z, m_n=product_(j=2)^(n-1)(9^j-8^j). Hence lambda_r(S6,infinity)=m_n exactly, with largest projected degree n(n-1)/2-1 and all other minimal degrees zero.
status: proved
tier: 0
depends_on: ["L9950"]
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:12:04Z
---

# Primary projection and an unbalanced edge direction

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9955_cramer_primary_projection_and_edge/_proof|_proof]]: The exact argument, its arithmetic costs and its stated scope.

***

The [proof](_proof.md) keeps the actual projected image and the whole last direction.
In particular an index divided by rank does not estimate that direction.

**Dependency role.** [[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|L9950 supplies the shifted unimodular origin block]].
[[theory/models_computation/burst_compression/L9957_projected_spans_and_boundary_failures/_index|L9957 records paid original images, including a nonunit image larger than 2^503]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence/_index|Exact reconstruction and rerun instructions]].

## Roadmap

The factorization and edge formula are complete. Uniform or same-word cofinal
control of the joint conditioning, primary and last-direction price remains
open. [[theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer/_index|The separated-chart transfer bypasses the original conditioning and cancellation estimates]].


**Current standing.** Author-recorded, tier 0. No independent review or uniform conclusion is inferred from the finite checks.
