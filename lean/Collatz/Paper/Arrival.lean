import Collatz.Paper.Common
import Collatz.Paper.Orbit

/-!
# The first visit at an exact time

These definitions state the shortcut arrival law and its phase criterion
without proofs. The correction measure counts all first visits, including
time zero. Conditioning selects starts by their first visit alone.
-/

namespace Collatz.Paper.Arrival

open Filter MeasureTheory Topology

/-- The correction when the first visit of `x` to `y` occurs at time `H`. -/
noncomputable def correction (x y H : ℕ) : ℝ :=
  (x : ℝ) * (3 : ℝ) ^ oddSteps x H / ((2 : ℝ) ^ H * y)

/-- Weak convergence against bounded continuous tests. Each visitor has
weight `1 / X` and a miss contributes zero to every test. -/
def CorrectionLaw (y : ℕ) (μ : Measure ℝ) : Prop :=
  IsFiniteMeasure μ ∧ ∀ f : BoundedContinuousFunction ℝ ℝ,
    let value (x : ℕ) : ℝ :=
      match Orbit.firstTime {y} x with
      | some H => f (correction x y H)
      | none => 0
    HasMean value (∫ u, f u ∂μ)

/-- Local dimension one almost everywhere for a finite measure on the line. -/
def ExactDimensionOne (μ : Measure ℝ) : Prop :=
  ∀ᵐ u ∂μ,
    (∀ r : ℝ, 0 < r → 0 < μ.real (Set.Icc (u - r) (u + r))) ∧
    Tendsto (fun r : ℝ => Real.log (μ.real (Set.Icc (u - r) (u + r))) / Real.log r)
      (𝓝[>] 0) (𝓝 1)

/-- The null closure includes the corrections of all individual visitors. -/
def CorrectionProperties (y : ℕ) (μ : Measure ℝ) : Prop :=
  let K := closure {u : ℝ | ∃ x H : ℕ, FirstVisit x y H ∧ correction x y H = u}
  0 < μ.real Set.univ ∧ HasDensity (P y) (μ.real Set.univ) ∧
    NullSingletonClass μ ∧ IsCompact μ.support ∧ μ.support ⊆ Set.Ioc 0 1 ∧
    volume K = 0 ∧ ExactDimensionOne μ

/-- For positive `p`, reduce the exponent to the interval `[0, p)`. -/
noncomputable def profileWeight (p z u : ℝ) : ℝ :=
  let w := z + log2 u
  (2 : ℝ) ^ (w - p * (⌊w / p⌋ : ℝ))

/-- The profile for period `p`, normalized by the visitor density. -/
noncomputable def profile (μ : Measure ℝ) (p z : ℝ) : ℝ :=
  p * Real.log 2 / ((2 : ℝ) ^ p - 1) * (∫ u, profileWeight p z u ∂μ) / μ.real Set.univ

/-- Mean, least positive period and total variation for the shortcut clock. -/
def ProfileProperties (μ : Measure ℝ) : Prop :=
  let Ω := profile μ theta
  (∀ z : ℝ, Integrable (profileWeight theta z) μ ∧ 0 < Ω z) ∧
    Continuous Ω ∧ (∃ z w : ℝ, Ω z ≠ Ω w) ∧
    (∫ z in (0 : ℝ)..theta, Ω z) = theta ∧
    IsLeast {p : ℝ | 0 < p ∧ Function.Periodic Ω p} theta ∧
    eVariationOn Ω (Set.Icc 0 theta) = ENNReal.ofReal (2 * Real.log 3)

/-- The scale at logarithmic height `v = log₂(X / y)`. -/
noncomputable def dateScale (v : ℝ) : ℝ :=
  sigma * Real.sqrt (v / gamma)

/-- One error function satisfies both estimates over all nonnegative dates. -/
def DateEstimate (y : ℕ) (d : ℝ) (Ω : ℝ → ℝ) : Prop :=
  ∃ r : ℝ → ℕ → ℝ,
    (∀ᶠ X : ℝ in atTop,
      let v := log2 (X / y)
      let b := dateScale v
      0 < b ∧ Summable (fun H : ℕ => |r X H|) ∧
        BddAbove (Set.range (fun H : ℕ => |r X H|)) ∧
        ∀ H : ℕ, prob (starts X) (fun x => FirstVisit x y H) =
          d / b * ProbabilityTheory.gaussianPDFReal 0 1 (((H : ℝ) - v / gamma) / b) *
            Ω ((H : ℝ) - v) + r X H) ∧
    Tendsto (fun X : ℝ => Real.sqrt (log2 (X / y)) * (⨆ H : ℕ, |r X H|) +
      ∑' H : ℕ, |r X H|) atTop (𝓝 0)

/-- All the selected dates lie in one fixed central window as the cutoff grows. -/
def CentralDates (y : ℕ) (X : ℕ → ℝ) (I : ℕ → Finset ℕ) : Prop :=
  Tendsto X atTop atTop ∧ ∃ M : ℝ, 0 < M ∧ ∀ᶠ n : ℕ in atTop,
    let v := log2 (X n / y)
    ∀ H ∈ I n, |(H : ℝ) - v / gamma| ≤ M * dateScale v

/-- The phase converges on the circle of circumference `theta`. -/
def PhaseLimit (y : ℕ) (X : ℕ → ℝ) (H : ℕ → ℕ) (s : ℝ) : Prop :=
  Tendsto (fun n : ℕ => (↑((H n : ℝ) - log2 (X n / y)) : AddCircle theta))
    atTop (𝓝 (s : AddCircle theta))

open scoped Classical in
/-- Starts whose first visit occurs on one of the selected dates. -/
noncomputable def selected (y : ℕ) (X : ℝ) (I : Finset ℕ) : Finset ℕ :=
  (starts X).filter fun x => ∃ H ∈ I, FirstVisit x y H

/-- The conditional law of the rescaled start is eventually defined and
converges weakly to the probability `ν`. -/
def ConditionalLimit (y : ℕ) (X : ℕ → ℝ) (I : ℕ → Finset ℕ) (ν : Measure ℝ) : Prop :=
  IsProbabilityMeasure ν ∧ (∀ᶠ n : ℕ in atTop, (selected y (X n) (I n)).Nonempty) ∧
    ∀ f : BoundedContinuousFunction ℝ ℝ,
      Tendsto (fun n : ℕ =>
        let S := selected y (X n) (I n)
        (∑ x ∈ S, f ((x : ℝ) / X n)) / S.card) atTop (𝓝 (∫ u, f u ∂ν))

/-- Each phase gives a singular continuous law with the stated distribution
function and scaling identity, common to all sequences with that phase limit. -/
def SingleDate (y : ℕ) (Ω : ℝ → ℝ) : Prop :=
  ∀ s : ℝ, ∃ ν : Measure ℝ, IsProbabilityMeasure ν ∧ ν.support ⊆ Set.Icc 0 1 ∧
    NullSingletonClass ν ∧ ν.MutuallySingular volume ∧ ExactDimensionOne ν ∧
    (∀ a : ℝ, 0 < a → a ≤ 1 →
      ν.real (Set.Iic a) = a * Ω (s - log2 a) / Ω s ∧
      ν.real (Set.Iic (a / 3)) = ν.real (Set.Iic a) / 3) ∧
    ∀ (X : ℕ → ℝ) (H : ℕ → ℕ), CentralDates y X (fun n => {H n}) →
      PhaseLimit y X H s → ConditionalLimit y X (fun n => {H n}) ν

/-- Consecutive intervals of central dates of growing length give the uniform law. -/
def GrowingIntervals (y : ℕ) : Prop :=
  ∀ (X : ℕ → ℝ) (H L : ℕ → ℕ),
    let I (n : ℕ) := Finset.Ico (H n) (H n + L n)
    CentralDates y X I → Tendsto L atTop atTop →
      ConditionalLimit y X I (volume.restrict (Set.Icc (0 : ℝ) 1))

/-- The first visit at an exact shortcut time, for each fixed target prime to three. -/
def ExactDateLaw : Prop :=
  ∀ y : ℕ, U3 y → ∃ μ : Measure ℝ, CorrectionLaw y μ ∧ CorrectionProperties y μ ∧
    ProfileProperties μ ∧ DateEstimate y (μ.real Set.univ) (profile μ theta) ∧
    SingleDate y (profile μ theta) ∧ GrowingIntervals y

/-- A sequence of central dates has a conditional limit exactly when its
phase converges modulo the least period. -/
def PhaseCriterion : Prop :=
  ∀ (y : ℕ) (X : ℕ → ℝ) (H : ℕ → ℕ), U3 y → CentralDates y X (fun n => {H n}) →
    ((∃ ν : Measure ℝ, ConditionalLimit y X (fun n => {H n}) ν) ↔
      ∃ s : ℝ, PhaseLimit y X H s)

end Collatz.Paper.Arrival
