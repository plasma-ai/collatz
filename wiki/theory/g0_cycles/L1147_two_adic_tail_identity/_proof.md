---
name: theory/g0_cycles/L1147_two_adic_tail_identity/_proof
desc: "The negative integer cone forces the two natural dyadic and ternary residues of every shortcut word to have identical normalized tails."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L1147_two_adic_tail_identity/_proof

***

The congruence defining \(r\) makes
\(t=(\rho+Yr)/M\) a positive integer. The negative integer
\(r-M\) has the prescribed first \(N\) parities, by the parity
bijection, and its affine endpoint is \(t-Y\). (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

The negative integer half-line is invariant under the shortcut
\(3x+1\) map: an even negative integer remains negative, and
\((3x+1)/2\le-1\) when \(x\le-1\) is odd. Hence
\(0<t<Y\). Also \(t=\rho M^{-1}\pmod Y\), so \(t=s\).
This proves \(\rho=Ms-Yr\). Substitution and \(D=M-Y\) give

\[
x-r=\frac{M(s-r)}D,\qquad
x-s=\frac{Y(s-r)}D,
\]

proving equality of the normalized tails. The argument neither
assumes nor concludes that \(x\) is integral. Thus a proposed
independent constraint from the second tail is redundant.

The negative cone is not invariant for every positive forcing:
the map with forcing at least five sends \(-1\) to a positive
integer. This distinction alone does not separate integer and
rational unit-forcing cycles. The negative cone is also invariant
for \(5x+1\), so it is not a multiplier-three exclusion mechanism.
