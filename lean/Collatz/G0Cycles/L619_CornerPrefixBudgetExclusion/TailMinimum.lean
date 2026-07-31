/-
The exact minimum carry of a completion tail.  The adjacent-swap module
supplies the local exchange and its terminating inversion measure; here an
independent structural induction proves the global lower bound and evaluates
the all-odd-then-all-even normal form.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.TailSwap

namespace Collatz.CornerPrefixBudget

/-- Scale-free carry of a parity tail.  Multiplication by
`2^k / 3^f` recovers `tailBudget k f`. -/
def tailWeight : List Bool → ℚ
  | [] => 0
  | false :: w => 1 + 2 * tailWeight w
  | true :: w => (2 / 3 : ℚ) * tailWeight w

theorem tailBudget_factorization (k f : ℕ) (w : List Bool) :
    tailBudget k f w =
      ((2 : ℚ) ^ k / (3 : ℚ) ^ f) * tailWeight w := by
  induction w generalizing k f with
  | nil => simp [tailBudget, tailWeight]
  | cons b w ih =>
      cases b
      · rw [tailBudget, tailWeight, ih]
        rw [pow_succ]
        ring
      · rw [tailBudget, tailWeight, ih]
        rw [pow_succ, pow_succ]
        ring

/-- Scale-free value of the normal form with `r` odd letters followed by
`e` even letters. -/
def minimumWeight (r e : ℕ) : ℚ :=
  (2 / 3 : ℚ) ^ r * ((2 : ℚ) ^ e - 1)

theorem two_thirds_pow_le_one (r : ℕ) : (2 / 3 : ℚ) ^ r ≤ 1 := by
  exact pow_le_one₀ (by norm_num) (by norm_num)

/-- Every word has at least the scale-free carry obtained by moving all odd
letters to the left.  This is also an independent audit of the repeated-swap
argument: the even-head case uses `(2/3)^r ≤ 1`, exactly the aggregate gain
from bubbling that even letter past `r` odd letters. -/
theorem minimumWeight_le_tailWeight (w : List Bool) :
    minimumWeight (tailOddCount w) (tailEvenCount w) ≤ tailWeight w := by
  induction w with
  | nil => simp [minimumWeight, tailOddCount, tailEvenCount, tailWeight]
  | cons b w ih =>
      cases b
      · have hpow := two_thirds_pow_le_one (tailOddCount w)
        simp only [tailOddCount, tailEvenCount, tailWeight, minimumWeight]
          at ih ⊢
        rw [pow_succ]
        calc
          (2 / 3 : ℚ) ^ tailOddCount w *
                ((2 : ℚ) ^ tailEvenCount w * 2 - 1) =
              2 * ((2 / 3 : ℚ) ^ tailOddCount w *
                ((2 : ℚ) ^ tailEvenCount w - 1)) +
                (2 / 3 : ℚ) ^ tailOddCount w := by ring
          _ ≤ 2 * tailWeight w + 1 := by linarith
          _ = 1 + 2 * tailWeight w := by ring
      · simp only [tailOddCount, tailEvenCount, tailWeight, minimumWeight]
          at ih ⊢
        rw [pow_succ]
        have hnonneg : (0 : ℚ) ≤ 2 / 3 := by norm_num
        calc
          (2 / 3 : ℚ) ^ tailOddCount w * (2 / 3) *
                ((2 : ℚ) ^ tailEvenCount w - 1) =
              (2 / 3) * ((2 / 3 : ℚ) ^ tailOddCount w *
                ((2 : ℚ) ^ tailEvenCount w - 1)) := by ring
          _ ≤ (2 / 3) * tailWeight w :=
            mul_le_mul_of_nonneg_left ih hnonneg

theorem tailWeight_replicate_false (e : ℕ) :
    tailWeight (List.replicate e false) = (2 : ℚ) ^ e - 1 := by
  induction e with
  | zero => simp [tailWeight]
  | succ e ih =>
      rw [List.replicate_succ, tailWeight, ih, pow_succ]
      ring

theorem tailWeight_true_prefix (r : ℕ) (w : List Bool) :
    tailWeight (List.replicate r true ++ w) =
      (2 / 3 : ℚ) ^ r * tailWeight w := by
  induction r with
  | zero => simp
  | succ r ih =>
      rw [List.replicate_succ, List.cons_append, tailWeight, ih, pow_succ]
      ring

/-- The all-odd-then-all-even normal form with the same two letter counts. -/
def sortedTail (w : List Bool) : List Bool :=
  List.replicate (tailOddCount w) true ++
    List.replicate (tailEvenCount w) false

theorem tailBudget_sortedTail_le (k f : ℕ) (w : List Bool) :
    tailBudget k f (sortedTail w) ≤ tailBudget k f w := by
  rw [tailBudget_factorization, tailBudget_factorization, sortedTail,
    tailWeight_true_prefix, tailWeight_replicate_false]
  exact mul_le_mul_of_nonneg_left (minimumWeight_le_tailWeight w) (by positivity)

/-- Exact geometric evaluation of a normal form with `r` odds then `e`
evens.  All exponents remain symbolic. -/
theorem tailBudget_sorted_counts (k f r e : ℕ) :
    tailBudget k f
        (List.replicate r true ++ List.replicate e false) =
      ((2 : ℚ) ^ (k + r + e) - (2 : ℚ) ^ (k + r)) /
        (3 : ℚ) ^ (f + r) := by
  rw [tailBudget_factorization, tailWeight_true_prefix,
    tailWeight_replicate_false]
  simp only [div_pow, pow_add]
  field_simp

/-- The filed corner normal form, with every natural subtraction guarded by
its actual suffix-count side condition. -/
theorem corner_sorted_tail_formula {k f : ℕ}
    (hf : f ≤ cornerK)
    (hfit : k + (cornerK - f) ≤ cornerA) :
    tailBudget k f
        (List.replicate (cornerK - f) true ++
          List.replicate (cornerA - k - (cornerK - f)) false) =
      ((2 : ℚ) ^ cornerA - (2 : ℚ) ^ (k + cornerK - f)) /
        (3 : ℚ) ^ cornerK := by
  have hodd : f + (cornerK - f) = cornerK := by omega
  have htime :
      k + (cornerK - f) + (cornerA - k - (cornerK - f)) = cornerA := by
    omega
  have hexp : k + (cornerK - f) = k + cornerK - f := by omega
  rw [tailBudget_sorted_counts, hodd, htime, hexp]

/-- Exact L619 completion-tail lower bound.  The hypotheses say that `w`
contains precisely the odd and even steps still available in the `(A,K)`
cell; they also make every displayed natural subtraction honest. -/
theorem corner_tail_minimum {k f : ℕ} (w : List Bool)
    (hf : f ≤ cornerK)
    (hfit : k + (cornerK - f) ≤ cornerA)
    (hodd : tailOddCount w = cornerK - f)
    (heven : tailEvenCount w = cornerA - k - (cornerK - f)) :
    ((2 : ℚ) ^ cornerA - (2 : ℚ) ^ (k + cornerK - f)) /
        (3 : ℚ) ^ cornerK ≤ tailBudget k f w := by
  calc
    ((2 : ℚ) ^ cornerA - (2 : ℚ) ^ (k + cornerK - f)) /
          (3 : ℚ) ^ cornerK =
        tailBudget k f (sortedTail w) := by
      rw [sortedTail, hodd, heven, corner_sorted_tail_formula hf hfit]
    _ ≤ tailBudget k f w := tailBudget_sortedTail_le k f w

end Collatz.CornerPrefixBudget
