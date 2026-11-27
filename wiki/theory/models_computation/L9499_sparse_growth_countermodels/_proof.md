---
name: theory/models_computation/L9499_sparse_growth_countermodels/_proof
title: "Nonmortal resets and zero-mean exponential excursions"
desc: "A typical growth exponent does not classify all finite-word behaviour."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Nonmortal resets and zero-mean exponential excursions

Let

    A=[[2,2],[0,0]], B=[[0,0],[2,2]].

Both have zero rows; their union column-support graph is strongly
connected. Every nonempty length-L product has one nonzero row, with
both entries 2^L, and entry-sum norm 2^(L+1). Multiplication by either
next matrix doubles the entries and chooses the surviving row. Thus no
product is zero or strictly positive. The two singleton classes do not
form a permutation partition, since each matrix sends both into one.
With v=(1,0) and o=(1,1), h=2^L is proper on canonical words. Assigning
each base-six digit to A or B, with both used, gives the same example.
No payment property is inferred.

For the second example use (x,l,1), initially (1,0,1), with

    [[2,0,0],[0,1,1],[0,0,1]] on digit 1,
    [[0,0,1],[0,1,1],[0,0,1]] on every other digit.

Output x+l. A length-L word with terminal 1-run r has

    h=L+2^r,   entry-sum product norm=L+2+2^r.

Indeed l increments each step, while x doubles on 1 and resets to 1
otherwise. For iid uniform digits, E r<=sum_(j>=1)6^(-j)=1/5. Since

    log(L+2+2^r)<=log(L+3)+r*log 2,

the mean log-norm divided by L tends to zero. But canonical words 1^L
have output L+2^L, exceeding every fixed polynomial in L. The readout
is proper because it is at least the canonical word length.

It does not pay. Set n_L=(6^L-1)/5, whose word is 1^L. The word of
2*n_L is 2^L, so h(2*n_L)=L+1<L+2^L=h(n_L) on an actual halving
edge. At L=2 this is 14->7 with values 3 and 6. Thus zero typical
growth does not imply polynomial growth even for a proper readout,
but a classification using the payment hypothesis is not refuted.

One cannot assign every zero-row component exponent minus infinity,
or replace every zero-rate family by finite polynomial pattern counts.
Branching, reducible components and terminal erasure need further
arguments; these examples do not rule out arguments that use payment.
