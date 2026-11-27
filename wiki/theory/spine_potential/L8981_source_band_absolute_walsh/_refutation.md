---
name: theory/spine_potential/L8981_source_band_absolute_walsh/_refutation
desc: "A uniform absolute Walsh bound on each original source band fails at its highest image band. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8981_source_band_absolute_walsh/_refutation

***

**Verification.** Author-recorded argument only. Finite executable checks do not replace its universal reasoning.

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x,
s=1/4, lambda_t(x)=3^o_t(x)/2^t, and
v(x)=2^v3(x+1)/(x+1)^(5/4). Put B_H=[2^H,2^(H+1)) intersect positive
integers, ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
r(x)=lambda_ell(x)(x)^s, and Ga(y)=sum_(R(x)=y)r(x)a(x).
For each original m, x_j=R^j(m), tau_0=0 and
tau_(j+1)=tau_j+ell(x_j). All weights are v(m)lambda_tau_j(m)^s.
This iterated G differs at source 1 from the birth transport Gamma_0,
which uses floor(log_2 m) including zero; it is not the section transfer
in L8965. No original price or actual future is replaced.

The unique all-odd length-K source in B_K is m=2^(K+1)-1,
whose endpoint is z=2*3^K-1. Write H=floor(log_2 z).
Every other source has at most K-1 odds, so by L8971 its endpoint
is below 2*3^(K-1). But 2^H>=3^K>2*3^(K-1). The entire highest
target band is therefore one positive original-price atom.
Every normalized Walsh coefficient of an atom has modulus one,
so the displayed ratio is (1+|kappa|)^H, unbounded. Its absolute
contraction bound is phi^H(1+|kappa|)^H=c1^H>1.

There is also a finite signed warning: the K=10 source 2047
reaches 118097 in B_16. Its next 16 steps have 11 odds and reach
319234, so its next multiplier is 177147/65536>1. This defeats
contraction for that pair of bands, not every possible eventual
signed threshold. Neither example refutes the all-source calendar
condition: larger original-source bands have not been included here.
