import Collatz.Paper.Common
import Collatz.Paper.Comparisons
import Collatz.Paper.Orbit
import Collatz.Paper.Parity
import Collatz.Paper.Segments

/-!
# Distinct values of parity words

These definitions state Theorem K without proofs. The letters prescribe
the branches freely. The three cases in K(2) concern the shortcut orbit
of the original positive start.
-/

namespace Collatz.Paper.Values

open Filter Topology

/-- The rational value at a signed input, with the first letter at position zero. -/
def wordValue {n : ℕ} (b : ℤ) (w : Parity.Word n) : ℚ :=
  let v := List.ofFn fun i : Fin n => decide (w i = 1)
  let a := (3 : ℤ) ^ (v.count true) * b + Comparisons.wordN v
  (a : ℚ) / (2 : ℚ) ^ n

/-- The normal term for positive lengths, with the convention at zero input. -/
noncomputable def normalTerm (b : ℤ) (n : ℕ) : ℝ :=
  if b = 0 then 0 else
    Orbit.normalCDF ((log2 |(b : ℝ)| - gamma * n) / (theta / 2 * Real.sqrt n))

/-- K(1). A single error constant works for all integers and positive lengths. -/
def DistinctValues : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∀ (b : ℤ) (n : ℕ), 1 ≤ n →
    let values := (Finset.univ : Finset (Parity.Word n)).image (wordValue b)
    |(values.card : ℝ) / (2 : ℝ) ^ n - normalTerm b n| ≤ C * (n : ℝ) ^ (-1 / 6 : ℝ)

/-- Words whose values at the shifted input have reduced denominator dividing `2^m`. -/
def retained (x k m : ℕ) : Finset (Parity.Word (k + m)) :=
  (Finset.univ : Finset (Parity.Word (k + m))).filter fun w =>
    (wordValue ((x : ℤ) + 2 ^ k) w).den ∣ 2 ^ m

/-- The number of distinct values among the retained words divided by `2^m`. -/
noncomputable def D (x k m : ℕ) : ℝ :=
  let values := (retained x k m).image (wordValue ((x : ℤ) + 2 ^ k))
  (values.card : ℝ) / (2 : ℝ) ^ m

/-- The second suffix length in the pair of limits. -/
noncomputable def secondLength (k : ℕ) : ℕ :=
  ⌊(k : ℝ) / gamma - (k : ℝ) ^ (2 / 3 : ℝ)⌋₊

/-- K(2). The exact word count and the joint limit at the two suffix lengths. -/
def TwoLengths : Prop :=
  ∀ x : ℕ, 1 ≤ x →
    (∀ k m : ℕ, (retained x k m).card = 2 ^ m) ∧
    ∃ p : ℝ × ℝ,
      Tendsto (fun k : ℕ => (D x k (4 * k), D x k (secondLength k))) atTop (𝓝 p) ∧
      (ReachesOne collatzT x → p = (0, 0)) ∧
      (Segments.EventuallyPeriodic x ∧ ¬ ReachesOne collatzT x → p = (1, 0)) ∧
      (Segments.Escaping x → p = (1, 1))

end Collatz.Paper.Values
