---
name: research/models_computation/annular_gluing/finite_horizon/rational_controls
title: "Integer and rational controls for the window suppliers"
desc: "Exact failed inequalities on four integer cycles and two positive rational cycles, plus integer lifts that change the finite horizon."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# Integer and rational controls for the window suppliers

***

Use [[theory/models_computation/annular_gluing/L5008_shifted_window_descent/_index|the fixed-window rank]]
and [[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|the finite-core supplier]].
All cycle steps and comparisons below are exact and re-runnable.

## Four integer cycles

The odd \(3n-1\) map has cycles \(5,7\) and \(17,25,37,55,41,61,91\).
The odd \(5n+1\) map has cycles \(13,33,83\) and \(17,43,27\).
Use walk slope \(19/10\) for the first map and \(121/50\) for the second;
the latter rank is \(n^{50}2^{50\Lambda_c(n)}\).

At \(c=12\), their least-rank states are respectively \(5,17,13,17\).
The shifted windows include the whole corresponding cycles, so \(P_c\)
requires \(R_c(q)<R_c(q)\). The four minimum ranks are

\[
5^{10}2^{73},\quad17^{10}2^{119},\quad
13^{50}2^{220},\quad17^{50}2^{149}.
\]

At \(c=8\), the proposed endpoint supplier requires the following false
inequalities at positive-defect states:

\[
7^{10}2^{56}<5^{10}2^{49},\qquad
41^{10}2^{93}<17^{10}2^{90},
\]
\[
83^{50}2^{91}<13^{50}2^{181},\qquad
43^{50}2^{78}<17^{50}2^{123}.
\]

Their shifted lengths are 15, 25, 17, 19. Each inequality is reversed.
At \(c=12\), the positive defect sums over a period are \(12/5,47/5,
26/25,39/50\), while the walk gains are \(4/5,23/10,13/50,13/50\).
The finite-core argument also fails: its states \(5,17,13,17\le31\)
do not reach 1 on these maps. Any required unit-potential inequalities
around a cycle would sum to its positive length being at most zero.

## A short-window integer failure

At \(c=1\), the converging integer 9 has shifted-window successors
\(7,11,17\), with exact ranks

\[
R_1(9)=892616806656,\quad R_1(7)=74049191673856,
\]
\[
R_1(11)=13279961395712,\quad R_1(17)=2015993900449.
\]

Thus the finite-horizon rank does not make \(P_c\) true by definition.
This does not refute the fixed \(c=8\) claim.

## A small positive rational cycle

The same \(3n+1\) odd map extends by exact 2-adic valuation to rationals
with odd numerator and denominator. It has the positive cycle

\[
19/5\longrightarrow31/5\longrightarrow49/5\longrightarrow19/5
\]

with valuation word \(1,1,3\). At \(c=8\), its horizons are 15, 21, 26
and its scaled maxima are 32, 37, 35. Its least rank is at \(19/5\):

\[
F_8(S(19/5))=R_8(19/5)
=\frac{26332729066864399876096}{9765625}.
\]

The shifted endpoint is \(49/5\), at length 14, and has larger rank.
Positivity and the affine identities are insufficient.

An integer can follow \(k\) repeats of this word exactly only if
\(v_2(5n-19)\ge5k+1\), and this condition is also sufficient.
For positive odd \(n\) and \(k\ge1\), the nonzero integer \(5n-19\ge-14\)
must then be a positive multiple of \(2^{5k+1}\ge64\). This forces
\(H_8(n)>5k\), so those prescribed word repetitions fit inside its
size-certified horizon. The least positive lifts at \(k=1,2,3\) are
55, 823, 13111, with horizons 46, 77, 109, against word budgets
5, 10, 15. Tests also retain \(k=4,8,16,32\). This is a one-center
budget and does not bound cumulative exchanges of different centers.

## A rational control outside the terminal core

Let

\[
q=\frac{3^{41}-2^{41}}{2^{65}-3^{41}}
=\frac{36472994178147530851}{420491770248316829}.
\]

Its exact valuation word is forty 1s followed by 25; its period is 41
and total valuation is 65. Its smallest value is \(q>33\). The least
\(c=8\) rank occurs at phase 7,

\[
r=\frac{629939303301171361891}{420491770248316829}.
\]

At \(r\), \(T=66\), \(A_T=90\), \(\lambda_8(r)=300\),
\(\lambda_8(n_T)=441\), and \(10X_8(r)=54\). The anchored gain is

\[
19\cdot66-10\cdot90+441-300=495>198=3T.
\]

Thus \(G3\) fails while every value stays above 33; \(P_8\) and \(Q_8\)
fail there too. The endpoint is
\(15917320850654694828324451/420491770248316829\). Its local maximum
is attained 129 further steps later, at valuation sum 201. In particular
that second horizon can be longer than the first.

The full finite \(P_8\)-window cylinder is determined by 292 binary bits.
Its least positive odd integer lift is

```text
3493610130408463252103052301871831872498362490744911312500957720029813489255487608193023
```

This integer has \(H_8=2326\), \(X_8=0\), and an immediate rank drop.
The witness's ordinary integer size changes its horizon, so this cylinder
does not transfer the rational failure to an integer failure. One lift
test is not an exclusion of all possible integer realizations.
