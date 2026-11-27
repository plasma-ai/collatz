---
name: theory/g2_divergence/L4407_projected_outer_observability/_refutation
title: An exact invisible leakage term at source four
desc: The golden-ratio spectral factor for u^4+s*u^2 leaves two even spatial monomials, both missed by every pd projector.
tags: []
sources: []
created: 2026-10-26T20:30:00Z
updated: 2026-10-26T20:30:00Z
---

# An exact invisible leakage term at source four

The complete orbit is 4,2,1,2,1,... . Its depths are
0,0,1,0,1,..., so time zero is pd. Each occurrence of 1 is also
pd of depth one, proving H2(1).

Set F_2=u^4+s u^2 and lambda=(3-sqrt(5))/2. Then 0<lambda<1
and lambda+1/lambda=3. The positive time outer factor is

$$
b_2(s,u)=\frac{\sqrt\lambda}{1+\lambda s u^{-2}}.
$$

Its denominator has no zero in the time disk, its constant is
positive, and on the two-torus

$$
|b_2|^{-2}=3+su^{-2}+\bar s u^2=1+|F_2|^2.
$$

Every nonconstant time term of b_2 has negative spatial exponent.
Thus P_+b_2=sqrt(lambda). In b_2F_2 only the first three terms of
the geometric expansion can contribute nonnegative spatial powers,
and direct multiplication gives

$$
C_2=-\sqrt\lambda\left(\lambda s u^2+
                              \lambda(1-\lambda)s^2\right),
\qquad
\|C_2\|_2^2=\lambda^3(1+\lambda)>0.
$$

Both spatial exponents are even. Every Pi_q with q>=1 selects odd
exponents, so every term on the proposed right side is zero. No
finite A_4 can satisfy the
[[theory/g2_divergence/L4407_projected_outer_observability/_index|stated
observability inequality]].

The prefix has its exact terminal identity
(1-sL)F_2=u^4-s^2u. This is neither an arbitrary symbol nor a
varying finite realizer. The error has a fixed finite norm; no claim
of growth with N, or failure of an estimate with an additive source
cost, follows from it.
