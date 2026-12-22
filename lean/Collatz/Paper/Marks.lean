import Collatz.Paper.Common

/-!
# Marks at related starts

Statements of Theorem D(1), (2), (4) and (6). This file contains no proofs.
Each vector law refers to the whole tuple at a single start.
-/

namespace Collatz.Paper.Marks

open Filter MeasureTheory Topology
open scoped NNReal

/-- Every coordinate of the vector is a mark. -/
def IsMarkVector {k : ℕ} (f : ℕ → Fin k → ℝ) : Prop :=
  ∀ i : Fin k, IsMark (fun x => f x i)

/-- The natural mean and variance of a mark. -/
def HasMeanVariance (f : ℕ → ℝ) (d v : ℝ) : Prop :=
  HasMean f d ∧ HasMean (fun x => f x ^ 2) (v + d ^ 2)

open scoped Classical in
/-- The law of a common draw with probability `w` and two independent draws otherwise. -/
noncomputable def mixture {α : Type} (μ : Law α) (w : ℝ) : Law (α × α) :=
  fun z => w * (if z.1 = z.2 then μ z.1 else 0) + (1 - w) * μ z.1 * μ z.2

/-- Uniform average on a finite nonempty set of integers. -/
noncomputable def uniformMean (A : Finset ℕ) (f : ℕ → ℝ) : ℝ :=
  (∑ x ∈ A, f x) / A.card

/-- Draw `x` uniformly from `A`, then `y` uniformly from `B x`.
Compare the resulting pair with the mixture on every event. -/
def PairApprox {α : Type} (f : ℕ → α) (μ : Law α) (A : Finset ℕ)
    (B : ℕ → Finset ℕ) (w ε : ℝ) : Prop :=
  ∀ S : Set (α × α),
    |uniformMean A (fun x => prob (B x) (fun y => (f x, f y) ∈ S)) - mass (mixture μ w) S| < ε

/-! ## D(1). Erased digits -/

/-- A finite family of half-open intervals of positive length in the unit interval. -/
def ValidIntervals (E : Finset (ℝ × ℝ)) : Prop :=
  ∀ I ∈ E, 0 ≤ I.1 ∧ I.1 < I.2 ∧ I.2 ≤ 1

/-- Digit positions start at zero at the low end. -/
def Erased (E : Finset (ℝ × ℝ)) (n i : ℕ) : Prop :=
  ∃ I ∈ E, ⌊I.1 * n⌋₊ ≤ i ∧ i < ⌊I.2 * n⌋₊

open scoped Classical in
/-- Uniform sampling here refreshes the erased bits independently. -/
noncomputable def refreshSet (E : Finset (ℝ × ℝ)) (n x : ℕ) : Finset ℕ :=
  (Finset.range (2 ^ n)).filter fun y =>
    ∀ i < n, ¬ Erased E n i → y.testBit i = x.testBit i

/-- Continuous real paths indexed by nonnegative time. -/
abbrev BrownianPath := C(ℝ≥0, ℝ)

/-- The coordinate process is standard Brownian motion from zero. -/
def IsWienerMeasure (P : Measure BrownianPath) : Prop :=
  IsProbabilityMeasure P ∧ ProbabilityTheory.IsBrownianReal (fun t (W : BrownianPath) => W t) P

/-- No Brownian zero at any time whose reversal belongs to an active interval. -/
noncomputable def psi (P : Measure BrownianPath) (E : Finset (ℝ × ℝ)) : ℝ :=
  P.real {W | ∀ s : ℝ≥0, s ≤ 1 →
    (∃ I ∈ E, gamma * I.1 < 1 - (s : ℝ) ∧ 1 - (s : ℝ) < I.2) → W s ≠ 0}

/-- The empty family and a single interval. -/
def ErasureWeights : Prop :=
  ∀ P : Measure BrownianPath, IsWienerMeasure P →
    psi P ∅ = 1 ∧
    ∀ a b : ℝ, 0 ≤ a → a < b → b ≤ 1 →
      psi P {(a, b)} = 2 / Real.pi * Real.arcsin (Real.sqrt ((1 - b) / (1 - gamma * a)))

/-- Joint law after erasing the positions specified by a fixed family of intervals. -/
def ErasurePairLaw : Prop :=
  ∀ (k : ℕ) (f : ℕ → Fin k → ℝ), IsMarkVector f →
    ∃ μ : Law (Fin k → ℝ), HasLaw f μ ∧
      ∀ P : Measure BrownianPath, IsWienerMeasure P →
      ∀ E : Finset (ℝ × ℝ), ValidIntervals E →
      ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop,
        PairApprox f μ (Finset.range (2 ^ n)) (refreshSet E n) (psi P E) ε

/-- Population variance of the means on consecutive equal blocks, starting at zero. -/
noncomputable def blockVariance (f : ℕ → ℝ) (n j : ℕ) : ℝ :=
  let L : ℕ := 2 ^ (n - j)
  let d := uniformMean (Finset.range (2 ^ n)) f
  uniformMean (Finset.range (2 ^ j)) fun i =>
    (uniformMean (Finset.range L) (fun x => f (i * L + x)) - d) ^ 2

/-- The arcsine profile holds uniformly from one block to singleton blocks. -/
def BlockVariances : Prop :=
  ∀ f : ℕ → ℝ, IsMark f →
    ∃ d v : ℝ, HasMeanVariance f d v ∧
      ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∀ j ≤ n,
        |blockVariance f n j - v * (2 / Real.pi) * Real.arcsin (Real.sqrt ((j : ℝ) / n))| < ε

/-- Theorem D(1), erased digits and block variances. -/
def ErasedDigits : Prop :=
  ErasureWeights ∧ ErasurePairLaw ∧ BlockVariances

/-! ## D(2) and D(4). Shifts and residues -/

/-- Integers of the half-open interval `[X, 2X)` for a real endpoint `X`. -/
noncomputable def interval (X : ℝ) : Finset ℕ :=
  Finset.Ico ⌈X⌉₊ ⌈2 * X⌉₊

/-- Theorem D(2), independence uniformly over macroscopic shifts. -/
def MacroscopicShifts : Prop :=
  ∀ (k : ℕ) (f : ℕ → Fin k → ℝ), IsMarkVector f →
    ∃ μ : Law (Fin k → ℝ), HasLaw f μ ∧
      ∀ a b : ℝ, 0 < a → a < b →
      ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop,
      ∀ h : ℕ, a * X ≤ h → (h : ℝ) ≤ b * X →
        PairApprox f μ (interval X) (fun x => {x + h}) 0 ε

/-- The entire residue class of `x` in the sample, including `x` itself. -/
noncomputable def residueClass (X : ℝ) (Q x : ℕ) : Finset ℕ :=
  (interval X).filter fun y => y % Q = x % Q

/-- Joint law after a uniform redraw in the observed class. -/
def ResiduePairLaw : Prop :=
  ∀ (k : ℕ) (f : ℕ → Fin k → ℝ), IsMarkVector f →
    ∃ μ : Law (Fin k → ℝ), HasLaw f μ ∧
      ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop, ∀ Q : ℕ, 1 ≤ Q →
        PairApprox f μ (interval X) (residueClass X Q) (min 1 ((Q : ℝ) / X)) ε

/-- Mean square deviation of the conditional mean from the natural mean. -/
def ResidueMeans : Prop :=
  ∀ f : ℕ → ℝ, IsMark f →
    ∃ d v : ℝ, HasMeanVariance f d v ∧
      ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop, ∀ Q : ℕ, 1 ≤ Q →
        |uniformMean (interval X) (fun x => (uniformMean (residueClass X Q x) f - d) ^ 2) -
          v * min 1 ((Q : ℝ) / X)| < ε

/-- Theorem D(4), residue classes uniformly over all positive moduli. -/
def Residues : Prop :=
  ResiduePairLaw ∧ ResidueMeans

/-! ## D(6). Geometric progressions -/

/-- The average at the first `N` selected indices, numbered from one. -/
noncomputable def geometricMean (f : ℕ → ℝ) (t q : ℝ) (k : ℕ → ℕ) (N : ℕ) : ℝ :=
  (∑ i ∈ Finset.Icc 1 N, f ⌊t * q ^ k i⌋₊) / N

/-- Almost sure convergence for each fixed mark and nonresonant ratio. -/
def NonresonantProgressions : Prop :=
  ∀ f : ℕ → ℝ, IsMark f →
    ∃ d : ℝ, HasMean f d ∧
      ∀ r s : ℚ, r + 2 * s ≠ 0 →
        let q := (2 : ℝ) ^ (r : ℝ) * (3 : ℝ) ^ (s : ℝ)
        1 < q → ∀ᵐ t : ℝ ∂volume.restrict (Set.Ioi 0),
          Tendsto (geometricMean f t q id) atTop (𝓝 d)

/-- Strictly increasing positive indices of linear growth, extended by `k 0 = 0`. -/
def SampleIndices (k : ℕ → ℕ) : Prop :=
  StrictMono k ∧ ∃ c : ℕ, ∀ i : ℕ, k i ≤ c * i

/-- At ratio `4/3` fix the lengths before taking a common full-measure set
for all nondegenerate binary marks and all allowed index sequences. -/
def SimultaneousSampling : Prop :=
  ∀ A : Set ℕ, 0 ∉ A → (∀ L : ℕ, ∃ N ∈ A, L ≤ N) →
    ∀ᵐ t : ℝ ∂volume.restrict (Set.Ioi 0),
    ∀ f : ℕ → ℝ, IsMark f → (∀ x : ℕ, f x = 0 ∨ f x = 1) →
    ∀ d : ℝ, HasMean f d → 0 < d → d < 1 →
    ∀ k : ℕ → ℕ, SampleIndices k →
      let B := geometricMean f t (4 / 3) k
      let lengths := (atTop : Filter ℕ) ⊓ Filter.principal A
      liminf B lengths = 0 ∧ limsup B lengths = 1

/-- Theorem D(6), convergence and simultaneous oscillation. -/
def GeometricProgressions : Prop :=
  NonresonantProgressions ∧ SimultaneousSampling

end Collatz.Paper.Marks
