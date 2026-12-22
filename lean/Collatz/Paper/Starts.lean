import Collatz.Paper.Common

/-!
# Predecessors in a prescribed class and the pair law

These definitions state Theorems B and C without proofs. Components allow
different meeting times. Coalescence compares both orbits at the same time.
-/

namespace Collatz.Paper.Starts

open Filter Topology

/-- The component of a positive start `x`. -/
def component (x : ℕ) : Set ℕ :=
  {y | 1 ≤ y ∧ ∃ i j : ℕ, collatzT^[i] x = collatzT^[j] y}

/-- The predecessor count and densities with a specified constant. -/
def PredecessorBounds (c : ℝ) : Prop :=
  (∀ y : ℕ, U3 y →
    (∀ X : ℝ, (y : ℝ) ≤ X →
      c * X / y ≤ (count (starts X) (fun x => X / 2 < (x : ℝ) ∧ x ∈ P y) : ℝ)) ∧
    ∃ d : ℝ, HasDensity (P y) d ∧ c / y ≤ d) ∧
  (∀ y : ℕ, 1 ≤ y → 3 ∣ y →
    P y = Set.range (fun j : ℕ => 2 ^ j * y) ∧ HasDensity (P y) 0)

/-- B(1). The dyadic bound holds down to `X = y`. -/
def TheoremB1 : Prop :=
  ∃ c : ℝ, 0 < c ∧ PredecessorBounds c

/-- A density lower bound in terms of the least element. -/
def DensityBound (B : Set ℕ) (c : ℝ) : Prop :=
  ∃ b : ℕ, IsLeast B b ∧ ∃ d : ℝ, HasDensity B d ∧ c / (2 * (b : ℝ)) ≤ d

/-- The invariant set and component bounds with a specified constant. -/
def InvariantBounds (c : ℝ) : Prop :=
  (∀ B : Set ℕ, Invariant B → B.Nonempty → DensityBound B c) ∧
  (∀ x : ℕ, 1 ≤ x → DensityBound (component x) c)

/-- B(2). The bound applies to every nonempty invariant set and every component. -/
def TheoremB2 : Prop :=
  ∃ c : ℝ, 0 < c ∧ InvariantBounds c

/-- B(3). Count starts in the class using any positive representative `a`. -/
def TheoremB3 : Prop :=
  ∀ α ε u₁ u₂ K : ℝ, 0 < α → α < 1 → 0 < ε → ε < 1 → u₁ < u₂ → 0 ≤ K →
    ∀ S : Finset ℕ, (∀ p ∈ S, Nat.Prime p ∧ Odd p) →
      ∃ c₀ R₀ : ℝ, 0 < c₀ ∧ 1 ≤ R₀ ∧
        ∀ (y : ℕ) (X : ℝ), U3 y →
          let R := X / (y : ℝ)
          let L := log2 R
          R₀ ≤ R →
            ∀ j q a : ℕ, 1 ≤ q → (∀ p : ℕ, Nat.Prime p → p ∣ q → p ∈ S) → 1 ≤ a →
              let m := 2 ^ j * q
              (m : ℝ) ≤ R ^ (1 - ε) →
              |2 * (oddSteps a j : ℝ) - (j : ℝ)| ≤ K * Real.sqrt L →
              let good (x : ℕ) : Prop :=
                α * X < (x : ℝ) ∧ Nat.ModEq m x a ∧
                  ∃ H : ℕ, TiltedVisit x y H ∧
                    u₁ * Real.sqrt L < (H : ℝ) - L / gamma ∧
                    (H : ℝ) - L / gamma < u₂ * Real.sqrt L
              c₀ * R / m ≤ (count (starts X) good : ℝ)

/-- Theorem B uses the same absolute constant in (1) and (2). -/
def TheoremB : Prop :=
  (∃ c : ℝ, 0 < c ∧ PredecessorBounds c ∧ InvariantBounds c) ∧ TheoremB3

/-- The sites and adjusted odd counts agree at the common deadline. -/
def CoalescesBy (x y m : ℕ) (d : ℤ) : Prop :=
  collatzT^[m] x = collatzT^[m] y ∧ (oddSteps x m : ℤ) = (oddSteps y m : ℤ) + d

/-- The affine partner, with a signed intercept. -/
def partner (d : ℕ) (I : ℤ) (x : ℕ) : ℤ :=
  (3 : ℤ) ^ d * x + I

/-- The block of `2^m` consecutive starts beginning at `x₀`. -/
def pairBlock (m x₀ : ℕ) : Finset ℕ :=
  Finset.Ico x₀ (x₀ + 2 ^ m)

/-- Both starts must be positive throughout the block. -/
def AdmissiblePair (m d : ℕ) (I : ℤ) (x₀ : ℕ) : Prop :=
  1 ≤ m ∧ (d ≠ 0 ∨ I ≠ 0) ∧
    ∀ x ∈ pairBlock m x₀, 1 ≤ x ∧ 1 ≤ partner d I x

/-- Failure of coalescence with offset `d` by time `m` on an admissible block. -/
noncomputable def failureProb (m d : ℕ) (I : ℤ) (x₀ : ℕ) : ℝ :=
  prob (pairBlock m x₀) (fun x => ¬ CoalescesBy x (partner d I x).toNat m (d : ℤ))

/-- The natural logarithm in the upper bound and the limit hypothesis. -/
noncomputable def logShift (d : ℕ) (I : ℤ) : ℝ :=
  Real.log (2 + |(I : ℝ)| / (1 + (3 : ℝ) ^ d))

/-- The error function at the limiting scaled offset. -/
noncomputable def erf (a : ℝ) : ℝ :=
  2 / Real.sqrt Real.pi * ∫ u in (0 : ℝ)..a, Real.exp (-(u ^ 2))

/-- The two absolute bounds for failure at a finite deadline. -/
def PairBounds : Prop :=
  ∃ c c' : ℝ, 0 < c ∧ 0 < c' ∧
    ∀ (m d : ℕ) (I : ℤ) (x₀ : ℕ), AdmissiblePair m d I x₀ →
      let p := failureProb m d I x₀
      c * min 1 ((1 + (d : ℝ)) / Real.sqrt m) ≤ p ∧
        p ≤ c' * (1 + (d : ℝ) + Real.sqrt (logShift d I)) / Real.sqrt m

/-- The deadline, offset, intercept and block can all vary along the sequence. -/
def PairLimit : Prop :=
  ∀ (m d : ℕ → ℕ) (I : ℕ → ℤ) (x₀ : ℕ → ℕ) (a : ℝ), 0 ≤ a →
    Tendsto m atTop atTop →
    (∀ᶠ k : ℕ in atTop, AdmissiblePair (m k) (d k) (I k) (x₀ k)) →
    Tendsto (fun k => (d k : ℝ) / Real.sqrt (m k)) atTop (𝓝 a) →
    Tendsto (fun k => logShift (d k) (I k) / (m k : ℝ)) atTop (𝓝 0) →
    Tendsto (fun k => failureProb (m k) (d k) (I k) (x₀ k)) atTop (𝓝 (erf a))

/-- Theorem C. The pair law. -/
def TheoremC : Prop :=
  PairBounds ∧ PairLimit

end Collatz.Paper.Starts
