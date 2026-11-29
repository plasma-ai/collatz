/-
Collatz/ModelsComputation/L5419_BranchedDistanceFloor/Statement.lean -- the
statement of claim L5419 (three inverse branches force entrance-pair
distance).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor.
Statement field: Use Z(A) from L5418, theta=41/64,
c=236623599/222935164968095780060, C0=2^40, and B0=9330. For a positive odd
integer w not divisible by 3, choose e0 in {1,...,6} with 2^e0 w=7 mod 9, set
r_i=(2^(e0+6i)w-1)/3 for i=0,1,2, R0=max_i r_i, and delta0=min_i
2^(-floor(log_2 r_i)). If A>=4 is dyadic, X=(A/2-1)/C0>=64R0, and w reaches 4A,
then Z(A)+Z(2A)>=delta0*[c(X/R0)^theta/(B0*(2+floor(log_2 X)))]^2.
Consequently an eventual dyadic upper bound Z(A)=O(A^beta) for any beta<41/32
implies boundedness of every positive integer Collatz orbit.

Rendering notes:

* `Z(A)` is `Collatz.L5418.Z A` and `omega` is the weight of L5418
  (imported, not restated); "dyadic A>=4" is `IsDyadic A` of L5405, integers
  are natural numbers and `T` is the corpus shortcut map `collatzT`. The
  constants `theta = 41/64`, `c`, `C0 = 2^40` and `B0 = 9330` are written out
  as literals.
* "A positive odd integer w not divisible by 3" is `w % 2 = 1 ∧ ¬ 3 ∣ w`.
  The first conjunct states that the exponent `e0 ∈ {1,...,6}` with
  `2^e0 w ≡ 7 (mod 9)` exists and is unique; the second takes every such
  `e0` (`1 ≤ e0 ≤ 6`, `(2 ^ e0 * w) % 9 = 7`).
* `r_i` is `root w e0 i`, the natural-number quotient `(2^(e0+6i) w - 1) / 3`
  (exact, since `2^(e0+6i) w ≡ 7 (mod 9)`); `R0` is `R0 w e0`, the maximum of
  the three, and `delta0` is `delta0 w e0`, the minimum of the three weights
  `omega (root w e0 i) = 1 / 2 ^ Nat.log 2 (root w e0 i)`, that is
  `2^(-floor(log_2 r_i))`.
* "`X = (A/2-1)/C0 >= 64 R0`" is the real inequality
  `64 * R0 ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40`; "`w` reaches `4A`" is
  `∃ k, 4 * A ≤ collatzT^[k] w`. `floor(log_2 X)` is the integer floor of
  `Real.logb 2 X` cast to `ℝ` (`X ≥ 64` here, so the argument is positive),
  and the powers `(X/R0)^theta` are real powers. The bound is
  `delta0 * (c (X/R0)^theta / (9330 (2 + floor(log_2 X))))^2 ≤ Z A + Z (2 * A)`.
* "An eventual dyadic upper bound `Z(A) = O(A^beta)`" is: for a real
  `beta < 41/32`, constants `C : ℝ` and `A0 : ℕ` with
  `Z A ≤ C * A ^ beta` (real power) for every dyadic `A ≥ A0`. "Boundedness
  of every positive integer Collatz orbit" is `∀ n, 1 ≤ n → ∃ M, ∀ k,
  collatzT^[k] n ≤ M`.
* The statement is the conjunction of the existence and uniqueness of `e0`,
  the pair floor for every such `w`, `e0` and `A`, and the implication to
  boundedness.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Collatz.ModelsComputation.L5418_ExitPairDistance.Statement

namespace Collatz.L5419

open Collatz Collatz.L5405 Collatz.L5418

/-- `r_i = (2^(e0+6i) w - 1) / 3`. -/
def root (w e0 i : ℕ) : ℕ :=
  (2 ^ (e0 + 6 * i) * w - 1) / 3

/-- `R0 = max_i r_i`. -/
def R0 (w e0 : ℕ) : ℕ :=
  max (max (root w e0 0) (root w e0 1)) (root w e0 2)

/-- `delta0 = min_i 2^(-floor(log_2 r_i))`. -/
noncomputable def delta0 (w e0 : ℕ) : ℝ :=
  min (min (omega (root w e0 0)) (omega (root w e0 1))) (omega (root w e0 2))

/-- The full claim: the choice of `e0`, the pair floor for `Z(A)+Z(2A)`, and
the implication from a dyadic upper bound `O(A^beta)`, `beta < 41/32`, to
boundedness of every positive integer orbit. -/
def statement : Prop :=
  (∀ w : ℕ, w % 2 = 1 → ¬ 3 ∣ w →
    ∃! e0 : ℕ, 1 ≤ e0 ∧ e0 ≤ 6 ∧ (2 ^ e0 * w) % 9 = 7) ∧
  (∀ w : ℕ, w % 2 = 1 → ¬ 3 ∣ w → ∀ e0 : ℕ, 1 ≤ e0 → e0 ≤ 6 →
    (2 ^ e0 * w) % 9 = 7 → ∀ A : ℕ, IsDyadic A →
      64 * (R0 w e0 : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40 →
      (∃ k : ℕ, 4 * A ≤ collatzT^[k] w) →
        delta0 w e0 *
          ((236623599 / 222935164968095780060 : ℝ) *
              ((((A : ℝ) / 2 - 1) / 2 ^ 40) / (R0 w e0 : ℝ)) ^ ((41 : ℝ) / 64) /
            (9330 * (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ)))) ^ 2 ≤
          Z A + Z (2 * A)) ∧
  (∀ β : ℝ, β < (41 : ℝ) / 32 →
    (∃ (C : ℝ) (A0 : ℕ), ∀ A : ℕ, IsDyadic A → A0 ≤ A → Z A ≤ C * (A : ℝ) ^ β) →
    ∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M)

end Collatz.L5419
