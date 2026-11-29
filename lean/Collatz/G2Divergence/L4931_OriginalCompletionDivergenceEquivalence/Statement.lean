/-
Collatz/G2Divergence/L4931_OriginalCompletionDivergenceEquivalence/Statement.lean
-- the statement of claim L4931 (original completion is equivalent to positive
ternary divergence).

Wiki claim: wiki/theory/g2_divergence/L4931_original_completion_divergence_equivalence.
Statement field: For a positive ordinary ternary shortcut trajectory x_s, put
Y_s=x_s+1 and Q_s=3^(number of odd steps before s)/2^s.
Then sup_s Y_s/Q_s is finite if and only if x_s tends to infinity,
equivalently if and only if no trajectory state repeats.
For a second divergent positive trajectory with coordinate X_t and
homogeneous gain P_t, retain a positive original affine slope a0 and
exactly transport it to a=a0 Q_s/P_t. At cofinal input and source
clocks, with rho=(Y_s-aX_t)/(aX_t), bounded rho above is equivalent
to divergence of the same original source x_s. The implication from
nonrepetition uses the finite ordinary-integer reciprocal theorem L6000.
No cofinal complete-depth condition and no original source supplier is asserted.

Rendering notes:

* "Positive ordinary ternary shortcut trajectory" is `x : ℕ → ℕ` with
  `IsTrajectory x`: every `x s` is positive and `x (s + 1) = collatzT (x s)`
  (the corpus shortcut map `T`).
* `oddBefore x s` counts the odd steps `i < s` (`x i % 2 = 1`); `gain x s` is
  `Q_s = 3 ^ oddBefore / 2 ^ s` in `ℝ`; `coord x s` is `Y_s = x_s + 1` in `ℝ`;
  `completion x s` is `Y_s / Q_s`. "sup finite" is `BddAbove` of the range
  of `completion x`. "Tends to infinity" is `Tendsto x atTop atTop`, and "no
  trajectory state repeats" is `Function.Injective x` (distinct times carry
  distinct states `x_s`).
* The second trajectory `y` has coordinate `X_t = coord y t` and homogeneous
  gain `P_t = gain y t`, defined from time 0 by the same formulas as for `x`
  (the proof's cuts at time 0). Its divergence is `Tendsto y atTop atTop`.
  The original affine slope `a0` is any real with `0 < a0`; the transported
  slope is `slope a0 x y s t = a0 * Q_s / P_t`, and `rho` is `relCarry`.
* "Cofinal input and source clocks" is a family of comparisons `k ↦ (s k, t k)`
  with both clocks cofinal, i.e. unbounded (`Cofinal`); this covers every
  family with both clocks tending to infinity. "Bounded rho above" is `BddAbove`
  of the range of `k ↦ rho` along the family. The family `s` and `t` is
  arbitrary otherwise, so the clocks may differ.
* The sentences "No cofinal complete-depth condition and no original source
  supplier is asserted" are negative: they assert nothing and so add no
  clause. Divergence of the source `x` alone, not of the input, is the right
  side of the second equivalence.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L4931

open Filter

/-- "positive ordinary ternary shortcut trajectory x_s": positive integers
with `x_(s+1) = T(x_s)`. -/
def IsTrajectory (x : ℕ → ℕ) : Prop :=
  (∀ s, 0 < x s) ∧ ∀ s, x (s + 1) = collatzT (x s)

/-- "the number of odd steps before s". -/
def oddBefore (x : ℕ → ℕ) (s : ℕ) : ℕ :=
  ((Finset.range s).filter (fun i => x i % 2 = 1)).card

/-- The homogeneous gain `Q_s = 3^(number of odd steps before s)/2^s`. -/
noncomputable def gain (x : ℕ → ℕ) (s : ℕ) : ℝ :=
  (3 : ℝ) ^ oddBefore x s / 2 ^ s

/-- The coordinate `Y_s = x_s + 1`. -/
noncomputable def coord (x : ℕ → ℕ) (s : ℕ) : ℝ :=
  (x s : ℝ) + 1

/-- The completion `Y_s / Q_s`. -/
noncomputable def completion (x : ℕ → ℕ) (s : ℕ) : ℝ :=
  coord x s / gain x s

/-- The exactly transported affine slope `a = a0 Q_s / P_t`, for the source
`x` at its clock `s` and the input `y` at its clock `t`. -/
noncomputable def slope (a0 : ℝ) (x y : ℕ → ℕ) (s t : ℕ) : ℝ :=
  a0 * gain x s / gain y t

/-- The relative carry `rho = (Y_s - a X_t) / (a X_t)`. -/
noncomputable def relCarry (a0 : ℝ) (x y : ℕ → ℕ) (s t : ℕ) : ℝ :=
  (coord x s - slope a0 x y s t * coord y t) / (slope a0 x y s t * coord y t)

/-- A clock family is cofinal: unbounded. -/
def Cofinal (s : ℕ → ℕ) : Prop :=
  ∀ N, ∃ k, N ≤ s k

/-- The claim: the three-way equivalence on one trajectory, and the coupled
criterion for a divergent second trajectory. -/
def statement : Prop :=
  (∀ x : ℕ → ℕ, IsTrajectory x →
      (BddAbove (Set.range (completion x)) ↔ Tendsto x atTop atTop) ∧
        (Tendsto x atTop atTop ↔ Function.Injective x)) ∧
    ∀ x y : ℕ → ℕ, IsTrajectory x → IsTrajectory y → Tendsto y atTop atTop →
      ∀ a0 : ℝ, 0 < a0 → ∀ s t : ℕ → ℕ, Cofinal s → Cofinal t →
        (BddAbove (Set.range (fun k => relCarry a0 x y (s k) (t k))) ↔
          Tendsto x atTop atTop)

end Collatz.L4931
