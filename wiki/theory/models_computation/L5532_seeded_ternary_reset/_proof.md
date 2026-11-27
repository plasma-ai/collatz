---
name: theory/models_computation/L5532_seeded_ternary_reset/_proof
desc: "Parity, contraction to the boundary, the exact escape criterion, and a bounded-height delay family."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# theory/models_computation/L5532_seeded_ternary_reset/_proof

The first digit exists and is nonzero because \(D\) and \(c\) are
units modulo three. Every subsequent digit exists uniquely because
\(2D\) is a unit modulo three. Each numerator divided by three is
odd, so every \(n_t\) is an odd integer and is nonzero.

Set \(\alpha_1=1\). Induction gives

\[
3^t n_t=\alpha_tD+\epsilon c,\qquad
\alpha_{t+1}=\alpha_t+2\eta_t3^t. \tag{1}
\]

Thus a boundary value \(n_t=\pm D\) implies \(D\mid c\).
Conversely, if \(D\mid c\), every state is an odd multiple of
\(D\), since division by three is invertible modulo \(D\).
Such a state cannot enter the open interval \((-D,D)\).

For the real size,

\[
|n_{t+1}|\le\frac{|n_t|+2D}{3},\qquad
\max(0,|n_{t+1}|-D)\le\frac{\max(0,|n_t|-D)}3.
\]

Put \(b=\operatorname{bit\_length}(|n_1|+D+1)\). After \(b\)
further steps the nonnegative integer excess is less than one, so it is
zero. This proves the stated bound \(1+b\). If \(D\nmid c\),
equation (1) rules out the boundary, proving strict escape. If
\(D\mid c\), the first value in the closed interval is on the
boundary. In fact both \(D\) and \(-D\) are fixed under the reset
rule, with digits \(1\) and \(-1\), respectively.

For the delay family let \(D=3^L+2\), \(c=4\cdot3^L+4\).
These satisfy every hypothesis, \(2<c/D<4\), and
\(D\nmid c\). The first digit is \(\epsilon=1\). Direct
induction gives

\[
n_s=D+2\cdot3^{L-s},\qquad 1\le s\le L.
\]

All these states exceed \(D\). At the next step the digit is
\(-1\), giving \(n_{L+1}=(2-D)/3\), strictly inside the
interval and nonzero. Therefore any proposed depth bound depending
only on an upper bound of four for \(c/D\) fails as \(L\) grows.

For a rational correction \(c/D\) arising from a cycle word, this is
an exact odd-residual process. On an integer cycle an integral seed stays
integral and cannot escape. Selecting a nonintegral seed remains a
separate arithmetic obligation. Equation (1) alone is not a small-real
integer coefficient vector on the original list: clearing its division
by \(3^t\) changes the real size. L5530 provides a separate literal
compilation using a backward recurrence segment.
