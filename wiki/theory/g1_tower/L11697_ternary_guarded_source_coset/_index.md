---
name: theory/g1_tower/L11697_ternary_guarded_source_coset
desc: |
  A nonempty coefficient coset forces a ternary integer nonroot and refunds
  its full common content in the original-source height.
tags: []
sources: []
id: L11697
statement: |
  Use d=16, m=3r, n=2r, L=m+n+1, c_i, F, z and E as in L11696.
  Let h_j=j(m+n-j), q_j=2^(mj)a_j/3^h_j, Q=sum_(j=0)^n q_j X^j,
  P=[QF]_(<=m), and Lambda={a in Z^(n+1):
  v2([X^k]QF)+(d+2)k>=E for all k>m}.
  Set H=max_(0<=j<=n)[h_j+c_(m-j)+(d+1)m], H_Q=n(m+d+1)-d,
  G=H-H_Q, ell(a)=3^H P(z), and
  Xi_r={a in Lambda:a_0=1, ell(a)=3^(G-1) modulo 3^G}.
  For every integer r>=1, G>0 and Xi_r is nonempty.
  For every a in Xi_r, put (Araw,Braw)=(3^(H+d)Q(z),3^H P(z)),
  g=gcd(Araw,Braw)>0, and (A,B)=(Araw/g,Braw/g).
  Then g is odd, 3 divides A, 3 does not divide B, and Au+B is nonzero
  for every ordinary integer u. With W=sum_(j=0)^n abs(q_j)z^j,
  max(abs(A),abs(B))<=3^[n(m+d+1)+1]W.
  Every ordinary source realizing the complete L-row native prefix satisfies
  v2(Au_0+B)>=E. Thus its precision-height gain is at least
  E-(log2 3)[n(m+d+1)+1]-log2 W.
  No cofinal upper bound on W in this specified coset is asserted.
status: proved
tier: 0
lean: Collatz.L11697.claim
depends_on: [L11696]
created: 2026-10-29T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L11697_ternary_guarded_source_coset

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11697_ternary_guarded_source_coset/_proof|_proof]]: Binary interpolation, a ternary unit column and full primitive division give the guarded coset.

***

The [proof](_proof.md) is author-recorded, tier 0. It constructs the coset
by binary interpolation and ternary CRT, then removes the entire common
content. The condition 3|A and 3 not dividing B is a literal use of
ordinary integer arithmetic. It does not exclude a rational source whose
denominator is divisible by three.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L11697.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded (tier 0). The Lean
proof uses the 2-adic tail bound and the size bounds of
[[theory/g1_tower/L11696_modular_source_image/_index|L11696]].

**Dependency roles.** [[theory/g1_tower/L11696_modular_source_image/_index|L11696]] supplies the coefficient
module, automatic tail conditions beyond degree m+n, and the complete
native pullback identity. Its short vector is not assumed to lie in Xi_r.

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|exact evidence]] retains full covering
bases at nine orders and tests the same 5260-bit source throughout.
Finite cover gains do not pay that source's height and give no finite
contradiction.

## Roadmap

The stated existence, primitive guard and price are proved at author
standing. The [[theory/g1_tower/L11699_eventual_coset_price/_index|eventual coset price]] is the missing uniform
bound even for this one nonlinear grammar. A further complete-carry
construction would be required for the [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/_index|full L527 sketch]].
