---
name: theory/g1_tower/L3214_rectangular_carry_moments
desc: Increasing degree below a normal contact cut gives an exact signed moment kernel, a rational quotient metric and source-preserving polynomial smoothing.
tags: []
sources: []
id: L3214
statement: |
  Let N=2m be a normal cut of the formal series f=sum c_j q^j over Q,
  theta=2/3, and m<=D<N. The space K_(D,N) of polynomials P of degree
  at most D with [Pf]_j=0 for D<j<N has dimension 2D-N+2 and its map
  pi_D(P)=3^D(P(theta),P(theta)+[Pf]_(<=D)(theta)) has rank two.
  Set b_j=c_j theta^j, beta_k=1+sum_(j<=k)b_j and
  u_k=2^(D-k)3^k p_(D-k). Then pi_D(P)=(sum u_k,sum beta_k u_k),
  the contacts are sum_k b_(k+l)u_k=0 for 1<=l<N-D, and the full
  weighted l1 cost is sum |u_k|. With V_(k,:)=(1,beta_k) and
  A_(k,l)=b_(k+l), the quadratic quotient metric is
  H=H0+R^t S^-1 R, H0=(V^tV)^-1, R=A^tV H0,
  S=A^tA-A^tV H0 V^tA, with S positive definite when contacts exist.
  The surviving evaluation kernel has dimension 2D-N. Rational lifts
  of primitive integral images, when c_j are integers, clear to integral
  rows with full image gcd equal to the clearing. At D=m+s<N,
  multiplication by 3^-s R0(3q/2), R0(1)=1 and deg R0<=s, preserves
  image and contact and convolves weighted coefficients by R0.
  Nonnegative coefficients of R0 contract l1 cost.
status: proved
tier: 0
depends_on: [L3187, L3200, L3213]
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T16:08:00Z
---

# theory/g1_tower/L3214_rectangular_carry_moments

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3214_rectangular_carry_moments/_proof|_proof]]: Predictable degree, reversal of weighted coefficients and exact projection expose the rectangular moment problem.

***

**Standing.** Author-recorded proof, tier 0. A normal cut means that both
reduced module rows have degree $m$. In every space here the second
polynomial is the specified truncation of $Pf$; it is not a freely
variable polynomial of zero coefficient cost.

**Dependency roles.**
[[theory/g1_tower/L3187_cofinal_rank_two_returns/_index|Predictable degree in L3187 gives the dimension]],
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 gives rank-two evaluation at normal degree]], and
[[theory/g1_tower/L3213_source_conditioned_contact_metric/_index|L3213 computes the complete constrained quotient]].

The [proof](_proof.md) includes the exact extra-degree l1 optimization and
the limitation of nonnegative corrections supported on silent columns.
Increasing degree gives no additional source precision. A least-quadratic
lift is rational and computable, but need not minimize l1 among all lifts.
Reselecting lattice directions in its metric need not minimize the l1
lattice pair either.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/_index|polynomial-module and moment evidence]],
which checks full contacts, all clearings and original-source valuations.

## Roadmap

The construction is proved. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|remaining cofinal estimate]]
must exploit the signed evaluation kernel with the actual original source.
