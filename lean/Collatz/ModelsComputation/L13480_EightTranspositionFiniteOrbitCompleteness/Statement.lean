/-
Collatz/ModelsComputation/L13480_EightTranspositionFiniteOrbitCompleteness/Statement.lean -- the
statement of claim L13480 (finite orbits of eight class transpositions).

Wiki claim: wiki/theory/models_computation/L13480_eight_transposition_finite_orbit_completeness.
Statement field: For every fixed k>=8, deciding whether k given distinct
individual canonical class transpositions have only finite group orbits on Z
is Pi^0_2-complete under computable many-one reductions. A canonical
transposition swaps a+mt with b+nt for every integer t, where m,n>0,
0<=a<m, 0<=b<n, and the two progressions are disjoint. Finite orbit sizes
need not have a common bound.

Rendering notes:

* The vocabulary is defined in
  `Collatz/ModelsComputation/CtFiniteOrbitsEight/Statement.lean`, which holds
  definitions only: a letter `(a, m, b, n)` of the L977 vocabulary is the
  canonical class transposition swapping `a + m t` with `b + n t`
  (`Letter.Valid` asks `m, n > 0`, `a < m`, `b < n` and disjoint
  progressions); `OnlyFiniteOrbits` asks every orbit of the generated group to
  be finite, with no common bound; `FiniteOrbitsProblem k` holds the lists of
  exactly `k` pairwise distinct canonical class transpositions with only
  finite orbits.
* Mathlib has no arithmetical hierarchy, so `IsPi02` states `Π⁰₂` directly,
  as `∀ a, ∃ b, R (x, a, b)` for a computable `R`, and `IsPi02Hard` asks a
  Mathlib-`Computable` many-one reduction from every `Π⁰₂` set of naturals.
* `totComplete`, `Π⁰₂`-completeness of totality, is the canonical complete
  set the proof reduces from; `finiteOrbitsComplete` adds to the card's
  completeness the promise that the reductions land on exactly `k` distinct
  canonical class transpositions (`PromisePi02Hard`).
-/
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Statement

namespace Collatz.L13480

open Collatz.CtFiniteOrbits

/-- Totality, the codes of total partial recursive functions, is a
`Π⁰₂`-complete set. -/
def totComplete : Prop := IsPi02Complete Tot

/-- For every `k ≥ 8` the finite-orbit problem for `k` distinct canonical class
transpositions is `Π⁰₂`-complete, hard through the promise. -/
def finiteOrbitsComplete : Prop :=
  ∀ k : ℕ, 8 ≤ k → IsPi02Complete (FiniteOrbitsProblem k) ∧ PromisePi02Hard k

/-- The full claim: totality and, for every `k ≥ 8`, the finite-orbit problem
are `Π⁰₂`-complete. -/
def statement : Prop :=
  totComplete ∧ finiteOrbitsComplete

end Collatz.L13480
