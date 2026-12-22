import Collatz.Paper.Common

/-!
# The two largest Syracuse classes

These definitions state Theorem J without proof. Depth counts odd returns.
The gap list runs backward from the endpoint.
-/

namespace Collatz.Paper.Residues

open Filter Topology

/-- The positive gaps in reverse time, with the last run at index zero. -/
abbrev Gaps (n : ℕ) := Fin n → ℕ+

/-- Independent gaps with probability `2^(-k)` at each positive integer `k`. -/
noncomputable def gapLaw (n : ℕ) : Law (Gaps n) :=
  fun g => ∏ i : Fin n, (1 / 2 : ℝ) ^ (g i : ℕ)

/-- The Syracuse offset modulo `3^n`. Each prefix includes its final gap. -/
def offset {n : ℕ} (g : Gaps n) : ZMod (3 ^ n) :=
  ∑ i : Fin n, (3 : ZMod (3 ^ n)) ^ i.val *
    (2 : ZMod (3 ^ n))⁻¹ ^ (∑ j ∈ Finset.Iic i, (g j : ℕ))

/-- The probability of the entire class in units of the all-ones probability. -/
noncomputable def scaledMass (n : ℕ) (a : ZMod (3 ^ n)) : ℝ :=
  (2 : ℝ) ^ n * mass (gapLaw n) {g | offset g = a}

/-- At positive depth, change the gap at index `r` of the all-ones list to two. -/
def secondClass (n : ℕ) : ZMod (3 ^ n) :=
  let r : ℕ := n - min 3 ((n + 1) / 2)
  (-1 : ZMod (3 ^ n)) + (3 : ZMod (3 ^ n)) ^ r * (2 : ZMod (3 ^ n))⁻¹ ^ (r + 1)

/-- Theorem J. The unique first and second classes at every positive depth,
the strict increase of both scaled masses and the bounds on their ratio. -/
def TwoLargestClasses : Prop :=
  let Cn (n : ℕ) : ℝ := scaledMass n (-1)
  let Nn (n : ℕ) : ℝ := scaledMass n (secondClass n)
  (∀ n : ℕ, 1 ≤ n →
    IsLaw (gapLaw n) ∧ secondClass n ≠ -1 ∧
      (∀ a : ZMod (3 ^ n), a ≠ -1 → scaledMass n a < Cn n) ∧
      (∀ a : ZMod (3 ^ n), a ≠ -1 → a ≠ secondClass n → scaledMass n a < Nn n) ∧
      Nn n < (754 / 1000 : ℝ) * Cn n ∧
      Cn n < Cn (n + 1) ∧ Nn n < Nn (n + 1)) ∧
  ∃ C N : ℝ, 0 < C ∧ Tendsto Cn atTop (𝓝 C) ∧ Tendsto Nn atTop (𝓝 N) ∧
    (752706 / 1000000 : ℝ) < N / C ∧ N / C < (752801 / 1000000 : ℝ)

end Collatz.Paper.Residues
