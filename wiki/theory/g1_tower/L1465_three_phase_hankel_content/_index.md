---
name: theory/g1_tower/L1465_three_phase_hankel_content
desc: |
  Explicit q-power and cyclotomic divisors of the three-phase Hankel
  coefficient content, with a cubic lower rate after specialization.
tags: []
sources: []
id: L1465
statement: |
  Fix d>=1. Put phi(j)=3a(a+1)/2+r(a+1) for j=3a+r,0<=r<3,
  p_j=phi(j)+dj, and w_j(q,X)=q^p_j X-sum_(l=0)^j 2^l q^(p_j-p_l)
  for j>=0. Let W_n(q,X)=det(w_(i+j)(q,X))_(0<=i,j<n).
  Let C_d=3d(d+1)/2, l_i=min(floor(i/7),floor(n/10)),
  Q_n=max(0,sum_(i<n)[l_i(n-1)-5l_i^2+(3d+1)l_i-C_d]), and
   e_m(n)=sum_(k>=1) max(0,n-3m(k+ceil(k/2))).
  Then q^Q_n times product_(m>=1) Phi_m(q)^e_m(n) divides W_n in Z[q,X].
  Here Phi_m is the mth cyclotomic polynomial, Q_n/n^3 ->23/600, and
  sum_m phi_Euler(m)e_m(n)/n^3 -> C, where
   C=pi^(-2) sum_(k>=1) [3(k+ceil(k/2))]^(-2).
  For E_n=sum_(i<n)phi(2i), define
   A_n(M)=2^(E_n+d n(n-1)) W_n(3/2,-3^d M) in Z[M], and let C_n
  be its full coefficient gcd on the nonzero orders n=7b. Then, along n=7b,
   liminf log2(odd(C_n))/n^3 >= (23/600+C)log2(3).
  For d=1 the full generic monic coefficient gcds at n=7,14,21 are
  q^19(q-1)^5; q^132(q-1)^22(q+1)^3; and
  q^417(q-1)^49(q+1)^12(q^2+q+1)^4, respectively.
  [algebraic determinant statement; no integer orbit assumed]
status: proved
tier: 0
depends_on: [L1464]
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1465_three_phase_hankel_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1465_three_phase_hankel_content/_proof|_proof]]: Sparse backward differences produce the q-power divisor; a formal
Fourier rank decomposition supplies the cyclotomic divisor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives the
sparse difference operators and formal root-of-unity rank bound directly.
It does not import an unexamined source proof. These are lower content
bounds, with no equality claim at general n.

**Dependency role.** [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464
ensures that the specialized determinant is nonzero at orders n=7b]],
so its coefficient content in the stated asymptotic rate is defined.
The polynomial divisibility assertions themselves hold for every n.

The [shared exact evidence](../L1464_three_phase_hankel_valuation/evidence/_index.md)
recomputes the finite generic gcds and specialization surplus, and checks
the operator identities without floating-point decisions.
[[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_index|L1466 uses these dividends in the primitive norm estimate]] and
explains why they do not yet prove [[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467 the open margin supplier]].

## Roadmap

The stated divisibility bounds are closed at author standing. Arithmetic
content beyond the proved polynomial factors, or a sharper determinant
norm, could change the remaining estimate.
