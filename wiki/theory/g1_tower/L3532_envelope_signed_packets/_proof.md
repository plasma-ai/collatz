---
name: theory/g1_tower/L3532_envelope_signed_packets/_proof
desc: "Evertse's fixed-dimensional inequality bounds the charged envelope, coefficient product, and dyadic valuation."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T20:40:00Z
---

# theory/g1_tower/L3532_envelope_signed_packets/_proof

***

Write alpha=log2(3), and let out remove the factors 2 and 3 from an
integer's absolute value. Evertse's Theorem 2 over Q, with
S={infinity,2,3} and T={2}, gives for these nondegenerate coordinates

```
V <= sum_i log2(out(x_i))
       + epsilon*log2(max_i |x_i|)+C(r,epsilon).          (1)
```

The maximum dyadic norm is one: min u_i=0 and every remaining factor
is odd. Taking a maximum of the finitely many dimension constants
covers every n<=r. No bound on their growth is used.

Every coefficient has absolute value at most P. Therefore

```
product_i out(x_i) <= M*P,
max_i |x_i| <= M*P*2^V*3^E,
(1-epsilon)V <= (1+epsilon)log2(M*P)+epsilon*alpha*E+C.
```

Choose epsilon>0 small enough that
rho=(1+epsilon)/(1-epsilon)<lambda and
eta=epsilon*alpha/(1-epsilon)<kappa. The quality is bounded above by

```
rho*log2(M) -(lambda-rho)log2(P) -(kappa-eta)*E
                                               + C/(1-epsilon).
```

Quality above one bounds P and E. Equation (1) then bounds V. There
are finitely many signed coefficient lists with bounded product, and
finitely many exponent lists with u_i<=V and e,v_i<=E. This proves
the statement, including finiteness of the envelope parameter itself.

Every application fixes the same ordinary integer M. Changing finite
realizers or dropping the marked bank does not give a contradiction to
this result. Positivity of M bounds its ordinary height; the signed
corrections remain in the exact sum. Cyclic zero subsums are excluded
by hypothesis, not by replacing negative coordinates with magnitudes.
