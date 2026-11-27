---
name: theory/g1_tower/L10450_weighted_evaluation_factor_removal
title: Paid removal of evaluation factors in weighted source kernels
desc: Under a fixed linear coefficient profile, every short kernel can be stripped to a short kernel with a nonzero evaluated denominator.
id: L10450
statement: |
  Let F=sum c_k z^k have nonnegative integer coefficients satisfying,
  on nonzero support, v2(c_k)=beta k+o(k) and log2(c_k)=beta k+o(k),
  for fixed beta>=0. Fix 0<rho<1 and N=n+floor(rho n). Suppose
  Q_n!=0 has degree at most n, q_j=2^floor(beta j) r_j with r_j integral
  and log2 ||r||_infinity=o(n), and P_n=[Q_n F]_{<=n} satisfies
  Q_n F-P_n=O(z^(N+1)). For all sufficiently large n, if r is the
  multiplicity of 3z-2 in Q_n, then r=o(n), (3z-2)^r divides P_n
  in Z[z], and Q*=Q_n/(3z-2)^r, P*=P_n/(3z-2)^r satisfy
  deg Q*,deg P*<=n-r, Q*F-P*=O(z^(N+1)), Q*(2/3)!=0,
  2^floor(beta(j+r)) divides Q*_j, and
  log2 max_j |Q*_j|/2^floor(beta j)=o(n).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:40:00Z
updated: 2026-10-28T20:51:41Z
---

# Paid removal of evaluation factors in weighted source kernels

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_proof|_proof]]: Complete polynomial division is affordable even at the critical weight, but an integer-root pair can remain.

***

The [[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_proof|proof]]
includes the critical weight $\beta=\log_2(3/2)$. Re-embedding the
quotient pair at the original degree cap $n$ leaves it in the same
kernel. Consequently
[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|L10446's short-vector existence]]
can be combined with this theorem to give a short vector with a nonzero
evaluated pair at every sufficiently large order. This is a corollary;
the factor-removal statement itself assumes the short vector and uses no
external result.

Nonzero evaluation does not imply arithmetic escape. The native cycle
$F=1/(1-2z)$ gives the primitive pair $(1,-1)$ after all factors are
removed, still rooted at the unchanged source $M=1$. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape|arithmetic escape discussion]]
keeps this distinction and the remaining transverse-vector cost explicit.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/_index|exact evidence]]
checks complete division, shifted grids, the critical norm bound and the
cycle control. Standing is author-recorded, tier 0.

## Roadmap

Together with cofinal full evaluation rank, this removes zero image and
long-vector existence as separate obstructions. The cost of an evaluated
direction outside the fixed integer-root line remains open.
