---
name: research/models_computation/automatic_order_compatibility/core_compatibility
title: "What exact ternary cores retain and what their combinations lose"
desc: "Literal block ranks are finite affine coordinates; exact cross-payments and prepaid chains delimit several attempted common ranks."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# What exact ternary cores retain and what their combinations lose

***

The [[theory/models_computation/L7704_affine_block_core_budget/_index|fixed-block core identity]]
supplies an exact integer budget:
\(\operatorname{core}_3(|(A-B)n+C|)\) divides by \(B\) on a
legal application of \((An+C)/B\). This proves that a finite ternary
presentation can rank arbitrarily long finite \(Q=EOO\) chains.
The missing link is compatibility between different literal blocks,
not the representation of one block's unbounded binary valuation.

## Recharge and the first two-block obstruction

Write \(K_O(n)=\operatorname{core}_3(n+1)\) and
\(K_Q(n)=\operatorname{core}_3(n+10)\). Their literal differences are

| Path | Source coordinates | Target coordinates | Difference |
| --- | --- | --- | --- |
| \(17\to26\) | \((2,1)\) | \((1,4)\) | \((1,-3)\) |
| \(566\to283\to425\to638\) | \((7,64)\) | \((71,8)\) | \((-64,56)\) |

For a common rank \(\alpha K_O+\beta K_Q\) with nonnegative weights,
64 times the first difference plus the second is \(-136\beta\le0\).
Its required payment is
\(\delta_{\rm even}+66\delta_{\rm odd}>0\) if either kind is
strict. This exact contradiction uses different starts as tests of
one proposed function; it does not join them into a fictitious orbit.

The weighted core
\(R(n)=2^{v_3(n+1)}\operatorname{core}_3(n+1)\)
is constant on every odd edge. On even \(n\), write \(n+1=3^b u\).
If \(b=0\), \(R(Tn)<R(n)\). If \(b\ge1\), then

\[
 R(Tn)-R(n)=\frac{(3^b-2^{b+1})u+1}{2}.
\]

This is positive exactly when \(b\ge2\), zero only at \(n=2\),
and otherwise negative. Setting only the terminal output to zero
removes that equality. Thus the unpaid even guard is exactly
\(n\equiv8\pmod9\), including \(8\to4\) with ranks \(4\to5\)
and \(26\to13\) with ranks \(8\to14\).

## More centres and finite word colours

Use the eight primitive affine forms

\[
 n+1,\ n+5,\ n+7,\ n+10,\quad
 11n+19,\ 11n+23,\ 11n+29,\ 11n+38.
\]

For each form \(X\), retain
\(U=\operatorname{core}_3(X)\), \(X-U\),
\(R=2^{v_3(X)}U\), \(X-R\), and \(v_3(X)\), together with \(n\).
All 41 coordinates have finite nonnegative affine ternary
presentations by L7704's construction.

The literal word \(OOEOO=O^2Q\) gives

\[
354203\to531305\to796958\to398479\to597719\to896579.
\]

Both endpoints agree modulo eight, have valuation tuple
\((2,0,1,4,0,1,5,2)\), and every one of the 41 coordinates is
nondecreasing. Thus even residue-dependent nonnegative coefficients
modulo eight cannot repair this rank. A constant halt flag has equal
value at these endpoints and does not help.

A further colour records, for each core's canonical ternary word,
its length modulo two, its number of trits two modulo two, and its
number of adjacent occurrences of 12 modulo two. Together with
\(n\bmod8\) this is finite control inspecting the entire word.
One retained ordinary integer supports 128 successive \(O^2Q\)
blocks; endpoints 10 and 12 have the same complete colour and
valuation tuple, while all the old coordinates are nondecreasing.
The exact integer and all word data are in the
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|replay assets]].

The general repair is settled by
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|the finite-colour local monotonicity theorem]]:
any nonnegative polynomial in finitely many such affine-core
coordinates, with arbitrary finite control, is excluded. It allows
signed polynomial coefficients, finite minima/maxima and finite
lexicographic tuples. It does not turn a fixed-block identity into
an all-matrix obstruction.

## Ordered subword counts: a repair outside local polynomials

For each core word retain the number \(C_p(w)\) of scattered
occurrences of every nonempty ternary pattern \(p\) of length at
most four. There are 120 patterns, hence 960 coordinates for eight
cores. Appending a digit has the noncommuting positive update

\[
 C_p(wd)=C_p(w)+[p\text{ ends in }d]C_{p^-}(w),\qquad C_\varnothing=1.
\]

These functions are not in general polynomials in the numerical
input on fixed affine-valuation cells, so L7705 does not dispose
of this repair.

They still have finite nonnegative linear presentations on the
original ternary input. In least-significant-digit order, the affine
map \(n\mapsto an+c\) has finite carry: emit
\((ad+\text{carry})\bmod3\) and replace the carry by its quotient
by three. Flush its bounded final carry. Removing initial output
zeros computes the core. Count reversed patterns on this reversed
word. Finite carry states and the pattern counters form a finite
nonnegative representation. Transposing transition matrices and
exchanging initial/terminal vectors gives the most-significant-digit
reading order.

This particular nonnegative combination also fails. A retained
80-letter word over \(O,Q\), expanded to 128 literal steps, maps

\[
\begin{split}
 n&=2769537486195189873970023772867145213893886,\\
 y&=339764729704150338152062245137047648112786140732857230.
\end{split}
\]

Its coefficients are

\[
\begin{split}
 A&=41745579179292917813953351511015323088870709282081,\\
 B&=340282366920938463463374607431768211456,\\
 C&=91594217777284021749302910150833587596624123170114.
\end{split}
\]

Here \(A=3^{104}\), \(B=2^{128}\), and \(By=An+C\).
All literal guards hold on this one input. Every old core coordinate
is nondecreasing; the minimum increase over the 120 subword counts
for the eight respective cores is \((6,6,6,6,5,5,5,5)\).
The full macro word, parity word and exact witnesses are retained
and recomputed. This defeats nonnegative sums of these 1001
coordinates. It says nothing universal about signed subword
expressions, longer patterns, or arbitrary noncommuting matrices.

## Consequence for the whole sketch

All these results are author-recorded. The two-block linear
obstruction and the fixed-colour theorem are exact; the finite
subword witness has its stated pattern cutoff. The native control
cycles have zero displacement for their own blocks and prevent
all-edge well-founded comparisons in their maps. The target's
positive offset gives a nonzero positive displacement for its
expanding blocks, but an all-block use of that feature remains
unconstructed.

The [[research/models_computation/automatic_order_compatibility/ternary_comparison|paired-cone construction]]
remains live with copied and reset matrix directions. Its missing
input is a common inequality on every actual prefix pair, not a
longer simulation or a replacement of one integer by changing CRT
realizers.
