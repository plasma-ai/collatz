---
name: theory/models_computation/moving_scale_hubs/L5403_short_horizon_survival/_proof
title: "Short parity horizons leave linearly many unfinished starts: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-12-09T08:21:53Z
---

# Short parity horizons leave linearly many unfinished starts: argument

***

Restrict starts to \(I=[A/4,A/2)\), an integer interval of length
\(A/4\). The first \(h\) parity bits are uniform on all binary words:
the parity map on residues modulo \(2^h\) is a bijection. One proof
is induction, appending either lift modulo \(2^{j+1}\) to a length-\(j\)
word; the two lifts' \(j\)-th iterates differ by the odd number \(3^s\),
so have opposite next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Here \(2^h\) divides the length of \(I\).

Drive a real process \(Y\) by these uniform bits, with \(Y_0=A/2\)
and maps \(y/2,(3y+1)/2\). It dominates the corresponding integer path
for each word. Its conditional mean increment is \(1/4\). Stop it on
first reaching \(A\). Its expected stopped value by \(h\) is at most
\(A/2+h/4\), hence its upper-crossing probability is at most
\(1/2+h/(4A)\). At least \(A/8-h/16\) actual starts stay below \(A\).
Every path from \(I\) remains at least
\(n/2^j\ge A/(4\cdot2^h)\ge d\), so these starts have not dipped.

On a fixed parity word of length \(j\), \(T^i(n)\) and \(T^j(n)\)
are affine with unequal slopes for \(i<j\). Equal slopes would require
\(3^{s_j-s_i}=2^{j-i}\), impossible. Thus each equality has at most
one integer solution. There are \(2^j\) words and \(j\) earlier indices,
so subtracting \(\sum_{j=1}^h j2^j\) removes every possible repetition.
For \(h=\lfloor\kappa k\rfloor\), this error is \(o(A)\) and the
lower-height condition holds eventually when \(\kappa<1-\epsilon\).

For \(\epsilon=1/16384,A=2^{64},h=32\), the lower bound is the integer
\(2305842742925721596\), exceeding \(100\cdot2^{40}\).
No enumeration at this height is involved. The expected-increment
calculation uses the literal \(3x+1\) map; the analogous \(5x+1\)
comparison has multiplicative mean \(3/2\), so this proof does not
give the same estimate there.
