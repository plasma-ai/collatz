---
name: theory/models_computation/moving_scale_hubs/L5446_block_monotonicity/_refutation
title: "Universal quarter-power block monotonicity \u2014 refutation"
desc: "The complete own-length process has an explicit increase even when its entire cohort eventually reaches the small cycle."
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Universal quarter-power block monotonicity — refutation

***

Take \(R=32,H=32768\), with one source at each integer 1 through 31.
After four blocks the live mass is one at each of \(4,334,425\), with no
upper exits. Their next own-length blocks kill 4 at 1 and give

\[
\begin{aligned}
334&\to167\to251\to377\to566\to283\to425\to638\to319,\\
425&\to638\to319\to479\to719\to1079\to1619\to2429\to3644.
\end{aligned}
\]

Thus the fifth live cohort has unit masses at 319 and 3644. Exact fourth-power
comparisons give

\[
Q_4<\frac32+\frac92+\frac{19}4=\frac{43}4,
\qquad Q_5>4+\frac{15}2=\frac{23}2>Q_4.
\]

The retained evidence reconstructs the initial cohort and all four preceding
blocks rather than treating these endpoints as an arbitrary input. Every
source later reaches its internal cycle; there are no upper exits or unresolved
paths. This refutes monotonicity only, not the open asymptotic budget.
