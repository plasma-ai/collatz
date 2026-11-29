/-
Collatz/ModelsComputation/L5822_RankedInverseBudget/Proof.lean -- proof of
claim L5822.

Wiki claim: wiki/theory/models_computation/L5822_ranked_inverse_budget (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Threshold bound: a guarded word from `y` to `m` with at most `K`
  letters from `{U, V}` has `(y+1) 2^K <= (m+1) 3^K` (`prune`), so the
  rejection test and the pruned `P` child lose no word.
* First-letter decomposition of word existence (`hasWord_step`) and
  the measure descent of the recursion (`qmeas_lt_P`, `qmeas_lt_pred`);
  `query_iff` identifies the recursion with word existence by
  well-founded recursion on the same measure.
* Inverse branches are inverse to `S` (`inv_S`, `run_S`, `exists_letter`),
  so an accepting word replays forward from `m` to `y`, and the orbit
  prefix from `m` to `y` reverses to a word whose division count is the
  o/u count of the prefix (`orbit_word`), at most `ouCount m <= K_n`
  (`prefixCount_le`).
* The claim composes: the equivalence, the rank facts, and the
  smaller-orbit-union calibration.
-/
import Collatz.ModelsComputation.L5822_RankedInverseBudget.Statement
import Mathlib.Tactic

namespace Collatz.L5822

theorem divisions_cons (l : Letter) (w : List Letter) :
    divisions (l :: w) = divisions w + if l = Letter.P then 0 else 1 := by
  simp [divisions, List.countP_cons]

theorem run_P (w : List Letter) (y : ℕ) : run (Letter.P :: w) y = run w (4 * y + 2) := rfl

theorem run_U (w : List Letter) (y : ℕ) :
    run (Letter.U :: w) y = if y % 3 = 0 then run w (4 * y / 3) else none := by
  by_cases h : y % 3 = 0 <;> simp [run, inv, h]

theorem run_V (w : List Letter) (y : ℕ) :
    run (Letter.V :: w) y = if y % 3 = 2 then run w ((2 * y - 1) / 3) else none := by
  by_cases h : y % 3 = 2 <;> simp [run, inv, h]

theorem run_U_some {w : List Letter} {y m : ℕ} (h : run (Letter.U :: w) y = some m) :
    y % 3 = 0 ∧ run w (4 * y / 3) = some m := by
  rw [run_U] at h
  split_ifs at h with h1
  exact ⟨h1, h⟩

theorem run_V_some {w : List Letter} {y m : ℕ} (h : run (Letter.V :: w) y = some m) :
    y % 3 = 2 ∧ run w ((2 * y - 1) / 3) = some m := by
  rw [run_V] at h
  split_ifs at h with h1
  exact ⟨h1, h⟩

theorem prune {w : List Letter} {y K m : ℕ} (h : run w y = some m) (hK : divisions w ≤ K) :
    (y + 1) * 2 ^ K ≤ (m + 1) * 3 ^ K := by
  induction w generalizing y K with
  | nil =>
    simp [run] at h
    subst h
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) _)
  | cons l w ih =>
    cases l with
    | P =>
      rw [run_P] at h
      rw [divisions_cons] at hK
      simp at hK
      have := ih h hK
      calc (y + 1) * 2 ^ K ≤ (4 * y + 2 + 1) * 2 ^ K := Nat.mul_le_mul_right _ (by omega)
        _ ≤ _ := this
    | U =>
      obtain ⟨hy, h⟩ := run_U_some h
      rw [divisions_cons] at hK
      simp at hK
      obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
      have := ih h (K := K') (by omega)
      have h2 : 2 * (y + 1) ≤ 3 * (4 * y / 3 + 1) := by omega
      calc (y + 1) * 2 ^ (K' + 1) = 2 * (y + 1) * 2 ^ K' := by ring
        _ ≤ 3 * (4 * y / 3 + 1) * 2 ^ K' := Nat.mul_le_mul_right _ h2
        _ = 3 * ((4 * y / 3 + 1) * 2 ^ K') := by ring
        _ ≤ 3 * ((m + 1) * 3 ^ K') := Nat.mul_le_mul_left _ this
        _ = (m + 1) * 3 ^ (K' + 1) := by ring
    | V =>
      obtain ⟨hy, h⟩ := run_V_some h
      rw [divisions_cons] at hK
      simp at hK
      obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
      have := ih h (K := K') (by omega)
      have h2 : 2 * (y + 1) ≤ 3 * ((2 * y - 1) / 3 + 1) := by omega
      calc (y + 1) * 2 ^ (K' + 1) = 2 * (y + 1) * 2 ^ K' := by ring
        _ ≤ 3 * ((2 * y - 1) / 3 + 1) * 2 ^ K' := Nat.mul_le_mul_right _ h2
        _ = 3 * (((2 * y - 1) / 3 + 1) * 2 ^ K') := by ring
        _ ≤ 3 * ((m + 1) * 3 ^ K') := Nat.mul_le_mul_left _ this
        _ = (m + 1) * 3 ^ (K' + 1) := by ring

theorem hasWord_step {n y K : ℕ} (hy : ¬ y < n) :
    HasWord n y K ↔
      (HasWord n (4 * y + 2) K ∨ (0 < K ∧ y % 3 = 0 ∧ HasWord n (4 * y / 3) (K - 1))) ∨
        (0 < K ∧ y % 3 = 2 ∧ HasWord n ((2 * y - 1) / 3) (K - 1)) := by
  constructor
  · rintro ⟨w, hw, m, hr, hm⟩
    cases w with
    | nil =>
      simp [run] at hr
      subst hr
      exact absurd hm hy
    | cons l w =>
      rw [divisions_cons] at hw
      cases l with
      | P =>
        rw [run_P] at hr
        simp at hw
        exact Or.inl (Or.inl ⟨w, hw, m, hr, hm⟩)
      | U =>
        obtain ⟨hy3, hr⟩ := run_U_some hr
        simp at hw
        exact Or.inl (Or.inr ⟨by omega, hy3, w, by omega, m, hr, hm⟩)
      | V =>
        obtain ⟨hy3, hr⟩ := run_V_some hr
        simp at hw
        exact Or.inr ⟨by omega, hy3, w, by omega, m, hr, hm⟩
  · rintro ((⟨w, hw, m, hr, hm⟩ | ⟨hK, hy3, w, hw, m, hr, hm⟩) | ⟨hK, hy3, w, hw, m, hr, hm⟩)
    · refine ⟨Letter.P :: w, ?_, m, ?_, hm⟩
      · rw [divisions_cons]; simpa using hw
      · rw [run_P]; exact hr
    · refine ⟨Letter.U :: w, ?_, m, ?_, hm⟩
      · rw [divisions_cons]; simp; omega
      · simp [run_U, hy3, hr]
    · refine ⟨Letter.V :: w, ?_, m, ?_, hm⟩
      · rw [divisions_cons]; simp; omega
      · simp [run_V, hy3, hr]

theorem query_iff (n y K : ℕ) : query n y K = true ↔ HasWord n y K := by
  rw [query]
  by_cases h1 : y < n
  · simp only [h1, ↓reduceIte]
    exact ⟨fun _ => ⟨[], by simp [divisions], y, by simp [run], h1⟩, fun _ => by simp⟩
  · by_cases h2 : n * 3 ^ K < (y + 1) * 2 ^ K
    · simp only [h1, h2, ↓reduceIte]
      constructor
      · intro h; exact absurd h (by simp)
      · rintro ⟨w, hw, m, hm, hmn⟩
        have := prune hm hw
        have : (m + 1) * 3 ^ K ≤ n * 3 ^ K := Nat.mul_le_mul_right _ hmn
        omega
    · simp only [h1, h2, ↓reduceIte]
      have hPc : (if hP : (4 * y + 3) * 2 ^ K ≤ n * 3 ^ K then query n (4 * y + 2) K else false)
          = true ↔ HasWord n (4 * y + 2) K := by
        by_cases hP : (4 * y + 3) * 2 ^ K ≤ n * 3 ^ K
        · rw [dite_eq_left_of_eq_true (eq_true hP)]
          have : qmeas n (4 * y + 2) K < qmeas n y K := qmeas_lt_P n y K hP
          exact query_iff n (4 * y + 2) K
        · rw [dite_eq_right_of_eq_false (eq_false hP)]
          constructor
          · intro h; exact absurd h (by simp)
          · rintro ⟨w, hw, m, hm, hmn⟩
            have : (4 * y + 3) * 2 ^ K ≤ (m + 1) * 3 ^ K := prune hm hw
            have : (m + 1) * 3 ^ K ≤ n * 3 ^ K := Nat.mul_le_mul_right _ hmn
            exact absurd (by omega) hP
      have hUc : (if hU : 0 < K ∧ y % 3 = 0 then query n (4 * y / 3) (K - 1) else false)
          = true ↔ (0 < K ∧ y % 3 = 0 ∧ HasWord n (4 * y / 3) (K - 1)) := by
        by_cases hU : 0 < K ∧ y % 3 = 0
        · rw [dite_eq_left_of_eq_true (eq_true hU)]
          have : qmeas n (4 * y / 3) (K - 1) < qmeas n y K := qmeas_lt_pred n y _ K hU.1
          rw [query_iff n (4 * y / 3) (K - 1)]
          tauto
        · rw [dite_eq_right_of_eq_false (eq_false hU)]
          simp only [Bool.false_eq_true, false_iff]
          tauto
      have hVc : (if hV : 0 < K ∧ y % 3 = 2 then query n ((2 * y - 1) / 3) (K - 1) else false)
          = true ↔ (0 < K ∧ y % 3 = 2 ∧ HasWord n ((2 * y - 1) / 3) (K - 1)) := by
        by_cases hV : 0 < K ∧ y % 3 = 2
        · rw [dite_eq_left_of_eq_true (eq_true hV)]
          have : qmeas n ((2 * y - 1) / 3) (K - 1) < qmeas n y K := qmeas_lt_pred n y _ K hV.1
          rw [query_iff n ((2 * y - 1) / 3) (K - 1)]
          tauto
        · rw [dite_eq_right_of_eq_false (eq_false hV)]
          simp only [Bool.false_eq_true, false_iff]
          tauto
      rw [hasWord_step h1]
      simp only [Bool.or_eq_true, hPc, hUc, hVc]
termination_by qmeas n y K

theorem S_zero : S 0 = 0 := by simp [S]

theorem iterate_S_zero (k : ℕ) : S^[k] 0 = 0 := Function.iterate_fixed S_zero k

theorem inv_S {l : Letter} {y z : ℕ} (h : inv l y = some z) : S z = y := by
  cases l with
  | P =>
    simp only [inv] at h
    injection h with h
    subst h
    unfold S
    split_ifs <;> omega
  | U =>
    simp only [inv] at h
    split_ifs at h with h1
    injection h with h
    subst h
    unfold S
    split_ifs <;> omega
  | V =>
    simp only [inv] at h
    split_ifs at h with h1
    injection h with h
    subst h
    unfold S
    split_ifs <;> omega

theorem run_S {w : List Letter} {y m : ℕ} (h : run w y = some m) : S^[w.length] m = y := by
  induction w generalizing y with
  | nil =>
    simp only [run, Option.some.injEq] at h
    subst h
    rfl
  | cons l w ih =>
    simp only [run] at h
    cases hi : inv l y with
    | none => rw [hi] at h; simp at h
    | some z =>
      rw [hi] at h
      have h' : run w z = some m := h
      rw [List.length_cons, Function.iterate_succ_apply', ih h']
      exact inv_S hi

theorem exists_letter (x : ℕ) :
    ∃ l, inv l (S x) = some x ∧ (l ≠ Letter.P ↔ isOU x) := by
  by_cases h2 : x % 2 = 1
  · have hS : S x = (3 * x + 1) / 2 := by simp [S, h2]
    have h3 : ((3 * x + 1) / 2) % 3 = 2 := by omega
    refine ⟨Letter.V, ?_, ?_⟩
    · rw [hS]
      simp only [inv, h3, ↓reduceIte]
      congr 1
      omega
    · simp [isOU, h2]
  · by_cases h4 : x % 4 = 0
    · have hS : S x = 3 * x / 4 := by simp [S, h2, h4]
      have h3 : (3 * x / 4) % 3 = 0 := by omega
      refine ⟨Letter.U, ?_, ?_⟩
      · rw [hS]
        simp only [inv, h3, ↓reduceIte]
        congr 1
        omega
      · simp [isOU, h4]
    · have hS : S x = (x - 2) / 4 := by simp [S, h2, h4]
      refine ⟨Letter.P, ?_, ?_⟩
      · rw [hS]
        simp only [inv]
        congr 1
        omega
      · simp [isOU, h2, h4]

/-- The number of o/u letters among the first `j` letters of the orbit of `m`. -/
def prefixCount (m j : ℕ) : ℕ :=
  ((Finset.range j).filter fun i => S^[i] m % 2 = 1 ∨ S^[i] m % 4 = 0).card

theorem orbit_word (m : ℕ) (j : ℕ) :
    ∃ w, run w (S^[j] m) = some m ∧ divisions w = prefixCount m j := by
  induction j with
  | zero => exact ⟨[], by simp [run], by simp [divisions, prefixCount]⟩
  | succ j ih =>
    obtain ⟨w, hw, hd⟩ := ih
    obtain ⟨l, hl, hc⟩ := exists_letter (S^[j] m)
    refine ⟨l :: w, ?_, ?_⟩
    · rw [Function.iterate_succ_apply']
      simp only [run, hl, Option.bind_some]
      exact hw
    · rw [divisions_cons, hd, prefixCount, prefixCount, Finset.card_filter, Finset.card_filter,
        Finset.sum_range_succ]
      by_cases hP : l = Letter.P
      · have : ¬ isOU (S^[j] m) := fun h => hc.mpr h hP
        simp only [isOU] at this
        simp [hP, this]
      · have := hc.mp hP
        simp only [isOU] at this
        simp [hP, this]

theorem nonzero_prefix {m i j : ℕ} (h : S^[j] m ≠ 0) (hij : i ≤ j) : S^[i] m ≠ 0 := by
  intro h0
  apply h
  have : S^[j] m = S^[j - i] (S^[i] m) := by
    rw [← Function.iterate_add_apply]
    congr 1
    omega
  rw [this, h0, iterate_S_zero]

theorem prefixCount_le {m j : ℕ} (hcert : ∃ t, S^[t] m = 0) (h : S^[j] m ≠ 0) :
    prefixCount m j ≤ ouCount m := by
  obtain ⟨t, ht⟩ := hcert
  have hfin : {j : ℕ | (∀ i ≤ j, S^[i] m ≠ 0) ∧ isOU (S^[j] m)}.Finite := by
    refine (Set.finite_Iio t).subset ?_
    rintro k ⟨hk, -⟩
    by_contra hkt
    have : t ≤ k := by simpa using hkt
    exact hk k le_rfl (by
      have : S^[k] m = S^[k - t] (S^[t] m) := by
        rw [← Function.iterate_add_apply]
        congr 1
        omega
      rw [this, ht, iterate_S_zero])
  unfold ouCount prefixCount
  rw [← Set.ncard_coe_finset]
  apply Set.ncard_le_ncard _ hfin
  intro i hi
  simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hi
  exact ⟨fun i' hi' => nonzero_prefix h (by omega), hi.2⟩

theorem claim : statement := by
  refine ⟨fun n y K _ => query_iff n y K, ?_, ?_⟩
  · intro n y K hn h1 h2
    have hD : (y + 1) * 2 ^ K ≤ n * 3 ^ K := by omega
    have hD' : ((y : ℤ) + 1) * 2 ^ K ≤ (n : ℤ) * 3 ^ K := by exact_mod_cast hD
    have h2K : (0 : ℤ) < 2 ^ K := by positivity
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [rankOf]
      linarith
    · unfold rankOf
      apply Prod.Lex.right
      push_cast
      nlinarith [mul_pos (by positivity : (0 : ℤ) < 3 * y + 2) h2K]
    · intro hK _
      unfold rankOf
      exact Prod.Lex.left _ _ (by omega)
    · intro hK _
      unfold rankOf
      exact Prod.Lex.left _ _ (by omega)
  · intro n K hn hcert hK y
    rw [query_iff]
    constructor
    · rintro ⟨w, hw, m, hr, hm⟩
      exact ⟨m, hm, w.length, run_S hr⟩
    · rintro ⟨m, hm, j, hj⟩
      by_cases hy : y = 0
      · exact ⟨[], by simp [divisions], y, by simp [run], by omega⟩
      · obtain ⟨w, hw, hd⟩ := orbit_word m j
        rw [hj] at hw
        refine ⟨w, ?_, m, hw, hm⟩
        rw [hd]
        exact (prefixCount_le (hcert m hm) (by rw [hj]; exact hy)).trans (hK.2 ⟨m, hm, rfl⟩)

end Collatz.L5822
