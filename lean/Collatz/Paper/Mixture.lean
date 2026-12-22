import Collatz.Paper.Common
import Collatz.Paper.Arrival

/-!
# Distinguishing phases and clocks

These definitions state the phase mixture theorem without proof. The weights
mix the probability laws of the rescaled start after conditioning on a date.
-/

namespace Collatz.Paper.Mixture

open MeasureTheory

/-- A clock charges coprime nonnegative costs for even and odd departures. -/
def ClockPeriod (p : ℝ) : Prop :=
  ∃ a b : ℕ, Nat.Coprime a b ∧ p = (b : ℝ) + (a : ℝ) * (theta - 1)

/-- The distribution function at each phase in one period of the clock. -/
def PhaseLaws (μ : Measure ℝ) (F : ℝ → ℝ → Measure ℝ) : Prop :=
  ∀ p : ℝ, ClockPeriod p →
    let Ω := Arrival.profile μ p
    0 < p ∧ (∀ z : ℝ, Integrable (Arrival.profileWeight p z) μ ∧ 0 < Ω z) ∧
      ∀ z ∈ Set.Ico 0 p, IsProbabilityMeasure (F p z) ∧ F p z (Set.Ioc 0 1) = 1 ∧
        ∀ c ∈ Set.Ioc (0 : ℝ) 1, (F p z).real (Set.Iic c) = c * Ω (z - log2 c) / Ω z

/-- Each pair carries its total mass, with phase in the interval `[0, p)`. -/
def MixingLaw (w : Law (ℝ × ℝ)) : Prop :=
  IsLaw w ∧ (Function.support w).Countable ∧
    ∀ q ∈ Function.support w, ClockPeriod q.1 ∧ q.2 ∈ Set.Ico 0 q.1

/-- Summability with weight `2^p / p^σ` at period `p`. -/
def FiniteMoment (w : Law (ℝ × ℝ)) (σ : ℝ) : Prop :=
  Summable (fun q : ℝ × ℝ => (2 : ℝ) ^ q.1 / q.1 ^ σ * w q)

/-- The mixture of the conditional laws with weights `w`. -/
noncomputable def mixture (F : ℝ → ℝ → Measure ℝ) (w : Law (ℝ × ℝ)) : Measure ℝ :=
  Measure.sum fun q : ℝ × ℝ => ENNReal.ofReal (w q) • F q.1 q.2

/-- Singular phases at one clock, identification at exponent one and a
single pair of mixtures on disjoint clocks for every larger exponent. -/
def PhaseMixtures : Prop :=
  ∀ y : ℕ, U3 y → ∃ (μ : Measure ℝ) (F : ℝ → ℝ → Measure ℝ),
    Arrival.CorrectionLaw y μ ∧ 0 < μ.real Set.univ ∧ HasDensity (P y) (μ.real Set.univ) ∧
    PhaseLaws μ F ∧
    (∀ p : ℝ, ClockPeriod p → ∀ z ∈ Set.Ico 0 p, ∀ z' ∈ Set.Ico 0 p, z ≠ z' →
      (F p z).MutuallySingular (F p z')) ∧
    (∀ w w' : Law (ℝ × ℝ), MixingLaw w → MixingLaw w' →
      FiniteMoment w 1 → mixture F w = mixture F w' → w = w') ∧
    ∃ w w' : Law (ℝ × ℝ), MixingLaw w ∧ MixingLaw w' ∧
      Disjoint (Prod.fst '' Function.support w) (Prod.fst '' Function.support w') ∧
      mixture F w = mixture F w' ∧
      ∀ σ : ℝ, 1 < σ → FiniteMoment w σ ∧ FiniteMoment w' σ

end Collatz.Paper.Mixture
