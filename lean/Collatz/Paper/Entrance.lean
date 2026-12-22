import Collatz.Paper.Common
import Collatz.Paper.Orbit

/-!
# First entrance into an interval

These definitions state the entrance rate and the criterion for a uniform
power bound without proofs. The first site can occur at time zero. A miss
contributes its own atom to the total variation distance.
-/

namespace Collatz.Paper.Entrance

open Filter

/-- First site in `F` for a uniform start through the real endpoint `R * 2^h`. -/
noncomputable def entranceLaw (F : Finset ℕ) (R : ℕ+) (h : ℝ) : Law (Option ℕ) :=
  fun z => prob (starts ((R : ℝ) * (2 : ℝ) ^ h)) (fun x => Orbit.firstSite F x = z)

/-- Half the sum of the absolute differences on `F` and `none`. -/
noncomputable def entranceError (μ : Finset ℕ → Law (Option ℕ)) (F : Finset ℕ)
    (R : ℕ+) (h : ℝ) : ℝ :=
  let α := entranceLaw F R h
  (|α none - μ F none| + ∑ y ∈ F, |α (some y) - μ F (some y)|) / 2

/-- For an initial interval the cutoff also sets the sampling scale. -/
noncomputable def intervalError (μ : Finset ℕ → Law (Option ℕ)) (h : ℝ) (R : ℕ+) : ℝ :=
  entranceError μ (Finset.Icc 1 (R : ℕ)) R h

/-- Each fixed target set has its own limiting probability law. At each
height the supremum defining `Δ` runs over all positive integer cutoffs. -/
def IsUniformError (μ : Finset ℕ → Law (Option ℕ)) (Δ : ℝ → ℝ) : Prop :=
  (∀ F : Finset ℕ, 0 ∉ F →
    HasLaw (Orbit.firstSite F) (μ F) ∧ ∀ y : ℕ, y ∉ F → μ F (some y) = 0) ∧
  ∀ h : ℝ, 1 ≤ h → IsLUB (Set.range (intervalError μ h)) (Δ h)

/-- Distance from `k * θ` to the nearest integer. -/
noncomputable def rotationGap (k : ℕ+) : ℝ :=
  let u := (k : ℝ) * theta
  |u - round u|

/-- The summand of `D(h)^2` at positive frequency `k`. -/
noncomputable def seriesTerm (h : ℝ) (k : ℕ+) : ℝ :=
  Real.exp (-(Real.pi ^ 2 * h * rotationGap k ^ 2) / gamma ^ 3) / (k : ℝ) ^ 2

/-- The lower bound uses the limit inferior as the interval grows.
The same upper constant works for arbitrary sets of at most `R` sites. -/
def EntranceRate : Prop :=
  ∃ (μ : Finset ℕ → Law (Option ℕ)) (Δ : ℝ → ℝ) (c C : ℝ),
    IsUniformError μ Δ ∧ 0 < c ∧ 0 < C ∧
    ∀ h : ℝ, 1 ≤ h →
      let D := Real.sqrt (∑' k : ℕ+, seriesTerm h k)
      let m := liminf (intervalError μ h) atTop
      Summable (seriesTerm h) ∧ 0 < D ∧
      c * D ≤ m ∧ m ≤ Δ h ∧ Δ h ≤ C * D ∧
      ∀ (R : ℕ+) (F : Finset ℕ), 0 ∉ F → F.card ≤ (R : ℕ) →
        entranceError μ F R h ≤ C * D

/-- The constant in the power criterion may depend on `τ`. The two
explicit powers have absolute constants. -/
def PowerCriterion : Prop :=
  ∃ (μ : Finset ℕ → Law (Option ℕ)) (Δ : ℝ → ℝ), IsUniformError μ Δ ∧
    (∀ τ : ℝ, 1 ≤ τ → ∃ d : ℝ,
      IsGLB (Set.range fun k : ℕ+ => (k : ℝ) ^ τ * rotationGap k) d ∧
      ((∃ C : ℝ, 0 < C ∧ ∀ h : ℝ, 1 ≤ h → Δ h ≤ C * h ^ (-1 / (2 * τ))) ↔ 0 < d)) ∧
    ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ h : ℝ, 1 ≤ h →
      c * h ^ (-1 / 2 : ℝ) ≤ Δ h ∧ Δ h ≤ C * h ^ (-25 / 206 : ℝ)

end Collatz.Paper.Entrance
