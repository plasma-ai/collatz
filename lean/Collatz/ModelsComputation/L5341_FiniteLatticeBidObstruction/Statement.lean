/-
Collatz/ModelsComputation/L5341_FiniteLatticeBidObstruction/Statement.lean --
the statement of claim L5341 (finite lattice combinations of bounded
increment dependence values are not both proper and weak).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction.
Statement field: No finite min/max lattice expression in scalar
binary-word values of bounded increment dependence, with optional fixed
additive constants, is both uniformly proper in canonical binary length
and weak under W(2m)>=W(m), W(2m+1)>=W(3m+2) for every m>=1. This
includes topical digit dynamics with bounded normalized reachable spread
and topical readout, and finite lattice combinations of such scalar
values.

Rendering notes:

* Binary words are `List Bool`, most significant digit first. The
  canonical word of a positive integer `n` is `b(n)`, its binary word
  below the actual leading 1, rendered by `binTail` of claim L5334
  (`b(1)` is empty). A scalar binary-word value is a function
  `List Bool → ℝ`, and the card's family `U_1, ..., U_r` is
  `U : Fin r → List Bool → ℝ`.
* "Bounded increment dependence" is `BoundedIncrementDependence U`, the
  card's inequality verbatim: a constant `D` with
  `|[U(uw) - U(u)] - [U(vw) - U(v)]| ≤ D` for all words `u v w`.
* "A finite min/max lattice expression ... with optional fixed additive
  constants" is `Phi : LatticeExpr r` of claim L5340: a finite tree of
  the variables `U_i`, binary `min`, binary `max`, and the fixed
  additive constants. The value `W` of the expression is
  `latticeValue U Phi : ℕ → ℝ`, `W(n) = Phi(U_1(b(n)), ..., U_r(b(n)))`
  with the constants included (`LatticeExpr.eval`).
* "Uniformly proper in canonical binary length" is
  `UniformlyProperInLength W`: for every real bound `B` there is a
  length `L` such that `W(n) ≥ B` for every positive integer `n` with
  `|b(n)| ≥ L`. "Weak under `W(2m) ≥ W(m)`, `W(2m+1) ≥ W(3m+2)` for
  every `m ≥ 1`" is `Weak W`, the two inequalities for all `m ≥ 1`.
* "Topical digit dynamics with bounded normalized reachable spread and
  topical readout" is `IsTopicalValue U` on the real state space
  `ℝ^d`: digit maps `A c` for `c : Bool` that are topical (`IsTopical`:
  monotone for the coordinatewise order and commuting with the addition
  of a constant to every coordinate), a topical readout `φ`
  (`IsTopicalReadout`, the same two properties for a scalar), an
  initial state `x₀`, the state `digitState A x₀ w` reached by reading
  the word `w` from left to right, a bound `R` on the spread
  (`max - min` over the coordinates, here the pairwise coordinate
  differences) of every reachable state, and the scalar value
  `U w = φ (digitState A x₀ w)`.
* The claim is stated for every finite family whose members are each
  either of bounded increment dependence or such a topical value,
  which covers the single values, the finite lattice combinations of
  them, and the mixed families; the consequence "this includes ..." is
  the second disjunct. The conclusion is the negation of the
  conjunction of the two properties for `W`.
-/
import Mathlib
import Collatz.ModelsComputation.L5340_ZeroRateBoundedWord.Statement
import Collatz.ModelsComputation.L5334_IntegralInverseNormalPeriods.Statement

namespace Collatz.L5341

/-- `U` has bounded increment dependence: the increment of `U` along a
suffix `w` depends on the prefix by at most a uniform constant. -/
def BoundedIncrementDependence (U : List Bool → ℝ) : Prop :=
  ∃ D : ℝ, ∀ u v w : List Bool, |(U (u ++ w) - U u) - (U (v ++ w) - U v)| ≤ D

/-- A topical map of `ℝ^d`: monotone and commuting with adding a
constant to every coordinate. -/
def IsTopical {d : ℕ} (F : (Fin d → ℝ) → (Fin d → ℝ)) : Prop :=
  Monotone F ∧ ∀ (x : Fin d → ℝ) (c : ℝ), F (fun i => x i + c) = fun i => F x i + c

/-- A topical readout `ℝ^d → ℝ`: monotone and commuting with adding a
constant to every coordinate. -/
def IsTopicalReadout {d : ℕ} (φ : (Fin d → ℝ) → ℝ) : Prop :=
  Monotone φ ∧ ∀ (x : Fin d → ℝ) (c : ℝ), φ (fun i => x i + c) = φ x + c

/-- The state reached from `x₀` by reading the word `w` from left to
right, applying the digit map `A c` for each digit `c`. -/
def digitState {d : ℕ} (A : Bool → (Fin d → ℝ) → (Fin d → ℝ)) (x₀ : Fin d → ℝ)
    (w : List Bool) : Fin d → ℝ :=
  w.foldl (fun x c => A c x) x₀

/-- `U` is the value of topical digit dynamics with bounded normalized
reachable spread and a topical readout. -/
def IsTopicalValue (U : List Bool → ℝ) : Prop :=
  ∃ (d : ℕ) (A : Bool → (Fin d → ℝ) → (Fin d → ℝ)) (x₀ : Fin d → ℝ)
    (φ : (Fin d → ℝ) → ℝ) (R : ℝ),
    (∀ c, IsTopical (A c)) ∧ IsTopicalReadout φ ∧
    (∀ (w : List Bool) (i j : Fin d), digitState A x₀ w i - digitState A x₀ w j ≤ R) ∧
    ∀ w, U w = φ (digitState A x₀ w)

/-- The value `W(n) = Phi(U_1(b(n)), ..., U_r(b(n)))` of a lattice
expression in scalar values at the canonical word of `n`. -/
def latticeValue {r : ℕ} (U : Fin r → List Bool → ℝ) (Phi : L5340.LatticeExpr r)
    (n : ℕ) : ℝ :=
  Phi.eval fun i => U i (L5334.binTail n)

/-- `W` is uniformly proper in the canonical binary length: for every
bound `B`, all positive integers whose canonical word has length at
least some `L` have `W n ≥ B`. -/
def UniformlyProperInLength (W : ℕ → ℝ) : Prop :=
  ∀ B : ℝ, ∃ L : ℕ, ∀ n : ℕ, 1 ≤ n → L ≤ (L5334.binTail n).length → B ≤ W n

/-- `W` is weak: `W(2m) ≥ W(m)` and `W(2m+1) ≥ W(3m+2)` for every
`m ≥ 1`. -/
def Weak (W : ℕ → ℝ) : Prop :=
  ∀ m : ℕ, 1 ≤ m → W m ≤ W (2 * m) ∧ W (3 * m + 2) ≤ W (2 * m + 1)

/-- The claim: no finite lattice expression in scalar values, each of
bounded increment dependence or topical, is both uniformly proper and
weak. -/
def statement : Prop :=
  ∀ (r : ℕ) (U : Fin r → List Bool → ℝ) (Phi : L5340.LatticeExpr r),
    (∀ i, BoundedIncrementDependence (U i) ∨ IsTopicalValue (U i)) →
    ¬ (UniformlyProperInLength (latticeValue U Phi) ∧ Weak (latticeValue U Phi))

end Collatz.L5341
