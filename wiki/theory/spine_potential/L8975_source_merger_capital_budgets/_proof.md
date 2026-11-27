---
name: theory/spine_potential/L8975_source_merger_capital_budgets/_proof
desc: "Positive normalization gives finite original-capital and entropy budgets for newly created mergers. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8975_source_merger_capital_budgets/_proof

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

Positive carry gives R(x)>=x lambda_ell(x), hence 0<d(x)<=1.
The normalized law satisfies b_(g+1)(y)=sum_(R(x)=y)d(x)b_g(x).
Divisor-layer summation proves
Z=sum_m v(m)m^(-s)<infinity and sum_m b_0(m)log(m+1)<infinity:
after n=m+1 the controlling series is sum_n 2^v3(n)n^(-3/2),
with geometric ratio 2/3^(3/2)<1, also after a logarithmic factor.
Moreover |log b_0(m)|=O(log(m+1)), so the source entropy is finite.

## Coarsening original-label partitions

At generation g give each state its original capital
C_g(x)=sum_(m:R^g(m)=x)b_0(m). Each b_g(x)<=C_g(x).
The groups of original labels only merge under deterministic R.
For incoming a_i=d(x_i)b_g(x_i), the function
(sum_i a_i)^p-sum_i a_i^p is increasing in every coordinate,
with derivative p[(sum_i a_i)^(p-1)-a_i^(p-1)]>=0. Thus D_g(y)
is at most C_(g+1)(y)^p-sum_(R(x)=y)C_g(x)^p.
Sum over y and g. The capital p-energy increases by these increments
and never exceeds Z^p, proving the first budget.

## Norm defects and entropy

For S=sum_i a_i>0 and u_i=a_i/S, Jensen applied to
sum_i u_i exp((p-1)log u_i) gives
(sum_i u_i^p)^(1/p)>=exp(-(1-1/p)H(u)), where
H(u)=-sum_i u_i log u_i. Hence

```text
S-(sum_i a_i^p)^(1/p)
 <=(1-1/p)[S log S-sum_i a_i log a_i].
```

The bracket increases in each coordinate, with derivative log(S/a_i).
Replace actual incoming weights by their original group capitals.
These capital entropy increments telescope. The final potential
sum_x C_g(x)log C_g(x) is at most Z log Z, proving the second budget.
Use 0 log 0=0.

For infinitely many sources, truncate the original labels first.
Each D_g(y) increases as these labels are added. Each delta_g(y)
does too, since its derivative in an incoming coordinate is
1-(a_i/||a||_p)^(p-1)>=0. Monotone convergence proves both full-v
bounds. This argument does not apply to a process which adds a
fresh v at every generation: that would repeatedly inject capital.

## Scope and native controls

The two positive sources 5 and 20 merge at R(5)=R(20)=4 with
lambda values 3/4 and 3/16, and both d^4=15/16. Under native
3x-1 they merge at 10 with lambda values 9/4 and 9/16 and both
d^4=9/8. Their first p-energy injection exceeds the entire
original p-capital allowance by the factor (9/8)^(p/4).
Thus the first budget is false for that native control.
Native five still has positive carry; these unweighted budgets alone
are not a proof of its Green finiteness. Neither budget pays spatial
weights or subsequent times. For example the abstract map R(x)=2x,
d=1 has no mergers but an atom has infinite spatial Green cost.
No such path is claimed here for positive shortcut Collatz.
