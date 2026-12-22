import Collatz.Paper.Common

/-!
# Orbits that do not repeat

Draft propositions for Theorem G, without formal proofs. A segment from
`x` has `N + 1` sites, indexed from zero. G(2) reads all their parities.
G(3) counts blocks among the `N` departures before the last site.
-/

namespace Collatz.Paper.Segments

open Filter

/-- The shortcut orbit from a positive start has distinct sites through time `N`. -/
def NonRepeating (x N : ℕ) : Prop :=
  1 ≤ x ∧ ∀ i j : ℕ, i < j → j ≤ N → collatzT^[i] x ≠ collatzT^[j] x

/-- A positive start with an unbounded orbit. -/
def Escaping (x : ℕ) : Prop :=
  1 ≤ x ∧ ∀ B : ℕ, ∃ i : ℕ, B < collatzT^[i] x

/-- A positive period holds from some time onward. -/
def EventuallyPeriodic (x : ℕ) : Prop :=
  ∃ a p : ℕ, 1 ≤ p ∧ ∀ i : ℕ, a ≤ i → collatzT^[i + p] x = collatzT^[i] x

/-! ## G(1). Sparse values -/

/-- Number of sites through time `N` whose value is at most `X`. -/
noncomputable def siteCount (x N : ℕ) (X : ℝ) : ℕ :=
  count (Finset.range (N + 1)) (fun i => (collatzT^[i] x : ℝ) ≤ X)

/-- The explicit bound at the entropy exponent. -/
def EntropyBound : Prop :=
  ∀ x N : ℕ, NonRepeating x N → ∀ X : ℝ, 1 ≤ X →
    (siteCount x N X : ℝ) ≤ 10 * X ^ (1 - eta)

/-- At least one site attains the stated lower bound for the maximum. -/
def LargeSite : Prop :=
  ∀ x N : ℕ, NonRepeating x N → ∃ i ≤ N,
    (((N : ℝ) + 1) / 10) ^ (1 / (1 - eta)) ≤ (collatzT^[i] x : ℝ)

/-- The reciprocal series on each escaping orbit converges with a uniform bound. -/
def ReciprocalSum : Prop :=
  10 / eta < 200 ∧ ∀ x : ℕ, Escaping x → ∃ s : ℝ,
    HasSum (fun i : ℕ => 1 / (collatzT^[i] x : ℝ)) s ∧ s ≤ 10 / eta

/-- The threshold from the distinct image estimate. -/
noncomputable def s₀ : ℝ :=
  (12 / 13 : ℝ) * log2 (2307770049 / 625000000) - (24 / 13 : ℝ) * Real.logb 3 (41 / 25)

/-- For every exponent strictly above `s₀`, one constant works for all segments. -/
def ImprovedBound : Prop :=
  ∀ s : ℝ, s₀ < s → ∃ C : ℝ, 0 < C ∧
    ∀ x N : ℕ, NonRepeating x N → ∀ X : ℝ, 1 ≤ X →
      (siteCount x N X : ℝ) ≤ C * X ^ s

/-- G(1), including the consequences and the improved exponent. -/
def SparseValues : Prop :=
  EntropyBound ∧ LargeSite ∧ ReciprocalSum ∧ ImprovedBound

/-! ## G(2). Factor complexity -/

/-- The `m` successive parity bits starting at time `i` spell `w`. -/
def OccursAt (x i : ℕ) {m : ℕ} (w : Fin m → Fin 2) : Prop :=
  ∀ j : Fin m, parityVec x (i + j.val) = (w j).val

/-- Distinct length-`m` factors wholly contained in the first `n` parities. -/
noncomputable def factorCount (x n m : ℕ) : ℕ :=
  {w : Fin m → Fin 2 | ∃ i : ℕ, i + m ≤ n ∧ OccursAt x i w}.ncard

/-- Distinct length-`m` factors anywhere in the infinite parity word. -/
noncomputable def infiniteFactorCount (x m : ℕ) : ℕ :=
  {w : Fin m → Fin 2 | ∃ i : ℕ, OccursAt x i w}.ncard

/-- Linear complexity at every length forces a large starting height. -/
def StartingHeight : Prop :=
  ∀ c ε : ℝ, 1 ≤ c → 0 < ε → ∃ n₀ : ℕ, ∀ x N : ℕ,
    NonRepeating x N → n₀ ≤ N + 1 →
    (∀ m : ℕ, 1 ≤ m → m ≤ N + 1 → (factorCount x (N + 1) m : ℝ) ≤ c * m) →
    (1 - ε) * ((N : ℝ) + 1) ≤ log2 x

/-- A bound at one sufficiently large length limits the number of steps. -/
def OneLength : Prop :=
  ∀ c c' : ℝ, 1 ≤ c → 0 ≤ c' → ∃ c'' : ℝ, 0 < c'' ∧ ∃ m₀ : ℕ, 1 ≤ m₀ ∧
    ∀ x N m : ℕ, NonRepeating x N → m₀ ≤ m → log2 x ≤ c' * m →
      (factorCount x (N + 1) m : ℝ) ≤ c * m → (N : ℝ) < c'' * m

/-- Bounded complexity with eventual periodicity, or divergence of the ratio. -/
def ComplexityDichotomy : Prop :=
  ∀ x : ℕ, 1 ≤ x →
    ((∃ C : ℕ, ∀ m : ℕ, infiniteFactorCount x m ≤ C) ∧ EventuallyPeriodic x) ∨
    Tendsto (fun m : ℕ => (infiniteFactorCount x m : ℝ) / m) atTop atTop

/-- G(2), for finite segments and infinite orbits. -/
def LowComplexity : Prop :=
  StartingHeight ∧ OneLength ∧ ComplexityDichotomy

/-! ## G(3). Rising blocks -/

/-- More than the ceiling of the critical odd count on the steps in `[u, v)`. -/
def ExceedsCeiling (x u v : ℕ) : Prop :=
  u < v ∧ ⌈((v : ℝ) - u) * lam⌉₊ < oddSteps (collatzT^[u] x) (v - u)

/-- The block exceeds its ceiling and no proper contiguous subblock does. -/
def RisingBlock (x u v : ℕ) : Prop :=
  ExceedsCeiling x u v ∧ ∀ s t : ℕ, u ≤ s → t ≤ v →
    ExceedsCeiling x s t → s = u ∧ t = v

/-- There are `k` disjoint rising blocks in `[0, N)`, with adjacency allowed. -/
def HasRisingBlocks (x N k : ℕ) : Prop :=
  ∃ u v : Fin k → Fin (N + 1),
    (∀ i : Fin k, RisingBlock x (u i).val (v i).val) ∧
    ∀ i j : Fin k, i < j → v i ≤ u j

/-- G(3). The maximum number of disjoint rising blocks controls the length. -/
def FewRisingBlocks : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∀ x N : ℕ, NonRepeating x N →
    ∃ M : ℕ,
      let L : ℝ := 2 + log2 x + M
      IsGreatest {k : ℕ | HasRisingBlocks x N k} M ∧
      (N : ℝ) ≤ C * L ^ 2 * (Real.log L) ^ 30

/-! ## G(4). Natural boundary -/

/-- Term of the orbit series at `z`, beginning with the start at time zero. -/
noncomputable def orbitTerm (x : ℕ) (z : ℂ) (n : ℕ) : ℂ :=
  (collatzT^[n] x : ℂ) * z ^ n

/-- The series converges inside the disk and diverges outside its closure. -/
def HasOrbitRadius (x : ℕ) (r : ℝ) : Prop :=
  (∀ z : ℂ, ‖z‖ < r → Summable (orbitTerm x z)) ∧
  (∀ z : ℂ, r < ‖z‖ → ¬ Summable (orbitTerm x z))

/-- A holomorphic extension agrees with the sum on the overlap of the disks. -/
def ExtendsThrough (x : ℕ) (r : ℝ) (ζ : ℂ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∃ g : ℂ → ℂ, DifferentiableOn ℂ g (Metric.ball ζ δ) ∧
    ∀ z ∈ Metric.ball ζ δ, ‖z‖ < r → HasSum (orbitTerm x z) (g z)

/-- G(4). The series has no continuation through any point of its circle. -/
def NaturalBoundary : Prop :=
  ∀ x : ℕ, 1 ≤ x → ¬ EventuallyPeriodic x → ∃ r : ℝ,
    (2 / 3 : ℝ) ≤ r ∧ r ≤ 1 ∧ HasOrbitRadius x r ∧
    ∀ ζ : ℂ, ‖ζ‖ = r → ¬ ExtendsThrough x r ζ

/-- The four clauses of Theorem G. -/
def TheoremG : Prop :=
  SparseValues ∧ LowComplexity ∧ FewRisingBlocks ∧ NaturalBoundary

end Collatz.Paper.Segments
