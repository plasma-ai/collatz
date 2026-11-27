---
name: theory/models_computation/L9250_formal_capture_depth_bound/_proof
title: "Proof: A lower bound for formal capture before descent"
desc: "Before the actual tail descends, a formal excess requires many nonodd letters; the uniformly cheap rational-entry band has exponential minimum depth."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: A lower bound for formal capture before descent

***

For a word in \(v=x+1\) write its affine numerator \(C\). A nonempty
word beginning at even \(Z\) starts with \(u\) or \(p\); its first
constant is one. Later multipliers are odd and added terms are even, so
\(C\) remains odd. Any alternative word with the same \(C\) must also
begin with \(u\) or \(p\): an initial \(o\) would make its eventual
constant even. If that word has ternary count \(a+e\), multiplication
of its first constant through the remaining letters gives

\[
C\ge3^{a+e-1}.
\]

On the actual tail the multiplicative correction is \(1+1/(3v)\) at
\(u\), \(1+1/v\) at \(p\), and one at \(o\). Since each preceding
\(v\ge N\),

\[
1+\frac{C}{3^a v_0}\le(1+1/N)^{L_T}.
\]

If \(L_T\le N/2\), the binomial expansion, bounded by the geometric
series in \(L_T/N\), gives
\((1+1/N)^{L_T}-1\le2L_T/N\). Combining the two inequalities proves
\(L_T\ge N3^{e-1}/(2v_0)\). If \(L_T>N/2\), the stated minimum
bound is immediate. Both cases give the first assertion.

In the normalized specialization the ratio in this minimum is
\(3^{D-1}/A\). Since \(D\ge r/4\) and
\(A<9^{r+1}/2^{H+1}\), it exceeds
\(s_0=2^{H+1}3^{-7r/4-3}\). This is less than one: indeed
\(2^{H+1}\le8(r+1)<27\cdot3^r\). Also \(N=12\cdot8^r-2>8^r\).
Substitution gives the strict lower bound in the statement. The base exceeds
one because \(8^4>3^7\), proving the polynomial-depth exclusion.

For an exactly priced candidate outside the uniform band, whenever
\(L_T\le(n+1)/2\), a useful necessary condition is

\[
D\le1+\log_3\frac{2L_T A}{n+1}.
\]

It must be combined with the exact entrance price; neither inequality by
itself supplies an attained capture.
