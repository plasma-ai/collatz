---
name: theory/g1_tower/L3657_proportional_gap_centered_content
desc: Two-factor elimination and a cyclotomic divisor for every centered determinant.
tags: []
sources: []
id: L3657
statement: |
  For n>=1 and s in Z, let D_(n,s) be the centered original-bank
  determinant from the rational extension of L3650. In the ring
  Z[1/2,a,a^(-1)][M], every coefficient is divisible by
  E_n(a)=product_(1<=m< n/3)(a^(10m)-2^(13m))^(n-3m).
  Put l_j=min(floor(j/2),max(0,floor((2(s+n-1+9j)-1)/42))) and
  Q_(n,s)=sum_(j<n)(l_j(s+n-1+9j)-(21l_j^2+l_j)/2-45).
  The formal a-order of every coefficient is at least Q_(n,s).
  Therefore for every odd integer a>2, eta in {1,-1}, and
  sufficiently large integer K, 2^K a^(-Q_(n,s))D_(n,s)/E_n(a)
  belongs to Z[M]. No complete-content assertion is made.
status: proved
tier: 0
depends_on: [L3650]
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:52:51Z
---

# theory/g1_tower/L3657_proportional_gap_centered_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3657_proportional_gap_centered_content/_proof|_proof]]: Triangular source elimination and three confluent vector families give the divisors.

***

Take the original-bank rational extension in
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]]
and keep $a$ as an indeterminate. Write
$D_{n,s}(M)=\det(y_{s+i+10j}(M))$.
The [proof](_proof.md) gives both divisors with negative indices and
all odd denominators accounted for.

**Standing.** Author-recorded proof, tier 0; no independent examination.
The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|exact evidence]]
checks specialized identities and divisibility at both control
multipliers and both signs. The proof, not the finite table, supplies
the all-order claim. Neither divisor is asserted maximal.

## Roadmap

The stated divisors are proved at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/centered_grid|The resulting sufficient margin remains negative at multiplier three]].
Further content or source-sensitive combinations remain possible.
