---
name: theory/g1_tower/L12387_complete_block_phase
desc: A complete block of contact equations has a strengthened old kernel and an exact affine integer-phase price.
tags: []
sources: []
id: L12387
statement: |
  Let F=sum c_j z^j be an integral formal series, n>=1, N>=n,
  1<=s<=r, and K(n,N)={(Q,R) in Z[z]^2:deg Q<=n,deg R<n,
  QF-R=0 mod z^N}. Write Q=P+z^s q, deg P<s, at grade n+s
  and order N+r. Set A_(m,i)=c_(m-i), B_(m,j)=c_(m+s-j),
  n<=m<N+r-s, 0<=i<=n, 0<=j<s, with negative c indices zero.
  Full contact is equivalent to Aq=-Bp and
  R=[PF]_<n+s+z^s[qF]_<n. If J_s={p in Z^s:Bp in A Z^(n+1)},
  there is an exact sequence 0 -> z^s K(n,N+r-s) -> K(n+s,N+r)
  -> J_s -> 0, the last map being the leading s coefficients of Q.
  For r=s its jet index equals the product of the successive nonzero
  diagonal leading ideals, when all those ideals are nonzero.
  For any nonempty affine integral contact class U0+L with an injective
  Euclidean embedding Phi, let e=Phi(U0), T have the embedded lattice
  basis as rows, G=T T^t and alpha=e T^t G^(-1). Its exact squared
  minimum is ||e-alpha T||^2+min_(z in Z^rank L)(alpha-z)G(alpha-z)^t.
  In the complete coefficient/original-image metric with weights wc>0,
  wi>0 and a known odd image divisor d0, this minimum delta^2 yields
  coefficient l1 <= floor sqrt((2g+1)delta^2/wc^2) and actual primitive
  margin >= V-bit_length(floor sqrt(2delta^2/wi^2)), provided every
  member has nonzero original value of exact valuation V and grade g.
  A fixed jet can have a nonzero perpendicular component; nearest-plane
  rounding bounds only the integer-phase component by the usual
  sum of squared Gram-Schmidt lengths divided by four.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T19:50:00Z'
updated: 2026-10-29T19:56:01Z
---

# theory/g1_tower/L12387_complete_block_phase

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12387_complete_block_phase/_proof|_proof]]: Full coefficient elimination and orthogonal projection retain the strengthened old order and integral correction phase.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains every
block row and the entire homogeneous correction lattice. It gives an
identity and a conditional price, not an H1 estimate of that price.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|complete evidence entry point]].
It checks whole block kernels, mixed-class obstructions, eight specified
raw Euclidean minima and finite grade repairs.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/block_phases|The full-block argument]]
uses this exact phase to state the missing source-conditioned estimate.
The finite-index case in
[[theory/g1_tower/L12384_selected_metric_rounding/_index|L12384]] has zero
perpendicular component; this proof also covers fixed jets of smaller rank.

## Roadmap

The algebraic and metric assertions are proved at author scope. Bounding
the selected phase and acquiring suitable grades at cofinal actual H1 cuts
remain open.
