---
name: theory/models_computation/L9247_expanded_pure_cofactor_donors/_proof
title: "Proof: Expanded pure donors and two actual capture certificates"
desc: "Five additional residual heads supply ordinary donors, including exact finite capture certificates at h=36 and40."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: Expanded pure donors and two actual capture certificates

***

For each row start at \(-1-3^s/2^{e+s+1}\), apply the displayed inverse
letters with their ternary guards, and obtain \(-3\). These finite rational
identities are replayed by the evidence. Put

\[
D=1+s-a_J,\quad B=b_J-e-s-3,\quad
d=\lfloor(2+s-a_J)/2\rfloor,\qquad
R=2^{B+3d}3^{D-2d}.
\]

This gives the table. The packet coefficients \(q^*=12R/8^d\) are
respectively \(2,6,2,3,6\). The stated hypotheses imply \(r+d\ge0\),
and the donor is positive. The direct-prefix argument of
[[theory/models_computation/L9241_normalized_companion_donors/_index|L9241]]
applies without change: if \(F=\operatorname{reverse}(J)\), then

\[
F(q^*9^{r+d}-3)+1=2^{H-e-s}3^s A_h.
\]

The integral final value forces every binary guard in \(F\); the following
\(H-e-s\) odd steps reach the claimed companion. The actual reserve is
\(2r+2+s\ge a_J\), independent of later tail counts.

For the two long certificates it is unnecessary to construct the enormous
ordinary cofactor in full. If \(b\) is the listed binary count, compute

\[
A_h\bmod2^{b+2}
=\frac{(9^{2^h}\bmod2^{b+h+5})-1}{2^{h+3}}.
\]

The positive residue of the power is one modulo \(2^{h+3}\), so this
quotient is well defined. Replay each stored word using this exact residue
of the actual integer, reducing the remaining modulus after each letter.
This verifies all literal guards through count \(b\). Independently compute
its counts and constant in the coordinate \(v=x+1\): the three letters
are \(3v/2,(3v+1)/4,(v+1)/4\). The two words have the same constant
\(C\) and binary count, and companion ternary count \(a+e\). Therefore

\[
\frac{3^a(3^H A_h)+C}{2^b}
=\frac{3^{a+e}(3^{H-e}A_h)+C}{2^b}
\]

as ordinary integers. This is an exact identity for the actual input, not
equality only of residues. The row's reserve and price give the smaller
ordinary donor, so the equality is a capture of the unchanged original.
