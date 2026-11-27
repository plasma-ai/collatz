---
name: theory/g1_tower/L3651_proportional_gap_content
desc: An all-order formal q-content divisor for the square period-ten mixed grid.
tags: []
sources: []
id: L3651
statement: |
  Use the affine reset sequence of L3650 with q formal, and set
  Theta_n(q,M)=det(y_(i+10j)(M))_(0<=i,j<n).
  Put l_j=max(0,min(floor(j/20),floor((10(n-1+9j)-5)/2100))) and
  Q_n=max(0,sum_(j<n)(10l_j(n-1+9j)-1050l_j^2-5l_j)-45n).
  Then q^Q_n divides Theta_n in Z[1/2][q,M], and
  Q_n=(331/378)n^3+O(n^2). After q=a/2 for an odd integer a>2
  and power-of-two denominator clearing, the coefficient content is
  divisible by a^Q_n. No assertion of the complete content is made.
status: proved
tier: 0
depends_on: [L3650]
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3651_proportional_gap_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3651_proportional_gap_content/_proof|_proof]]: Source elimination, a uniform Laurent bound and triangular column operations yield the divisor.

***

**Standing.** Author-recorded proof, not independently examined.
The [proof](_proof.md) is an all-order operator estimate, not an
extrapolation of finite contents.

**Dependency role.**
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the source-annihilating operator and extended clocks]].
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/_index|The proportional-gap sketch uses the divisor in its square-grid norm comparison]].

## Roadmap

The divisor is proved at author standing. Combined with the available
ordinary norm estimate it does not yield a positive cubic margin at
$a=3$. That negative sufficient lower bound is not a cofinal
impossibility theorem for the actual primitive polynomials.
