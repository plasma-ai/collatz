---
name: theory/models_computation/L5213_closed_seam_run_bounds/_proof
title: "Proof of L5213"
desc: "Literal integer differences bound matched runs; balanced contraction bounds the gaps on a closed nonterminal unit output."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Proof of L5213

***

Use weight w(e)=2e-1. For the unit map,
T(n)<=2^w(e)n, strictly at every odd n>1. Multiplication around a
nonterminal cycle proves E>0. Source and output weights agree on matches;
insertions and deletions have weight zero. The output weight is therefore
qE>0, so the output is nonterminal and all its labels are at least 3.

If a smaller closed output contained a source label, deterministic forward
iteration would reach the source maximum M. Thus their labels never agree
at a seam. On an equal-parity step their difference changes to d/2 or
3d/2, decreasing v_2(d) by exactly one. At odd difference the parities
disagree. Since 1<=abs(d)<=M-1, every matched run has at most H steps.
This calculation is valid on the two actual positive cycles for any odd
offset s; it asserts no positive continuation of arbitrary starts at
negative offset.

All source weight qE occurs on the matched letters. Each such letter has
weight at most 1, so qE<=RH. In particular at least one match is present.
Between consecutive maximal matched runs, concatenate the source deletion
paths, and separately the output insertion paths. Interleaved moves on the
other side leave that side fixed. Each concatenation is therefore a single
literal balanced path, possibly empty. No commutation preserving strict
seam order is assumed.

For a positive-offset balanced path of length 2h whose odd inputs are at
least m, multiplication of its step ratios gives

    y/x <= [(3/4)(1+s/(3m))]^h.

The factor is less than 1 exactly when m>s. On a unit nonterminal cycle
m>=3, so it is at most 5/6. Every nonempty concatenated gap satisfies

    3 <= y <= x*(5/6)^(L/2) <= M*(5/6)^(L/2),

hence L<=B. There are R cyclic gaps, giving the source and output length
bounds R(H+B).

Finally a closed output is r copies of its primitive cycle, and
qE=rE_t. Thus q is a positive multiple of E_t/gcd(E,E_t). Substitute
this in qE<=RH to obtain the claimed lower bound on R.

The unit assumption is essential for the constant 5/6. The terminal path
1,2,1 has m=1 and contraction factor 1; the condition m>s/3 is insufficient.
The path 3,5,8,4,2 followed by r terminal turns is balanced, has length
4+2r and maximum 8. Therefore the length bound is false for arbitrary
insertions merely starting outside the terminal cycle. Closed outputs with
positive excess cannot contain these paths. For 5x+1 the corresponding
balanced multiplier starts with 5/4 and the unit bound does not transfer.
