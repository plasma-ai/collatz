---
name: theory/g0_cycles/L2780_cyclic_height_transport/_proof
desc: "Prefix telescoping, full-conductor cancellation, and the exact scope of height transport."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2780_cyclic_height_transport/_proof

Write F_e(x)=(mx+d)/2^e. Composing a positive word gives

\[
 F_w(x)=\frac{m^Kx+d c_w}{2^A},\qquad
 c_w=\sum_{j=0}^{K-1}m^{K-1-j}2^{S_j},\qquad
 x_w=\frac{d c_w}{D}.
\]

Here D is odd, coprime to m, and nonzero. Every rotated c_w is odd.
Consequently all rotated fixed points are odd rationals with odd
denominator. The affine rows connect them, and their declared valuations
are exact: m x_i+d=2^{e_i}x_(i+1) with x_(i+1) odd in the 2-adic sense.
If x_0 is integral, forward iteration puts every phase in Z[1/2], while
its rotated fixed-point formula puts it in (1/D)Z. Since D is odd, every
phase is an odd integer. Thus D|d c_w tests the entire integer orbit.

For e'_i=e_i+h_(i+1)-h_i, telescoping gives
S'_j=S_j+h_j-h_0 and A'=A. Substitution into c_w' proves

\[
 2^{h_0}c_{w'}=\sum_j m^{K-1-j}2^{S_j+h_j}.
\]

Since 2 is invertible modulo ell=|D|/gcd(|D|,d), this is precisely the
full prime-power integrality condition. The numerator is positive, so the
sign is d/D. Subtracting the recorded height differences reconstructs w;
its fixed-point formula then reconstructs every original phase. This is a
decorated inverse. It does not say that an arbitrary integer target has
an integer inverse with arbitrary decorations.

For any target u with the same counts, set h_j=S_j(u)-S_j(w), then subtract
the minimum. The cyclic positive variation is at most
sum_i max(u_i-e_i,0)<=sum_i(u_i-1)=A-K, so the height range is at most A-K.
This proves reachability, not existence of a distinct or smaller target.

For an ordinary nontrivial positive source, every odd x_i>1. Multiplying
the literal rows yields

\[
 2^A=\prod_i(3+1/x_i)<4^K.
\]

Thus A<2K. An output whose primitive orbit is 1 would have every exponent
2 and A=2K, which is impossible. A positive integral height output with
smaller maximum therefore decreases the original lexicographic rank
(primitive odd period, maximum). Its primitive period may divide K;
repetition of a presentation is never credited as a decrease.

Finally, if y is the output and Z_i=2^{h_i}y_i-x_i, direct substitution gives

\[
 2^{e_i} Z_{i+1}=mZ_i+d(2^{h_i}-1).
\]

These cyclic equations have a unique rational solution because D!=0.
Rounding a nonintegral solution cannot preserve the same equations.
