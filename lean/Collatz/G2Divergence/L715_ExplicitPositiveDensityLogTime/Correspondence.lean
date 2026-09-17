/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Correspondence.lean
-- author-side clock and count interfaces for claim L715.

Wiki claim: collatz/theory/g2_divergence/L715_explicit_positive_density_log_time.
These lemmas relate the bounded witness to the least hitting witness, express
the strict count on [1, X), and record clock monotonicity and boundary values.
They supply no independent whole-statement fidelity verdict.
-/
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement
import Mathlib.Data.Nat.Find
import Mathlib.Tactic.NormNum

/-!
# Clock and counting correspondences

Author-side interface lemmas for L715: bounded reachability versus the least
hitting witness, strict interval counting, clock monotonicity, and small endpoint
cases. These clarify the authored statement; they are not the independent
whole-statement fidelity audit. The reviewer-authored kernel keepers of the
fidelity_v2 examination are the separate `Fidelity.lean` and `FidelitySpec.lean`
beside this file; the claim page records their standing, and this module
supplies none of them.
-/

namespace Collatz.L715

noncomputable section

attribute [local instance] Classical.propDecidable

theorem fastConvergent_iff_least_hitting_time (C : ℝ) (n : ℕ) :
    fastConvergent C n ↔
      0 < n ∧ ∃ k : ℕ,
        collatzC^[k] n = 1 ∧
        (∀ j : ℕ, j < k → collatzC^[j] n ≠ 1) ∧
        (k : ℝ) ≤ C * Real.log (n : ℝ) := by
  constructor
  · rintro ⟨hnpos, k, hk, hreach⟩
    have h : ∃ j : ℕ, collatzC^[j] n = 1 := ⟨k, hreach⟩
    refine ⟨hnpos, Nat.find h, Nat.find_spec h, ?_, ?_⟩
    · intro j hj
      exact Nat.find_min h hj
    · have hleast : Nat.find h ≤ k := Nat.find_min' h hreach
      have hleastReal : (Nat.find h : ℝ) ≤ (k : ℝ) := by
        exact_mod_cast hleast
      exact hleastReal.trans hk
  · rintro ⟨hnpos, k, hreach, _hleast, hk⟩
    exact ⟨hnpos, k, hk, hreach⟩

theorem countBelow_eq_card_filter_range (C : ℝ) (X : ℕ) :
    countBelow C X = ((Finset.range X).filter (fastConvergent C)).card := by
  exact Nat.count_eq_card_filter_range (fastConvergent C) X

theorem countBelow_eq_card_strict_interval (C : ℝ) (X : ℕ) :
    countBelow C X =
      ((Finset.Ico 1 X).filter fun (n : ℕ) => ∃ k : ℕ,
        (k : ℝ) ≤ C * Real.log (n : ℝ) ∧ collatzC^[k] n = 1).card := by
  rw [countBelow_eq_card_filter_range]
  congr 1
  ext n
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico, fastConvergent]
  constructor
  · rintro ⟨hnX, hnpos, hwitness⟩
    exact ⟨⟨hnpos, hnX⟩, hwitness⟩
  · rintro ⟨⟨hnpos, hnX⟩, hwitness⟩
    exact ⟨hnX, hnpos, hwitness⟩

theorem fastConvergent_mono {C D : ℝ} (hCD : C ≤ D) {n : ℕ}
    (hn : fastConvergent C n) : fastConvergent D n := by
  rcases hn with ⟨hn, k, hk, hreach⟩
  have hnOne : (1 : ℝ) ≤ (n : ℝ) := by
    exact_mod_cast hn
  exact ⟨hn, k, hk.trans (mul_le_mul_of_nonneg_right hCD
    (Real.log_nonneg hnOne)), hreach⟩

theorem countBelow_mono_clock {C D : ℝ} (hCD : C ≤ D) (X : ℕ) :
    countBelow C X ≤ countBelow D X := by
  apply Nat.count_mono_left
  intro n _ hn
  exact fastConvergent_mono hCD hn

theorem not_fastConvergent_zero (C : ℝ) : ¬ fastConvergent C 0 := by
  simp [fastConvergent]

theorem fastConvergent_one (C : ℝ) : fastConvergent C 1 := by
  refine ⟨by decide, 0, ?_, ?_⟩ <;> simp

theorem countBelow_zero (C : ℝ) : countBelow C 0 = 0 := by
  simp [countBelow]

theorem countBelow_one (C : ℝ) : countBelow C 1 = 0 := by
  simp [countBelow, Nat.count_one, not_fastConvergent_zero]

theorem countBelow_two (C : ℝ) : countBelow C 2 = 1 := by
  rw [countBelow, show 2 = 1 + 1 from rfl, Nat.count_succ]
  change countBelow C 1 + (if fastConvergent C 1 then 1 else 0) = 1
  simp [countBelow_one, fastConvergent_one]

end
end Collatz.L715
