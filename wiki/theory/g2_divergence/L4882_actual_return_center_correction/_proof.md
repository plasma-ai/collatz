---
name: theory/g2_divergence/L4882_actual_return_center_correction/_proof
title: "Actual return centers: proof and counterexamples"
desc: "Equal-weight affine subtraction, dyadic rigidity for a fixed center, and complete ordinary replay witnesses."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Actual return centers: proof and counterexamples

***

On plus coordinates, an actual T-parity word w of length L and
weight s acts by z ->(3^s z+Cplus(w))/2^L. At equal endpoint lag,
both actual words have the same weight. Multiplying their equations
by q,p and subtracting proves

    2^L c_next=3^s c+E,
    E=q Cplus(u)-p Cplus(v).

Since L>=1, 2^L-3^s is a nonzero odd integer. The center
theta=E/(2^L-3^s) has odd denominator and the claimed affine
formula follows. The incoming c retains the whole original prefixes;
neither endpoint word can be freely rewritten.

## Consecutive common-center returns

Write a common center as N/D in lowest terms, with D odd. The
integer d_i=D c_i-N satisfies d_(i+1)=3^s_i d_i/2^L_i.
Thus 2^(sum L_i) divides d_0 for every finite sequence of these
consecutive returns. If d_0!=0, total elapsed length is at most
v2(d_0). Cofinal cuts force d_0=0, hence theta is an integer and
all return carries equal theta. Recurrence of one center separated
by maps of different centers does not satisfy this hypothesis.
The argument also holds on the 2-adic carry lattice; it does not
by itself distinguish an ordinary original or establish descent.

## Exact A guards

At lag one, put u=010000000111 and v0=000111010000. Both have
weight four and Cplus(u)=13797=3*4599=3 Cplus(v0). The
length-12 parity bijection shows that v=v0 if and only if c=0
modulo 4096: with Z's input residue fixed, U=(Z-c)/3 has v0's
residue exactly when c is zero modulo 4096. Hence only this guard
gives c_next=81c/4096. Exactly binomial(12,4)=495 residue classes
have a weight-four output, and hence return to lag one. They have
495 distinct centers, with extrema -48168/4015 and 1557/4015.
Distinctness follows from the parity-residue bijection for Cplus;
the extrema can also be checked by the finite 495-word enumeration. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

At the ordinary n=4680482815, output clock 18 has (a,c)=(1,-4).
The actual input u has output 001011010000 and ends at (1,0),
with 4096c_next=81c+324. The whole original word is
1111111111111110110010000000111 and its entire displayed input
floor is n. Applying the unguarded zero-defect formula would give
-81/1024 instead of zero.

## Two changing centers on one actual quiet history

Take the large original in the statement. Direct exact iteration from
n and h gives, at output clocks 250,262,274,

    (a,c)=(1,-727117344),(1,-14379030),(1,-284352).

The actual input blocks are both u. The output blocks are respectively
000110010100 and 010000110010. Thus with lambda=81/4096,

    theta_1=-2016/4015, theta_2=-4362/4015,
    theta_12=(lambda theta_1+theta_2)/(1+lambda)
            =-18030048/16770655,
    theta_12-theta_1=-9609216/16770655.

The last numerator is divisible by three but not nine, and its
denominator is prime to three. The residual has ternary valuation
one, not increasing precision from simply repeating the input macro.
These are one- and two-macro windows of lengths 12 and 24, not the
literal adjacent zero-gap lengths in the universal block-map theorem.

The finite computational certificate retains the exact original and
replays all pair states through output clock 274, the whole n-orbit
floor through input clock 275, and the complete n orbit to its first
one at clock 1558. From the known 1,2 cycle, D_n at that last clock
is three; backward recursion D(t)=max(3v2(x_t+1),D(t+1)-2)
then gives D_n(251)=D_n(263)=D_n(275)=1. Thus quietness uses
the complete ordinary future. No divergence is claimed for this source.

## Controls

The 3x-1 cycle 5,7,10 has full return (9x-5)/8 and integer
center five, which common-center rigidity correctly permits.
The affine-center calculation and positive integer projection
iterates also survive for multiplier five; they imply no convergence.
The two actual A returns here contract, so they do not refute a bound
on centers selected at growth-doubling quiet cuts. They show only
that changing boundary contributions cannot be suppressed.
