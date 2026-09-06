---
name: library/mazur_2026_positive_density_log_time/lemma_6_1
title: 'Lemma 6.1: weighted source charge and distinct integer counts'
desc: |
  For the selected terminal histories, X U_(n,X) <= M times the number of
  distinct sources, all lying in [X,32X). Histories are retained until
  multiplicity and per-source charge have been controlled.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, Lemma 6.1 and Proposition 6.3.
created: 2026-09-06T22:00:00Z
updated: 2026-09-06T22:00:00Z
---

# Lemma 6.1: weighted source charge and distinct integer counts

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

***

Use the fixed convergent seed `M`, initial weight 1, and restricted terminal
family defining `U_(n,X)` in
[[library/mazur_2026_positive_density_log_time/proposition_5_3|Proposition 5.3]].
Thus `P = M`. Let `S_(n,X)` be the set of **distinct positive integer
sources** of that family. For a scale `X` common to the generation's
admissible intervals, Lemma 6.1 states

    X U_(n,X) <= P #S_(n,X),    S_(n,X) is contained in [X,32X).

This is the bridge from a weighted history sum to ordinary integer counting.
`U_(n,X)` itself is not a cardinality, and histories are not discarded merely
because endpoints agree.

**Read status: claims checked; proof not independently verified here.** The
statement and definitions were checked on pages 7-8 of the
[version 2 paper](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).
The proof charges a source `x` by at most `P/x`: its affine orbit identity
bounds `x` times its history weight by `M`. Actual valuations and prescribed
first crossings recover the cuts. The orbit cannot hit `M` twice, because
`M > 1` and `S(M) = 1`. The physical inverse bounds put all selected sources
in the displayed half-open interval.

The additional scale-coverage Lemma 6.2 matters: it supplies a common
admissible generation for every sufficiently large external scale. Combining
it with a uniform lower mass `U_(n,X) >= eta` and a source-wise time bound
`tau(x) <= C log x`, Proposition 6.3 gives

    #{1 <= x < Y : tau(x) <= C log x} >= eta Y/(32P)

for every sufficiently large integer `Y`. The seed, coarse residue modulus,
and positive constants are already fixed; only the generation varies with
`Y`. A result limited to a separated sequence of scales would not be this
all-cutoff conclusion.
