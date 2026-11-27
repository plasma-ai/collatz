---
name: theory/g1_tower/L3660_proportional_gap_partial_taylor
desc: Exact partial Taylor values give an odd evaluation character for varying-order derivative modules.
tags: []
sources: []
id: L3660
statement: |
  In L3650's original-bank coordinates, let a>2 be an odd integer,
  eta in {1,-1}, n>=1, and J=(j_0,...,j_(n-1)) an increasing
  tuple of nonnegative integers. Let P_J be the complete primitive
  integer polynomial of det(y_(i+10j_h)(M))_(i,h<n).
  Its leading coefficient is odd. For every 0<=l<=n with 20|l,
  v2(P_J^(n-l)(rho)/(n-l)!)=T_l(J_<l)+l/2, where T_0=0
  and T_l is the denominator-cleared first-packet cost of L3652.
  For n=20b, the primitive window polynomials with J=(s,...,s+n-1),
  0<=s<=b, are linearly independent over Q.
status: proved
tier: 0
depends_on: [L3650, L3652]
created: 2026-10-27T09:13:00Z
updated: 2026-10-27T09:34:28Z
---

# theory/g1_tower/L3660_proportional_gap_partial_taylor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3660_proportional_gap_partial_taylor/_proof|_proof]]: Mixed-minor dominance, complete derivative content and a strict Monge rank certificate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) extends
[[theory/g1_tower/L3652_proportional_gap_values/_index|L3652's complete-tail value]]
to mixed homogeneous/tail minors. It consumes that claim's unreviewed
kernel reduction and finite certificate without raising their standing.

[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the original-bank affine coordinates, bilinear clocks and ordered tail nodes]].

For $\ell$ divisible by twenty, primitive divided derivatives of
orders $\ell+r$ have an exact value after their complete content
is removed. Aligning these values defines a nonzero evaluation
character on their coefficient lattice. This proves noncancellation
for odd combinations independently of any root bound.

The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|exact evidence]]
checks mixed blocks, partial derivatives, full contents and controls.
Finite tests in the other nineteen tail-size residue classes are
not an extension of the theorem to those classes.

## Roadmap

The stated partial values and rank lower bound are closed at author
standing. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives|derivative module still needs a cofinal ordinary-norm bound]].
The rank result gives $b+1$, not $n+1$, independent polynomials.
Neither full rank nor a positive finite margin proves the target.
