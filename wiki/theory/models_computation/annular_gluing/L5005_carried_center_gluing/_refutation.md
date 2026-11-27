---
name: theory/models_computation/annular_gluing/L5005_carried_center_gluing/_refutation
title: "Carried-center block envelopes glue across returns: refutation"
desc: "Author-recorded argument for L5005, with its hypotheses and limits explicit."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Carried-center block envelopes glue across returns: refutation

***

Write S(n)=(3n+1)/2^v2(3n+1), alpha=log2(3), and
q_c(n)=v2(n+c)-log2(c+1). An unbounded center-height rebate can be made finite
by retaining the center throughout a short word and taking a lower envelope.
Let R(n,c)=q_c(n)+alpha*v3(c+1).
For n>1 take its initial run of valuation-2 steps and the first following
letter a different from 2; call the resulting word length ell. This word is
finite: during its 2-run, n_i-1=(3/4)^i*(n-1), and the binary valuation of
n_i-1 drops by 2 each time. Use only centers c whose negative integer orbit
follows this entire actual word, and define

    G(n)=sup_c min_(0<=i<=ell) [i+R(n_i,c_i)],         (21)
    G(1)=0.

This suppresses the pole and is finite at every n. To see it without a center
cutoff, write r=v3(c+1) and s=v3(2^a-4) for the last letter, a!=2. Along
each initial valuation-2 step, R stays constant and v3(c_i+1) increases by 1.
At the last step,

    c_ell+1 = [3*(c_(ell-1)+1)+(2^a-4)]/2^a.

If r+ell>s, its ternary valuation is exactly s, and the last member of the
minimum is bounded above by ell+log2((n_ell+1)/2)+s*alpha. Otherwise
r<=s-ell and the initial member is bounded above using v2(n+c)<=log2(n+c). Both bounds
are finite and independent of the center. Admissible centers exist by taking
a sufficiently large binary complement of n, so G(n) is a real number.
This proves pointwise finiteness only, not a global lower bound or descent.

The repair fails on the same genuine return 41->31->47. Exactly

    2^G(41)=16/13,       2^G(47)>=8.                  (22)

For the upper bound at 41, an admissible center has
N=41+c=2^K*u with K>=4, u odd, N>41. Its last center is
c_2=9*2^(K-3)*u-47, so v3(c_2+1)=0. The last member of the minimum,
after exponentiating, is

    4*2^(K-3)/(9*2^(K-3)*u-46).

For K=4, u>=3 gives a bound 1; for K=5, u>=3 gives 8/31; for K>=6,
u>=1 and the expression decreases with 2^(K-3), giving at most 16/13.
The center c=23 attains 16/13. At 47 the center c=1 follows the first
letter 1, and both members of its minimum equal log2(8). Thus the required
two-step inequality would be 16/13>=32. It remains false after adding any
function of the annular index to G, since both endpoints lie in D_5.

The script verifies the attaining centers, all bounds used in (22), and
the suppression of the centers c_r=2^(1+2*3^(r-1))-3 at n=3. Because (21) is finite on every
positive integer, imposing unit descent on the four control cycles would
still give respectively 0>=2, 0>=7, 0>=3, and 0>=3. Taking a lower envelope
to suppress an infinite upper envelope does not supply the required
direction of the boundary inequality. In particular, it is not legitimate
to infer global descent from the local pointwise-finiteness proof.
