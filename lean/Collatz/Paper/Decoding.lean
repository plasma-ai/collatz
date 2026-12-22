import Collatz.Paper.Arrival

/-!
# Reading a path backwards

These definitions state the singularity and recovery results without proofs.
The path starts at the target and runs backwards in shortcut time.
-/

namespace Collatz.Paper.Decoding

open Filter MeasureTheory Topology

/-- An inverse path visits distinct sites prime to three. -/
def InversePath (y : ℕ) (x : ℕ → ℕ) : Prop :=
  x 0 = y ∧ Function.Injective x ∧
    ∀ i : ℕ, U3 (x i) ∧ collatzT (x (i + 1)) = x i

/-- At all sufficiently large depths the mass at each site is its visitor
density divided by the visitor density `d` of the target. -/
def PathLaw (y : ℕ) (d : ℝ) (ν : Measure (ℕ → ℕ)) : Prop :=
  IsProbabilityMeasure ν ∧ (∀ᵐ x ∂ν, InversePath y x) ∧
    ∀ᶠ k : ℕ in atTop, ∀ u : ℕ, U3 u → FirstVisit u y k →
      ∃ b : ℝ, HasDensity (P u) b ∧ ν.real {x | x k = u} = b / d

/-- The limit has the normalized correction law. For each positive period
one Borel function recovers the entire path almost surely. -/
def Recovery (y : ℕ) (μ : Measure ℝ) (ν : Measure (ℕ → ℕ)) : Prop :=
  ∃ D : (ℕ → ℕ) → ℝ,
    (∀ᵐ x ∂ν, 0 < D x ∧
      Tendsto (fun k : ℕ => Arrival.correction (x k) y k) atTop (𝓝 (D x))) ∧
    ProbabilityTheory.HasLaw D ((μ Set.univ)⁻¹ • μ) ν ∧
    ∀ p : ℝ, 0 < p → ∃ decode : ℝ → ℕ → ℕ, Measurable decode ∧
      ∀ᵐ x ∂ν,
        let z := -log2 (D x)
        decode (z - p * (⌊z / p⌋ : ℝ)) = x

/-- Singularity under every nontrivial positive dilation and recovery
under the unique probability law with the specified eventual marginals. -/
def InverseReading : Prop :=
  ∀ y : ℕ, U3 y → ∃ μ : Measure ℝ, Arrival.CorrectionLaw y μ ∧
    let d := μ.real Set.univ
    0 < d ∧ HasDensity (P y) d ∧
      (∀ r : ℝ, 0 < r → r ≠ 1 → μ.MutuallySingular (μ.map (fun u : ℝ => r * u))) ∧
      ∃ ν : Measure (ℕ → ℕ), PathLaw y d ν ∧
        (∀ ν' : Measure (ℕ → ℕ), PathLaw y d ν' → ν' = ν) ∧
        Recovery y μ ν

end Collatz.Paper.Decoding
