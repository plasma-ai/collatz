---
name: theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/_refutation
desc: "The exact P=3, B=5 witness refutes the statement, with every geometric gap length included."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/_refutation

***

This refutes the statement, not merely an argument for it. Take
s=3/2, z=sqrt(2)/4, P=3 and B=5<27. L6070's exact transfer gives

```text
u=mu_3({1,...,5})=(12943104+371296*sqrt(2))/134217727,
v=mu_4({1,...,5})=
  (-134293580054356747670528+155600865661499456762496*sqrt(2))
  /2417851639229258349412351.
```

Both probabilities are positive. Since rho^2=27/(2*sqrt(2)-1)^2,
exact arithmetic gives rho^2*v^2-u^2>0, so rho*v>u. The
ratio is approximately 1.00451432178. The positivity and strict
inequality are checked as exact field signs, not by the approximation.

For completeness the finite evaluation includes all nonnegative gap
lengths. At count j put D=3^j and h=2*3^(j-1). Since 2^h=1
modulo D, the combined probability of e congruent to r modulo h is
(1-z)z^r/(1-z^h), for 0<=r<h. Starting from mu_0(0)=1, use

```text
mu_j(q)=sum_(a=0)^(3^(j-1)-1) mu_(j-1)(a)
        *sum_(r=0)^(h-1) [(1-z)z^r/(1-z^h)]
        *1_(q=(3a+1)2^(-(1+r)) mod D).                (1)
```

Thus u and v require only four finite recursions in Q(sqrt(2)).
The [executable evidence](evidence/_index.md) evaluates (1), verifies
unit mass and nonnegative probabilities, checks the two displayed
values, and determines the sign of rho^2*v^2-u^2 exactly. For
opposite-sign rational coefficients a,b, the sign of a+b*sqrt(2)
is sign(a)*sign(a^2-2b^2); equal-sign and zero cases are direct.
Every check remains active under optimized Python.

The additional B=10 witness has ratio approximately 1.34425179403.
Both adjacent conductors exceed each boundary. Consequently the
failure occurs inside the deep sum, with no shallow/deep crossing.
A cumulative estimate allowing positive increments, or a fixed-block
renewal inequality, is not refuted by these witnesses.
