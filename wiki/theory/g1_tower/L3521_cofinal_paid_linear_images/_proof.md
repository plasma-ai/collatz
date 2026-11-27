---
name: theory/g1_tower/L3521_cofinal_paid_linear_images/_proof
title: "Proof: Cofinal paid prescribed linear images"
desc: Primitive two-variable collisions and a controlled lift give cofinal positive full margins at adaptive precision, without integer-root separation.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Cofinal paid prescribed linear images

***

Write eta=f(q) in Z_2, which is odd. For k>=1, map the (2^k+1)^2 pairs in {0,...,2^k}^2 to u+v eta modulo 2^(2k). Two collide. Their nonzero difference (U,Vv) has |U|,|Vv|<=2^k and the stated contact. Neither coefficient is zero: eta is a unit and a nonzero coefficient this small cannot vanish alone modulo 2^(2k).

Let g=gcd(U,Vv)>0 and t=v2(g). Divide by the whole gcd and choose the overall sign so that the coprime pair (u,v) has v>0. Put nu=2k-t. Then t<=k, nu>=k, both u,v are odd, and

```text
u+v eta = 0 modulo 2^nu,
max(|u|,|v|)^2 <= 2^(2k-2t) <= 2^nu.
```

Choose L maximal with p^(2L)<=2^nu. Thus L tends to infinity,
p^(2L)<=2^nu<p^(2L+2), and nu/L tends to 2 log2 p. Eventually nu>=L+1 and the coefficient gcd has stabilized at L-1. Set

```text
V=h(u+vz),     V0=p^L z-B_L,     R=V-V0,     J=D=1.
```

The image V has full content h, odd slope, and coefficients of magnitude less than h p^(L+1). Both V and V0 reduce to z+1 modulo two, so R has even coefficients. The truncation identity gives old contact L+1 for V0; V has that contact because nu>=L+1. Finally V(1)=0 modulo h and V0(1)=p^L-B_L=0 modulo h. These are exactly L3515's correction-image conditions. Its literal correction is supported in x Z[x]. Add z-[f]_<=L to obtain the prescribed A(0)=1.

For the cost, choose a fixed finite Bezout relation sum beta_d f_d=h and define

```text
F_d=sum_(i<=d) f_i q^i,
C=(2/h) sum_d |beta_d| q^(-d)(b+F_d),
c_p=(p+3)/2,
K=1+(1+C)(hp+1+c_p*q)/(1-q)+C*hp.
```

These constants are independent of L and nu. The coefficient bounds imply |R_1|/p^L<hp+1 and |R_0|/p^L<hp+F_L. L3516 therefore bounds the literal correction by

```text
(1+C)(hp+1+c_p*q)(b+F_L)/(1-q)+C(hp+F_L).
```

Since hp+F_L<=hp(b+F_L), adding the base source gives W<=K p^L(b+F_L). This includes the full numerator and every denominator. The image content is exactly the odd h, so

```text
2^nu h/W >= h p^L/[K(b+F_L)].
```

Critical growth gives F_L<= (L+1) max_(i<=L) max(1,f_i q^i)=2^o(L), proving divergence of this gain.

The chosen coefficients use the original word through precision 2k, potentially beyond the truncation degree L. There is no restriction to selection from only L digits. Removing common dyadic content before choosing L is essential. The argument does not claim a fixed arbitrary precision slope, nor formal x-order nu, nor a negative-axis sign bound.

The proof uses no integer-bank hypothesis. For an actual orbit only identification of eta with the same ordinary signed bank permits the integer ceiling, and that ceiling requires a separate nonzero value at that bank. Both offsets and multiplier five preserve the construction; their admissible root sets differ.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
