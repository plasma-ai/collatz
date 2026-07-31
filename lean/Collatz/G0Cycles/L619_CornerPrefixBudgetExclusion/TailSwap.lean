/-
The adjacent-swap core of L619's completion-tail argument.  `true` denotes
an odd shortcut step and `false` an even shortcut step.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.BudgetIdentity

namespace Collatz.CornerPrefixBudget

/-- Carry contributed by an abstract parity tail beginning at time `k` after
`f` odd steps. -/
def tailBudget : ℕ → ℕ → List Bool → ℚ
  | _, _, [] => 0
  | k, f, false :: w =>
      (2 : ℚ) ^ k / (3 : ℚ) ^ f + tailBudget (k + 1) f w
  | k, f, true :: w => tailBudget (k + 1) (f + 1) w

/-- Time and odd-count state on exiting an abstract parity tail. -/
def tailExitState : ℕ → ℕ → List Bool → ℕ × ℕ
  | k, f, [] => (k, f)
  | k, f, false :: w => tailExitState (k + 1) f w
  | k, f, true :: w => tailExitState (k + 1) (f + 1) w

def tailOddCount : List Bool → ℕ
  | [] => 0
  | false :: w => tailOddCount w
  | true :: w => tailOddCount w + 1

def tailEvenCount : List Bool → ℕ
  | [] => 0
  | false :: w => tailEvenCount w + 1
  | true :: w => tailEvenCount w

/-- Number of pairs in which an even letter lies to the left of an odd
letter.  Every `even,odd -> odd,even` swap lowers this natural measure by
exactly one. -/
def tailInversions : List Bool → ℕ
  | [] => 0
  | true :: w => tailInversions w
  | false :: w => tailOddCount w + tailInversions w

theorem tailExitState_eq (k f : ℕ) (w : List Bool) :
    tailExitState k f w = (k + w.length, f + tailOddCount w) := by
  induction w generalizing k f with
  | nil => simp [tailExitState, tailOddCount]
  | cons b w ih =>
      cases b
      · rw [tailExitState, ih]
        simp [tailOddCount]
        omega
      · rw [tailExitState, ih]
        simp [tailOddCount]
        omega

theorem tailOddCount_append (u v : List Bool) :
    tailOddCount (u ++ v) = tailOddCount u + tailOddCount v := by
  induction u with
  | nil => simp [tailOddCount]
  | cons b u ih =>
      cases b <;> simp [tailOddCount, ih, Nat.add_comm,
        Nat.add_left_comm]

theorem tailEvenCount_append (u v : List Bool) :
    tailEvenCount (u ++ v) = tailEvenCount u + tailEvenCount v := by
  induction u with
  | nil => simp [tailEvenCount]
  | cons b u ih =>
      cases b <;> simp [tailEvenCount, ih, Nat.add_comm,
        Nat.add_left_comm]

theorem tail_length_eq_counts (w : List Bool) :
    w.length = tailOddCount w + tailEvenCount w := by
  induction w with
  | nil => simp [tailOddCount, tailEvenCount]
  | cons b w ih =>
      cases b <;> simp [tailOddCount, tailEvenCount, ih, Nat.add_assoc,
        Nat.add_comm, Nat.add_left_comm]

/-- The two adjacent orders leave exactly the same time and odd-count state,
so every later contribution is unchanged. -/
theorem tailExitState_swap (k f : ℕ) (w : List Bool) :
    tailExitState k f (false :: true :: w) =
      tailExitState k f (true :: false :: w) := by
  simp [tailExitState, Nat.add_comm, Nat.add_left_comm]

/-- Exact local `even,odd -> odd,even` comparison.  In the swapped order the
affected even contribution is multiplied by `2/3`; equivalently, the old
order exceeds it by one third of the old contribution. -/
theorem tailBudget_swap_exact (k f : ℕ) (w : List Bool) :
    tailBudget k f (true :: false :: w) +
        ((2 : ℚ) ^ k / (3 : ℚ) ^ f) / 3 =
      tailBudget k f (false :: true :: w) := by
  simp [tailBudget, pow_succ]
  ring

theorem tailBudget_swap_lt (k f : ℕ) (w : List Bool) :
    tailBudget k f (true :: false :: w) <
      tailBudget k f (false :: true :: w) := by
  have hpos : 0 < ((2 : ℚ) ^ k / (3 : ℚ) ^ f) / 3 := by positivity
  linarith [tailBudget_swap_exact k f w]

/-- The strict adjacent comparison remains valid behind an arbitrary common
prefix; the induction simply transports the starting `(time,odd-count)`
state to the swap site. -/
theorem tailBudget_swap_lt_under_prefix (k f : ℕ) (p w : List Bool) :
    tailBudget k f (p ++ true :: false :: w) <
      tailBudget k f (p ++ false :: true :: w) := by
  induction p generalizing k f with
  | nil => simpa using tailBudget_swap_lt k f w
  | cons b p ih =>
      cases b
      · simpa [tailBudget] using ih (k := k + 1) (f := f)
      · simpa [tailBudget] using ih (k := k + 1) (f := f + 1)

/-- The inversion count is the terminating measure for repeated adjacent
swaps: the unsorted `even,odd` order has exactly one more inversion. -/
theorem tailInversions_swap (p w : List Bool) :
    tailInversions (p ++ false :: true :: w) =
      tailInversions (p ++ true :: false :: w) + 1 := by
  induction p with
  | nil =>
      simp [tailInversions, tailOddCount]
      omega
  | cons b p ih =>
      cases b <;>
        simp [tailInversions, tailOddCount, tailOddCount_append, ih,
          Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

end Collatz.CornerPrefixBudget
