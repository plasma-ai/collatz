import Collatz.Paper.Common

/-!
# Polynomial samples of marks

`PolynomialSamples` states Theorem D(3). The stages have unit length, with
the smaller index taking priority on contact. The final blocks determine
which coordinates share a draw from the natural law. This file contains
definitions only.
-/

namespace Collatz.Paper.Polynomials

open MeasureTheory
open scoped NNReal

/-- Every polynomial is nonconstant with positive leading coefficient. -/
def Admissible {k : ℕ} (Q : Fin k → Polynomial ℤ) : Prop :=
  ∀ i, 1 ≤ (Q i).natDegree ∧ 0 < (Q i).leadingCoeff

/-- Active tails agree up to a power of two times a power of three.
The rational equality permits negative exponents. -/
def SameGroup (Q R : Polynomial ℤ) (m : ℕ) : Prop :=
  1 ≤ m ∧ m ≤ Q.natDegree ∧ Q.natDegree = R.natDegree ∧
    ∃ a c : ℤ, ∀ r : ℕ, m ≤ r →
      (Q.coeff r : ℚ) = (2 : ℚ) ^ a * (3 : ℚ) ^ c * (R.coeff r : ℚ)

/-- One continuous path for each stage and particle. -/
abbrev Drivers (k : ℕ) := ℕ × Fin k → C(ℝ≥0, ℝ)

/-- All the driving paths are independent standard Brownian motions. -/
def IsDriverLaw {k : ℕ} (ν : Measure (Drivers k)) : Prop :=
  IsProbabilityMeasure ν ∧
    ProbabilityTheory.iIndepFun (fun (j : ℕ × Fin k) (ω : Drivers k) => ω j) ν ∧
    ∀ j : ℕ × Fin k, ProbabilityTheory.IsBrownianReal (fun t (ω : Drivers k) => ω j t) ν

open scoped Classical in
/-- Follow the first earlier path met in the same group, including at
time zero. The earlier paths already follow all their own contacts. -/
noncomputable def followEarlier {k : ℕ} (Q : Fin k → Polynomial ℤ) (m : ℕ)
    (z : Fin k → ℝ≥0 → ℝ) (i : Fin k) : Fin k → ℝ≥0 → ℝ :=
  let hits (t : ℝ≥0) := Finset.univ.filter fun j : Fin k =>
    j < i ∧ SameGroup (Q i) (Q j) m ∧ z i t = z j t
  let τ := sInf {t : ℝ≥0 | t ≤ 1 ∧ (hits t).Nonempty}
  if h : (hits τ).Nonempty then
    let j := (hits τ).min' h
    Function.update z i (fun t => if t < τ then z i t else z j t)
  else z

/-- Stage `m` runs from `m - 1` to `m`. Removed particles stay fixed. -/
noncomputable def stage {k : ℕ} (Q : Fin k → Polynomial ℤ) (ω : Drivers k)
    (m : ℕ) (x : Fin k → ℝ) : Fin k → ℝ :=
  let free : Fin k → ℝ≥0 → ℝ := fun i t =>
    if m ≤ (Q i).natDegree then x i + (ω (m, i) t - ω (m, i) 0) else x i
  let paths := (List.finRange k).foldl (followEarlier Q m) free
  fun i => paths i 1

/-- Positions after the first `m` stages, starting together at zero. -/
noncomputable def positions {k : ℕ} (Q : Fin k → Polynomial ℤ) (ω : Drivers k)
    (m : ℕ) : Fin k → ℝ :=
  (List.range m).foldl (fun x r => stage Q ω (r + 1) x) (fun _ => 0)

/-- A collection of blocks. Only partitions receive positive mass. -/
abbrev Blocks (k : ℕ) := Finset (Finset (Fin k))

open scoped Classical in
/-- Collect each group of coincident particles at its removal time.
Taking the image counts every block once. -/
noncomputable def stagedPartition {k : ℕ} (Q : Fin k → Polynomial ℤ)
    (ω : Drivers k) : Blocks k :=
  Finset.univ.image fun i : Fin k =>
    let m := (Q i).natDegree
    let z := positions Q ω m
    Finset.univ.filter fun j : Fin k => SameGroup (Q i) (Q j) m ∧ z i = z j

/-- The probabilities of the final partitions. -/
noncomputable def partitionLaw {k : ℕ} (Q : Fin k → Polynomial ℤ)
    (ν : Measure (Drivers k)) : Law (Blocks k) :=
  fun π => ν.real {ω | stagedPartition Q ω = π}

/-- The law uses only the degrees and group relations. A pair grouped at
stage one stays together. A pair never grouped stays apart. -/
def PartitionProperties {k : ℕ} (Q : Fin k → Polynomial ℤ) (ν : Measure (Drivers k)) : Prop :=
  let p := partitionLaw Q ν
  IsLaw p ∧
    (∀ π : Blocks k, MeasurableSet {ω | stagedPartition Q ω = π}) ∧
    (∀ R : Fin k → Polynomial ℤ, Admissible R →
      (∀ i, (Q i).natDegree = (R i).natDegree) →
      (∀ i j m, SameGroup (Q i) (Q j) m ↔ SameGroup (R i) (R j) m) →
      p = partitionLaw R ν) ∧
    ∀ i j : Fin k,
      let w := mass p {π | ∃ B ∈ π, i ∈ B ∧ j ∈ B}
      (SameGroup (Q i) (Q j) 1 → w = 1) ∧
      ((¬ ∃ m : ℕ, SameGroup (Q i) (Q j) m) → w = 0)

/-- Given the partition, take independent draws from the block marginals
of the joint law at a single start. -/
noncomputable def mixture {k : ℕ} (p : Law (Blocks k)) (μ : Law (Fin k → ℝ)) :
    Law (Fin k → ℝ) :=
  fun s => ∑ π : Blocks k, p π * ∏ B ∈ π, mass μ {v | ∀ i ∈ B, v i = s i}

/-- The same natural vector law supplies all the block marginals.
Integer evaluation followed by `toNat` implements the zero extension. -/
def VectorLaw {k : ℕ} (ν : Measure (Drivers k)) : Prop :=
  ∀ f : ℕ → Fin k → ℝ, (∀ i, IsMark (fun x => f x i)) →
    ∃ μ : Law (Fin k → ℝ), HasLaw f μ ∧
      ∀ Q : Fin k → Polynomial ℤ, Admissible Q →
        HasLaw (fun x i => f ((Q i).eval (x : ℤ)).toNat i) (mixture (partitionLaw Q ν) μ)

/-- The two linear examples in Theorem D(3). -/
def LinearSamples : Prop :=
  ∀ f : ℕ → ℝ, IsMark f →
    HasDensity {x | 1 ≤ x ∧ f (2 * x) ≠ f (3 * x)} 0 ∧
    ∃ μ : Law ℝ, HasLaw f μ ∧
      HasLaw (fun x => (f x, f (5 * x))) (fun s => μ s.1 * μ s.2)

/-- Theorem D(3). One Brownian experiment per list length supplies the
partition law for all polynomial lists and all vectors of marks. -/
def PolynomialSamples : Prop :=
  (∀ k : ℕ, 1 ≤ k → ∃ ν : Measure (Drivers k), IsDriverLaw ν ∧
    (∀ Q : Fin k → Polynomial ℤ, Admissible Q → PartitionProperties Q ν) ∧
    VectorLaw ν) ∧ LinearSamples

end Collatz.Paper.Polynomials
