---
name: theory/models_computation/pair_trace/L6022_word_preserving_transplant/_proof
desc: "Subtracting two affine word identities proves full-guard invariance and the exact binary-diameter restriction."
tags: []
sources: []
created: 2026-10-26T22:10:27Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L6022_word_preserving_transplant/_proof

***

The actual donor identity is \(2^MZ=3^PY+C\).
Subtracting it from the proposed identity at \(x\) gives
\[
 z-Y=\frac{2^M(x-Z)}{3^P}.                      \tag{1}
\]
Because two and three are coprime, \(z\) is integral exactly when
\(3^P\mid x-Z\). When integral, \(z-Y\) is a multiple of
\(2^M\). Therefore \(z\) has the same first \(M\) parity bits as
\(Y\). If \(z>0\), these are the required actual positive path,
and its endpoint is \(x\).

Two integers share their first \(M\) parity bits exactly when
they agree modulo \(2^M\). The forward direction follows by
subtracting their affine word identities; the reverse follows
bit by bit because odd multipliers preserve binary valuation. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
This applies to negative integers too. Consequently \(-c\)
has the same word as \(Y\) exactly when \(c\equiv-Y\pmod{2^M}\),
and its endpoint is
\[
 -R=\frac{-3^Pc+C}{2^M}.
\]
The negative integers stay negative under this map, so \(R>0\).
The proposed positive source can equivalently be written
\[
 z=\frac{2^M(x+R)}{3^P}-c,\qquad
 3^P\mid x+R.                                  \tag{2}
\]
Under \(c\mapsto c+2^Mk\), \(R\mapsto R+3^Pk\).
In (2) the source change is \(2^Mk-2^Mk=0\), and the guard
changes by a multiple of \(3^P\). Thus the representation shift
cannot repair a failed guard or change a clock.

If \(1\leq Y,z\leq L\), then \(|z-Y|\leq L-1\).
Under \(2^M\geq L\), the only multiple of \(2^M\) in that
range is zero, so (1) forces \(z=Y,x=Z\).
If \(Y>L\geq z\geq1\), then the positive integer
\(Y-z\) is a nonzero multiple of \(2^M\), proving
\(2^M\leq Y-z\leq Y-1\).
Finally \(P\leq M\), so \(3^P/2^M\leq(3/2)^M\);
the claimed clock-length restriction follows.

## Exact failure and permitted repair

The donor 17 realizes \(1010\), with \(M=4,P=2,C=7\)
and endpoint 10. At target 8, the proposed source is \(121/9\).
Negative representatives \(c=15,31,47,127\) have
\(R=8,17,26,71\); all give the same noninteger candidate and
fail the full modulus nine.

A permitted large donor is 1051, with word \(1101111101\),
\(M=10,P=8,C=9221\), and endpoint \(6743=182+3^8\).
At target 182, equation (1) gives \(z=1051-2^{10}=27\).
This is the unequal-count head for source 63 in
[[theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_index|L6020's explicit family]].
It changes the word relative to the failed 17-to-8 transplant and
lies outside the bounded-donor restriction.

The proof uses coprimality and exact actual words. Its analogous
algebra also holds for other odd multipliers, so it is a guard
restriction, not a convergence argument. It leaves the \(3x-1\)
and \(5x+1\) cycle controls untouched.
