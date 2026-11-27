---
name: theory/g1_tower/L3891_full_prefix_packets
desc: "Every packet overlap has odd maximal-minor gcd one and an exact signed prefix expansion; a sparse contact pair survives a zero derivative."
tags: []
sources: []
id: L3891
statement: |
  Let n>=2, 1<=r<n, B=2^J with J>=0, z an integer, and
  f=A0+sum_(k=1..r)Ak*q^k+B*q^n-B*z*q^(n+1) modulo q^(2n),
  with integral Ak. The gcd of the maximal contact minors has odd
  part one. The Hankel determinant is (-1)^(n(n-1)/2)*B^n*d_n,
  where the complete coefficient sequence d is the reciprocal of
  1-t-sum_(k=1..r)(Ak/B)*z^(n-k)*t^(n-k+1). At every normal
  cut the complete odd image index is odd(h_n). If n>=2r,
  h_n=(-1)^(n(n-1)/2)*B^(n-1)*(B+z^(n-r)*V_r(z)),
  V_r(z)=sum k*Ak*z^(r-k). The legal prefix 3q^2+4q^3,
  B=8,z=-2 has V_r=0 and odd index one for all n>=6.
  For z nonzero and n>=2r, D=sum Ak*z^(r-k),
  U=(D-z^r*A(q))/(1-zq), P=U+B*z^r*q^n and
  C=A0*P+A*U+B*D*q^n satisfy Pf-C=B^2*z^r*q^(2n)*(1-zq).
  For nonnegative Ak and x=2/3 with |z|x>1 the weighted
  one-norm of P is at most |z|^r*(3^n*A(x)/(|z|x-1)+B*2^n).
status: proved
tier: 0
depends_on: ["L3890"]
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3891_full_prefix_packets

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3891_full_prefix_packets/_proof|_proof]]: All-overlap contact gcd, complete Hessenberg expansion and a sparse repair of a vanishing prefix derivative.

[[theory/g1_tower/L3891_full_prefix_packets/evidence/_index|evidence/]]: Exact author checks of L3891, with full input scope and control maps.

***

Author-recorded, tier 0. The [proof](_proof.md) establishes the stated
identities and scope. The [executable evidence](evidence/_index.md)
checks the specified finite instances with exact arithmetic. Neither
constitutes independent verification or a solution of L527.

## Roadmap

The complete packet calculation is proved, including overlap and the zero-derivative branch. It does not supply the full future of an actual H1 orbit.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|The full-prefix sketch states how this result enters the remaining argument and which bridge is open]].
