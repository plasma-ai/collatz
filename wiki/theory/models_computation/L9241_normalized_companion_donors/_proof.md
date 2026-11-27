---
name: theory/models_computation/L9241_normalized_companion_donors/_proof
title: "Proof of the normalized donor prefixes"
desc: "Tail counts cancel from the reserve, and direct prefixes establish all actual guards."
tags: []
sources: []
created: 2026-10-28T07:05:32Z
updated: 2026-10-28T07:05:32Z
---

# Proof of the normalized donor prefixes

***

The [[theory/models_computation/L9233_exact_cofactor_centers/_index|exact normalized recurrence]] gives
\(A_h\) odd and
\(Q=9^{r+1}=1+2^{H+1}A_h\). All formulas below use this entire
ordinary cofactor, not a residue representative.

## Cancellation in a constructed head

Let an actual tail have counts \((a,b)\), and let a zero head \(G_0\)
have counts \((a+e,b)\). For a row \((e,s,J)\), set
\(G=G_0V^{H-e-s}J\). Its counts and those of
\(f=op\,o^H T\) are

\[
a_G=H+a-s+a_J,\quad b_G=b+H-e-s+b_J,\qquad
a_f=H+1+a,\quad b_f=H+3+b.
\]

Consequently, putting \(D=a_f-a_G\) and \(B=b_G-b_f\),

\[
D=1+s-a_J,\quad B=b_J-e-s-3,\quad
d=\left\lfloor\frac{1+D}{2}\right\rfloor
=\left\lfloor\frac{2+s-a_J}{2}\right\rfloor.
\]

The [[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|exact actual-reserve condition]] is
\(a_G\le2r+1+a_f\), hence simply
\(2r+2+s\ge a_J\). Both tail counts cancel. The shifted ratio is
\(R=2^{B+3d}3^{D-2d}\), and
\(q^*=12\cdot2^B3^{D-2d}\). Direct evaluation gives the table.
Every residual word is guarded from
\(-1-3^s/2^{e+s+1}\) to \(-3\). Since \(r\ge3\), all eight
guard inequalities hold. This uses only the constructive direction of
the fixed-tail theorem, not its tail-dependent completeness threshold.

By [[theory/models_computation/L9238_zero_head_companions/_index|the companion equivalence]], a zero head supplies an
actual coincidence. The stronger direct assertion below does not require
one to have been found.

## Direct ordinary prefixes

For every nonnegative integer of the form \(q8^j-3\), the packet
\((ou)^j\) is literal and ends at \(q9^j-3\). Indeed one packet
sends \(8t-3\) through \(12t-4\) to \(9t-3\), satisfying both
guards. Iterating proves the assertion. The table has positive integral
\(q^*\), \(r+d\ge0\), and
\(m+3=q^*8^{r+d}=R(n_h+3)\). All resulting \(m\) are nonnegative;
the smallest potentially zero packet exponent occurs in the last row,
which is admissible only at much larger \(h\). Every \(R<1\).

Let \(F=\operatorname{reverse}(J)\). Its affine extension has slope
\(3^{a_J}/2^{b_J}\), and the residual identity gives
\(F(-3)=-1-3^s/2^{e+s+1}\). At the end of the donor packet,
\(z=q^*9^{r+d}-3\), substitute the definitions to obtain

\[
F(z)+1=\frac{3^s(Q-1)}{2^{e+s+1}}
=2^{H-e-s}3^sA_h. \tag{1}
\]

This affine computation is also a guard proof. A forward letter has odd
numerator slope and denominator 2 or 4. Once a dyadic intermediate is
nonintegral, such a letter cannot restore integrality: its numerator
retains negative 2-adic valuation before the next division. Since the
last value in (1) is integral, every preceding value in the finite word
\(F\) was integral. For each letter this is exactly its binary guard.
Starting with nonnegative \(z\), these guarded letters preserve
nonnegativity. The odd part on the right of (1) proves that the following
\(H-e-s\) odd steps are literal and finish at
\(3^{H-e}A_h-1\).

The original packet ends at \(12\cdot9^r-3\). Its next two letters
\(op\) end at \((Q-3)/2\), whose value plus one is \(2^H A_h\).
Thus the next \(H\) odd steps are literal and finish at \(Z_h\).
Any actual subsequent meeting of these two ordinary paths yields capture
by the same \(m<n_h\), even if the binary and ternary clocks differ.

For the first row this reduces to the especially short pair

\[
n_h\xrightarrow{(ou)^r\,op\,o^H} Z_h,\qquad
8^{r+1}-3\xrightarrow{(ou)^{r+1}\,p\,o^{H-1}} Z_{h,1}.
\]

The two actual cofactors and their literal prefixes remain available when
equal-clock zero heads fail permanently. They do not, by themselves,
prove eventual meeting.
