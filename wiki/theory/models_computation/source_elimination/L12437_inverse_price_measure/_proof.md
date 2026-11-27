---
name: theory/models_computation/source_elimination/L12437_inverse_price_measure/_proof
title: "A squared-price bound for inverse ternary cylinders: argument"
desc: "The ternary measure of inputs admitting a native inverse word with homogeneous multiplier below 1/K is at most K^-2."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:21:45Z
---

# A squared-price bound for inverse ternary cylinders: argument

[[theory/models_computation/source_elimination/L12437_inverse_price_measure/_index|Claim and standing]]

For a word W write lambda(W)=2^l/3^b and attach weight
w(W)=lambda(W)^(-2). Its admission cylinder has measure 3^(-b).
Conditional on that cylinder, the current value is Haar-uniform on Z3:
the inverse affine map divides the fixed residue class by precisely 3^b
and multiplies its free parameter by a ternary unit.

An E child always exists and multiplies weight by 1/4. An O child exists
on one of the three lifts and multiplies weight by 9/4. Thus the sum of
expected child weights equals the parent contribution:

\[
\frac14+\frac13\frac94=1.
\]

Stop a branch at its first lambda<1/K. At a finite tree depth the total
expected weight of stopped and still-live nodes is one. Each stopped
node has weight greater than K^2, so the sum of the measures of its
cylinder is at most K^(-2). The union of those cylinders has no greater
measure. Increasing the depth gives the event of a finite hitting word
by monotone convergence. No independence between different branches is
used; overlap only strengthens the upper bound.

## The numerical-price limitation

For an ordinary positive H, a native word has
F(H)=(2^l H-B)/3^b with B>=0 and B/3^b<2^l: each E contribution
is at most the corresponding power of 2, and O can only diminish it.
If 3^b<=H/2 and F(H)<H/K, then

\[
F(H)>\lambda(H-3^b)\ge\lambda H/2,
\qquad \lambda<2/K.
\]

Hence the **set of admission cylinders** for such short-divisor
payments is contained in a set of measure at most min(1,4/K^2).
This containment does not make the size condition meaningful for a
3-adic integer, give the density of all ordinary payers with unbounded
words, or select a word for one fixed source. In particular it does not
force that source to return to any prescribed ordinary height.

For 5x+1 the analogous squared-weight sum is
1/4+(1/5)(25/4)=3/2, so this conservation proof does not transfer.
The 3x-1 map has the same admission-weight identity in H=x-1 but its
inverse E is 2H+1; the subtractive positive-price estimate changes.
Its complete cycles remain admitted, as the controls explicitly show.
