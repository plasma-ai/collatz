---
name: theory/spine_potential/L10858_survivor_residue_support_barrier/_proof
desc: "Sparse surviving parity classes force total variation near one at linear residue resolution, even after a linear number of deletions. Complete argument."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L10858_survivor_residue_support_barrier/_proof

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x; lambda_t(z)=3^o_t(z)/2^t. Put sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)), and
W_H=sum_(B_H)w. Let ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
and tau_g(z) be its actual successive sample times. Set

```text
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z),
V_(H,g,q)=sum_(z in B_H)w(z)p_g(z)^q.
```

The threshold belongs to the original z. Every source keeps its complete
actual future; an infinite head and its cycle tail are not removed.

The parity-prefix bijection on B_H gives exactly binomial(H,2) sources
with H-2 odd inputs. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Their common homogeneous multiplier is
(3/2)^H/9>1/2 for H>=4. Positive carry gives R(z)>=lambda_H(z)z,
so all survive. The image support of any nonempty subset has at most
binomial(H,2) elements. If a probability measure is supported on M
residues among 2^j, its total variation distance from uniform is at
least the uniform mass of the complement, 1-M/2^j. This also holds
for arbitrary positive source prices. Removing O(H) sources cannot
empty a class of size binomial(H,2) for all large H.

For the aggregate claim, if the first word has o odd inputs, write
z=2^H+r with 0<=r<2^H, extending T to all integers by the same formulas.
Its affine formula gives R(z)=3^o+T^H(r). The auxiliary source
r-2^H is negative and shares the first H parity bits, so
T^H(r-2^H)=T^H(r)-3^o. Since T preserves negative integers, this is
negative. Also T^H(r)>=0, including T(0)=0. Thus
0<=T^H(r)<3^o and R(z)<2*3^o. A survivor has
R(z)>z/2>=2^(H-1), so o>(H-2)/log_2(3). Since 1/log_2(3)>1/2,
the elementary binomial tail estimate bounds its cardinality by
O(2^(c0 H)) for some c0<1. For example choose any fixed p strictly
between 1/2 and 1/log_2(3); for all large H the count is at most
sum_(o>=pH)binomial(H,o)<=2^(h(p)H), with h(p)<1.
The support argument with j=H-1 proves the final conclusion.

This rules out full next-window total-variation uniformity, not a direct
weighted moment estimate of one specific function. Short-residue tests
that omit sparse classes do not pay those classes or the unobserved
next parity bits. A repair must price the actual weighted next-window
multiplier with the omitted sources retained.
