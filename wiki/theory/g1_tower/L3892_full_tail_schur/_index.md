---
name: theory/g1_tower/L3892_full_tail_schur
desc: "Actual H1 sources require later deposits than a packet, and a full-tail Schur formula retains all coefficients through the contact order."
tags: []
sources: []
id: L3892
statement: |
  For one actual positive-three H1 source with original bank Y,
  let R be its last nonzero source ordinal below 2n, with R=0 if
  there is no positive such ordinal. Then
  R*log2(3)>=2n+J_R-O_Y(log(n+2)), so R>n+1 eventually.
  For any rational source f through ordinal 2n-1 with n>=2 and
  B=f_n nonzero, let r<n be its last positive nonzero ordinal
  before n, or r=0. Set t_s=f_(n+s)/B, g=1/t modulo q^n, and
  T_ij=sum_(i<k<=r, n+i-k>=j) f_k*g_(n+i-k-j).
  Then h_n=(-1)^(n(n-1)/2)*B^(n-r)*det(B*I_r+T).
  For a legal integer source, g_s belongs to 2 Z_(2) for s>0.
  This does not force odd maximal-minor gcd one: the actual seed
  27 at n=13 has g_min=13*2^38. Cofinal alignment of nonzero
  f_n with normal cuts is not part of the statement.
status: proved
tier: 0
depends_on: ["L3349"]
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3892_full_tail_schur

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3892_full_tail_schur/_proof|_proof]]: The last-deposit bound on actual H1 sources and an exact Schur formula retaining the complete later tail.

[[theory/g1_tower/L3892_full_tail_schur/evidence/_index|evidence/]]: Exact author checks of L3892, with full input scope and control maps.

***

Author-recorded, tier 0. The [proof](_proof.md) establishes the stated
identities and scope. The [executable evidence](evidence/_index.md)
checks the specified finite instances with exact arithmetic. Neither
constitutes independent verification or a solution of L527.

## Roadmap

The full-tail identity and packet-transfer obstruction are proved. A universal supplier still needs a cost bound and treatment of possible zero pivots.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|The full-prefix sketch states how this result enters the remaining argument and which bridge is open]].
