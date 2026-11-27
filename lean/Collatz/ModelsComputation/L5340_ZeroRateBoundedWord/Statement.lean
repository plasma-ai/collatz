/-
Collatz/ModelsComputation/L5340_ZeroRateBoundedWord/Statement.lean
-- the statement of claim L5340 (zero fair rate and bounded
concatenation defect force a bounded infinite prefix path).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word.
Statement field: Let V map finite binary words to R^r, with V(empty)=0
and a uniformly bounded Euclidean concatenation defect. If E V(U_N)/N
tends to zero for uniform length-N words, some infinite binary word has
all prefix values in a bounded set. Consequently a uniformly proper
finite min/max lattice expression in scalar functions of bounded
concatenation defect has strictly positive fair lattice rate.

Rendering notes:

* Binary words are `List Bool`; `V` is a function `List Bool →
  EuclideanSpace ℝ (Fin r)` for a dimension `r : ℕ`, so the norm is the
  Euclidean norm. "V(empty)=0" is `V [] = 0`; "uniformly bounded
  Euclidean concatenation defect" is `∃ D, ∀ u v, ‖V (u ++ v) - V u -
  V v‖ ≤ D`.
* `E V(U_N)` for a uniform length-`N` word `U_N` is `fairMean V N`, the
  average of `V (List.ofFn f)` over the `2 ^ N` functions `f : Fin N →
  Bool`; "E V(U_N)/N tends to zero" is the limit `(1/N) • fairMean V N →
  0` in `ℕ`.
* "Infinite binary word" is `f : ℕ → Bool`, its prefix of length `n` is
  `prefixWord f n`, and "all prefix values in a bounded set" is
  `Bornology.IsBounded` of the set of values `V (prefixWord f n)` over
  `n : ℕ`.
* In the consequence the scalar functions are `U i : List Bool → ℝ` for
  `i : Fin r`. The card's canonical scalars include the empty word and
  its bounded-increment-dependence comparison reduces, by taking one
  prefix empty, to bounded concatenation defect of `U - U(empty)`; the
  hypothesis is that defect form, `|U (u ++ v) - U u - U v + U []| ≤ D`
  for a constant `D`, which contains the case `U [] = 0` with plain
  defect and is equivalent to bounded increment dependence.
* A "finite min/max lattice expression" is a `LatticeExpr r`: a finite
  tree of variables `U_i`, binary `min`, binary `max`, and the fixed
  additive constants the card allows (`addConst e c` is `e + c`).
  `LatticeExpr.eval` evaluates it with its constants; `evalHom`
  evaluates the homogeneous expression obtained by deleting the
  constants, which the card uses to compute the rate.
* "Uniformly proper" is `UniformlyProper W`: for every real bound `B`
  there is a length `L` such that every binary word of length at least
  `L` has `W w ≥ B` (equivalently the minimum of `W` over words of
  length `m` tends to `+∞`).
* The "fair rate" of `U_i` is the limit `λ_i` of `E U_i(U_N)/N`, and
  the "fair lattice rate" is `Φ(λ_1, ..., λ_r)`, the homogeneous
  expression `evalHom` at the rates. The claim states that the rates
  exist and that `0 < evalHom Φ λ`; since limits are unique, this says
  that the fair lattice rate is strictly positive.
-/
import Mathlib

namespace Collatz.L5340

open Filter Topology

/-- `E F(U_N)` for a uniform word `U_N` of length `N`: the average of
`F (List.ofFn f)` over the `2 ^ N` functions `f : Fin N → Bool`. -/
noncomputable def fairMean {E : Type} [AddCommGroup E] [Module ℝ E]
    (F : List Bool → E) (N : ℕ) : E :=
  (1 / (2 : ℝ) ^ N) • ∑ f : Fin N → Bool, F (List.ofFn f)

/-- The prefix of length `n` of the infinite binary word `f`. -/
def prefixWord (f : ℕ → Bool) (n : ℕ) : List Bool :=
  List.ofFn fun i : Fin n => f i

/-- A finite min/max lattice expression in `r` variables, with fixed
additive constants. -/
inductive LatticeExpr (r : ℕ) : Type
  | var : Fin r → LatticeExpr r
  | min : LatticeExpr r → LatticeExpr r → LatticeExpr r
  | max : LatticeExpr r → LatticeExpr r → LatticeExpr r
  | addConst : LatticeExpr r → ℝ → LatticeExpr r

/-- Evaluation of a lattice expression, additive constants included. -/
def LatticeExpr.eval {r : ℕ} : LatticeExpr r → (Fin r → ℝ) → ℝ
  | .var i, x => x i
  | .min a b, x => Min.min (a.eval x) (b.eval x)
  | .max a b, x => Max.max (a.eval x) (b.eval x)
  | .addConst a c, x => a.eval x + c

/-- Evaluation of the homogeneous lattice expression obtained by
deleting the additive constants. -/
def LatticeExpr.evalHom {r : ℕ} : LatticeExpr r → (Fin r → ℝ) → ℝ
  | .var i, x => x i
  | .min a b, x => Min.min (a.evalHom x) (b.evalHom x)
  | .max a b, x => Max.max (a.evalHom x) (b.evalHom x)
  | .addConst a _, x => a.evalHom x

/-- `W` is uniformly proper in the binary length: for every bound `B`
all words of length at least some `L` have `W w ≥ B`. -/
def UniformlyProper (W : List Bool → ℝ) : Prop :=
  ∀ B : ℝ, ∃ L : ℕ, ∀ w : List Bool, L ≤ w.length → B ≤ W w

/-- First part: zero fair rate and bounded Euclidean concatenation
defect give an infinite binary word whose prefix values are bounded. -/
def boundedWord : Prop :=
  ∀ (r : ℕ) (V : List Bool → EuclideanSpace ℝ (Fin r)),
    V [] = 0 →
    (∃ D : ℝ, ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D) →
    Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0) →
    ∃ f : ℕ → Bool, Bornology.IsBounded (Set.range fun n => V (prefixWord f n))

/-- Second part: for scalar functions of bounded concatenation defect, a
uniformly proper finite min/max lattice expression has fair rates
`lam i` whose lattice combination `Φ(lam)` is strictly positive. -/
def positiveLatticeRate : Prop :=
  ∀ (r : ℕ) (U : Fin r → List Bool → ℝ) (Phi : LatticeExpr r),
    (∀ i : Fin r, ∃ D : ℝ, ∀ u v : List Bool,
      |U i (u ++ v) - U i u - U i v + U i []| ≤ D) →
    UniformlyProper (fun w => Phi.eval fun i => U i w) →
    ∃ lam : Fin r → ℝ,
      (∀ i : Fin r,
        Tendsto (fun N : ℕ => fairMean (U i) N / N) atTop (𝓝 (lam i))) ∧
      0 < Phi.evalHom lam

/-- The full claim: the bounded infinite prefix path, and the strictly
positive fair lattice rate. -/
def statement : Prop :=
  boundedWord ∧ positiveLatticeRate

end Collatz.L5340
