---
name: theory/g0_cycles/L1144_balanced_phase_split_certificates/_proof
desc: "Short-word phase transfers exclude primitive integer closure at (16,10) and (27,17), while retaining the full conductor."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1144_balanced_phase_split_certificates/_proof

***

Appending a zero leaves the numerator unchanged; appending a one
replaces \(\rho\) by \(3\rho+2^n\). This proves the polynomial
recurrence, with \(P_{0,0}=1\) and zero outside the allowed range.
It remains exact modulo \(X^g-1\), retaining both the additive
phase \(2^n\) and the frequency multiplication by three.

Set \(A=2^n,Y=3^k,Q=A+Y\). In a cyclic word of type \((2n,2k)\),
the counts in complementary length-\(n\) windows sum to \(2k\),
and sliding a window changes its count by at most one. Some cut
therefore has two halves \(u,v\) of weight \(k\). Rotation
preserves divisibility by \(Q\), since \(Q\mid A^2-Y^2\) and
both two and three are units modulo \(Q\). At that cut,

\[
\rho(uv)=Y\rho(u)+A\rho(v)
  \equiv Y(\rho(u)-\rho(v))\pmod Q.
\]

Injectivity forces \(u=v\), so the word is imprimitive. The
exact recurrence at \((8,5)\) produces 56 distinct exponents
modulo \(499\), all with coefficient one. This is a short-word
certificate for the whole primitive \((16,10)\) family, including
its complete three-block subfamily. Its support is retained in
`evidence/assets/split_certificates.json` and recomputed by the checker.

For the second cell, length-13 window counts have average
\(13\cdot17/27=221/27\); the same sliding argument supplies a
window of weight eight. Write \(a=13,k=8,b=14,l=9\),
\(A=2^a,Y=3^k,B_0=2^b,Z=3^l\). The concatenation numerator is

\[
Z\rho(u)+A\rho(v),\qquad D=AB_0-YZ=5077565.
\]

The recurrence computes the 1287-term and 2002-term short
polynomials. Put \(G=D/5=1015513\). Retain, among product terms
with exponent divisible by \(G\), the quotient exponent modulo
five. The resulting polynomial is exactly

\[
H(V)=4V+6V^2+3V^3+4V^4.
\]

Its constant coefficient is zero, proving the claimed exclusion.
The checker recomputes this coupled coefficient product, not the
complete long-word census. With a primitive fifth root \(\zeta\),
\(H(1)=17\) and \(\sum_{j=1}^4H(\zeta^j)=-17\): the phases
cancel before any magnitude bound is taken.

Integer closure implies full \(D\mid\rho\). Rotation preserves
it, so the cyclic cuts lose no hypothetical integer orbit.
The general recurrence is symbolic, but the two coefficient
calculations are finite certificates. Uniform injectivity is
false, and no uniform zero-coefficient inequality is inferred.
