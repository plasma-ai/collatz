---
name: theory/g2_divergence/L9444_integral_kernel_forcing
title: Integral kernel forcing and binary Hankel rank
desc: "An image-divisibility and lattice-volume inequality forces an initial state row into the defect row space; binary Hankel windows admit a bordered-sign determinant bound."
tags: []
sources: []
id: L9444
statement: |
  Let q>=2, m>=1 and n>=1 be integers. Let p_0,...,p_(m-1)
  be integers coprime to q, and let Y_0,...,Y_m be rows in Z^n.
  Put d_k=qY_(k+1)-p_k Y_k, M=(d_k)_(k<m),
  Lambda=ker_R(M) intersect Z^n, and assume rank(M)<n.
  Every A in Lambda satisfies q^m | A.Y_0. If
  q^m>det(Lambda)||Y_0||_2, then Y_0 lies in rowspace_R(M).
  Here det is Euclidean lattice covolume. For the binary specialization
  q y_(j+1)=p y_j-D s_j, with coprime p,q, D!=0 and s_j in {0,1},
  use M=(s_(k+i))_(0<=k<m,0<=i<=L), L>=m+1.
  If q^m>det(ker_Z M)||(y_0,...,y_L)||_2, then the
  (m+1)-by-L matrix (s_(j+i))_(0<=j<=m,0<=i<L) has rank at most m.
  If rho=rank(M), then det(ker_Z M)<=
  (L+2)^((rho+1)/2)/2^rho.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:03:30Z
updated: 2026-10-28T08:03:30Z
---

# Integral kernel forcing and binary Hankel rank

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9444_integral_kernel_forcing/_proof|_proof]]: Divisibility of a lattice image, a covolume identity, and bordered sign matrices give the forcing and binary determinant bounds.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. This is a sufficient forcing inequality, not a
uniform determinant estimate on a hypothetical divergent orbit.

The [proof](_proof.md) includes the rank-one kernel case and the full
integer covolume argument. The variable-clock statement does not require
constant multipliers. Its binary rank consequence additionally uses the
Hankel shift structure.

[[theory/g2_divergence/L9445_binary_finite_source_exclusion/_index|L9445 combines this forcing with long gaps between normal Hankel orders to exclude a bounded range of binary sources]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/_index|research account keeps the remaining fixed-source and arbitrary-return gaps separate]].

## Roadmap

The stated inequalities and conditional rank conclusion are proved at
author standing. A determinant estimate of sufficient strength for every
fixed positive source remains open.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/evidence/main.py`.
The finite checks calibrate the identities; the universal argument is the
written proof.
