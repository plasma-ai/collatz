---
name: mazur_2026_positive_lower_density_predecessors/formalization
title: 'Formalization: positive lower density of Collatz predecessors'
desc: |
  The three public Lean statements and their definitions, read from the source
  supplement, and the publisher's reported checks; the corpus has not built,
  replayed or adapted the development.
tags: []
sources: []
created: 2026-10-13T12:01:07Z
updated: 2026-11-27T03:28:16Z
---

# Formalization: positive lower density of Collatz predecessors

[[mazur_2026_positive_lower_density_predecessors/_index|Source digest]]

***

## Public statements and interpretation

The public interface module is `CollatzPredecessorDensity.lean`, in the
source supplement revision 1.1 (a 55,103-byte ZIP linked from the
[formalization page](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/),
read 2026-10-13). The supplement's `LICENSE` file puts its Lean code under
the Apache License 2.0; this card's term is the paper's. The module states
three theorems:

```lean
theorem predecessors_positive_lower_density
    {a : ℕ} (ha : 0 < a) (hthree : ¬ 3 ∣ a) :
    HasPositiveLowerDensity (predecessors a)

theorem nonconvergence_positive_lower_density_of_counterexample
    (hbad : ∃ n : ℕ, 0 < n ∧ ¬ Reaches n 1) :
    HasPositiveLowerDensity nonconvergentStarts

theorem universal_reaches_one_of_arbitrarily_dense_convergence
    (hstat : ArbitrarilyDenseConvergence) :
    ∀ n : ℕ, 0 < n → Reaches n 1
```

The definitions they unfold to are direct. The step sends an even n to n/2
and an odd n to 3n + 1, the ordinary map, one application per
step. `Reaches a b` is `∃ m, collatzStep^[m] a = b`, so zero steps are
allowed. `predecessors a` is `{n | 0 < n ∧ Erdos1135.Reaches n a}` and
`nonconvergentStarts` is `{n : ℕ | 0 < n ∧ ¬ Erdos1135.Reaches n 1}`. The
count below `X`
is mathlib's `Nat.count` of the set, so it counts distinct positive integers
strictly below `X`. `HasPositiveLowerDensity s` is

```lean
∃ c : ℝ, 0 < c ∧ ∃ X0 : ℕ, ∀ X : ℕ, X0 ≤ X →
  c * (X : ℝ) ≤ (countBelow s X : ℝ)
```

so the target is fixed first, then `c` and `X0`, then every cutoff from `X0`
on. `ArbitrarilyDenseConvergence` says that for every real ε > 0 and every
natural N some natural X ≥ N with X > 0 has at least (1 − ε)X elements of
`predecessors 1` below X.

These are [[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Theorem 1.1]]
and the two assertions of
[[mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2]]
in the form Section 6 of the manuscript states, with no extra hypothesis, no
accelerated map and no fallback value for an orbit that does not reach its
target. Display (1.3) and the converse of the criterion are argued in the
text only; Proposition 3.1 is the text's presentation of inputs the formal
proof uses in its own form; none is a separate declaration.

## Reported checks and standing

**Read status: claims checked.** The interface file and the definitions
above were read in the source supplement; the statements were compared with
the manuscript and with the formalization page and its three artifact
records, read 2026-10-13. No Lean was built or run here, and this page
assigns no verification tier.

The supplement holds the new extension modules, an audit module and the
author's verification records; it is not a standalone library. It assembles
with the unchanged supporting source release v2.1 of the
[[mazur_2026_positive_density_log_time/_index|preceding paper]], under Lean
`leanprover/lean4:v4.30.0-rc2` and the mathlib revision that card's
[[mazur_2026_positive_density_log_time/formalization|formalization record]]
names. Section 6 of the manuscript reports a fresh compilation of the eleven
extension, support and interface modules against that release on September
7, 2026, reusing its compiled dependencies, with only `propext`,
`Classical.choice` and `Quot.sound` in the three roots' axiom reports; it
claims no full rebuild and no independent `leanchecker` run. The
formalization page adds that the publisher later rebuilt the complete
388-file import closure with the owning Lake target, reusing compiled
third-party dependencies including mathlib, and audited the three roots with
no `sorryAx` or unexpected axiom. Both are external evidence; neither is a
corpus build or audit. The formalization page (read 2026-11-25) states that
the supporting package's `lean-toolchain` pins
`leanprover/lean4:v4.30.0-rc2`, the version named above, which lies in the
range that the advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. Both checks ran on that version. A
check on an affected version does not rule the defect out; no sign of it
was looked for here.

The corpus's
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
adapts the preceding release's target-1 endpoint natively. No corpus Lean
module adapts or imports this extension, and no claim card states its
theorems, so the corpus accepts no claim on it: the paper's claim page stays
claimed.
