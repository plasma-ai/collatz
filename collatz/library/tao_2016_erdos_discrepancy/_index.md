---
name: library/tao_2016_erdos_discrepancy
title: "The Erdős discrepancy problem"
desc: |
  Unbounded homogeneous-progression discrepancy and its limited implications for Collatz orbit words.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# The Erdős discrepancy problem

[[library/_index|..]]

[[library/tao_2016_erdos_discrepancy/tao_2016_erdos_discrepancy.pdf|tao_2016_erdos_discrepancy.pdf]]: ...

***

Terence Tao, *The Erdős discrepancy problem*, Discrete Analysis **2016**,
Paper No. 1, [DOI and journal record](https://doi.org/10.19086/da.609).
The inspected edition is [arXiv:1509.05363v6](https://arxiv.org/abs/1509.05363v6),
January 13, 2017, a 27-page revision carrying the journal publication date
February 28, 2016. Results here refer to that revision. Its
[primary PDF](https://arxiv.org/pdf/1509.05363v6) explicitly carries a Creative
Commons Attribution license on p. 1; copyright remains with Terence Tao.
The bundled copy is unchanged; the printed grant does not specify a license
version; the arXiv record states the Creative Commons Attribution 4.0 license
(https://creativecommons.org/licenses/by/4.0/), which fixes the version. Held
as [tao_2016_erdos_discrepancy.pdf](tao_2016_erdos_discrepancy.pdf): 436,359
bytes, SHA-256
`9c13d7a396da3354bf30bc719464230cf91ddf16ef0666612c9530b07e1d68a2`.

**Read status: claims checked for Theorem 1.1 and Corollary 1.2, p. 2**, using
the discrepancy definition on p. 1. The proof has not been verified. The
abstract's account of the proof ingredients is a reading guide only.

Theorem 1.1 says that if `H` is a real or complex Hilbert space and
`f: N → H` has `||f(n)|| = 1` for every positive integer `n`, then

\[
\sup_{N,d\ge1}\left\|\sum_{j=1}^{N}f(jd)\right\|_H=\infty.
\]

Corollary 1.2 specializes to signs. The method passes through stochastic
completely multiplicative functions and logarithmically averaged correlation
estimates. This makes the paper useful background for distinguishing
multiplicative averaging from ordinary time averages in Collatz research.

Any infinite Collatz parity word encoded as signs meets the scalar theorem's
hypotheses. The conclusion, however, concerns some homogeneous arithmetic
progressions of time indices, with both their step and length allowed to
vary. It gives neither a specified sign of drift nor an imbalance in the
initial segments that control orbit growth. Even an alternating sign sequence
has unbounded discrepancy on the even indices.

A Collatz application therefore needs a new bridge from these progression
sums to weighted valuation sums or another sufficient growth criterion.
The theorem alone does not distinguish terminating, periodic, or hypothetical
divergent trajectories. Its value is a precise constraint on orbit-word
models, with the indexing and norm conditions kept visible.
