import Collatz.Paper.Common
import Collatz.Paper.Duration

/-!
# First visits and inverse masses

These definitions state Theorem O without proofs. Depth counts odd returns.
Every positive odd start is allowed. Only the first experiment excludes
earlier visits to the target.
-/

namespace Collatz.Paper.Mass

open Filter MeasureTheory Topology
open scoped ENNReal

/-- All positive odd starts at `y` after `n` returns, including multiples of three. -/
def oddSources (y n : ℕ) : Set ℕ :=
  {x | 1 ≤ x ∧ Odd x ∧ syracuse^[n] x = y}

/-- First visits to `y` at odd depth `n`, allowing depth zero. -/
def firstSources (y n : ℕ) : Set ℕ :=
  {x | x ∈ oddSources y n ∧ ∀ i < n, syracuse^[i] x ≠ y}

/-- Each first visitor contributes its reciprocal weight at the inverse multiplier. -/
noncomputable def firstMeasure (y n : ℕ) : Measure ℝ :=
  Measure.sum fun x : firstSources y n =>
    (x.val : ℝ≥0∞)⁻¹ • Measure.dirac ((Duration.multiplier x.val n)⁻¹)

/-- One error bound for all intervals, with either convention at each endpoint. -/
def IntervalBound (y n : ℕ) (μ : Measure ℝ) (ε : ℝ) : Prop :=
  ∀ J : Set ℝ, J.OrdConnected →
    |(firstMeasure y n).real J - gamma * Real.log 2 * μ.real J| < ε

/-- The supports of the finite measures converge at a fixed unit target. -/
def SupportLimit (y : ℕ) (μ : Measure ℝ) : Prop :=
  μ.support.Nonempty ∧ IsCompact μ.support ∧
    (∀ n : ℕ, IsFiniteMeasure (firstMeasure y n) ∧
      (firstMeasure y n).support.Nonempty ∧ IsCompact (firstMeasure y n).support) ∧
    Tendsto (fun n : ℕ => Metric.hausdorffDist (firstMeasure y n).support μ.support)
      atTop (𝓝 0)

/-- O(1). The same correction measures occur in both interval limits.
Only the interval bound in the equivalence is uniform in the target. -/
def FirstVisits : Prop :=
  ∃ μ : ℕ → Measure ℝ,
    (∀ y : ℕ, IsUnit3 y → Arrival.CorrectionLaw y (μ y) ∧ SupportLimit y (μ y) ∧
      ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, IntervalBound y n (μ y) ε) ∧
    ((∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∀ y : ℕ, IsUnit3 y →
      IntervalBound y n (μ y) ε) ↔ ¬ ∃ x : ℕ, Segments.Escaping x)

/-! ## All visits above one -/

/-- The odd sites above one index the vectors of inverse masses. -/
abbrev Site := {y : ℕ // Odd y ∧ 1 < y}

/-- The positive base of the complex power for a path from `x` to `y`. -/
noncomputable def powerBase (x y n : ℕ) : ℝ :=
  (3 : ℝ) ^ n * x / ((2 : ℝ) ^ Duration.clock x n * y)

/-- The contribution of one start, with its phase at real frequency `t`. -/
noncomputable def sourceTerm (n : ℕ) (t : ℝ) (y : Site) (x : oddSources y.val n) : ℂ :=
  (x.val : ℂ)⁻¹ * (powerBase x.val y.val n : ℂ) ^ (Complex.I * (t : ℂ))

/-- The bases are positive and every complex series converges absolutely. -/
def MassSeries : Prop :=
  ∀ (n : ℕ) (y : Site),
    (∀ x ∈ oddSources y.val n, 0 < powerBase x y.val n) ∧
    ∀ t : ℝ, Summable (sourceTerm n t y)

/-- The mass at one site at depth `n`, including repeated visits. -/
noncomputable def inverseMass (n : ℕ) (t : ℝ) (y : Site) : ℂ :=
  ∑' x : oddSources y.val n, sourceTerm n t y x

/-- The change in the vector after one more odd return. -/
noncomputable def difference (n : ℕ) (t : ℝ) (y : Site) : ℂ :=
  inverseMass (n + 1) t y - inverseMass n t y

/-- Counting measure gives the sequence norm, including the supremum at infinity. -/
noncomputable def differenceNorm (p : ℝ≥0∞) (n : ℕ) (t : ℝ) : ℝ :=
  lpNorm (difference n t) p Measure.count

/-- The limiting norm shared by O(2) and O(3). -/
noncomputable def D (p : ℝ≥0∞) (t : ℝ) : ℝ :=
  limUnder atTop (fun n : ℕ => differenceNorm p n t)

/-- The norms are finite and converge locally uniformly in real frequency. -/
def NormConvergence (p : ℝ≥0∞) : Prop :=
  (∀ (n : ℕ) (t : ℝ), MemLp (difference n t) p Measure.count) ∧
    TendstoLocallyUniformly (differenceNorm p) (D p) atTop

/-- O(2). The supremum norm at zero frequency tests universal visitation. -/
def NormLimit : Prop :=
  MassSeries ∧ (∀ p : ℝ≥0∞, 1 < p → NormConvergence p) ∧
    (CollatzConjectureT ↔ D ⊤ 0 = 0)

/-! ## Frequency means -/

/-- The squared norm multiplied by the character at frequency `-ξ`. -/
noncomputable def integrand (f : ℝ → ℝ) (ξ t : ℝ) : ℂ :=
  Complex.exp (-Complex.I * (t : ℂ) * (ξ : ℂ)) * (f t : ℂ) ^ 2

/-- The complex mean over the interval from zero to a positive `R`. -/
noncomputable def frequencyMean (f : ℝ → ℝ) (ξ R : ℝ) : ℂ :=
  (∫ t in (0 : ℝ)..R, integrand f ξ t) / (R : ℂ)

/-- Both means converge to the same real coefficient. The second limit
allows independent growth of the depth and the averaging length. -/
def MeanLimits (ξ b : ℝ) : Prop :=
  (∀ R : ℝ, 0 < R →
    IntervalIntegrable (integrand (D 2) ξ) volume 0 R ∧
    ∀ n : ℕ, IntervalIntegrable (integrand (differenceNorm 2 n) ξ) volume 0 R) ∧
  Tendsto (frequencyMean (D 2) ξ) atTop (𝓝 (b : ℂ)) ∧
  Tendsto (fun z : ℕ × ℝ => frequencyMean (differenceNorm 2 z.1) ξ z.2)
    ((atTop : Filter ℕ) ×ˢ (atTop : Filter ℝ)) (𝓝 (b : ℂ))

/-- Each unit above one admits a choice of `b`. Every such choice separates
the two possible outcomes for the start `v`. -/
def Separation (B : ℝ → ℝ) : Prop :=
  ∀ v : ℕ, IsUnit3 v → 1 < v →
    let u (b : ℕ) : ℕ := 4 ^ b * v + (4 ^ b - 1) / 3
    let allowed (b : ℕ) : Prop := 1 ≤ b ∧ Nat.Coprime (u b) (3 * v)
    (∃ b : ℕ, allowed b) ∧ ∀ b : ℕ, allowed b →
      let ξ := Real.log ((u b : ℝ) / v) - 2 * (b : ℝ) * Real.log 2
      let value := (u b : ℝ) * v * B ξ
      (ReachesOne collatzT v → value < 1 / 2) ∧
      (¬ ReachesOne collatzT v → (7 / 6 : ℝ) < value)

/-- O(3). The nonzero coefficients have bounded frequencies exactly when
the only positive shortcut cycle is `1, 2`. -/
def FrequencyTest : Prop :=
  MassSeries ∧ NormConvergence 2 ∧ ∃ B : ℝ → ℝ,
    (∀ ξ : ℝ, MeanLimits ξ (B ξ)) ∧
    (Bornology.IsBounded {ξ : ℝ | B ξ ≠ 0} ↔ Duration.cycleMinima = {1}) ∧
    Separation B

end Collatz.Paper.Mass
