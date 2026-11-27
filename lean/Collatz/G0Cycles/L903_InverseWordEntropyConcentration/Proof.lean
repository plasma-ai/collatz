/-
Collatz/G0Cycles/L903_InverseWordEntropyConcentration/Proof.lean -- proof of
claim L903.

Wiki claim: wiki/theory/g0_cycles/L903_inverse_word_entropy_concentration (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exact inverse branches and the ternary transfer (4): roots congruent
  modulo `3^|w|` pass the same divisibility tests along `w`
  (`admissible_iff_of_dvd`), so every weight at `n ≡ -1 (mod 3^m)` equals
  the weight at `-1` (`weight_transfer`, `mass_transfer`,
  `wordLaw_transfer`); from a positive odd root every intermediate value is
  positive and odd (`walk_take_pos_odd`).
* The negative root: only `R_1` returns to `-1` (`eq_of_invStep_eq_neg_one`),
  so a word at `-1` is its leading ones followed by a path that never
  returns (`escapes_of_ne`, `escapes_leadOnes`, `allOnePrefix_of_le_leadOnes`),
  and the end value determines the word, the unique forward path
  (`walk_injective`).
* The telescoping bound (1): each step with output `z_j ≥ 3` costs at most
  `(3/4)^sigma (z_(j-1)/z_j)^sigma` (`step_bound`), so a word's weight is at
  most `rho^(escapes) * (1/z)^sigma` at its end value `z` (`word_bound`, with
  `b = (1/2)^sigma`, `b_eq`).
* The odd series (2): `(1/u)^sigma` telescopes against
  `((u-2)^(1-sigma) - u^(1-sigma))/(2(sigma-1))` (`term_le`,
  `series_partial`), bounding the sum over distinct odd `z ≥ 3` by
  `1/(2(sigma-1))` (`odd_series_le`).
* The bounds (3): a word outside the all-one prefix of length `m-t`
  escapes at least `t+1` times, so the complement mass is at most
  `rho^(t+1)/(2(sigma-1))` (`compl_sum_le`, `compl_tsum_le`; summing the
  injective end values once, below the card's sum over first-arrival
  times); the complete mass lies in `[1, B(b)]` (`total_sum_le`,
  `summable_weight`, `one_le_mass`, `mass_le_bigB`, `tail_le`), giving the
  prefix bound (`prefixProb_eq`, `prefix_bound`, `prefixProb_le_one`).
* The moment (5) and entropy (6): the tilted law is the law at `b'`
  (`moment_term`, `moment_le`); the tangent line of `exp` gives Jensen's
  inequality (`tangent_le`, `exp_mean_le`), bounding the mean deficit
  (`summable_mean`, `mean_le`); the entropy is
  `log mass + log(1/b) E D` (`entropy_term`, `entropy_eq`, `entropy_le`).
* `claim` composes these at every root of the class (`root_claims`) and for
  the family `n_m = 2*3^m - 1` (`familyRoot_inClass`, `family_claims`, the
  prefix error tending to zero).
-/
import Collatz.G0Cycles.L903_InverseWordEntropyConcentration.Statement

namespace Collatz.L903

open Classical

/-! Exact inverse branches and the ternary transfer (4) -/

theorem three_mul_invStep {a : ℕ} {x : ℤ} (h : (3 : ℤ) ∣ 2 ^ a * x - 1) :
    3 * invStep a x = 2 ^ a * x - 1 :=
  Int.mul_ediv_cancel' h

theorem odd_invStep {a : ℕ} {x : ℤ} (ha : 1 ≤ a) (h : (3 : ℤ) ∣ 2 ^ a * x - 1) :
    Odd (invStep a x) := by
  have e := three_mul_invStep h
  obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  have : Odd (3 * invStep (a' + 1) x) := by
    rw [e]
    exact ⟨2 ^ a' * x - 1, by ring⟩
  exact (Int.odd_mul.mp this).2

theorem admissible_iff_of_dvd : ∀ (w : List ℕ) (x x' : ℤ),
    (3 : ℤ) ^ w.length ∣ x - x' → (Admissible w x ↔ Admissible w x')
  | [], _, _, _ => by simp [Admissible]
  | a :: w, x, x', h => by
    simp only [List.length_cons, pow_succ] at h
    have h3 : (3 : ℤ) ∣ 2 ^ a * x - 1 - (2 ^ a * x' - 1) := by
      have : (3 : ℤ) ∣ x - x' := dvd_trans (dvd_mul_left _ _) h
      have e : 2 ^ a * x - 1 - (2 ^ a * x' - 1) = 2 ^ a * (x - x') := by ring
      rw [e]
      exact dvd_mul_of_dvd_right this _
    have key : (3 : ℤ) ∣ 2 ^ a * x - 1 → (3 : ℤ) ∣ 2 ^ a * x' - 1 →
        (3 : ℤ) ^ w.length ∣ invStep a x - invStep a x' := by
      intro hx hx'
      obtain ⟨c, hc⟩ := h
      have e1 := three_mul_invStep hx
      have e2 := three_mul_invStep hx'
      refine ⟨2 ^ a * c, ?_⟩
      have : 3 * (invStep a x - invStep a x') = 3 * (3 ^ w.length * (2 ^ a * c)) := by
        rw [mul_sub, e1, e2]
        linear_combination 2 ^ a * hc
      exact mul_left_cancel₀ (by norm_num) this
    constructor
    · rintro ⟨ha, hx, hw⟩
      have hx' : (3 : ℤ) ∣ 2 ^ a * x' - 1 := by
        have := dvd_sub hx h3
        rwa [sub_sub_cancel] at this
      exact ⟨ha, hx', (admissible_iff_of_dvd w _ _ (key hx hx')).mp hw⟩
    · rintro ⟨ha, hx', hw⟩
      have hx : (3 : ℤ) ∣ 2 ^ a * x - 1 := by
        have := dvd_add hx' h3
        rwa [add_sub_cancel] at this
      exact ⟨ha, hx, (admissible_iff_of_dvd w _ _ (key hx hx')).mpr hw⟩

theorem walk_take_pos_odd : ∀ (w : List ℕ) (x : ℤ), Admissible w x → 0 < x → Odd x →
    ∀ j : ℕ, 0 < walk (w.take j) x ∧ Odd (walk (w.take j) x)
  | [], x, _, hx, ho, j => by simp [walk, hx, ho]
  | a :: w, x, ⟨ha, h3, hw⟩, hx, ho, j => by
    cases j with
    | zero => simp [walk, hx, ho]
    | succ j =>
      simp only [List.take_succ_cons, walk]
      have e := three_mul_invStep h3
      have hpos : 0 < invStep a x := by
        have h2 : (2 : ℤ) ≤ 2 ^ a := by
          calc (2 : ℤ) = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ a := pow_le_pow_right₀ (by norm_num) ha
        nlinarith
      exact walk_take_pos_odd w _ hw hpos (odd_invStep ha h3) j

/-! The negative root -1 -/

theorem invStep_one_neg_one : invStep 1 (-1) = -1 := by
  norm_num [invStep]

theorem eq_of_invStep_eq_neg_one {a : ℕ} {x : ℤ} (ha : 1 ≤ a)
    (h3 : (3 : ℤ) ∣ 2 ^ a * x - 1) (h : invStep a x = -1) : x = -1 ∧ a = 1 := by
  have e := three_mul_invStep h3
  rw [h] at e
  obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  have e2 : 2 ^ a' * x = -1 := by
    rw [pow_succ] at e
    linarith
  have ha' : a' = 0 := by
    rcases Nat.eq_zero_or_pos a' with h0 | h0
    · exact h0
    · exfalso
      have h2 : (2 : ℤ) ≤ 2 ^ a' := by
        calc (2 : ℤ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ a' := pow_le_pow_right₀ (by norm_num) h0
      have hx : 0 < -x := by nlinarith
      nlinarith
  subst ha'
  simp at e2
  exact ⟨by linarith, rfl⟩

theorem invStep_le_neg_one {a : ℕ} {x : ℤ} (h3 : (3 : ℤ) ∣ 2 ^ a * x - 1) (hx : x ≤ -1) :
    invStep a x ≤ -1 := by
  have e := three_mul_invStep h3
  have : (1 : ℤ) ≤ 2 ^ a := one_le_pow₀ (by norm_num)
  nlinarith

theorem walk_le_neg_one : ∀ (w : List ℕ) (x : ℤ), Admissible w x → x ≤ -1 → walk w x ≤ -1
  | [], _, _, hx => hx
  | _ :: w, _, ⟨_, h3, hw⟩, hx => walk_le_neg_one w _ hw (invStep_le_neg_one h3 hx)

theorem odd_walk : ∀ (w : List ℕ) (x : ℤ), Admissible w x → Odd x → Odd (walk w x)
  | [], _, _, hx => hx
  | _ :: w, _, ⟨ha, h3, hw⟩, _ => odd_walk w _ hw (odd_invStep ha h3)

theorem length_le_sum : ∀ (w : List ℕ) (x : ℤ), Admissible w x → w.length ≤ w.sum
  | [], _, _ => le_rfl
  | a :: w, _, ⟨ha, _, hw⟩ => by
    have := length_le_sum w _ hw
    simp only [List.length_cons, List.sum_cons]
    omega

/-- The number of steps of `w` from `x` whose output is not `-1`. -/
def escapes : List ℕ → ℤ → ℕ
  | [], _ => 0
  | a :: w, x => (if invStep a x = -1 then 0 else 1) + escapes w (invStep a x)

/-- The number of leading letters of `w` equal to 1. -/
def leadOnes : List ℕ → ℕ
  | [] => 0
  | a :: w => if a = 1 then leadOnes w + 1 else 0

theorem escapes_of_ne : ∀ (w : List ℕ) (x : ℤ), Admissible w x → x ≤ -1 → x ≠ -1 →
    escapes w x = w.length ∧ walk w x ≠ -1
  | [], _, _, _, hne => ⟨rfl, hne⟩
  | a :: w, x, ⟨ha, h3, hw⟩, hx, hne => by
    have hR : invStep a x ≠ -1 := fun h => hne (eq_of_invStep_eq_neg_one ha h3 h).1
    obtain ⟨h1, h2⟩ := escapes_of_ne w _ hw (invStep_le_neg_one h3 hx) hR
    refine ⟨?_, h2⟩
    simp only [escapes, hR, ite_false, h1, List.length_cons]
    omega

theorem escapes_leadOnes : ∀ (w : List ℕ), Admissible w (-1) →
    escapes w (-1) + leadOnes w = w.length ∧ (leadOnes w < w.length → walk w (-1) ≠ -1)
  | [], _ => by simp [escapes, leadOnes]
  | a :: w, ⟨ha, h3, hw⟩ => by
    by_cases h1 : a = 1
    · subst h1
      rw [invStep_one_neg_one] at hw
      obtain ⟨e, f⟩ := escapes_leadOnes w hw
      simp only [escapes, leadOnes, walk, invStep_one_neg_one, ite_true, List.length_cons]
      exact ⟨by omega, fun h => f (by omega)⟩
    · have hR : invStep a (-1) ≠ -1 := fun h => h1 (eq_of_invStep_eq_neg_one ha h3 h).2
      obtain ⟨e, f⟩ := escapes_of_ne w _ hw (invStep_le_neg_one h3 le_rfl) hR
      simp only [escapes, leadOnes, walk, hR, h1, ite_false, List.length_cons]
      exact ⟨by omega, fun _ => f⟩

theorem getElem_eq_one_of_lt_leadOnes : ∀ (w : List ℕ) (i : ℕ) (hi : i < w.length),
    i < leadOnes w → w[i] = 1
  | [], i, hi, _ => absurd hi (by simp)
  | a :: w, i, hi, h => by
    by_cases ha : a = 1
    · cases i with
      | zero => simpa using ha
      | succ i =>
        simp only [leadOnes, ha, ite_true] at h
        simp only [List.getElem_cons_succ]
        exact getElem_eq_one_of_lt_leadOnes w i (by simpa using hi) (by omega)
    · simp [leadOnes, ha] at h

theorem allOnePrefix_of_le_leadOnes {m k : ℕ} (a : Fin m → ℕ) (h : k ≤ leadOnes (List.ofFn a)) :
    allOnePrefix k a := by
  intro i hi
  have := getElem_eq_one_of_lt_leadOnes (List.ofFn a) i (by simp) (by omega)
  simpa [List.getElem_ofFn] using this

theorem eq_of_two_pow_mul_eq_aux {a a' : ℕ} {y y' : ℤ} (hy : Odd y)
    (h : 2 ^ a * y = 2 ^ a' * y') (hle : a ≤ a') : a = a' ∧ y = y' := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
  have h2 : y = 2 ^ d * y' := by
    rw [pow_add, mul_assoc] at h
    exact mul_left_cancel₀ (by positivity) h
  cases d with
  | zero => simpa using h2
  | succ d =>
    exfalso
    rw [h2, pow_succ] at hy
    exact Int.not_even_iff_odd.mpr hy ⟨2 ^ d * y', by ring⟩

theorem eq_of_two_pow_mul_eq {a a' : ℕ} {y y' : ℤ} (hy : Odd y) (hy' : Odd y')
    (h : 2 ^ a * y = 2 ^ a' * y') : a = a' ∧ y = y' := by
  rcases le_total a a' with hle | hle
  · exact eq_of_two_pow_mul_eq_aux hy h hle
  · obtain ⟨h1, h2⟩ := eq_of_two_pow_mul_eq_aux hy' h.symm hle
    exact ⟨h1.symm, h2.symm⟩

theorem walk_injective : ∀ (w w' : List ℕ) (x x' : ℤ), Admissible w x → Admissible w' x' →
    w.length = w'.length → Odd x → Odd x' → walk w x = walk w' x' → x = x' ∧ w = w'
  | [], [], _, _, _, _, _, _, _, h => ⟨h, rfl⟩
  | [], _ :: _, _, _, _, _, hl, _, _, _ => absurd hl (by simp)
  | _ :: _, [], _, _, _, _, hl, _, _, _ => absurd hl (by simp)
  | a :: w, a' :: w', x, x', ⟨ha, h3, hw⟩, ⟨ha', h3', hw'⟩, hl, hx, hx', h => by
    obtain ⟨e1, e2⟩ := walk_injective w w' _ _ hw hw' (by simpa using hl)
      (odd_invStep ha h3) (odd_invStep ha' h3') h
    have k1 := three_mul_invStep h3
    have k2 := three_mul_invStep h3'
    have : 2 ^ a * x = 2 ^ a' * x' := by
      rw [e1] at k1
      linarith
    obtain ⟨rfl, rfl⟩ := eq_of_two_pow_mul_eq hx hx' this
    exact ⟨rfl, by rw [e2]⟩

/-! The telescoping bound (1) -/

theorem step_bound {σ : ℝ} (hσ : 0 ≤ σ) {a : ℕ} {x : ℤ} (ha : 1 ≤ a)
    (h3 : (3 : ℤ) ∣ 2 ^ a * x - 1) (hx : x ≤ -1) :
    ((1 / 2 : ℝ) ^ σ) ^ (a - 1) ≤
      ((3 / 4 : ℝ) ^ σ) ^ (if invStep a x = -1 then 0 else 1) *
        (-(x : ℝ) / -(invStep a x : ℝ)) ^ σ := by
  have k := three_mul_invStep h3
  have hR := invStep_le_neg_one h3 hx
  have hxr : (x : ℝ) ≤ -1 := by exact_mod_cast hx
  split_ifs with h
  · obtain ⟨-, rfl⟩ := eq_of_invStep_eq_neg_one ha h3 h
    rw [h]
    simp only [Nat.sub_self, pow_zero, one_mul]
    push_cast
    rw [neg_neg, div_one]
    exact Real.one_le_rpow (by linarith) hσ
  · have hR3 : invStep a x ≤ -3 := by
      obtain ⟨c, hc⟩ := odd_invStep ha h3
      omega
    have hR3r : (invStep a x : ℝ) ≤ -3 := by exact_mod_cast hR3
    obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
    have kr : 3 * (invStep (a' + 1) x : ℝ) = 2 * ((2 : ℝ) ^ a' * (x : ℝ)) - 1 := by
      have := congrArg (fun z : ℤ => (z : ℝ)) k
      push_cast at this
      rw [this]
      ring
    simp only [Nat.add_sub_cancel, pow_one]
    rw [Real.rpow_pow_comm (by norm_num), ← Real.mul_rpow (by norm_num)
      (div_nonneg (by linarith) (by linarith))]
    apply Real.rpow_le_rpow (by positivity) _ hσ
    have hP : (0 : ℝ) < 2 ^ a' := by positivity
    have hY : (0 : ℝ) < -(invStep (a' + 1) x : ℝ) := by linarith
    rw [one_div_pow, div_le_iff₀ hP]
    have e : 3 / 4 * (-(x : ℝ) / -(invStep (a' + 1) x : ℝ)) * 2 ^ a' =
        3 * (-((2 : ℝ) ^ a' * (x : ℝ))) / (4 * -(invStep (a' + 1) x : ℝ)) := by
      field_simp
    rw [e, le_div_iff₀ (by positivity)]
    linarith

theorem word_bound {σ : ℝ} (hσ : 0 ≤ σ) : ∀ (w : List ℕ) (x : ℤ), Admissible w x → x ≤ -1 →
    ((1 / 2 : ℝ) ^ σ) ^ (w.sum - w.length) ≤
      ((3 / 4 : ℝ) ^ σ) ^ escapes w x * (-(x : ℝ) / -(walk w x : ℝ)) ^ σ
  | [], x, _, hx => by
    have hxr : (x : ℝ) ≤ -1 := by exact_mod_cast hx
    simp only [walk, escapes, List.sum_nil, List.length_nil, Nat.sub_self, pow_zero, one_mul]
    rw [div_self (by linarith), Real.one_rpow]
  | a :: w, x, ⟨ha, h3, hw⟩, hx => by
    have hR := invStep_le_neg_one h3 hx
    have ih := word_bound hσ w _ hw hR
    have hs := step_bound hσ ha h3 hx
    have hlen := length_le_sum w _ hw
    have e : (a :: w).sum - (a :: w).length = (a - 1) + (w.sum - w.length) := by
      simp only [List.sum_cons, List.length_cons]
      omega
    have hxr : (x : ℝ) ≤ -1 := by exact_mod_cast hx
    have hRr : (invStep a x : ℝ) ≤ -1 := by exact_mod_cast hR
    have hWr : (walk w (invStep a x) : ℝ) ≤ -1 := by exact_mod_cast walk_le_neg_one w _ hw hR
    rw [e, pow_add]
    calc ((1 / 2 : ℝ) ^ σ) ^ (a - 1) * ((1 / 2 : ℝ) ^ σ) ^ (w.sum - w.length)
        ≤ (((3 / 4 : ℝ) ^ σ) ^ (if invStep a x = -1 then 0 else 1) *
            (-(x : ℝ) / -(invStep a x : ℝ)) ^ σ) *
          (((3 / 4 : ℝ) ^ σ) ^ escapes w (invStep a x) *
            (-(invStep a x : ℝ) / -(walk w (invStep a x) : ℝ)) ^ σ) :=
          mul_le_mul hs ih (by positivity) (mul_nonneg (by positivity)
            (Real.rpow_nonneg (div_nonneg (by linarith) (by linarith)) _))
      _ = ((3 / 4 : ℝ) ^ σ) ^ escapes (a :: w) x * (-(x : ℝ) / -(walk (a :: w) x : ℝ)) ^ σ := by
        have hm : (-(x : ℝ) / -(invStep a x : ℝ)) ^ σ *
            (-(invStep a x : ℝ) / -(walk w (invStep a x) : ℝ)) ^ σ =
            (-(x : ℝ) / -(walk w (invStep a x) : ℝ)) ^ σ := by
          rw [← Real.mul_rpow (div_nonneg (by linarith) (by linarith))
            (div_nonneg (by linarith) (by linarith))]
          congr 1
          have hR0 : (invStep a x : ℝ) ≠ 0 := ne_of_lt (by linarith)
          have hW0 : (walk w (invStep a x) : ℝ) ≠ 0 := ne_of_lt (by linarith)
          field_simp
        simp only [escapes, walk, pow_add]
        rw [← hm]
        ring

/-! The odd series (2) -/

theorem term_le {s u : ℝ} (hs : 0 < s) (hu : 3 ≤ u) :
    (1 / u) ^ (s + 1) ≤ ((1 / (u - 2)) ^ s - (1 / u) ^ s) / (2 * s) := by
  have hu0 : 0 < u := by linarith
  have hv0 : 0 < u - 2 := by linarith
  have e1 : (1 / u) ^ (s + 1) = (1 / u) ^ s * (1 / u) := by
    rw [Real.rpow_add (by positivity), Real.rpow_one]
  have e2 : (1 / (u - 2)) ^ s = (1 / u) ^ s * (u / (u - 2)) ^ s := by
    rw [← Real.mul_rpow (by positivity) (by positivity)]
    congr 1
    field_simp
  have hlog : 2 / u ≤ Real.log (u / (u - 2)) := by
    have := Real.one_sub_inv_le_log_of_pos (show 0 < u / (u - 2) by positivity)
    have e : 1 - (u / (u - 2))⁻¹ = 2 / u := by
      field_simp
      ring
    linarith
  have hexp : 1 + 2 * s / u ≤ (u / (u - 2)) ^ s := by
    rw [Real.rpow_def_of_pos (by positivity)]
    have := Real.add_one_le_exp (Real.log (u / (u - 2)) * s)
    have h2 : 2 * s / u ≤ Real.log (u / (u - 2)) * s := by
      calc 2 * s / u = 2 / u * s := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right hlog hs.le
    linarith
  rw [e1, e2, le_div_iff₀ (by positivity)]
  calc (1 / u) ^ s * (1 / u) * (2 * s) = (1 / u) ^ s * (1 + 2 * s / u) - (1 / u) ^ s := by ring
    _ ≤ (1 / u) ^ s * (u / (u - 2)) ^ s - (1 / u) ^ s := by gcongr

theorem series_partial {s : ℝ} (hs : 0 < s) : ∀ K : ℕ,
    ∑ k ∈ Finset.range K, (1 / (2 * (k : ℝ) + 3)) ^ (s + 1) ≤
      (1 - (1 / (2 * (K : ℝ) + 1)) ^ s) / (2 * s)
  | 0 => by simp
  | K + 1 => by
    rw [Finset.sum_range_succ]
    have ih := series_partial hs K
    have ht := term_le hs (show (3 : ℝ) ≤ 2 * K + 3 by have := (Nat.cast_nonneg (α := ℝ) K); linarith)
    have e : (2 * (K : ℝ) + 3) - 2 = 2 * K + 1 := by ring
    rw [e] at ht
    have e2 : (2 * ((K + 1 : ℕ) : ℝ) + 1) = 2 * K + 3 := by push_cast; ring
    rw [e2]
    have : (1 - (1 / (2 * (K : ℝ) + 1)) ^ s) / (2 * s) +
        ((1 / (2 * (K : ℝ) + 1)) ^ s - (1 / (2 * (K : ℝ) + 3)) ^ s) / (2 * s) =
        (1 - (1 / (2 * (K : ℝ) + 3)) ^ s) / (2 * s) := by ring
    linarith

theorem odd_series_le {s : ℝ} (hs : 0 < s) (T : Finset ℤ) (hT : ∀ y ∈ T, 3 ≤ y ∧ Odd y) :
    ∑ y ∈ T, (1 / (y : ℝ)) ^ (s + 1) ≤ 1 / (2 * s) := by
  set K := T.sup Int.toNat
  have hsub : T ⊆ (Finset.range K).image (fun k : ℕ => (2 * k + 3 : ℤ)) := by
    intro y hy
    obtain ⟨h3, c, hc⟩ := hT y hy
    rw [Finset.mem_image]
    have : y.toNat ≤ K := Finset.le_sup (f := Int.toNat) hy
    refine ⟨(c - 1).toNat, ?_, ?_⟩
    · rw [Finset.mem_range]
      omega
    · omega
  calc ∑ y ∈ T, (1 / (y : ℝ)) ^ (s + 1)
      ≤ ∑ y ∈ (Finset.range K).image (fun k : ℕ => (2 * k + 3 : ℤ)), (1 / (y : ℝ)) ^ (s + 1) := by
        apply Finset.sum_le_sum_of_subset_of_nonneg hsub
        intro y hy _
        obtain ⟨k, _, rfl⟩ := Finset.mem_image.mp hy
        positivity
    _ = ∑ k ∈ Finset.range K, (1 / (2 * (k : ℝ) + 3)) ^ (s + 1) := by
        rw [Finset.sum_image (by intro i _ j _ h; simp at h; omega)]
        push_cast
        rfl
    _ ≤ (1 - (1 / (2 * (K : ℝ) + 1)) ^ s) / (2 * s) := series_partial hs K
    _ ≤ 1 / (2 * s) := by
        have : 0 ≤ (1 / (2 * (K : ℝ) + 1)) ^ s := by positivity
        gcongr
        linarith

/-! Parameters and root weights -/

theorem one_lt_sigma {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) : 1 < sigma b := by
  have h := Real.logb_lt_logb one_lt_two hb hb2
  rw [one_div, Real.logb_inv, Real.logb_self_eq_one one_lt_two] at h
  unfold sigma
  linarith

theorem b_eq {b : ℝ} (hb : 0 < b) : b = (1 / 2 : ℝ) ^ sigma b := by
  rw [sigma, one_div, Real.inv_rpow (by norm_num), Real.rpow_neg (by norm_num), inv_inv,
    Real.rpow_logb (by norm_num) (by norm_num) hb]

theorem rho_pos (b : ℝ) : 0 < rho b :=
  Real.rpow_pos_of_pos (by norm_num) _

theorem rho_lt_one {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) : rho b < 1 :=
  Real.rpow_lt_one (by norm_num) (by norm_num) (by linarith [one_lt_sigma hb hb2])

theorem tail_le {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (t : ℕ) :
    rho b ^ t * (1 / (2 * (sigma b - 1))) ≤ rho b ^ t / (2 * (sigma b - 1) * (1 - rho b)) := by
  have hσ := one_lt_sigma hb hb2
  have hρ := rho_pos b
  have hρ1 := rho_lt_one hb hb2
  rw [← div_eq_mul_one_div]
  apply div_le_div_of_nonneg_left (by positivity)
    (mul_pos (mul_pos two_pos (by linarith)) (by linarith))
  nlinarith [mul_pos (sub_pos.2 hσ) hρ]

theorem one_le_bigB {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) : 1 ≤ bigB b := by
  have hσ := one_lt_sigma hb hb2
  have hρ := rho_pos b
  have hρ1 := rho_lt_one hb hb2
  have : 0 ≤ rho b / (2 * (sigma b - 1) * (1 - rho b)) :=
    div_nonneg hρ.le (mul_pos (mul_pos two_pos (by linarith)) (by linarith)).le
  unfold bigB
  linarith

theorem weight_nonneg {m : ℕ} {n : ℤ} {b : ℝ} (hb : 0 ≤ b) (a : Fin m → ℕ) :
    0 ≤ weight m n b a := by
  unfold weight
  split_ifs <;> positivity

theorem weight_le_one {m : ℕ} {n : ℤ} {b : ℝ} (hb : 0 ≤ b) (hb1 : b ≤ 1) (a : Fin m → ℕ) :
    weight m n b a ≤ 1 := by
  unfold weight
  split_ifs
  · exact pow_le_one₀ hb hb1
  · norm_num

theorem deficit_eq {m : ℕ} (a : Fin m → ℕ) :
    deficit a = (List.ofFn a).sum - (List.ofFn a).length := by
  simp [deficit, List.sum_ofFn]

theorem admissible_replicate_one : ∀ m : ℕ, Admissible (List.replicate m 1) (-1)
  | 0 => trivial
  | m + 1 => ⟨le_rfl, by norm_num, by rw [invStep_one_neg_one]; exact admissible_replicate_one m⟩

theorem weight_ones (m : ℕ) (b : ℝ) : weight m (-1) b (fun _ => 1) = 1 := by
  simp [weight, admissible_replicate_one m, deficit]

/-! The first-arrival bounds (3) at the root -1 -/

theorem compl_sum_le {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) {m t : ℕ} (ht : t ≤ m)
    (F : Finset (Fin m → ℕ)) :
    ∑ a ∈ F, (if allOnePrefix (m - t) a then 0 else weight m (-1) b a) ≤
      rho b ^ (t + 1) * (1 / (2 * (sigma b - 1))) := by
  have hσ := one_lt_sigma hb hb2
  set S := F.filter (fun a => Admissible (List.ofFn a) (-1) ∧ ¬ allOnePrefix (m - t) a) with hS
  set y : (Fin m → ℕ) → ℤ := fun a => -(walk (List.ofFn a) (-1)) with hy_def
  have hfacts : ∀ a ∈ S, t + 1 ≤ escapes (List.ofFn a) (-1) ∧ 3 ≤ y a ∧ Odd (y a) := by
    intro a ha
    obtain ⟨hadm, hpre⟩ := (Finset.mem_filter.mp ha).2
    have hl : ¬ (m - t ≤ leadOnes (List.ofFn a)) :=
      fun h => hpre (allOnePrefix_of_le_leadOnes a h)
    obtain ⟨e, f⟩ := escapes_leadOnes _ hadm
    rw [List.length_ofFn] at e f
    have hne := f (by omega)
    have hle := walk_le_neg_one _ _ hadm le_rfl
    have hodd := odd_walk _ _ hadm ⟨-1, by norm_num⟩
    refine ⟨by omega, ?_, hodd.neg⟩
    obtain ⟨c, hc⟩ := hodd
    simp only [hy_def]
    omega
  have hpt : ∀ a ∈ S, weight m (-1) b a ≤ rho b ^ (t + 1) * (1 / (y a : ℝ)) ^ sigma b := by
    intro a ha
    obtain ⟨hesc, hy3, -⟩ := hfacts a ha
    have hadm : Admissible (List.ofFn a) (-1) := (Finset.mem_filter.mp ha).2.1
    have hy3r : (3 : ℝ) ≤ (y a : ℝ) := by exact_mod_cast hy3
    calc weight m (-1) b a
        = ((1 / 2 : ℝ) ^ sigma b) ^ ((List.ofFn a).sum - (List.ofFn a).length) := by
          simp only [weight, hadm, ite_true]
          rw [deficit_eq, ← b_eq hb]
      _ ≤ ((3 / 4 : ℝ) ^ sigma b) ^ escapes (List.ofFn a) (-1) *
            (-((-1 : ℤ) : ℝ) / -(walk (List.ofFn a) (-1) : ℝ)) ^ sigma b :=
          word_bound (by linarith) _ _ hadm le_rfl
      _ = rho b ^ escapes (List.ofFn a) (-1) * (1 / (y a : ℝ)) ^ sigma b := by
          simp [rho, hy_def]
      _ ≤ rho b ^ (t + 1) * (1 / (y a : ℝ)) ^ sigma b := by
          apply mul_le_mul_of_nonneg_right _ (Real.rpow_nonneg (by positivity) _)
          exact pow_le_pow_of_le_one (rho_pos b).le (rho_lt_one hb hb2).le hesc
  have hinj : Set.InjOn y S := by
    intro a ha a' ha' h
    have hadm := (Finset.mem_filter.mp ha).2.1
    have hadm' := (Finset.mem_filter.mp ha').2.1
    have hw : walk (List.ofFn a) (-1) = walk (List.ofFn a') (-1) := by
      simpa [hy_def] using h
    exact List.ofFn_injective
      (walk_injective _ _ _ _ hadm hadm' (by simp) ⟨-1, by norm_num⟩ ⟨-1, by norm_num⟩ hw).2
  calc ∑ a ∈ F, (if allOnePrefix (m - t) a then 0 else weight m (-1) b a)
      = ∑ a ∈ S, weight m (-1) b a := by
        rw [hS, Finset.sum_filter]
        apply Finset.sum_congr rfl
        intro a _
        by_cases h1 : Admissible (List.ofFn a) (-1) <;> by_cases h2 : allOnePrefix (m - t) a <;>
          simp [h1, h2, weight]
    _ ≤ ∑ a ∈ S, rho b ^ (t + 1) * (1 / (y a : ℝ)) ^ sigma b := Finset.sum_le_sum hpt
    _ = rho b ^ (t + 1) * ∑ z ∈ S.image y, (1 / (z : ℝ)) ^ ((sigma b - 1) + 1) := by
        rw [← Finset.mul_sum, Finset.sum_image hinj, sub_add_cancel]
    _ ≤ rho b ^ (t + 1) * (1 / (2 * (sigma b - 1))) := by
        apply mul_le_mul_of_nonneg_left _ (pow_nonneg (rho_pos b).le _)
        apply odd_series_le (by linarith)
        intro z hz
        obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hz
        exact ⟨(hfacts a ha).2.1, (hfacts a ha).2.2⟩

theorem total_sum_le {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) {m : ℕ} (F : Finset (Fin m → ℕ)) :
    ∑ a ∈ F, weight m (-1) b a ≤ 1 + rho b * (1 / (2 * (sigma b - 1))) := by
  have hsplit : ∑ a ∈ F, weight m (-1) b a =
      ∑ a ∈ F, (if allOnePrefix m a then weight m (-1) b a else 0) +
        ∑ a ∈ F, (if allOnePrefix m a then 0 else weight m (-1) b a) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro a _
    split_ifs <;> simp
  have h1 : ∑ a ∈ F, (if allOnePrefix m a then weight m (-1) b a else 0) ≤ 1 := by
    calc ∑ a ∈ F, (if allOnePrefix m a then weight m (-1) b a else 0)
        ≤ ∑ a ∈ F, (if a = (fun _ => 1) then (1 : ℝ) else 0) := by
          apply Finset.sum_le_sum
          intro a _
          split_ifs with h h'
          · exact weight_le_one hb.le (by linarith) a
          · exact absurd (funext fun i => h i i.2) h'
          · norm_num
          · norm_num
      _ ≤ 1 := by
          rw [Finset.sum_ite_eq']
          split_ifs <;> norm_num
  have h2 := compl_sum_le hb hb2 (Nat.zero_le m) F
  simp only [Nat.sub_zero, zero_add, pow_one] at h2
  linarith

theorem summable_weight {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) :
    Summable (weight m (-1) b) :=
  summable_of_sum_le (fun a => weight_nonneg hb.le a) (total_sum_le hb hb2)

theorem one_le_mass {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) : 1 ≤ mass m (-1) b := by
  rw [← weight_ones m b]
  exact (summable_weight hb hb2 m).le_tsum _ (fun j _ => weight_nonneg hb.le j)

theorem mass_le_bigB {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) : mass m (-1) b ≤ bigB b := by
  have h := Real.tsum_le_of_sum_le (fun a => weight_nonneg hb.le a) (total_sum_le (m := m) hb hb2)
  have h1 := tail_le hb hb2 1
  rw [pow_one] at h1
  unfold mass bigB
  linarith

theorem compl_tsum_le {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) {m t : ℕ} (ht : t ≤ m) :
    ∑' a : Fin m → ℕ, (if allOnePrefix (m - t) a then 0 else weight m (-1) b a) ≤
      rho b ^ (t + 1) * (1 / (2 * (sigma b - 1))) :=
  Real.tsum_le_of_sum_le (fun a => by split_ifs; exact le_rfl; exact weight_nonneg hb.le a)
    (compl_sum_le hb hb2 ht)

theorem prefixProb_eq {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m k : ℕ) :
    prefixProb m (-1) b k = 1 -
      (∑' a : Fin m → ℕ, (if allOnePrefix k a then 0 else weight m (-1) b a)) / mass m (-1) b := by
  have hW := summable_weight hb hb2 m
  have hZ : 0 < mass m (-1) b := lt_of_lt_of_le one_pos (one_le_mass hb hb2 m)
  have hfE : Summable (fun a : Fin m → ℕ => if allOnePrefix k a then weight m (-1) b a else 0) :=
    Summable.of_nonneg_of_le (fun a => by split_ifs; exact weight_nonneg hb.le a; exact le_rfl)
      (fun a => by split_ifs; exact le_rfl; exact weight_nonneg hb.le a) hW
  have hfC : Summable (fun a : Fin m → ℕ => if allOnePrefix k a then 0 else weight m (-1) b a) :=
    Summable.of_nonneg_of_le (fun a => by split_ifs; exact le_rfl; exact weight_nonneg hb.le a)
      (fun a => by split_ifs; exact weight_nonneg hb.le a; exact le_rfl) hW
  have hsplit : mass m (-1) b =
      ∑' a : Fin m → ℕ, (if allOnePrefix k a then weight m (-1) b a else 0) +
        ∑' a : Fin m → ℕ, (if allOnePrefix k a then 0 else weight m (-1) b a) := by
    rw [← hfE.tsum_add hfC, mass]
    apply tsum_congr
    intro a
    split_ifs <;> simp
  have hprob : prefixProb m (-1) b k =
      (∑' a : Fin m → ℕ, (if allOnePrefix k a then weight m (-1) b a else 0)) / mass m (-1) b := by
    rw [prefixProb, ← tsum_div_const]
    apply tsum_congr
    intro a
    simp only [wordLaw]
    split_ifs <;> simp
  rw [hprob, eq_sub_iff_add_eq, ← add_div, ← hsplit, div_self hZ.ne']

theorem compl_tsum_nonneg {b : ℝ} (hb : 0 < b) (m k : ℕ) :
    0 ≤ ∑' a : Fin m → ℕ, (if allOnePrefix k a then 0 else weight m (-1) b a) :=
  tsum_nonneg (fun a => by split_ifs; exact le_rfl; exact weight_nonneg hb.le a)

theorem prefix_bound {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) {m t : ℕ} (ht : t ≤ m) :
    1 - rho b ^ (t + 1) / (2 * (sigma b - 1) * (1 - rho b)) ≤ prefixProb m (-1) b (m - t) := by
  rw [prefixProb_eq hb hb2]
  have h1 := compl_tsum_le hb hb2 ht
  have h0 := compl_tsum_nonneg hb m (m - t)
  have h2 := div_le_self h0 (one_le_mass hb hb2 m)
  have h3 := tail_le hb hb2 (t + 1)
  linarith

theorem prefixProb_le_one {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m k : ℕ) :
    prefixProb m (-1) b k ≤ 1 := by
  rw [prefixProb_eq hb hb2]
  have h0 := compl_tsum_nonneg hb m k
  have hZ : 0 < mass m (-1) b := lt_of_lt_of_le one_pos (one_le_mass hb hb2 m)
  have := div_nonneg h0 hZ.le
  linarith

/-! The exponential moment (5) and the entropy (6) -/

theorem wordLaw_nonneg {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) (a : Fin m → ℕ) :
    0 ≤ wordLaw m (-1) b a :=
  div_nonneg (weight_nonneg hb.le a) (zero_le_one.trans (one_le_mass hb hb2 m))

theorem summable_wordLaw {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) :
    Summable (wordLaw m (-1) b) :=
  (summable_weight hb hb2 m).div_const _

theorem tsum_wordLaw {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) :
    ∑' a : Fin m → ℕ, wordLaw m (-1) b a = 1 := by
  simp only [wordLaw]
  rw [tsum_div_const]
  exact div_self (lt_of_lt_of_le one_pos (one_le_mass hb hb2 m)).ne'

theorem moment_term {b b' : ℝ} (hb : 0 < b) (m : ℕ) (a : Fin m → ℕ) :
    wordLaw m (-1) b a * (b' / b) ^ deficit a = weight m (-1) b' a / mass m (-1) b := by
  simp only [wordLaw, weight]
  split_ifs
  · rw [div_mul_eq_mul_div, ← mul_pow, mul_div_cancel₀ _ hb.ne']
  · simp

theorem summable_moment {b b' : ℝ} (hb : 0 < b) (hb' : 0 < b') (hb'2 : b' < 1 / 2) (m : ℕ) :
    Summable (fun a : Fin m → ℕ => wordLaw m (-1) b a * (b' / b) ^ deficit a) := by
  simp only [moment_term hb]
  exact (summable_weight hb' hb'2 m).div_const _

theorem moment_le {b b' : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (hb' : 0 < b') (hb'2 : b' < 1 / 2)
    (m : ℕ) : tiltedMoment m (-1) b b' ≤ bigB b' := by
  rw [tiltedMoment]
  simp only [moment_term hb]
  rw [tsum_div_const]
  have h0 : 0 ≤ mass m (-1) b' := zero_le_one.trans (one_le_mass hb' hb'2 m)
  exact (div_le_self h0 (one_le_mass hb hb2 m)).trans (mass_le_bigB hb' hb'2 m)

theorem nat_mul_log_le {r : ℝ} (hr : 0 < r) (d : ℕ) : (d : ℝ) * Real.log r ≤ r ^ d := by
  have := Real.add_one_le_exp ((d : ℝ) * Real.log r)
  rw [Real.exp_nat_mul, Real.exp_log hr] at this
  linarith

theorem tangent_le {r : ℝ} (hr : 0 < r) (μ : ℝ) (d : ℕ) :
    Real.exp (Real.log r * μ) * (1 + Real.log r * ((d : ℝ) - μ)) ≤ r ^ d := by
  have h1 : r ^ d = Real.exp (Real.log r * μ) * Real.exp (Real.log r * ((d : ℝ) - μ)) := by
    rw [← Real.exp_add, ← Real.exp_log (pow_pos hr d), Real.log_pow]
    congr 1
    ring
  rw [h1]
  apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
  linarith [Real.add_one_le_exp (Real.log r * ((d : ℝ) - μ))]

theorem exp_mean_le {ι : Type*} {π : ι → ℝ} {D : ι → ℕ} {r : ℝ} (hr : 0 < r)
    (hπ0 : ∀ a, 0 ≤ π a) (hπ : Summable π) (hπ1 : ∑' a, π a = 1)
    (hD : Summable (fun a => π a * (D a : ℝ))) (hM : Summable (fun a => π a * r ^ D a)) :
    Real.exp (Real.log r * ∑' a, π a * (D a : ℝ)) ≤ ∑' a, π a * r ^ D a := by
  have key : ∀ μ : ℝ, (∑' a, π a * (D a : ℝ)) = μ →
      Real.exp (Real.log r * μ) ≤ ∑' a, π a * r ^ D a := by
    intro μ hμ
    have h1 : ∑' a, (Real.exp (Real.log r * μ) * (1 - Real.log r * μ) * π a +
        Real.exp (Real.log r * μ) * Real.log r * (π a * (D a : ℝ))) =
        Real.exp (Real.log r * μ) := by
      rw [(hπ.mul_left _).tsum_add (hD.mul_left _), tsum_mul_left, tsum_mul_left, hπ1, hμ]
      ring
    rw [← h1]
    refine Summable.tsum_le_tsum (fun a => ?_) ((hπ.mul_left _).add (hD.mul_left _)) hM
    have := mul_le_mul_of_nonneg_left (tangent_le hr μ (D a)) (hπ0 a)
    calc _ = π a * (Real.exp (Real.log r * μ) * (1 + Real.log r * ((D a : ℝ) - μ))) := by ring
      _ ≤ _ := this
  exact key _ rfl

theorem summable_mean {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) :
    Summable (fun a : Fin m → ℕ => wordLaw m (-1) b a * (deficit a : ℝ)) := by
  have hbb : b < (b + 1 / 2) / 2 := by linarith
  have hr : 1 < (b + 1 / 2) / 2 / b := (one_lt_div hb).mpr hbb
  have hL : 0 < Real.log ((b + 1 / 2) / 2 / b) := Real.log_pos hr
  have hS := (summable_moment (b' := (b + 1 / 2) / 2) hb (by linarith) (by linarith) m).div_const
    (Real.log ((b + 1 / 2) / 2 / b))
  refine Summable.of_nonneg_of_le
    (fun a => mul_nonneg (wordLaw_nonneg hb hb2 m a) (Nat.cast_nonneg _)) (fun a => ?_) hS
  rw [le_div_iff₀ hL, mul_assoc]
  exact mul_le_mul_of_nonneg_left (nat_mul_log_le (r := (b + 1 / 2) / 2 / b) (by linarith) _)
    (wordLaw_nonneg hb hb2 m a)

theorem mean_le {b b' : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (hbb' : b < b') (hb'2 : b' < 1 / 2)
    (m : ℕ) :
    ∑' a : Fin m → ℕ, wordLaw m (-1) b a * (deficit a : ℝ) ≤
      Real.log (bigB b') / Real.log (b' / b) := by
  have hb' : 0 < b' := by linarith
  have hr : 0 < b' / b := div_pos hb' hb
  have hL : 0 < Real.log (b' / b) := Real.log_pos ((one_lt_div hb).mpr hbb')
  have h := exp_mean_le hr (wordLaw_nonneg hb hb2 m) (summable_wordLaw hb hb2 m)
    (tsum_wordLaw hb hb2 m) (summable_mean hb hb2 m) (summable_moment hb hb' hb'2 m)
  have hM := moment_le hb hb2 hb' hb'2 m
  rw [tiltedMoment] at hM
  have hlog : Real.log (b' / b) * ∑' a : Fin m → ℕ, wordLaw m (-1) b a * (deficit a : ℝ) ≤
      Real.log (bigB b') := by
    rw [Real.le_log_iff_exp_le (lt_of_lt_of_le one_pos (one_le_bigB hb' hb'2))]
    linarith
  rw [le_div_iff₀ hL]
  linarith

theorem entropy_term {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) (a : Fin m → ℕ) :
    -(wordLaw m (-1) b a * Real.log (wordLaw m (-1) b a)) =
      Real.log (mass m (-1) b) * wordLaw m (-1) b a +
        Real.log (1 / b) * (wordLaw m (-1) b a * (deficit a : ℝ)) := by
  have hZ : 0 < mass m (-1) b := lt_of_lt_of_le one_pos (one_le_mass hb hb2 m)
  simp only [wordLaw, weight]
  split_ifs
  · rw [Real.log_div (pow_pos hb _).ne' hZ.ne', Real.log_pow, one_div, Real.log_inv]
    ring
  · simp

theorem summable_entropy {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) :
    Summable (fun a : Fin m → ℕ => -(wordLaw m (-1) b a * Real.log (wordLaw m (-1) b a))) := by
  simp only [entropy_term hb hb2]
  exact ((summable_wordLaw hb hb2 m).mul_left _).add ((summable_mean hb hb2 m).mul_left _)

theorem entropy_eq {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (m : ℕ) :
    entropy m (-1) b = Real.log (mass m (-1) b) +
      Real.log (1 / b) * ∑' a : Fin m → ℕ, wordLaw m (-1) b a * (deficit a : ℝ) := by
  rw [entropy]
  simp only [entropy_term hb hb2]
  rw [((summable_wordLaw hb hb2 m).mul_left _).tsum_add ((summable_mean hb hb2 m).mul_left _),
    tsum_mul_left, tsum_mul_left, tsum_wordLaw hb hb2 m, mul_one]

theorem entropy_le {b b' : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) (hbb' : b < b') (hb'2 : b' < 1 / 2)
    (m : ℕ) :
    entropy m (-1) b ≤
      Real.log (bigB b) + Real.log (1 / b) * Real.log (bigB b') / Real.log (b' / b) := by
  rw [entropy_eq hb hb2, mul_div_assoc]
  have hZ : 0 < mass m (-1) b := lt_of_lt_of_le one_pos (one_le_mass hb hb2 m)
  have h1 := Real.log_le_log hZ (mass_le_bigB hb hb2 m)
  have hlb : 0 ≤ Real.log (1 / b) := Real.log_nonneg (by rw [le_div_iff₀ hb]; linarith)
  have h2 := mul_le_mul_of_nonneg_left (mean_le hb hb2 hbb' hb'2 m) hlb
  linarith

/-! Transfer to the positive roots -/

theorem weight_transfer {m : ℕ} {n : ℤ} (h : n ≡ -1 [ZMOD 3 ^ m]) (c : ℝ) :
    weight m n c = weight m (-1) c := by
  funext a
  have hd : (3 : ℤ) ^ (List.ofFn a).length ∣ n - (-1) := by
    rw [List.length_ofFn]
    exact Int.modEq_iff_dvd.mp h.symm
  simp only [weight, admissible_iff_of_dvd _ _ _ hd]

theorem mass_transfer {m : ℕ} {n : ℤ} (h : n ≡ -1 [ZMOD 3 ^ m]) (c : ℝ) :
    mass m n c = mass m (-1) c := by
  unfold mass
  rw [weight_transfer h]

theorem wordLaw_transfer {m : ℕ} {n : ℤ} (h : n ≡ -1 [ZMOD 3 ^ m]) (c : ℝ) :
    wordLaw m n c = wordLaw m (-1) c := by
  funext a
  unfold wordLaw
  rw [weight_transfer h, mass_transfer h]

theorem root_claims {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) {m : ℕ} {n : ℤ} (hn : InClass m n) :
    rootClaims b m n := by
  obtain ⟨hpos, hodd, hmod⟩ := hn
  have hlaw := wordLaw_transfer hmod b
  refine ⟨⟨?_, ?_⟩, ?_, ?_, ?_, ?_, ?_⟩
  · rw [weight_transfer hmod]
    exact summable_weight hb hb2 m
  · rw [mass_transfer hmod]
    exact lt_of_lt_of_le one_pos (one_le_mass hb hb2 m)
  · intro a hadm j _
    exact walk_take_pos_odd _ _ hadm hpos hodd j
  · intro t ht
    simp only [prefixProb, hlaw]
    exact prefix_bound hb hb2 ht
  · intro b' hbb' hb'2
    simp only [tiltedMoment, hlaw]
    exact ⟨summable_moment hb (by linarith) hb'2 m, moment_le hb hb2 (by linarith) hb'2 m⟩
  · simp only [hlaw]
    exact summable_entropy hb hb2 m
  · intro b' hbb' hb'2
    simp only [entropy, hlaw]
    exact entropy_le hb hb2 hbb' hb'2 m

/-! The family `n_m = 2*3^m - 1` -/

theorem familyRoot_inClass (m : ℕ) : InClass m (familyRoot m) := by
  have h3 : (1 : ℤ) ≤ 3 ^ m := one_le_pow₀ (by norm_num)
  refine ⟨by unfold familyRoot; linarith, ⟨3 ^ m - 1, by unfold familyRoot; ring⟩, ?_⟩
  rw [Int.modEq_iff_dvd]
  exact ⟨-2, by unfold familyRoot; ring⟩

theorem family_claims {b : ℝ} (hb : 0 < b) (hb2 : b < 1 / 2) : familyClaims b := by
  refine ⟨familyRoot_inClass, ⟨_, fun m =>
    (root_claims hb hb2 (familyRoot_inClass m)).2.2.2.2.2 ((b + 1 / 2) / 2)
      (by linarith) (by linarith)⟩, ?_⟩
  intro k
  have hρ0 := rho_pos b
  have hρ1 := rho_lt_one hb hb2
  have hlow : Filter.Tendsto
      (fun m : ℕ => 1 - rho b ^ (m - k + 1) / (2 * (sigma b - 1) * (1 - rho b)))
      Filter.atTop (nhds 1) := by
    have h1 : Filter.Tendsto (fun m : ℕ => m - k + 1) Filter.atTop Filter.atTop :=
      Filter.tendsto_atTop_atTop.mpr fun N => ⟨N + k, fun m hm => by omega⟩
    have h2 := (tendsto_pow_atTop_nhds_zero_of_lt_one hρ0.le hρ1).comp h1
    have h3 := (tendsto_const_nhds (x := (1 : ℝ))).sub
      (h2.div_const (2 * (sigma b - 1) * (1 - rho b)))
    simpa [Function.comp_def] using h3
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow tendsto_const_nhds ?_ ?_
  · filter_upwards [Filter.eventually_ge_atTop k] with m hm
    have := (root_claims hb hb2 (familyRoot_inClass m)).2.2.1 (m - k) (Nat.sub_le m k)
    rwa [Nat.sub_sub_self hm] at this
  · filter_upwards with m
    simp only [prefixProb, wordLaw_transfer (familyRoot_inClass m).2.2]
    exact prefixProb_le_one hb hb2 m k

theorem claim : statement := by
  intro b hb hb2
  exact ⟨fun m n hn => root_claims hb hb2 hn, family_claims hb hb2⟩

end Collatz.L903
