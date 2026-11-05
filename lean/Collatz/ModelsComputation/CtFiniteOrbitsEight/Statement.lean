import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Words

/-!
# Finite orbits of eight class transpositions: statement

Statement of the eight-generator theorem of the class-transposition research
page `wiki/research/models_computation/ct_finite_orbits/eight_generators`: for
every fixed `k ≥ 8`, deciding whether `k` given distinct individual canonical
class transpositions generate a group with only finite orbits on `ℤ` is
`Π⁰₂`-complete under computable many-one reductions. This is a fragment
landing in `namespace Collatz.CtFiniteOrbits`, with no claim identifier and
no claim surface; `Main.lean` proves `eightGenerators : EightGenerators`.
This module holds definitions only.

A letter `(a, m, b, n)` of the L977 vocabulary (`Letter`, `Letter.Valid`,
`apply1`) is the canonical class transposition swapping `a + m t` with
`b + n t` for every `t : ℤ`: `Letter.Valid` asks `m, n > 0`, `a < m`, `b < n`
and disjoint progressions. The orbit of `x` under the group a list of letters
generates is the set of integers reached from `x` by finitely many generator
applications (`orbit`); each class transposition is an involution, so this is
the orbit of the generated group. Orbit sizes need not be uniformly bounded.

Mathlib has no arithmetical hierarchy, so `IsPi02` states it directly: a set
is `Π⁰₂` when membership is `∀ a, ∃ b, R (x, a, b)` for a computable relation
`R` (Mathlib's `ComputablePred`). Hardness is many-one reducibility of every
`Π⁰₂` set of naturals by a Mathlib-`Computable` map (`IsPi02Hard`), and
`PromisePi02Hard` asks the reductions to land in the promise: exactly `k`
pairwise distinct canonical class transpositions. `Tot`, totality of the
partial recursive function with a given code, is the canonical complete set
named in the statement.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

/-- `y` is the image of `x` under one class transposition of the list. -/
def GenStep (L : List Letter) (x y : ℤ) : Prop := ∃ l ∈ L, apply1 l x = y

/-- The orbit of `x` under the group the letters generate: the integers reached
from `x` by finitely many generator applications. -/
def orbit (L : List Letter) (x : ℤ) : Set ℤ := {y | Relation.ReflTransGen (GenStep L) x y}

/-- Every orbit is finite; the orbit sizes need not be bounded. -/
def OnlyFiniteOrbits (L : List Letter) : Prop := ∀ x : ℤ, (orbit L x).Finite

/-- The letters denote pairwise distinct permutations of `ℤ`. -/
def DistinctMaps (L : List Letter) : Prop := L.Pairwise fun l l' => apply1 l ≠ apply1 l'

/-- The promise: exactly `k` pairwise distinct canonical class transpositions. -/
def ValidInstance (k : ℕ) (L : List Letter) : Prop :=
  L.length = k ∧ (∀ l ∈ L, l.Valid) ∧ DistinctMaps L

/-- The yes-instances: `k` distinct canonical class transpositions whose
generated group has only finite orbits. -/
def FiniteOrbitsProblem (k : ℕ) : Set (List Letter) :=
  {L | ValidInstance k L ∧ OnlyFiniteOrbits L}

/-- A `Π⁰₂` set: membership is `∀ a, ∃ b, R (x, a, b)` for a computable `R`. -/
def IsPi02 {α : Type} [Primcodable α] (S : Set α) : Prop :=
  ∃ R : α × ℕ × ℕ → Prop, ComputablePred R ∧ ∀ x, x ∈ S ↔ ∀ a, ∃ b, R (x, a, b)

/-- Every `Π⁰₂` set of naturals many-one reduces to `S` by a computable map. -/
def IsPi02Hard {α : Type} [Primcodable α] (S : Set α) : Prop :=
  ∀ T : Set ℕ, IsPi02 T → ∃ f : ℕ → α, Computable f ∧ ∀ n, n ∈ T ↔ f n ∈ S

/-- `Π⁰₂`-complete: `Π⁰₂` and `Π⁰₂`-hard. -/
def IsPi02Complete {α : Type} [Primcodable α] (S : Set α) : Prop :=
  IsPi02 S ∧ IsPi02Hard S

/-- Every `Π⁰₂` set of naturals reduces by a computable map into the promise
instances of length `k`, membership matching orbit finiteness. -/
def PromisePi02Hard (k : ℕ) : Prop :=
  ∀ T : Set ℕ, IsPi02 T → ∃ f : ℕ → List Letter, Computable f ∧
    ∀ n, ValidInstance k (f n) ∧ (n ∈ T ↔ OnlyFiniteOrbits (f n))

/-- Totality: the codes of total partial recursive functions. -/
def Tot : Set ℕ :=
  {c | ∀ n, (Nat.Partrec.Code.eval (Denumerable.ofNat Nat.Partrec.Code c) n).Dom}

/-- The eight-generator theorem: totality is a `Π⁰₂`-complete set, and for
every `k ≥ 8` the finite-orbit problem for `k` distinct canonical class
transpositions is `Π⁰₂`-complete, hard through the promise. -/
def EightGenerators : Prop :=
  IsPi02Complete Tot ∧
    ∀ k : ℕ, 8 ≤ k → IsPi02Complete (FiniteOrbitsProblem k) ∧ PromisePi02Hard k

end Collatz.CtFiniteOrbits
