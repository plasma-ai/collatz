---
name: theory/g1_tower/pointwise_slack/L8871_signed_edge_refinement/_proof
desc: |
  Nearest-integer digits recover the exact endpoints, and translation preserves the joint source form while adding a large toll.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# theory/g1_tower/pointwise_slack/L8871_signed_edge_refinement/_proof

***

The backward formula is the nearest integer to 2y_(r+1)/3; there
are no half-integer ties. It gives d_r in {-1,0,1} and preserves
positive integers. Let C' be its weighted digit sum. Iteration gives
2^K n=3^K y_0+C', and

```text
|C'|<=sum_(r=0)^(K-1)3^(K-1-r)2^r=3^K-2^K.
```

Since 0<C<2^K, the integer 3^K(y_0-m)=C-C' lies strictly
between -3^K and 3^K. It is therefore zero, proving y_0=m and C'=C.

For a hypothetical nonnegative-digit refinement, the first digit is
odd because m is odd, and hence equals one. The last digit is nonzero
modulo three because C is prime to three. It is consequently at least
one. As K>=2 these are distinct terms and force
C>=3^(K-1)+2^(K-1)>2^K, a contradiction.

Translation by one gives
2u_(r+1)=3u_r+(d_r+1). Its weighted sum is
C+3^K-2^K, which exceeds 2^K because 3^K>2^(K+1) for K>=2.
Thus it fails even C<2^K, and in particular the .951 floor.

For a full equal-clock prefix, translation sends
T=2^B m-3^B M to T+3^B-2^B=T+q. Hence
gcd(q,T+q)=gcd(q,T), and (q',p') becomes (q',p'+q').
The source becomes M-1, leaving (M-1)q'+(p'+q')=Mq'+p'
and n=(m-M)/g unchanged. The coordinate shear has determinant one,
so every two-prefix determinant is unchanged too. For M=1 the new
source is zero; for every odd M it is even. It is not an admissible
ordinary positive unit-six source for the original model.

**Controls and verification record.** Positivity and ordinary
integrality fix the endpoints, rather than a varying finite congruence
source. Signed digits are essential. Native minus changes the toll
sign, and native five changes the digit system; this proof transports
no exclusion to either. The exact finite replay checks endpoints,
digits, translated tolls and floor failures. Standing is author tier 0.
