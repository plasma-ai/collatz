---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/construction_limits
title: "Exact boundaries of the comparison constructions"
desc: "A full-space degree-28 obstruction, failed aggregate pivots, singular feedback and surviving mixed-sign repairs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Exact boundaries of the comparison constructions

***

## A fixed degree can obstruct robustness without obstructing payment

For P=2187,Q=2048,N=48,d=28 the word

```text
010001000000101000000100010111110011100111101111
```

has a 19 by 29 convolution matrix M and an exact rational dual c
with max_j|u^j-(cM)_j|<=43818880381/2^40
<47021442854/2^40<=u^48. Thus every comparison at this degree
is non-robust at every height, by the same argument as L9330.
The witness and dual are in the evidence assets. Its least positive
native source in y=0 modulo 139 has 535 bits.

At degree 36 it is repaired by the denominator with coefficients
[-6,-7,-5,0,-5,0,0,0,0,0,2,4,5,2,0,5,5,2], then zeros.
Its height is 48, its numerator is the truncated convolution, and
its source price exceeds 2^112. Evaluated pairs can also pay the
original degree. Non-robustness never implies source alignment.

## The integer feedback cost

The cluster construction of
[[theory/models_computation/annular_gluing/L9329_defect_comparison_constructions/_index|L9329]] fails
outside its location hypothesis. The p=8 period 10011101 with
flips 8,31 has residual 2 at coefficient 36 in its first proposed
row. The retained periods 16,32,64 also fail this premature pivot
assignment. The two-defect integral feedback construction repairs
all four and has the symbolic polynomial height bound in L9329.

For arbitrary defects, eliminating the triangular coefficient window
gives b_J=A_s s+A_f f+A_T z and
Gz=(I-S A_s)s-(F_agg+S A_f)f, G=I+S A_T. General G need not
be invertible. At p=8, period 11010110, flip positions

```text
10,12,14,15,18,19,20,21,22,23,24,26,30,31.
```

The exact retained G has rank 7 and annihilates
(1,0,-1,0,0,0,0,0). Its matrix is recomputed from the elimination;
the checker does not merely trust a stored rank. A singular pivot
system does not mean that the whole integer kernel has no useful
row. L9329's middle-band comparison bypasses it.

For arbitrary early defects in [p,2p-1] and the single last defect
4p-1, B=1-X^(2p) has numerator degree at most 4p-1 and price
at most P^(2p)(P^(2p)+Q^(2p)). For arbitrary middle defects
[p,4p-1], the larger shift 5p gives the sign-protected L9329 row.
Neither construction covers arbitrary binary words.

## A nonperiodic first test

The retained de Bruijn words of orders 6,7,8,9 have lengths
64,128,256,512; their cyclic blocks of the defining length are
all distinct. The windows are balanced. Twelve exact paid pairs,
one per word and native ratio, survive direct polynomial and source
replay. The counterexample in the refutation of L9331 also admits
three exact paid pairs.
They motivate mixed-sign integer-kernel selection beyond periodic
completion. Their finite success supplies no uniform height,
shape or cofinal affordability theorem.

The antichain counterexample excludes universal availability of
one-positive-coefficient denominators, not every positive realization.
On the robustness counterexample a real sign guard succeeds.
These are the precise repairs retained for
the open comparison-cost link, not reasons to declare the frame
impossible or the target refuted.
