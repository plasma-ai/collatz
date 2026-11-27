---
name: alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis
title: "riemannHypothesis: the Riemann hypothesis"
desc: |
  Every zero of the Riemann zeta function other than the trivial zeros
  -2, -4, -6, ... has real part 1/2: Mathlib's RiemannHypothesis, proved.
tags: []
sources: []
created: 2026-11-25T05:15:46Z
updated: 2026-11-25T09:23:16Z
---

# riemannHypothesis: the Riemann hypothesis

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Source digest]]

***

**Source.** `theorem riemannHypothesis` in `src/Main.lean` of the
development on the
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with the same name and type at both of the card's commits.

**Read status.** Claims checked: the statement was read against Mathlib's
definition of `RiemannHypothesis`; the proof was not read, and nothing was
built here.

## Statement

For every complex $s$ with $\zeta(s)=0$ that is not one of
$-2,-4,-6,\ldots$, $\operatorname{Re}s=1/2$.

The theorem's type is Mathlib's `RiemannHypothesis`. The declaration, quoted
from `src/Main.lean` without its proof, and Mathlib's definition, quoted from
`Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (Apache License 2.0) and the
same at the Mathlib revisions both of the card's commits pin, read:

```lean
theorem riemannHypothesis : RiemannHypothesis

def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

The hypothesis $s\ne1$ in Mathlib's definition only excludes the pole, where
Mathlib gives `riemannZeta` a finite value.

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. The joint statement of the Lean FRO
and the Mathlib Initiative certifies this theorem's statement and proof.

## Bears on

- [[cramer_1936_order_magnitude_difference_between_consecutive_prime/_index|Cramér's results on prime gaps]]:
  the results that card records as proved under the Riemann hypothesis hold
  without it.
