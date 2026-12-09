---
name: theory/models_computation/source_elimination/L10007_rational_separation_blockers/_proof
desc: "A positive-dimensional blocked 2-adic set obeys uniform logarithmic rational separation, including a localized first-exit version; it contains no rational source."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10007_rational_separation_blockers/_proof

***

## Cylinder measure and rational exclusions

Use the native words OOOO(OOE|OOOE) infinitely. The E-sum estimate in
[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001]]
gives S_t<64/81. Give the two blocks probabilities 2^(-3s) and 2^(-4s).
For a cylinder specifying m native letters its mass is at most
2^(-s(m-7)): four initial letters and at most three incomplete block letters
are the only loss. The native parity coding is an isometry for the binary
prefix metric, so this is also the bound on 2-adic balls. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

For each rational rho of height H exclude its ball of depth
floor(8 log2 H)+24. There are at most 4H+1 reduced rationals of exact
height H with positive odd denominator. The total excluded mass is less than

    2^(-16s) sum_(H>=1) (4H+1) H^(-8s)
    <= 2^(-16s)*5*(1+1/(8s-2)) < 11/12.

The elementary integral comparison bounds the series because 8s>2.
For the last strict inequality, L10001 gives s>719/2500, whence
16s>23/5, 2^23>24^5, and 5*(1+625/188)<22. Thus the two factors
are less than 1/24 and 22. A positive-mass remainder survives. Restricting
the measure to it retains the cylinder upper bound up to a constant, so
every cover by sufficiently small balls has positive s-dimensional cost.
Its Hausdorff dimension is at least s. The integral valuation outside each
removed ball is at most floor(8 log2 H)+23, as required.

## Localization

After w O^M, an OOE block contributes 4/9 to the local E-sum and has
multiplier 9/8; an OOOE block contributes 8/27 and has multiplier 27/16.
Thus every concatenation has local E-sum at most 4, by summing a geometric
majorant. The displayed condition in the statement keeps its entire
continuation below 9. Set L=m+M. The cylinder bound now loses L+3 letters.
Remove balls of depth floor(8 log2 H)+L+20; the same mass calculation
proves the result with additive constant L+19.

For the actual original A=121033243190, the prefix through its first
center exit is OOOOEE, with S_6=16/27 and mu_6=81/64. Since
S_6+4/mu_6=304/81<9, M=0 works and the constant is 25.
This preserves its finite first-exit data, not the identity Y=3^A on
the new infinite tails.

## Scope and integrality

Taking rho=Y shows that no rational Y lies in the set. In particular this
is not a positive integer counterexample, and it is not a countermodel
to a hypothesis retaining the exact equality Y=3^A. It obstructs an
inference from native 2-adic dynamics and these separation inequalities
alone. It does not obstruct every strengthening of a separation bound.
The unlocalized words have v2(Y-9) in {6,7}, hence v2(49Y-425)=4;
the genuine resonant power at A=6 instead has valuation 5. Therefore the
construction does not preserve all elementary resonance identities.
