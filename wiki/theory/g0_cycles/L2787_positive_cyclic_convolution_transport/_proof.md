---
name: theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_proof
desc: "Full-modulus reindexing, literal integer closure, and the decorated inverse."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:22:00Z
---

# theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_proof

All congruences are in the localization of the rationals whose
denominators are coprime to D. In particular 2, 3 and each coefficient
denominator are units. The identity 2^A=3^K modulo D makes the expression
3^(K-1-j)2^S_j periodic modulo D, even when j is an arbitrary integer.
Consequently, shifting j by t gives

\[
 \sum_{j=0}^{K-1}3^{K-1-j}2^{S_{j-t}}
 \equiv 3^{-t}C_w\pmod D.
\]

Let Z_j be the convolution in the statement. Its weighted sum is thus
(sum_t beta_t 3^(-t))C_w modulo D. On substituting the carry row, the
same sum becomes sum_j 3^(K-1-sigma(j))2^H_(sigma(j)). The map sigma
extends to a bijection of Z because sigma(j+K)=sigma(j)+K and its
residues are distinct. Periodicity modulo D and reindexing its residues
give 2^H_0 C_f. This proves the claimed congruence using all prime powers
of D. It also holds modulo g=gcd(D,C_w), so g divides C_f. Since the
two fixed-point denominators before reduction are D, the reduced target
denominator divides the reduced source denominator.

For completeness, the unit-forcing fixed point of any positive word v
with these counts is C_v/D. Composition gives

\[
 F_v(x)=\frac{3^Kx+C_v}{2^A},\qquad
 F_e(x)=\frac{3x+1}{2^e}.
\]

The rotated fixed-point numerators and D are odd, and all their values
are positive. If the initial fixed point is integral, every forward
phase lies in Z[1/2]. Its rotated formula also lies in (1/D)Z. Their
intersection is Z since D is odd. Hence every phase is an odd integer,
and 3y_i+1=2^f_i y_(i+1) has exact valuation f_i. This proves whole-orbit
closure, positivity and preservation of unit forcing, rather than a
single congruence at an anchor.

Put d_(j,t)=S_(j-t)-S_j and r_j=H_(sigma(j))-S_j. Dividing each forward
row by 2^S_j gives the inverse certificate

\[
 \sum_t\beta_t2^{d_{j,t}}=3^{c_j}2^{r_j},\qquad
 S_j=H_{\sigma(j)}-r_j.
\]

Keeping the anchor normalization recovers all prefixes, their successive
differences, and the unique original fixed point C_w/D. If the admitted
source was ordinary, its recovered phases remain the same positive
integers. This does not claim that arbitrary decorations on an arbitrary
integer target yield an integral source.

The proof extends algebraically to positive odd multiplier m and odd forcing d
by using D=2^A-m^K and x=d C_w/D. A positive target then requires d/D>0.
This extension supplies no rank decrease. In particular the controls for
3x-1 and 5x+1 are not excluded by a transport identity alone.
