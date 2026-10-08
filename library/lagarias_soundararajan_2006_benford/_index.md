---
name: lagarias_soundararajan_2006_benford
title: "Lagarias–Soundararajan (2006): Benford's law for the 3x+1 function"
desc: |
  Quantitative discrepancy for most finite shortcut-orbit prefixes, with the seed-size constraint explicit.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-08T03:40:38Z
---

# Lagarias–Soundararajan (2006): Benford's law for the 3x+1 function

[[_index|..]]

[[lagarias_soundararajan_2006_benford/lagarias_soundararajan_2006_benford.pdf|lagarias_soundararajan_2006_benford.pdf]]: ...

[[lagarias_soundararajan_2006_benford/theorem_2_1|theorem_2_1]]: An exceptional-set estimate for first N iterates, for fixed integer base and X at least 2^N.

***

Jeffrey C. Lagarias and K. Soundararajan, *Benford's law for the 3x+1 function*,
Journal of the London Mathematical Society **74** (2006), 289–303; published
identity recorded in the [author's
bibliography](https://websites.umich.edu/~lagarias/3x%2B1.html). The inspected
[primary full text](https://arxiv.org/pdf/math/0509175v2) is
[arXiv:math/0509175v2](https://arxiv.org/abs/math/0509175v2), deposited and
internally dated August 9, 2006. Page references here use this version. No
general redistribution grant was verified under the legacy arXiv license: the
abstract page reads "assumed 1991-2003 license"
(https://arxiv.org/abs/math/0509175v2, read 2026-10-02), every other right
reserved. Held as
[lagarias_soundararajan_2006_benford.pdf](lagarias_soundararajan_2006_benford.pdf):
198,492 bytes.

**Read status: claims checked for Theorem 2.1, preprint p. 5**, the discrepancy
definition in Section 2, and the shortcut-map convention. The introduction and
proof outline were read for context; the proof is not independently verified.

The paper quantifies how the logarithms of most finite initial orbit segments
approximate uniform distribution modulo one, yielding a finite-sample form of
Benford behavior. The extracted
[[lagarias_soundararajan_2006_benford/theorem_2_1|Theorem 2.1]]
keeps the essential quantifiers: the base is a fixed integer, the first `N`
iterates are taken, and starting values are sampled from an interval extending
at least to `2^N`. Both odd and even shortcut iterates are included.

This is useful when assessing claims of digit randomness or statistical
regularity in orbit prefixes. It does not assert independent successive digits,
or Benford behavior along the entire infinite orbit of any fixed input.
In particular, an orbit that reaches the trivial cycle cannot have uniform
logarithmic fractional parts over its infinite tail. The paper's proof connects
finite parity information to a logarithmic random walk, then controls the
approximation error; using that model outside the stated averaging regime
requires additional mathematics.
