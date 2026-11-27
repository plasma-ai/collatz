---
name: theory/g0_cycles/L1148_compact_return_window/_proof
desc: "The numerator height window gives a compact return band and excludes small-denominator rational phases, including the decorated forcing foil."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1148_compact_return_window/_proof

***

The numerator satisfies
\(0<\rho\le\rho_{\max}=2^{N-K}(3^K-2^K)\), by putting
its odd positions as far to the right as possible. For an actual
integer path of weight \(K\), its return displacement is

\[
\delta=T^N(a)-a=\frac{\rho-Da}{2^N}.
\]

The inequalities \(a>0\), \(\rho>0\) and
\(Da\le D\lfloor U\rfloor\le\rho_{\max}\) give

\[
-\big((3/2)^K-1\big)<\delta<(3/2)^K-1.
\]

Integer rounding yields \(|\delta|\le R\). With the convention
\(J=0\) when \(R=0\), one has \(2^J>R\), giving the
claimed exact consistency-bit test. This needs no irrationality
measure. Moreover \(T^N(a)<B\), since
\(3^Ka+\rho<3^KB+DB=2^NB\).

Every positive rational word has \(0<x<B\). If its canonical
residue \(r\) lies in \([0,B)\), then \(qr-X\) is a multiple
of \(2^N\) with absolute value less than \(qB\). For \(q>1\)
it is nonzero, so \(qB>2^N\). For an actual path the useful
equivalent denominator formula is

\[
\rho=Da+2^N\delta,\qquad q=D/\gcd(D,\delta).
\]

For the final clause, use the denominator bound in L1143. Write
its base parameters as \(a_0,b_0\), \(X=2^{a_0}>Y=3^{b_0}\),
and its decoration parameters as \(p=r_0,s=r_0+1\).
Put \(d=2ps,N=a_0d,K=b_0d\). Since
\(D=X^d-Y^d\ge X^{d-1}\), the full-cell numerator bound gives
\(B\le2^{N-K+a_0}\). L1143 supplies
\(1<q_W<2^{2a_0(p+s)}\). For \(r_0\ge4\) and
\(a_0/b_0\le5/3\),

\[
K=2b_0r_0(r_0+1)\ge a_0(4r_0+3).
\]

Indeed \(6r_0^2-14r_0-15>0\) on that range. Therefore
\(q_WB<2^{N-K+a_0(2p+2s+1)}\le2^N\), contradicting the
necessary residue-window condition for every phase.

This removes the stated small-denominator foil, not all rational
words. The integer path starting at 171 has type \((27,17)\),
ends at 175, stays below \(B=26018\), and its rational word has
full denominator \(5077565\). The height restriction is not
closure. A strict zero-coefficient bound is still missing.
