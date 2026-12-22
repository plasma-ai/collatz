import Collatz.Paper.Common

/-!
# The law of a typical orbit

These definitions state Theorem A and its visitor corollary. This file contains
no proofs. The coordinates of the coupling are the start, the infinite sequence
of bits and the restart, in that order.
-/

namespace Collatz.Paper.Orbit

open Filter MeasureTheory Topology

/-- The first bit is `b 0`. Count the ones in the first `t` bits. -/
def ones (b : ℕ → Bool) (t : ℕ) : ℕ :=
  ∑ i ∈ Finset.range t, if b i then 1 else 0

/-- Height after `t` steps of the walk from `v`. -/
noncomputable def walkHeight (v : ℝ) (b : ℕ → Bool) (t : ℕ) : ℝ :=
  v - t + theta * ones b t

/-- The first time the walk is at or below the cutoff. -/
def FirstPassage (v r : ℝ) (b : ℕ → Bool) (t : ℕ) : Prop :=
  walkHeight v b t ≤ r ∧ ∀ i < t, r < walkHeight v b i

/-- The restart is uniform on every cylinder extending a stopping prefix.
These marginals hold before restricting to successful paths. -/
def CouplingLaw (X r : ℝ) (μ : Measure (ℕ × (ℕ → Bool) × ℕ)) : Prop :=
  IsProbabilityMeasure μ ∧
    (∀ a : ℕ, μ.real {p | p.1 = a} = prob (starts X) (fun x => x = a)) ∧
    (∀ (b : ℕ → Bool) (m : ℕ),
      μ.real {p | ∀ i < m, p.2.1 i = b i} = (1 / 2 : ℝ) ^ m) ∧
    (∀ᵐ p ∂μ, ∃ t : ℕ, FirstPassage (log2 X) r p.2.1 t) ∧
    ∀ (b : ℕ → Bool) (t m z : ℕ), FirstPassage (log2 X) r b t → t ≤ m →
      μ.real {p | (∀ i < m, p.2.1 i = b i) ∧ p.2.2 = z} =
        (1 / 2 : ℝ) ^ m * prob (starts ((2 : ℝ) ^ walkHeight (log2 X) b t)) (fun y => y = z)

/-- One event gives both equalities at all times after the delay. -/
def TailAgreement (v r c : ℝ) (p : ℕ × (ℕ → Bool) × ℕ) : Prop :=
  let (x, b, x') := p
  ∃ t : ℕ, FirstPassage v r b t ∧
    ∀ n : ℕ, (t : ℝ) + c * r ^ (1 / 8 : ℝ) ≤ n →
      collatzT^[n] x = collatzT^[n - t] x' ∧
      oddSteps x n = ones b t + oddSteps x' (n - t)

/-- A(1). The same coupling works for all error exponents. -/
def TheoremA1 : Prop :=
  ∃ (c : ℝ) (C : ℝ → ℝ), 0 < c ∧ (∀ A : ℝ, 0 < A → 0 < C A) ∧
    ∀ X r : ℝ, 2 ≤ X → 2 ≤ r → r < log2 X →
      ∃ μ : Measure (ℕ × (ℕ → Bool) × ℕ), CouplingLaw X r μ ∧
        ∀ A : ℝ, 0 < A →
          μ.real {p | ¬ TailAgreement (log2 X) r c p} ≤ C A * r ^ (-A)

/-- The sixteenth power of the tilted value, computed in the naturals. -/
def tiltedPower (x t : ℕ) : ℕ :=
  2 ^ t * (collatzT^[t] x) ^ 16

/-- The least time attaining the least tilted value. -/
noncomputable def landingTime (x : ℕ) : ℕ :=
  sInf {t : ℕ | ∀ u : ℕ, tiltedPower x t ≤ tiltedPower x u}

/-- The site at the first tilted minimum. -/
noncomputable def label (x : ℕ) : ℕ :=
  collatzT^[landingTime x] x

/-- A head is an odd positive integer prime to three that labels itself. -/
def IsHead (z : ℕ) : Prop :=
  IsUnit3 z ∧ label z = z

open scoped Classical in
/-- The first time of entry into `F`, with `none` for infinite time. -/
noncomputable def firstTime (F : Finset ℕ) (x : ℕ) : Option ℕ :=
  let times := {t : ℕ | collatzT^[t] x ∈ F}
  if times.Nonempty then some (sInf times) else none

/-- The first site in `F`, or `none` if the orbit misses `F`. -/
noncomputable def firstSite (F : Finset ℕ) (x : ℕ) : Option ℕ :=
  (firstTime F x).map fun t => collatzT^[t] x

/-- A(2). Total variation limits, masses of heads and invariant densities. -/
def TheoremA2 : Prop :=
  (∀ F : Finset ℕ, 0 ∉ F → ∃ ν : Law (Option ℕ),
    HasLaw (firstSite F) ν ∧ ∀ z : ℕ, z ∉ F → ν (some z) = 0) ∧
  ∃ μ : Law ℕ, HasLaw label μ ∧
    (∀ z : ℕ, ¬ IsHead z → μ z = 0) ∧
    (∃ c c' : ℝ, 0 < c ∧ c ≤ c' ∧ ∀ z : ℕ, IsHead z → c / z ≤ μ z ∧ μ z ≤ c' / z) ∧
    ∀ B : Set ℕ, Invariant B → HasDensity B (mass μ B)

/-- The standard normal distribution function. -/
noncomputable def normalCDF (s : ℝ) : ℝ :=
  (ProbabilityTheory.gaussianReal 0 1).real (Set.Iic s)

/-- The real threshold used for both landing times and first visits. -/
noncomputable def deadline (X s : ℝ) : ℝ :=
  let m := log2 X / gamma
  m + s * sigma * Real.sqrt m

/-- A(3). Each joint limit uses the total variation limit of its site law.
The finite-set event includes only actual visits. -/
def TheoremA3 : Prop :=
  (∃ μ : Law ℕ, HasLaw label μ ∧
    ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop, ∀ (s : ℝ) (S : Set ℕ), 0 ∉ S →
      |prob (starts X) (fun x => (landingTime x : ℝ) ≤ deadline X s ∧ label x ∈ S) -
        normalCDF s * mass μ S| < ε) ∧
  ∀ F : Finset ℕ, 0 ∉ F → ∃ ν : Law (Option ℕ), HasLaw (firstSite F) ν ∧
    ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop, ∀ (s : ℝ) (S : Set ℕ), S ⊆ (F : Set ℕ) →
      |prob (starts X) (fun x => ∃ t : ℕ, firstTime F x = some t ∧
        (t : ℝ) ≤ deadline X s ∧ collatzT^[t] x ∈ S) -
        normalCDF s * mass ν (some '' S)| < ε

/-- Theorem A. The law of a typical orbit. -/
def TheoremA : Prop :=
  TheoremA1 ∧ TheoremA2 ∧ TheoremA3

open scoped Classical in
/-- The sample for the conditional law, including the start at one. -/
noncomputable def visitors (X : ℝ) : Finset ℕ :=
  (starts X).filter (ReachesOne collatzT)

/-- Arrival time at one, conditional on a visit, and the fixed deadlines. -/
def VisitorCorollary : Prop :=
  (∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop, ∀ s : ℝ,
    |prob (visitors X) (fun x => (totalStoppingTime x : ℝ) ≤ deadline X s) -
      normalCDF s| < ε) ∧
  1 / gamma < 5 ∧
  ∀ c : ℝ, 1 / gamma < c →
    Tendsto (fun X : ℝ => (count (visitors X)
      (fun x => c * log2 X < (totalStoppingTime x : ℝ)) : ℝ) / X) atTop (𝓝 0)

end Collatz.Paper.Orbit
