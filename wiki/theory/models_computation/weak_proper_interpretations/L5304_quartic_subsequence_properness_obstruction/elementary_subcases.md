---
name: theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/elementary_subcases
desc: "Order-insensitive weak values fail properness, and every real quadratic weak subsequence potential is constant."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/elementary_subcases

***

## Order-insensitive values

**Proved here.** If a canonical value depends only on digit counts, the
dynamic rule tR->2R in a prefix of count vector x gives

    P(x+e_t) >= P(x+e_2).

The boundary rule L2->Lft in a suffix of the same counts gives

    P(x+e_2) >= P(x+e_f+e_t).

Iterate these two *value inequalities*, choosing the contexts afresh each
time. Then P(e_t)>=P(k e_f+e_t) for every k, contradicting properness.
This is not a claim that 3 rewrites to every integer represented by f^k t;
it uses the additional order-insensitivity assumption to identify values.

## Quadratic subsequence potentials

The quadratic statement also allows order-sensitive scattered-subsequence terms. Let

    P(w)=c + sum_i a_i #i(w) + sum_{i,j} b_ij #(i before j in w),

with arbitrary real coefficients. Suppose all eleven rules are weak in
every canonical context. **Then P is constant. Proved here.**

For a local rewrite, the difference is affine in the counts of its prefix
and suffix. Each coefficient must be nonnegative, since a context can
repeat one letter arbitrarily often. For every prefix letter i, the four
noncommutation A rules imply

    b_if+b_i1 >= b_i0+b_it,
    b_i2 >= b_i1,    b_i0 >= b_i1,
    b_it+b_i1 >= b_i2+b_if.

Adding the first and last forces b_i0=b_i1=b_i2, and then b_if=b_it.
The same argument on suffix coefficients gives equal binary rows and equal
ternary rows. Thus b has just four block values:

                  binary column   ternary column
    binary row          A                B
    ternary row         C                D.

The dynamic prefix inequalities give A>=0, C>=0, A>=B, C>=D. The boundary
suffix inequalities give C>=2A and D>=2B. The constant term of f0->0f,
whose letter counts do not change, gives B>=C. Therefore

    A >= B >= C >= 2A,    A>=0,

so A=B=C=0; also 0=C>=D>=2B=0. All b vanish. The remaining constant
rule inequalities give a_f=a_t=x, a_0=a_1=a_2=y, x>=0, x>=y, y>=2x,
hence x=y=0. This proves the collapse over reals, not merely a search box.
