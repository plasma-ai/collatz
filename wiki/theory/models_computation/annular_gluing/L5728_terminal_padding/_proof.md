---
name: theory/models_computation/annular_gluing/L5728_terminal_padding/_proof
title: "Terminal valuation padding gives infinite source certificates \u2014 proof"
desc: "Any specified finite literal orbit to 1 yields an infinite arithmetic family with a sound coarse P16 certificate after enough terminal valuation-two letters."
tags: []
sources: []
created: 2026-10-27T13:02:34Z
updated: 2026-10-27T13:02:34Z
---

# Terminal valuation padding gives infinite source certificates — proof

Let \(y>1\) be odd and have the specified finite path to 1, of
length \(d\) and total valuation \(D\). Put
\[
r=6d+1,\quad t=d+r,\quad A=D+2r,\quad
K\ge A+1,\quad m=y+2^Kz,\quad z\in\mathbb Z_{>0}.
\]
The sources have the same first \(d\) valuations. The literal
terminal orbit consists of valuation twos, and the remaining binary
difference exponent stays at least one through the next \(r\) letters.
Thus these also agree, and
\[
S^t(m)=1+3^t2^{K-A}z,\qquad A_t=A.                      \tag{1}
\]
More explicitly, at each intermediate time the difference from the
finite terminal-extended orbit of \(y\) is \(3^i2^{K-A_i}z\).
It is divisible by two and its exponent exceeds the next prescribed
valuation before that step. This proves the valuation agreement
inductively. Every state of \(m\) through \(t\) is at least 3.

Write \(b_t=2^A S^t(m)\). The literal drift gives
\[
b_t/m\le(10/3)^t,\qquad (10/3)^{10}<2^{19},
\]
and hence the first guard
\[
b_t^{10}<m^{10}2^{19t}.                                \tag{2}
\]
Also \((10/3)^4<2^7\). Since \(D\ge d\) and \(r=6d+1\),
\[
18+501t<270A .
\]
Therefore
\[
2^9(b_t/m)^{154}<2^{9+(539/2)t}<2^{19t+135A},            \tag{3}
\]
which is the second guard.

To see why the guards suffice, the
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|prefix envelope]]
bounds the possible record gain by \(9\max(0,K_t-K_0)\).
With \(H(n)=\lfloor\log_2(n^{16})\rfloor\), the exact floors give
\[
K_t-K_0<16\log_2(b_t/m)-15A+1 .
\]
If \(K_t\le K_0\), (2) certifies rank descent. Otherwise
\[
(b_t/m)^{10}2^{9(K_t-K_0)}
 <2^9(b_t/m)^{154}2^{-135A}<2^{19t}
\]
by (3), again certifying descent.

The comparison time belongs to the original allowed range. If \(a_0\)
is the first valuation, then \(a_0\le D\), \(A\le K-1\),
\(m>2^K\), and
\[
S(m)>2^{K+1-a_0},\qquad
A-a_0<16(K+1-a_0)\le H(Sm).
\]
Thus \(A\le a_0+H(Sm)\), so \(t\le T\).
In fact \(A<H(m)\); these certificates lie before source exhaustion.

The arithmetic is specific to the terminal valuation-two identity.
For \(3n-1\), the fixed state 1 has valuation one. For \(5n+1\),
1 maps to 3. Neither control has the padding word in (1);
the positive literal carry and the three-times drift also enter.
The finite tests use \(y=3,27,1723519\), \(z=1,3,17\), and \(K=A+1\).
The last base has no coarse certificate in its own allowed window;
the larger source has a longer window and is certified at a new time.
No certificate at an invalid old time is being transferred.

**Verification and gap.** Author-recorded proof with exact finite
calibrations. Arbitrary deep sources need not have \(K>D+2r\) for
a smaller convergent representative. The theorem does not supply
that missing coverage.
