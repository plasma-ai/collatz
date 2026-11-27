---
name: theory/models_computation/burst_compression/L12752_positive_pin_endpoint_dominance/_proof
title: "Positive-pin endpoint proof"
desc: "Literal complete original evaluation and a uniformly dominated tail."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Positive-pin endpoint proof

***

Let Z in Lambda be integral, g=|Z_0|>0, and use the same complete prefix and
profiles as in the complete profile conventions. Suppose

    F(Z)=max_k |Z_k|/9^w_k <= 2^n g.                 (EP)

Then for every real p>=129, the complete original values satisfy

    P(z)-p Q(z) != 0.                               (EP-NZ)

Proof. Put x_k=8^o_k 9^-s_k Z_k and t=q^(8n)z, with q=8/9 and z=128/243.
The literal complete formulas are

    Q(z)=sum_(k=0)^(2n) x_k t^k,
    P(z)=sum_(k=0)^(2n) x_k t^k S_(8n-k),
    S_j=sum_(a=0)^j q^(binom(a,2)+C_a) z^a.

Since C_a>=0, 1<=S_j<=C*=1/(1-z)=243/115. These are finite real partial
sums only: the rational source F_2(z) is NOT identified with the infinite
real series. Moreover |x_0|=q^(n^2)g, and

    sum_(k=1)^(2n) |x_k| t^k / |x_0|
      <= (F/g) sum_(k=1)^(2n) q^(-floor(k^2/4)) (q^(8n)z)^k
      <= 2^n r_n/(1-r_n),  r_n=z q^(7n).

The last step uses floor(k^2/4)<=nk for 1<=k<=2n (a deliberately loose
bound avoiding fractional powers). Let beta_n=2^n r_n/(1-r_n).
Because 2q^7=4194304/4782969<1, beta_n decreases for n>=2. At n=2,

    beta_2=2251799813685248/4996110613134211 < 0.451,
    (129+C*) beta_2 < 129-C*.

The last comparison is exact rational arithmetic. Since
(p-C*)/(p+C*) increases with p, (p+C*) beta_n<p-C* for every p>=129.
The k=0 term of P-pQ has magnitude at least |x_0|(p-C*); the sum of all
other term magnitudes is at most |x_0|(p+C*) beta_n. Strict dominance proves
(EP-NZ). The same estimate also makes Q(z) nonzero.

Thus a sequence of endpoint rows satisfying (EP) and

    log2 F(Z) <= c n^2+O(n),  c<118.5-66log2(3),      (EP-price)

would give the nonzero integer consumer cofinally for a FIXED eligible
positive ordinary source p=1+b_0>=129. Its fixed height costs only O(1).
The balanced-digit construction supplies complete integral polynomial
preimages with H<=F+4n^2; all n evaluated vanishings are retained. These
preimages need not satisfy the stronger polynomial identity T(Y)R(Y)=0.
No return to an expensive first polynomial cutoff is assumed.
