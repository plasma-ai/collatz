---
name: theory/spine_potential/L11964_shallow_coalescence_obstruction/_proof
desc: "Complete author argument for L11964 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11964_shallow_coalescence_obstruction/_proof

***

The bound itself holds for any q>0. The original E=2^(K+1)-1
has horizon image Y=2*3^K-1 and mu_K mass p^K, p=z/(1+z).
Put Z=T^b(Y). If T^b(x)=Z, then T(w)>=w/2 and
T(w)+1<=(3/2)(w+1) give

```text
x >= Y/3^b-1 > 3^(K-b),
```

where K>b ensures the final strict inequality. Thus the lower endpoint
2^J of the band containing x is greater than 3^(K-b)/2. Any horizon
image in that same band is less than 2*3^h, where h is its first-K
odd count, by L11959. Necessarily h>=K-b-1: h<=K-b-2 would give
2*3^h<3^(K-b)/2. The binomial prefix law consequently bounds the
mu_K mass of that band by p^K S_(K,b+1). Therefore

```text
nu_K(x) <= 2*3^(-(K-b))p^K S_(K,b+1).
```

There are at most 2^b actual b-step predecessors of Z, each with
multiplier at most (3/2)^(qb). The particular atom Y contributes
at least p^K 2^(-qb) to the numerator at Z. Dividing this lower
numerator by the upper denominator proves the claimed bound.
The predecessor count is an upper bound, so nonexistent inverse
branches are never inserted as positive lower mass.

For fixed b, S is a polynomial in K, while 3^K grows faster than
kappa^(-K). To cover b proportional to K take K=4n and b=n. At
q=1/4, z<3/2, and binom(4n,d)z^(-d) increases for d<=n+1.
Moreover binom(4n,n+1)<=3 binom(4n,n) and
binom(4n,n)<=(256/27)^n, the latter from the binomial probability
at p=1/4 being at most one. Hence

```text
S_(4n,n+1) <= 4(n+2)z^(-n-1)(256/27)^n,
R_n(4n) >= z/[8(n+2)] (729/512)^n.
```

The ratio to (9/10)kappa^(-4n) diverges, since
(729/512)kappa^4>1. Substitution of z>13/10 already proves this
strict inequality. Monotonicity of R_b in L11963 covers every b<=n.

The exact finite test encloses z and 2^(1/4) with denominator 2^80,
upper-bounds S, and lower-bounds the displayed R bound. At K=256,
b=64 it gives R_b>14411301351 and allowed A_K<808. It also certifies
failure for b=0,...,12. This is a pointwise-certificate obstruction;
it is not a lower bound on the actual scalar FF ratio and does not
refute the divergent-source restriction or L529.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
