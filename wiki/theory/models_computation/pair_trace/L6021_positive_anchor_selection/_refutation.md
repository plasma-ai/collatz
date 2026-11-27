---
name: theory/models_computation/pair_trace/L6021_positive_anchor_selection/_refutation
desc: "An exact time-37 crossing defeats every positive anchor; a modular selector and a zero-root construction isolate the remaining coverage problem."
tags: []
sources: []
created: 2026-10-26T22:10:27Z
updated: 2026-10-26T22:10:27Z
---

# theory/models_computation/pair_trace/L6021_positive_anchor_selection/_refutation

***

Use the actual integers \(n=394519010299\) and \(n+4\).
Their first positive completion crossing is at \(t=37\), where
\[
 X=810715000358,\quad Y=7296435003217,\quad
 O=24,\quad P=26,\quad g=9,\quad K=5.
\]
The original clock is \(282429536481/137438953472>2\).
Exact iteration gives
\[
 X_s3^{P_s}\leq(Y_s+1)3^{O_s}\quad(0\leq s<37)
\]
and every original clock through time 40 is at least one.
The four possible anchors have the following exact data.

| \(c\) | \((5-c)/9\) | Match length \(v_2(Y+c)\) | First integer time |
| --- | --- | --- | --- |
| 1 | \(4/9\) | 1 | 5 |
| 2 | \(1/3\) | 0 | 1 |
| 3 | \(2/9\) | 2 | 4 |
| 4 | \(1/9\) | 0 | 3 |

Their paths until integer clearing are respectively
\[
\begin{aligned}
4/9&\to2/9\to1/9\to2/3\to1/3\to1,\\
1/3&\to1,\\
2/9&\to1/9\to2/3\to1/3\to1,\\
1/9&\to2/3\to1/3\to1.
\end{aligned}
\]
Every clearing time exceeds its match length. In particular, reducing
a denominator does not rescue selection.

Adding \(2^{40}\ell\), \(\ell\geq0\), to both original starts
preserves their words through time 40. At time \(s\leq40\), the
state increments are \(3^{O_s}2^{40-s}\ell\) and
\(3^{P_s}2^{40-s}\ell\), so the crossing inequalities are unchanged.
At time 37, \(X\bmod8\), \(Y\bmod8\), \(g\), and \(K\) are
unchanged. The four valuations in the table are below three and
therefore persist. This proves the whole counterexample cylinder,
not merely a finite sample of its lifts.

## Exact positive selector

More generally let actual positive integers obey
\(Y=3^dX-K\), \(d\geq1,K\geq2\), and put \(g=3^d\).
Follow \(X\) through its \(d\)-th subsequent odd step. This takes
a finite word \(u\), of length \(h\) and carry \(C_u\), since a
positive integer cannot be halved indefinitely. Its endpoint obeys
\[
 2^hX_h=gX+C_u.
\]
Let \(p_*\) be the least positive representative of \(gX\) modulo
\(2^h\), with zero represented by \(2^h\). Then
\(m=(p_*+C_u)/2^h\) is a positive integer.

The anchor \(p/g\), \(1\leq p<K\), matches all \(h\) original
bits if and only if \(p\equiv gX\pmod{2^h}\). This follows from
the binary uniqueness of a finite parity word, valid also for
rationals with odd denominator. Hence such a positive anchor exists
exactly when \(p_*<K\). Choosing \(c=K-p_*\) then gives
\[
 2^h\mid Y+c,\qquad T_u(p_*/g)=m,\qquad
 X_h=m+\frac{Y+c}{2^h}.                         \tag{1}
\]
The condition \(2^h<K\) is sufficient. A reduced denominator may
clear sooner; the selector criterion concerns matching the entire
word \(u\).

In the displayed counterexample, \(u=011\), \(h=3\), and
\(p_*=9X\bmod8=6\geq K\). The table also rules out every
earlier clearing event, which the whole-word criterion alone would
not exclude.

## Negative zero-anchor repair

For the same word \(u\), set
\[
 \rho_0=-C_u/g,\qquad c_0=K+C_u.
\]
Then
\[
 Y+c_0=gX+C_u=2^hX_h,\qquad T_u(\rho_0)=0.       \tag{2}
\]
The original and side match the trajectories of \(\rho_0\) and
\(-c_0\) for exactly
\[
 H=h+v_2(X_h)
\]
bits: the initial differences have valuation \(H\), which decreases
by one at every matching step. After time \(h\), the remaining
matched original bits are zeros. The relative original clock is
\(g/2^H\). Thus an original clock \(A_t\) contracts whenever
\(A_tg<2^H\). This inequality is not forced by (2).

For the counterexample \(C_u=10,c_0=15,\rho_0=-10/9\), and
the full matches have length five:
\[
\begin{aligned}
-10/9&\to-5/9\to-1/3\to0\to0\to0
 &&(01100),\\
-15&\to-22\to-11\to-16\to-8\to-4
 &&(10100).
\end{aligned}
\]
Direct calculation gives
\[
 T^{42}(n)=228013593851<n,\qquad
 A_{42}=2541865828329/4398046511104<1.
\]
Every earlier original clock is at least one, so the positive
affine carry excludes any earlier value below \(n\). On
\(n+2^{42}\ell\) the endpoint increases by \(3^{26}\ell\);
the strict descent therefore persists throughout this narrower
cylinder.

The cleared integer in (1) is not an incoming source into \(X_h\):
their difference is \((Y+c)/2^h>0\). Neither positive clearing
nor the zero-root identity by itself supplies an actual joining
head. The
[[theory/models_computation/pair_trace/L6022_word_preserving_transplant/_index|full transplant guard]]
identifies the additional arithmetic obligation.
