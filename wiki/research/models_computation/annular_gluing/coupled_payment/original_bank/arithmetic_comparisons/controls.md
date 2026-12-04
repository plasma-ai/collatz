---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/controls
title: "Exact controls for arithmetic comparison selection"
desc: "One-original native samples, a positive integer alignment, a rational-root distinction, changed-root pairs, and finite stopped-bank checks."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact controls for arithmetic comparison selection

***

## Three target words and exact source prices

The asset `evidence/assets/comparison_words.json` retains one160-digit
word for each ratio and coefficient witnesses at lengths48,80,120,160.
They were selected by a finite width-four, two-digit-lookahead comparison
search. The evidence checks witnesses, not optimality of that search.
For every prefix of each word it uses the same compatible positive
integer in the native coset. The largest retained endpoint price values
are approximately2^196.136,2^442.728 and2^814.217 for9/8,243/128 and
2187/2048. The comparison method neither equates these finite originals
nor asserts that any survives infinitely.

The short-row selection for
[[theory/models_computation/annular_gluing/L12835_arithmetic_comparison_completeness/_index|the adjacent-root completeness theorem]]
is tested at every length12,...,160 on these three words. It gives447
eligible rows, all with an arithmetic guard on these samples. The
true-degree endpoint price exponents are137.931,272.925,569.029.
Clearing adjacent rows together at degree floor(3N/4) is checked at
N=24,48,80,120,160: all15 checks include the exact padding cost. At
N=160 their price exponents are93.552,161.977,413.702.

The guard is not valid for every evaluated row. At9/8, word110 and
source63, B=7+X-10X^2 and A=7+8X-9X^2 give U=-1,V=567,T=11511 and
D_63=0. This is the positive native path63,71,80,90, with actual odd
Collatz source121. Nonzero evaluation is not nonalignment.

## A fixed positive integer

At P=3,Q=2, start y_0=1, take e_i=y_i mod2 and set
y_(i+1)=(3y_i+e_i)/2=ceil(3y_i/2). This is a strictly increasing positive
integer path forever. The general P<Q^2 comparison theorem applies,
using theta=9/16 for the short-row degree.

Among its309 selected rows at lengths12,...,320,299 align with1. The
last293 roots, at lengths28,...,320, are all exactly1. The raw endpoint
price is about2^27.510, while every valid guarded or independent-pair
price is strictly below2. This is an exact control on the inference from
cheap rows to paid rows. It does not refute any target-ratio exclusion.

## A fixed positive rational

Start6/5 at3/2. For a current numerator a coprime to5, let e=a mod2 and
a'=(3a+5e)/2. The numerator remains positive and coprime to5 forever,
so this is a fixed rational path, never a positive integer path. Its
2-adic digit value is6/5. Every comparison satisfies

```text
2^N divides18U+5V,       |18U+5V|<11T.
```

Thus raw price>=11 forces root6/5. The arithmetic guard accepts this
noninteger root. The robustness and source-floor sign guards exclude
roots>=1, and nonnegative completion excludes positive roots, so these
real guards reject it. An independent pair has at least one nonzero
dividend at6/5 and therefore has price<11. The real-guard/pair system
has bounded prices on this infinite word; the arithmetic system is
unbounded by L12835.

The320-digit test has255 consecutive final roots6/5. Its largest sampled
arithmetic price is about2^28.310 at N=318; the N=320 price is about
2^26.449. Its largest sampled real-guard/pair price is about2^2.810.
The exact inequalities, not these rounded logarithms, are checked.
The finite body is also replayed on one compatible positive integer,
which is never asserted to follow the infinite rational word.

Both positive controls have non-eventually-periodic digit words. Otherwise
their digit series would be rational and its evaluation at Q/P in either
topology would give the same ordinary rational z=-(R/P)F(Q/P)<=0,
contradicting the positive rational source. Thus restricting to
nonperiodic words does not remove these controls at3/2.

## Changing a stable root

Take the320 digits of the source1 control and flip digit161. This is
not an orbit of1 after the changed digit. The checker chooses one
positive integer compatible with the entire modified body and checks
all dividends against it. At lengths173 and176 a selected root1 is
followed by a distinct root. The shifted-old/new pair prices are
approximately9608.555 and7392.366, computed exactly as the minimum
of the raw prices. A carried comparison earns no new price on its own.

## Finite repeat and bank tests

The repeat corpus contains15 bodies of lengths60,160,300,400, plus
three400-digit balance witnesses. Its146008 first-versus-later repeated
factor pairs pass both divisibilities and the cleared source inequality.
The three extra words contain both0u0 and1u1 for an inner word u of
length13 on actual compatible positive native sources. The native
finite-window conditions therefore do not force that balance property.

All304 applicable binary words of lengths3,...,8 per ratio pass the
finite clock, giving912 checks. Fibonacci-prefix bodies of lengths
8,24,80,160, with one original chosen to force the next incompatible
block, give exit/end odd times43/44,123/124,403/404,803/804. Their1376
actual edges and850 center exchanges obey the single-bank lift in
[[theory/models_computation/annular_gluing/L12833_low_complexity_stopped_payment/_index|the stopped payment theorem]].

The four native cycle controls retain D=4,2224,-36,-48 and exhaust
their fixed banks at odd times98,111,80,88. No nonzero offset, periodic
mass or native-five skip-free assumption is used as payment.
