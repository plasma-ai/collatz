---
name: theory/g0_cycles/L2784_contextual_padding_clock_obstruction/_proof
desc: "Backward literalness turns a formal padding identity into a falsifiable two-clock orbit condition."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2784_contextual_padding_clock_obstruction/_proof

The word U_0=(1,1,3) fixes 19/5. Its J image is 31/5, fixed by
V_0=(1,3,1); indeed F_(V_0) J=J F_(U_0). Define

\[
 z_r=J(F_{U_r}^{-1}(19/5))
     =\frac{1012}{135}(8/9)^r-\frac{35}{27}.
\]

If the asserted word v existed, applying its identity to
F_(U_r)^(-1)(19/5) would give F_v(z_r)=31/5. This is a literal orbit
condition, not just a formal evaluation. To see this, work backwards
from the odd rational endpoint 31/5. For each positive exponent e, the
predecessor (2^e y-1)/3 is an odd rational with odd denominator; the
equation 3x+1=2^e y then has exact valuation e. Every step of v must
therefore agree with the unique odd-rational Collatz trajectory of z_r.

For r=7, the exact seed is 1285298249/645700815. Repeated literal
iteration enters the cycle (37/5,29/5,23/5), after 43 odd steps, without
ever visiting 31/5. The evidence reconstructs every row, not merely the
terminal cycle. Thus no s is possible.

For r=9, the first hit of 31/5 has odd and dyadic counts (78,123).
The cycle through that point is (31/5,49/5,19/5), with one lap of
counts (3,5). The required counts for U_9 U_0^s are (21+3s,32+5s).
But at the first hit

\[
 3(123-32)-5(78-21)=-12.
\]

Each subsequent hit adds (3,5), so this defect remains -12. It cannot
equal the zero defect required for any padding depth. Reaching the
right cycle without the right two clocks does not complete the rewrite.

The same exact test at r=3 first reaches 31/5 at (21,34), which is
(9,14)+4(3,5); a literal target exists at s=4. This positive control
distinguishes the obstruction from a blanket rejection of contextual
padding. The retained finite evidence is sufficient for the two seeds;
the written backward and lap arguments carry the quantifier over all s.
