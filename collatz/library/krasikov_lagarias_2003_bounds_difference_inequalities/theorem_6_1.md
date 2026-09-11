---
name: library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1
title: 'Theorem 6.1: the general-target density bound'
desc: |
  Krasikov-Lagarias Theorem 6.1: every positive target not divisible by three
  has at least x^0.84 shortcut-map predecessors below x for all sufficiently
  large x. The target-dependent threshold is unspecified; the statement is
  checked, and the source proof is not verified here.
tags: []
sources:
- I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 Problem using Difference Inequalities,
  arXiv:math/0205002v1 (30 April 2002), Theorem 6.1, p. 16; journal publication Acta Arith. 109 (2003), 237-258.
created: 2026-09-05T00:36:37Z
updated: 2026-09-11T00:00:00Z
---

# Theorem 6.1: the general-target density bound

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Source digest]]

***

## Statement

Theorem 6.1 is on **printed page 16, PDF file page 16** of the held
arXiv:math/0205002v1 preprint dated April 30, 2002. The map convention
appears on its unnumbered title page (file page 1). The journal edition
has not been compared; these are preprint locations.

Use the shortcut map `T(n) = n/2` for even `n` and
`T(n) = (3n + 1)/2` for odd `n`. For a positive integer `a`, let
`pi_a(x)` count the positive integers `n <= x` for which some iterate
`T^j(n)` equals `a`, with nonnegative integer iteration index `j`.

For every positive integer `a` with `3` not dividing `a`, there is a
threshold `x_0(a)` such that

    pi_a(x) >= x^0.84    for every x >= x_0(a).

There is no parity or non-cycle restriction on the target. The threshold
depends on `a` and is unspecified in the source statement; this page
supplies neither a computable threshold nor uniformity over targets.

## Proof and read status

**Read status: claims checked; proof not verified.** The target domain,
counting definition, exponent, target-dependent threshold and map
convention were compared clause by clause against file pages 16 and 1.
The statement has no parity or cycle-exclusion hypothesis. Its threshold
is not made effective or uniform by this transcription.

The proof immediately below Theorem 6.1 on printed/file page 16 invokes
[[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Theorem 2.2]]
and a computer-found positive feasible solution at `k = 11` and
`lambda = 1.7922310`. The [[library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2 support record]]
records the printed numerical data and attribution. The source proof
has only been located and its inputs identified; its reasoning and
numerical feasibility have not been verified here. The textual
qualifications on the Theorem 2.2 page remain explicit, without silently
amending either source theorem.

The existing primary-source read and independent literature-interface
audit are recorded in
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|L83's source-use discussion in Step 4]]
and [[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's standing account]].
That account describes scrutiny of the imported statement and its
hypotheses, not a proof of the source theorem. Its original scope is
retained; it does not independently accept these edited library pages.

## Corpus use

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]] applies
this theorem to a target on a hypothetical bad orbit. Its
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|proof records
the map-convention bridge, target construction and predecessor inclusion]].
Those consumer arguments have not been audited in this source extraction.
The separate scale-free import from Theorem 2.2 and its numeric linear-program
qualification are additional inputs to L83, not clauses of Theorem 6.1.

The [[library/krasikov_lagarias_2003_bounds_difference_inequalities/evidence/verify/theorem_2_2_table_2/_index|retained scoped source-fidelity review]]
records PASS for revision `95db850ba522b82f5a312fe7f118a54029f2c40c`. That pin
excludes this filing link and later metadata; the verdict grants no source or
consumer proof, numerical or LP certificate, or tier award.
