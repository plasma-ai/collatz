---
name: research/spine_potential/pointwise_slack/refinements
desc: |
  Exact reduced-height approximation and signed-digit interfaces, with the scalar clock correction and their unpaid source costs.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# research/spine_potential/pointwise_slack/refinements

***

## Reduced approximants and the actual dyadic error

On a hypothetical positive integer equal-clock path with growing
clocks and every floor, let r=2/3, S_j=T_j/3^B_j and s=lim S_j.
[[theory/g1_tower/pointwise_slack/L8870_equal_clock_approximants/_index|L8870]]
proves existence of this limit and the exact errors for
theta_j=p'_j/q'_j at its actual reduced height H_j=q'_j:

```text
s-S_j=r^B_j R_j, 0<R_j<4/5, R_j -> 0,
theta_j-s=r^B_j(s-R_j)/(1-r^B_j),
|theta_j+M|_2=2^(-B_j-v2(n_j)),
|theta_j-s| |theta_j+M|_2 >= (s/2)(M+4/5)^(-a) H_j^(-a)
```

eventually, where a=log2(3)<2. Thus this family cannot give a
simultaneous exponent two at unbounded reduced height. Every gcd and
dyadic bank factor is retained. No algebraicity of s is assumed or
proved, and other approximation families are not classified.

For S_j itself the exact product is
|s-S_j| |S_j+M|_2=R_j/3^B_j, because m_j is odd. The lower
bound R_j>=3^-K_j only yields the often intended borderline
estimate under an extra K_j/B_j -> 0 hypothesis. That hypothesis
does not follow from subgeometric cumulative clocks.

For a precise scalar counterexample, set B_1=2, K_j=j+2 except
at j=2^r>=2, where K_j=B_j, and B_(j+1)=B_j+K_j. Between
successive powers of two the added ordinary terms total O(4^r),
while the one burst doubles B. Hence
B_(2^(r+1))<=2 B_(2^r)+O(4^r), proving B_j=O(j^2).
Thus log B_j/j tends to zero and K_j tends to infinity, yet
K_j/B_j=1 infinitely often. Taking D_j=K_j gives the analogous
ternary example. This is a scalar construction, not an integer path.

No finite real limit M+lim T_j/3^E_j is proved here for every
unequal-clock path. The available carry estimate is o(number of
edges), not O(1). Finite terminal proxies cannot supply that premise.

## Signed rational-base refinement

The usual rational-base transition is 2v=3u+a with a in {0,1,2};
see the primary [Akiyama–Frougny–Sakarovitch account, sections 2.1–2.3](https://www.irif.fr/~cf/publications/AFSwords05.pdf).
No exclusion result from that source is used as a premise.

[[theory/g1_tower/pointwise_slack/L8871_signed_edge_refinement/_index|L8871]]
derives the exact interface. A positive equal-clock floor edge cannot
be directly refined into those nonnegative digits with the same
endpoints: its first and last digits would force C>2^K. Backward
nearest-integer rounding instead gives positive integer banks and
digits in {-1,0,1}, recovering the original C exactly.

Translating all banks by minus one makes the digits nonnegative but
changes each complete toll to C+3^K-2^K>2^K. It sends
(M,q',p') to (M-1,q',p'+q'), leaving the original source form,
bank differences and joint determinants unchanged. The translated
source is not a positive unit-six source; for M=1 it is zero.
The original floor is lost at every translated edge.

On the required C=1 words [12,13], [40]^4 and [40,41,42,43],
the added toll logarithms total approximately 39.606, 253.594 and
263.104 bits. A K=40 block contains 19 negative, 12 positive and
9 zero signed digits. Its refinement has forty unit-clock steps;
the representation does not preserve a sublinear edge count or
the original toll price. **[GAP digit payment]** A constraint on
the original centered toll with a sublinear total charge is missing.
No such constraint is constructed, and this equal-clock interface
does not settle the unequal-clock or fixed-bank cycle cases.

## Quantitative fixed-dimension interface

The fixed-length theorem remains separate from a uniform-in-length
source bound. A stronger quantitative interface than a mere count
of exceptional subspaces is described by
[Evertse and Ferretti's published quantitative Subspace Theorem](https://annals.math.princeton.edu/2013/177-2/p04);
Theorem 2.3 and section 2.4 of the [author text](https://arxiv.org/pdf/1008.2340)
give a distinguished subspace and finitely many exceptional height
intervals. In the coordinate-and-sum case the distinguished subspace
is described by vanishing subsums. Positivity can avoid that subspace,
but does not locate the final exceptional interval uniformly in
dimension. One point in each growing dimension is not excluded by
this interface. This is an interface analysis, not an imported new
premise or a universal barrier to quantitative methods.

The exact bank-anchored window test on the 256-edge path retains
m_j as each r-edge window's source and checks
beta-log m_j-sum_window log C_i-.01log(2^beta m_(j+r))>0.
For r=1,...,6 it finds respectively 2,4,6,7,7,8 qualifying windows,
all starting at j<=7. A supply of enough qualifying fixed-dimensional
points without unpaid banks or aggregated tolls remains unproved.

These first tests and corrections do not prove the
[[research/spine_potential/pointwise_slack/history|original source-payment
bound]]. The [[theory/g1_tower/pointwise_slack/evidence/_index|finite replay]]
uses exact rational truncated tails, checks each approximation guard,
reconstructs signed digits and retains every translated toll.
