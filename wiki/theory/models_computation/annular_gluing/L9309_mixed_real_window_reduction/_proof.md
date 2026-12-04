---
name: theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction/_proof
title: "Proof of positive-real windows forced by an infinite mixed orbit"
desc: "Complete author-recorded argument at the exact scope of the owning statement."
tags: []
sources: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:00:00Z
---

# Proof of positive-real windows forced by an infinite mixed orbit

***

## The domain and digit recursion

At complete motif boundaries set z=27(n+5)/4. The motif maps are
z'=9z/8 for f and z'=(81/64)(z-1) for g. Every boundary of an infinite
mixed path is followed by valuation 1, so its native odd n is 3 modulo 4
and z is an integer. For f this forces z=0 mod 8. For g, integrality
of its ending boundary forces z=1 mod 64. Introducing its intermediate
digit state therefore gives the exact recursion

\[
 z_{j+1}=\frac98(z_j-\epsilon_j),\qquad
 \epsilon_j=z_j\bmod8\in\{0,1\}.
\]

A g contributes 10 and an f contributes 0, so no two ones are adjacent.
Intermediate digit states inside g are auxiliary integers; they are not
asserted to equal z at an actual odd-orbit time. The initial z is at
least 54. With q=8/9, a nonadjacent binary tail is at most
1/(1-q^2)=81/17. Hence xi=z_0-sum epsilon_j*q^j is positive, and

\[
 \xi(9/8)^t=z_t-\sum_{j\ge0}\epsilon_{t+j}q^j.
\]

The unrestricted claim for every positive integer z is false: z_0=1
gives 1,0,0,... with digits 1000... and xi=0. It is outside the native
domain and the positive-real conclusion.

## Closed finite-prefix windows

For a nonadjacent k-digit word e put P_e=sum e_j*q^j. Let R_e be its
residue modulo 8^k, interpreting odd denominators by modular inversion.
The recursion implies z_t=R_e mod 8^k. After those k digits, the tail
is bounded by U_e=81/17 if e_(k-1)=0 and by U_e=72/17 if e_(k-1)=1.
Thus the fractional part of (xi/8^k)(9/8)^t lies in the union S_k of
the circle projections of

\[
 \left[\frac{R_e-P_e-q^kU_e}{8^k},\frac{R_e-P_e}{8^k}\right].
\]

Enumerating the nonadjacent words for k=1,2,3 gives

~~~text
S1 = {0} union [8/17,1],
S2 = {0} union [1/17,1/9] union [16/17,1],
S3 = {0} union [2/17,10/81] union [15/17,8/9] union [152/153,1].
~~~

The k=3 case proves the statement. The real being tested changes scale
with k; these are not successive restrictions on one unchanged real.

## Integrality and scope

Native compatibility supplies the integer digit states and their residues.
The tail identity keeps the one original and a single positive xi for
every time. No rational native shadow substitutes for the original. A
positive real satisfying only the windows has not been shown to reconstruct
a positive integer mixed path; the exclusion is a sufficient input.

For 3n-1 the f cycle through 5 instead has shifted coordinate
27(n-5)/4=0 at its f boundaries. Its zero configuration is not ruled out.
For 5n+1 the motif multipliers differ. The argument alone excludes no
native control cycle and proves no Collatz termination statement.
