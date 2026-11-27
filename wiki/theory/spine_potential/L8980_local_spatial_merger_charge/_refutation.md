---
name: theory/spine_potential/L8980_local_spatial_merger_charge/_refutation
desc: "A universal local spatial payment for newly created mergers fails on two actual-priced sources. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8980_local_spatial_merger_charge/_refutation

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

For odd K>=3 take x_1=2^(K+1)-4 and x_2=2^(K+1)-3.
The pair 8a+4,8a+5 joins at 3a+2 in three steps, with one odd
step each. With a=2^(K-2)-1, the following K-3 steps are all odd.
Thus both K-step endpoints are y=2*3^(K-2)-1, with o=K-2 and
lambda=3^(K-2)/2^K. Both valuation factors in the original v
are one when K is odd. Put N=2^(K+1). Then d(x_i)->1,
b_0(x_i) is asymptotic to N^(-3/2), and

```text
y^gamma D_0(y)/sum_i x_i^gamma b_0(x_i)^p
 ~ (2^(p-1)-1)(y/N)^gamma -> infinity.
```

Every asymptotic follows directly from these displayed exact
integer formulas. The ratio y/N grows like 3^(K-2)/2^K.
Hence no fixed C works. These are the original prices on a
two-source restriction. A complete source-band average can still
compensate these sparse pairs; the counterexample does not rule
out such compensation.
