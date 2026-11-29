/-
Collatz/ModelsComputation/L5193_ProgressionSourceTransfer/Statement.lean -- the
statement of claim L5193 (quantitative transport to a fixed source progression).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5193_progression_source_transfer.
Statement field: Every positive tail P of a nonempty arithmetic progression modulo 2^alpha 3^beta contains a forward ancestor y of every positive three-unit n, with T^d(y)=n, d<=D and y+1<=C_P n for explicit constants depending only on P. The deterministic lift has multiplicity at most D+1. For any fixed canonical j=2 progression P in L5188, with a_P the restricted source, h=19+2p+q, b_P=L^h a_P and c(j,v)=(2^j v)^(-2), explicit finite constants M,B give ||sum_{t<N} L^t c||_2 <= M ||sum_{t<N} L^t b_P||_2+B for all N. Sublinear squared occupation energy or c0 total occupation for b_P is equivalent to convergence of every positive integer. No such boundary estimate is constructed.

Rendering notes:

* `T` is `collatzT`; `L` is `pushL` of L5150 and `sum_{t<N} L^t` is
  `occupation N`; `||.||_2` is `l2norm`; the state space is the L5150 `State`.
* "A positive tail P of a nonempty arithmetic progression modulo
  `2^alpha 3^beta`" is `progressionTail α β a N`: the positive integers `m ≥ N`
  with `m ≡ a` modulo `2^α 3^β`, for every `α β a N`. Such a set is nonempty
  (it contains a positive element in every residue class beyond any bound), so
  nonemptiness is not a separate hypothesis. "A positive three-unit" is
  `IsThreeUnit n`: `0 < n` and `3 ∤ n`.
* "Contains a forward ancestor `y` of every positive three-unit `n`, with
  `T^d(y) = n`, `d <= D`, `y + 1 <= C_P n`" together with "the deterministic lift
  has multiplicity at most `D + 1`" is `ancestorLift P`: natural numbers `D`, `C`
  and a function `lift` with `lift n ∈ P`, some `d ≤ D` with
  `collatzT^[d] (lift n) = n` and `lift n + 1 ≤ C * n` for every three-unit `n`,
  and every `y` is the lift of at most `D + 1` three-units (`Set.encard`). "Explicit
  constants depending only on `P`" is the existence of `D`, `C` before `lift`; the
  statement does not record the formulas.
* "A fixed canonical `j = 2` progression `P` in L5188" is the family of
  originals of one fixed parameter triple: `originals p q r` is the set of `n`
  that have a `D P^p` exit `z = 2^(3q+r) u - 5` (`IsExit p q r u n` with
  `Params p q r u`) for some `u`; the parameters range over `p, q ≥ 1`,
  `r ∈ {1, 2, 3}`. Every such `n` has `n + 1 = 4 v` with `gcd(v, 6) = 1`, so its
  state is `(2, v)` ("canonical with `j = 2`").
* `a_P`, the restricted source, is `sourceP p q r`: the source `a` of L5150
  restricted (`Set.indicator`) to the states `pi(n)`, `n` in `originals p q r`,
  where `pi` is `burstAddr`. `h = 19 + 2p + q` and `b_P = L^h a_P` is
  `boundarySource p q r` (`pushL^[h]`). `c(j, v) = (2^j v)^(-2)` is `cSource`.
* "Explicit finite constants `M, B` give the inequality for all `N`" is `transfer`:
  for every `p, q ≥ 1`, `r ∈ {1, 2, 3}`, there exist real `M, B ≥ 0` with the
  inequality for every natural `N` (the constants are not recorded). `||.||_2` is
  the L5150 `l2norm`; every function it is applied to is summable, so no junk
  value of `tsum` enters.
* "Sublinear squared occupation energy" is `sublinearEnergy b`:
  `||w_N(b)||_2^2 / N` tends to `0`. "`c0` total occupation" is `totalInC0 b`:
  the total occupation `sup_N w_N(b)(y)` is finite at every state (`BddAbove`) and
  tends to `0` along the cofinite filter on states (for every `ε > 0` only finitely
  many states `y` have `w_N(b)(y) > ε` for some `N`). "Convergence of every
  positive integer" is `AllConverge`: every `n ≥ 1` has `ReachesOne collatzT n`.
  The equivalence is stated for each fixed `p, q, r` as `equivalences`: both
  `sublinearEnergy` and `totalInC0` of `b_P` are equivalent to `AllConverge`.
* The sentence "No such boundary estimate is constructed" says that the
  estimates in the equivalence are not established; it is a remark, not a
  mathematical clause, and is not part of `statement`.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5188_InjectiveShadowBoundary.Statement

namespace Collatz.L5193

open Collatz
open Collatz.L5150 (State burstAddr pushL source occupation l2norm)
open Collatz.L5188 (Params IsExit)

/-- The positive tail beyond `N` of the class of `a` modulo `2^α 3^β`. -/
def progressionTail (α β a N : ℕ) : Set ℕ :=
  {m | 0 < m ∧ N ≤ m ∧ m % (2 ^ α * 3 ^ β) = a % (2 ^ α * 3 ^ β)}

/-- A positive three-unit: positive and prime to three. -/
def IsThreeUnit (n : ℕ) : Prop :=
  0 < n ∧ ¬ 3 ∣ n

/-- `P` contains a forward ancestor of every positive three-unit within `D` steps and
linear height `C`, chosen by a lift of multiplicity at most `D + 1`. -/
def ancestorLift (P : Set ℕ) : Prop :=
  ∃ D C : ℕ, ∃ lift : ℕ → ℕ,
    (∀ n : ℕ, IsThreeUnit n → lift n ∈ P ∧
      ∃ d : ℕ, d ≤ D ∧ collatzT^[d] (lift n) = n ∧ lift n + 1 ≤ C * n) ∧
    ∀ y : ℕ, {n : ℕ | IsThreeUnit n ∧ lift n = y}.encard ≤ ((D + 1 : ℕ) : ℕ∞)

/-- Every positive tail of every nonempty progression modulo `2^α 3^β` has the
ancestor lift. -/
def progressionLift : Prop :=
  ∀ α β a N : ℕ, ancestorLift (progressionTail α β a N)

/-- The progression of originals with a `D P^p` exit of parameters `p, q, r`. -/
def originals (p q r : ℕ) : Set ℕ :=
  {n | ∃ u : ℕ, Params p q r u ∧ IsExit p q r u n}

/-- The states `pi(n)` of the originals of the progression. -/
def sourceSet (p q r : ℕ) : Set State :=
  {x | ∃ n ∈ originals p q r, burstAddr n = x.1}

/-- The restricted source `a_P`. -/
noncomputable def sourceP (p q r : ℕ) : State → ℝ :=
  (sourceSet p q r).indicator source

/-- The boundary source `b_P = L^h a_P`, `h = 19 + 2p + q`. -/
noncomputable def boundarySource (p q r : ℕ) : State → ℝ :=
  pushL^[19 + 2 * p + q] (sourceP p q r)

/-- The auxiliary source `c(j, v) = (2^j v)^(-2)`. -/
noncomputable def cSource (x : State) : ℝ :=
  1 / ((2 : ℝ) ^ x.1.1 * (x.1.2 : ℝ)) ^ 2

/-- The all-horizon occupation comparison to the fixed progression. -/
def transfer : Prop :=
  ∀ p q r : ℕ, 1 ≤ p → 1 ≤ q → (r = 1 ∨ r = 2 ∨ r = 3) →
    ∃ M B : ℝ, 0 ≤ M ∧ 0 ≤ B ∧ ∀ N : ℕ,
      l2norm (occupation N cSource) ≤
        M * l2norm (occupation N (boundarySource p q r)) + B

/-- Every positive integer converges: its shortcut orbit reaches `1`. -/
def AllConverge : Prop :=
  ∀ n : ℕ, 1 ≤ n → ReachesOne collatzT n

/-- Sublinear squared occupation energy: `||w_N(b)||_2^2 / N → 0`. -/
def sublinearEnergy (b : State → ℝ) : Prop :=
  Filter.Tendsto (fun N : ℕ => l2norm (occupation N b) ^ 2 / N) Filter.atTop (nhds 0)

/-- The total occupation of `b` is finite at every state and lies in `c0`. -/
def totalInC0 (b : State → ℝ) : Prop :=
  (∀ y : State, BddAbove (Set.range fun N : ℕ => occupation N b y)) ∧
    ∀ ε : ℝ, 0 < ε → {y : State | ∃ N : ℕ, ε < occupation N b y}.Finite

/-- The two occupation criteria for `b_P` are each equivalent to convergence of every
positive integer. -/
def equivalences : Prop :=
  ∀ p q r : ℕ, 1 ≤ p → 1 ≤ q → (r = 1 ∨ r = 2 ∨ r = 3) →
    (sublinearEnergy (boundarySource p q r) ↔ AllConverge) ∧
      (totalInC0 (boundarySource p q r) ↔ AllConverge)

/-- The full claim. -/
def statement : Prop :=
  progressionLift ∧ transfer ∧ equivalences

end Collatz.L5193
