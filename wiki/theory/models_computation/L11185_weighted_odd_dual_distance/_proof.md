---
name: theory/models_computation/L11185_weighted_odd_dual_distance/_proof
title: "Gaussian parity transference with an explicit constant"
desc: "Poisson summation bounds an odd coset using the distance to its shifted dual lattice."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Gaussian parity transference with an explicit constant

***

Work in the k-dimensional real span of L. The nontrivial parity
condition implies eta/2 is not in L*, so epsilon>0. For a closest
psi in L*, and any odd x, the inner product
<eta/2-psi,x> lies in 1/2+Z. Cauchy--Schwarz gives
||x||>=1/(2epsilon).

For the upper bound set rho_s(x)=exp(-pi||x||^2/s^2), and sum
rho_s over a set using the same notation. Poisson summation gives

```text
rho_s(L+t)<=rho_s(L),
rho_(sqrt(2)s)(L)<=2^(k/2)rho_s(L).
```

The first inequality follows by taking absolute values of the dual
Fourier phases. For the second, write both expressions on the dual
and use rho_(1/(sqrt(2)s))(L*)<=rho_(1/s)(L*).
For any translate and radius R these imply

```text
rho_s({x in L+t:||x||>=R})
 <= 2^(k/2) exp(-pi R^2/(2s^2)) rho_s(L).
```

Choose s=sqrt(k)/epsilon and alpha=sqrt(2)exp(-pi/2)<1/3.
Every point of L*+eta/2 has length at least epsilon, so the
last estimate at scale 1/s bounds its total mass by
alpha^k rho_(1/s)(L*). Applying Poisson summation to the parity
character gives, for O={x in L:<eta,x> odd},

```text
rho_s(O)
 = (rho_s(L)-s^k/det(L)*rho_(1/s)(L*+eta/2))/2
 >= (1-alpha^k)rho_s(L)/2.
```

The mass outside radius s sqrt(k) is at most alpha^k rho_s(L).
Since alpha^k<(1-alpha^k)/2, some odd point has norm less than
s sqrt(k)=k/epsilon. This proves the stated weak upper bound too.

For the matrix formulation let E=W ker_R(A). Saturation makes
Gamma a direct summand of Z^N, so each integral functional on
Gamma extends to Z^N. Hence

```text
(W Gamma)*=P_E(W^(-1)Z^N).
```

The functional lambda_j is represented in E by
P_E(W^(-1)e_j). Its half-coset distance is half the minimum of
||P_E(W^(-1)z)|| over z in e_j+2Z^N. The orthogonal complement
of E is W^(-1)row(A). Orthogonal projection therefore expresses
that minimum as D, and epsilon=D/2. The preceding inequalities
become 1/D and 2k/D. In particular, discarding the row-space
metric would discard the quantity the proof actually estimates.
