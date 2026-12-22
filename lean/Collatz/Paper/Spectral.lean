import Collatz.Paper.Common

/-!
# The Walsh spectral sample

Theorem D(5) gives a weak limit for the sampled positions and the component
law of that limit. This file states the result and contains no proof.
-/

namespace Collatz.Paper.Spectral

open Filter MeasureTheory Topology
open scoped NNReal

/-- The Walsh character reads position zero as the least significant bit. -/
noncomputable def character (A : Finset ℕ) (x : ℕ) : ℝ :=
  (-1 : ℝ) ^ (∑ i ∈ A, x / 2 ^ i % 2)

/-- The Walsh coefficient on the uniform cube of integers in `[0, 2^n)`. -/
noncomputable def walsh (f : ℕ → ℝ) (n : ℕ) (A : Finset ℕ) : ℝ :=
  (∑ x ∈ Finset.range (2 ^ n), f x * character A x) / (2 : ℝ) ^ n

/-- All nonempty subsets of the first `n` positions. -/
def masks (n : ℕ) : Finset (Finset ℕ) :=
  (Finset.range n).powerset.erase ∅

/-- The total squared weight of the nonconstant characters. -/
noncomputable def normalizer (f : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ A ∈ masks n, walsh f n A ^ 2

/-- The position set associated to a mask at scale `n`. -/
noncomputable def positions (n : ℕ) (A : Finset ℕ) : Set ℝ :=
  (fun i : ℕ => (i : ℝ) / n) '' (A : Set ℕ)

/-- Expectation of a test on the sampled set when the normalizer is positive. -/
noncomputable def sampleMean (f : ℕ → ℝ) (g : Set ℝ → ℝ) (n : ℕ) : ℝ :=
  (∑ A ∈ masks n, walsh f n A ^ 2 * g (positions n A)) / normalizer f n

/-- Each zero in the closed time interval contributes a closed interval. -/
def limitSet {Ω : Type} (W : ℝ≥0 → Ω → ℝ) (ω : Ω) : Set ℝ :=
  {x | ∃ s : ℝ≥0, s ≤ 1 ∧ W s ω = 0 ∧
    x ∈ Set.Icc (1 - (s : ℝ)) (min 1 ((1 - (s : ℝ)) / gamma))}

/-- Continuity in Hausdorff distance on nonempty compact subsets of `[0, 1]`. -/
def IsHausdorffTest (g : Set ℝ → ℝ) : Prop :=
  ContinuousOn (fun K : TopologicalSpace.NonemptyCompacts ℝ => g (K : Set ℝ))
    {K | (K : Set ℝ) ⊆ Set.Icc 0 1}

/-- The sample is defined eventually and converges in law to `K`. -/
def HausdorffLaw {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) (K : Ω → Set ℝ) : Prop :=
  (∀ᵐ ω ∂μ, (K ω).Nonempty ∧ IsCompact (K ω) ∧ K ω ⊆ Set.Icc 0 1) ∧
    ∀ (f : ℕ → ℝ) (m m₂ : ℝ), IsMark f → HasMean f m →
      HasMean (fun x => f x ^ 2) m₂ → 0 < m₂ - m ^ 2 →
      (∀ᶠ n : ℕ in atTop, 0 < normalizer f n) ∧
        ∀ g : Set ℝ → ℝ, IsHausdorffTest g →
          Integrable (fun ω => g (K ω)) μ ∧
          Tendsto (sampleMean f g) atTop (𝓝 (∫ ω, g (K ω) ∂μ))

/-- Number of connected components, with infinity allowed. -/
noncomputable def componentCount (K : Set ℝ) : ℕ∞ :=
  ENat.card (ConnectedComponents K)

/-- The limit has finitely many components almost surely, with a geometric law. -/
def ComponentLaw {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) (K : Ω → Set ℝ) : Prop :=
  (∀ᵐ ω ∂μ, componentCount (K ω) < ⊤) ∧
    ∀ j : ℕ, 1 ≤ j →
      let E := {ω | componentCount (K ω) = (j : ℕ∞)}
      let p := Real.sqrt (1 - gamma)
      NullMeasurableSet E μ ∧ μ.real E = p * (1 - p) ^ (j - 1)

/-- Theorem D(5). The same Brownian zero set determines both laws. -/
def SpectralSample : Prop :=
  ∀ (Ω : Type) [MeasurableSpace Ω] (μ : Measure Ω) (W : ℝ≥0 → Ω → ℝ),
    IsProbabilityMeasure μ → ProbabilityTheory.IsBrownianReal W μ →
      HausdorffLaw μ (limitSet W) ∧ ComponentLaw μ (limitSet W)

end Collatz.Paper.Spectral
