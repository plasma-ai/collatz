/-
Collatz/ModelsComputation/L5440_PolynomialClimberConsumer/Statement.lean -- the
statement of claim L5440 (a complete polynomial-climber criterion for
boundedness).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer.
Statement field: Let T be the positive integer shortcut 3x+1 map, theta=21/32,
and N(R,H)=#{1<=u<R: T^t(u)>=H for some t>=0}. If a fertile odd integer w has
an unbounded orbit, then N(R,H)>=2^(-46-theta)(R/w)^theta for every R>=128w and
every finite H. Consequently, for any fixed kappa>1, a cofinal
N(R,ceil(R^kappa))=o(R^theta) along dyadic R implies that every orbit is
bounded. If 0<=beta<theta and N(R,ceil(R^kappa))=O(R^beta) eventually on
dyadic R, then the full shortcut record satisfies
M(n)=O(n^(kappa theta/(theta-beta))).

Rendering notes:

* The map `T` is the corpus shortcut map `collatzT` (`n / 2` on even and
  `(3n + 1) / 2` on odd values), acting on `ℕ`; "positive" is `1 ≤ u` in the
  count and `1 ≤ n` for the starting values of the two consequences.
  "Fertile odd" is `w % 2 = 1 ∧ ¬ 3 ∣ w`, which forces `w ≥ 1`. "`w` has an
  unbounded orbit" is `∀ B, ∃ t, B < T^t(w)`.
* `theta` is the real `21 / 32`. `N(R, H)` is `climbCount R H`, the
  cardinality (`Set.ncard`, the set lying below `R`, hence finite) of the
  set of `u : ℕ` with `1 ≤ u`, `u < R` and `H ≤ T^t(u)` for some `t`; the
  cutoff `R` is a real number and the height `H` a natural number ("finite
  `H`"; `⌈R^κ⌉` is a natural number). `2^(-46-theta)` is the real power
  `(2 : ℝ) ^ (-46 - theta)` and `(R/w)^theta` the real power `Real.rpow`.
* "Dyadic `R`" is `R = 2^j` with `j : ℕ`, and `ceil` is `⌈·⌉₊`. "A cofinal
  `N(R, ⌈R^κ⌉) = o(R^theta)` along dyadic `R`" is read in its weakest
  form, a subsequence: for every `ε > 0` there are arbitrarily large `j`
  with `N(2^j, ⌈(2^j)^κ⌉) ≤ ε (2^j)^theta`; a hypothesis that holds along
  every dyadic `R` satisfies it, so the claim covers that reading. "Every
  orbit is bounded" is `∀ n ≥ 1, ∃ B, ∀ t, T^t(n) ≤ B`.
* "`N(R, ⌈R^κ⌉) = O(R^β)` eventually on dyadic `R`" is the existence of a
  real `C` and a threshold `J` with `N(2^j, ⌈(2^j)^κ⌉) ≤ C (2^j)^β` for every
  `j ≥ J`. The record `M(n) = max_t T^t(n)` is finite for each `n` (part of
  what is proved), so "`M(n) = O(n^e)`" is stated, without the supremum, as
  one real `C` with `T^t(n) ≤ C n^e` for every `n ≥ 1` and every `t`, where
  `e = κ theta / (theta - β)`. In the last two consequences `κ > 1` is
  fixed and arbitrary.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Set.Card
import Collatz.Core.Maps

namespace Collatz.L5440

open Collatz

/-- The exponent `theta = 21/32`. -/
noncomputable def theta : ℝ := 21 / 32

/-- `climbCount R H = N(R, H)`: the number of `u` with `1 ≤ u < R` whose
shortcut orbit reaches height `H`. -/
noncomputable def climbCount (R : ℝ) (H : ℕ) : ℕ :=
  {u : ℕ | 1 ≤ u ∧ (u : ℝ) < R ∧ ∃ t : ℕ, H ≤ collatzT^[t] u}.ncard

/-- The full claim: the lower count for an unbounded fertile root, the
boundedness criterion from a cofinal `o(R^theta)` upper count, and the
record bound from an eventual `O(R^β)` upper count. -/
def statement : Prop :=
  (∀ w : ℕ, w % 2 = 1 → ¬ 3 ∣ w → (∀ B : ℕ, ∃ t : ℕ, B < collatzT^[t] w) →
    ∀ R : ℝ, 128 * (w : ℝ) ≤ R → ∀ H : ℕ,
      (2 : ℝ) ^ (-46 - theta) * (R / w) ^ theta ≤ (climbCount R H : ℝ)) ∧
  (∀ κ : ℝ, 1 < κ →
    (∀ ε : ℝ, 0 < ε → ∀ J : ℕ, ∃ j : ℕ, J ≤ j ∧
      (climbCount ((2 : ℝ) ^ j) ⌈((2 : ℝ) ^ j) ^ κ⌉₊ : ℝ) ≤ ε * ((2 : ℝ) ^ j) ^ theta) →
    ∀ n : ℕ, 1 ≤ n → ∃ B : ℕ, ∀ t : ℕ, collatzT^[t] n ≤ B) ∧
  (∀ κ : ℝ, 1 < κ → ∀ β : ℝ, 0 ≤ β → β < theta →
    (∃ C : ℝ, ∃ J : ℕ, ∀ j : ℕ, J ≤ j →
      (climbCount ((2 : ℝ) ^ j) ⌈((2 : ℝ) ^ j) ^ κ⌉₊ : ℝ) ≤ C * ((2 : ℝ) ^ j) ^ β) →
    ∃ C : ℝ, ∀ n : ℕ, 1 ≤ n → ∀ t : ℕ,
      (collatzT^[t] n : ℝ) ≤ C * (n : ℝ) ^ (κ * theta / (theta - β)))

end Collatz.L5440
