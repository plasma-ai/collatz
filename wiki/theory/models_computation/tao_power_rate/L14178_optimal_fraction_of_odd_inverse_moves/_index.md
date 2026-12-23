---
name: theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves
desc: |
  The supremum fraction of odd inverse moves forced at
  every root by a finite depth bound is the positive root
  of the entropy equation. No finite bound attains it.
tags: []
sources:
  - "D. Applegate and J. C. Lagarias, Lower bounds for the total stopping time of 3x+1 iterates (2003), sections 3 to 5"
  - "A. Skryl, The exact inverse cost and entropy of Collatz paths (2026), Theorem 1"
  - "A. Garcia-Labiad, Exact totals and moment spectra for Collatz inverse trees (2026), Corollary 6.1 and section 8"
id: L14178
statement: |
  Work on positive integers prime to three. A walk can
  double the current z or move to (2z-1)/3 if z is 2 or 8
  modulo 9. Call the latter move odd. A finite depth D exists
  such that each starting point admits a walk of some length
  1<=d<=D with at least alpha d odd moves if and only if
  alpha<p_*, where p_* in (1/2,1) solves H_2(p)=p log_2 3
  with binary entropy H_2. For alpha<p_* every sufficiently
  large common length works even with distinct sites. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148]
created: 2026-12-22T19:47:27Z
updated: 2026-12-22T20:25:43Z
---

# theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_proof|_proof]]: Reverse strict first visits below the threshold. At
equality concatenate qualifying walks and bound the
fraction of roots permitting the resulting words.

***

**Allowing a different length at each root does not attain
the limiting fraction of odd moves.**

## Statement

Starting at any positive integer prime to three one may double,
or move from $z$ to $(2z-1)/3$ when $z\equiv2,8\bmod9$.
The latter move is called odd. A walk may revisit sites.
Let $H_2$ denote binary entropy and $p_*\in(1/2,1)$ the
solution of $H_2(p)=p\log_2 3$.

There is one finite $D$ such that every starting point admits
a walk of length $1\le d\le D$ with at least $\alpha d$ odd
moves exactly when $\alpha<p_*$. In this range every sufficiently
large common length works with distinct sites.

## What it says

This is the path test for inverse tree certificates in
[[../library/applegate_lagarias_2003_total_stopping_time/_index|Applegate and Lagarias]].
Every proposed depth can be checked for legal walks on a
finite set of ternary classes. The endpoint $p_*=0.609089\ldots$
is excluded even if the walk can repeat sites.

[Skryl, Theorem 1](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md)
and [Garcia-Labiad, Corollary 6.1](https://doi.org/10.5281/zenodo.25466522)
identify the worst-root cost per inverse gap as $1/p_*$
in the limit. The exclusion of equality at bounded depth
also follows from the occupancy estimate in Garcia-Labiad,
section 8. With such a bound $D$, concatenation up to the
$n$th odd step would give cost at most $n/p_*+D$ everywhere.
Even allowing padding, only $O(n^{-1/2})$ of the invertible
classes admit this cost.

## What it does not give

The proof gives no small explicit certificate for a chosen
fraction. The guaranteed fraction over all roots does not limit
the odd fraction on one path.

## Standing

Proved, tier 0. See the [proof](_proof.md) and `ph_certificate`
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.

**Dependency roles.** The lower bound uses the constant
profiles of [[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]].
The endpoint exclusion uses the mean over roots.

## How to verify

Track the restriction on the last source modulo three.
Concatenate the walks before taking a union bound. Keep the
square root in Stirling's formula at the limiting fraction.

## Roadmap

The threshold and its nonattainment are proved.
