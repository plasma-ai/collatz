/-
Collatz/ModelsComputation/L6001_CoefficientStoppingDivergenceBridge/Proof.lean -- proof of claim L6001.

Wiki claim: wiki/theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit arithmetic: shortcut iterates of a positive integer stay positive
  (`iterate_pos`); the odd count is additive along the orbit
  (`oddCount_add`); and `3^A_t(m) m <= 2^t T^t(m)`, strictly once an odd
  step occurs, with `2^t T^t(m) = m` before any (`pow_mul_iterate`).
* Repetition: a repeated value makes the orbit periodic, with the odd count
  growing by the period's count each period (`iterate_periodic`,
  `oddCount_periodic`); a divergent orbit is injective
  (`Diverges.injective`), and an orbit that does not diverge repeats a value
  (`exists_repeat`).
* The cycle sign: a positive cycle of length `p >= 1` with `a` odd inputs
  has `3^a < 2^p`, since an all-even cycle cannot return
  (`cycle_contracts`). Repeating the cycle drives the coefficient of the
  whole prefix below one, so `chi(m) = infinity` forces divergence
  (`diverges_of_chi_eq_top`).
* The carry: the exact identity `2^t T^t(m) = 3^A_t(m) m exp(C_t)`
  (`two_pow_mul_iterate_eq`) and L6000's carry bound at `M = 1` on the
  injective orbit give `T^t(m) <= coeff m t * m exp(K/3)`
  (`iterate_le_coeff`), so the coefficient walk tends to infinity on a
  divergent orbit (`Diverges.tendsto_coeff`).
* The suffix: the walk attains a global minimum at a finite time `u`;
  multiplicativity (`coeff_add`) makes every nonempty coefficient prefix of
  the suffix at `T^u(m)` at least one, and a power of three never equals a
  nonzero power of two (`coeff_ne_one`) (`divergent_suffix`).
* `claim` composes the two halves into the equivalence.
-/
import Collatz.ModelsComputation.L6001_CoefficientStoppingDivergenceBridge.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof
import Mathlib

namespace Collatz.L6001

open Filter Finset

/-! Orbit arithmetic -/

theorem collatzT_pos {n : ℕ} (hn : 0 < n) : 0 < collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem iterate_pos {m : ℕ} (hm : 0 < m) (n : ℕ) : 0 < collatzT^[n] m := by
  induction n with
  | zero => exact hm
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem two_mul_collatzT (n : ℕ) :
    2 * collatzT n = if n % 2 = 1 then 3 * n + 1 else n := by
  unfold collatzT
  split_ifs <;> omega

theorem iterate_zero_eq (n : ℕ) : collatzT^[n] 0 = 0 :=
  Function.iterate_fixed (by decide) n

theorem oddCount_succ (m t : ℕ) :
    oddCount m (t + 1) = oddCount m t + if collatzT^[t] m % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [range_add_one, filter_insert]
  split_ifs with h
  · rw [card_insert_of_notMem (by simp)]
  · rfl

theorem oddCount_add (m s t : ℕ) :
    oddCount m (s + t) = oddCount m s + oddCount (collatzT^[s] m) t := by
  induction t with
  | zero => simp [oddCount]
  | succ k ih =>
    rw [← add_assoc, oddCount_succ, ih, oddCount_succ, ← Function.iterate_add_apply,
      add_comm k s, add_assoc]

theorem oddCount_le (m t : ℕ) : oddCount m t ≤ t :=
  (card_filter_le _ _).trans (card_range t).le

/-- `3^A_t(m) m <= 2^t T^t(m)`, strictly once an odd step occurs, and with
equality `2^t T^t(m) = m` while no odd step has occurred. -/
theorem pow_mul_iterate (m t : ℕ) :
    3 ^ oddCount m t * m ≤ 2 ^ t * collatzT^[t] m ∧
      (0 < oddCount m t → 3 ^ oddCount m t * m < 2 ^ t * collatzT^[t] m) ∧
      (oddCount m t = 0 → 2 ^ t * collatzT^[t] m = m) := by
  induction t with
  | zero => simp [oddCount]
  | succ k ih =>
    obtain ⟨h1, h2, h3⟩ := ih
    have hT := two_mul_collatzT (collatzT^[k] m)
    rw [oddCount_succ, Function.iterate_succ_apply', pow_succ]
    by_cases ho : collatzT^[k] m % 2 = 1
    · simp only [ho, ↓reduceIte] at hT ⊢
      have e : 2 ^ k * 2 * collatzT (collatzT^[k] m) =
          2 ^ k * (3 * collatzT^[k] m + 1) := by rw [mul_assoc, hT]
      rw [e, pow_succ]
      refine ⟨?_, fun _ => ?_, fun h => by omega⟩
      · nlinarith [Nat.one_le_two_pow (n := k)]
      · nlinarith [Nat.one_le_two_pow (n := k)]
    · simp only [ho, ↓reduceIte] at hT ⊢
      have e : 2 ^ k * 2 * collatzT (collatzT^[k] m) = 2 ^ k * collatzT^[k] m := by
        rw [mul_assoc, hT]
      simp only [add_zero, e]
      exact ⟨h1, h2, h3⟩

/-! The coefficient stopping time -/

theorem chi_eq_top_iff (m : ℕ) :
    chi m = ⊤ ↔ ∀ t : ℕ, 1 ≤ t → ¬ 3 ^ oddCount m t < 2 ^ t := by
  simp [chi, iInf_eq_top]

theorem chi_lt_top_iff (m : ℕ) :
    chi m < ⊤ ↔ ∃ t : ℕ, 1 ≤ t ∧ 3 ^ oddCount m t < 2 ^ t := by
  rw [lt_top_iff_ne_top, Ne, chi_eq_top_iff]
  push Not
  rfl

/-! Repetition and periodicity -/

/-- A repeated value makes the orbit periodic from the first repetition on. -/
theorem iterate_periodic {m i p : ℕ} (h : collatzT^[i + p] m = collatzT^[i] m) (k : ℕ) :
    collatzT^[i + k * p] m = collatzT^[i] m := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [add_mul, one_mul, ← add_assoc, add_comm, Function.iterate_add_apply, ih,
      ← Function.iterate_add_apply, add_comm, h]

theorem oddCount_periodic {m i p : ℕ} (h : collatzT^[i + p] m = collatzT^[i] m) (k : ℕ) :
    oddCount m (i + k * p) = oddCount m i + k * oddCount (collatzT^[i] m) p := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [add_mul, one_mul, ← add_assoc, oddCount_add, ih, iterate_periodic h]
    ring

/-- A divergent orbit never repeats a value. -/
theorem Diverges.injective {m : ℕ} (hd : Diverges m) :
    Function.Injective (fun n => collatzT^[n] m) := by
  intro i j hij
  by_contra hne
  wlog hlt : i < j generalizing i j
  · exact this hij.symm (Ne.symm hne) (by omega)
  obtain ⟨p, rfl⟩ : ∃ p, j = i + p := ⟨j - i, by omega⟩
  have hper := iterate_periodic (m := m) (i := i) (p := p) hij.symm
  obtain ⟨N, hN⟩ := eventually_atTop.mp (hd.eventually_gt_atTop (collatzT^[i] m))
  have := hN (i + N * p) (by nlinarith)
  rw [hper] at this
  exact lt_irrefl _ this

/-- A bounded (non-divergent) orbit repeats a value. -/
theorem exists_repeat {m : ℕ} (hd : ¬ Diverges m) :
    ∃ i p : ℕ, 1 ≤ p ∧ collatzT^[i + p] m = collatzT^[i] m := by
  by_contra hne
  push Not at hne
  apply hd
  apply Function.Injective.nat_tendsto_atTop
  intro i j hij
  by_contra h
  rcases lt_or_gt_of_ne h with hlt | hlt
  · exact hne i (j - i) (by omega) (by rw [Nat.add_sub_cancel' hlt.le]; exact hij.symm)
  · exact hne j (i - j) (by omega) (by rw [Nat.add_sub_cancel' hlt.le]; exact hij)

/-! A cycle contracts -/

/-- On a positive cycle of length `p >= 1` with `a` odd inputs, `3^a < 2^p`. -/
theorem cycle_contracts {y p : ℕ} (hy : 0 < y) (hp : 1 ≤ p) (hc : collatzT^[p] y = y) :
    3 ^ oddCount y p < 2 ^ p := by
  obtain ⟨_, h2, h3⟩ := pow_mul_iterate y p
  rw [hc] at h2 h3
  rcases Nat.eq_zero_or_pos (oddCount y p) with h0 | hpos
  · have := h3 h0
    have : 2 ≤ 2 ^ p := Nat.le_self_pow (by omega) 2
    nlinarith
  · exact lt_of_mul_lt_mul_right (h2 hpos) hy.le

/-- "an integer with chi(m)=infinity has a divergent orbit". -/
theorem diverges_of_chi_eq_top {m : ℕ} (hchi : chi m = ⊤) : Diverges m := by
  rw [chi_eq_top_iff] at hchi
  by_contra hd
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · have h0 : oddCount 0 1 = 0 := by decide
    exact hchi 1 le_rfl (by rw [h0]; norm_num)
  obtain ⟨i, p, hp, hper⟩ := exists_repeat hd
  set y := collatzT^[i] m
  have hy : 0 < y := iterate_pos hm i
  have hc : collatzT^[p] y = y := by
    simp only [y]; rw [← Function.iterate_add_apply, add_comm]; exact hper
  have hlt := cycle_contracts hy hp hc
  set a := oddCount y p
  have hr : ((3 : ℝ) ^ a / 2 ^ p) < 1 := by
    rw [div_lt_one (by positivity)]; exact_mod_cast hlt
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one
    (show (0 : ℝ) < 2 ^ i / 3 ^ oddCount m i by positivity) hr
  apply hchi (i + k * p)
  · by_contra h0
    have hi : i = 0 := by omega
    have hk0 : k = 0 := by
      rcases Nat.eq_zero_or_pos k with h | h
      · exact h
      · nlinarith
    subst hi hk0
    simp [oddCount] at hk
  · rw [oddCount_periodic hper]
    rw [div_pow, div_lt_div_iff₀ (by positivity) (by positivity)] at hk
    have : ((3 : ℕ) ^ (oddCount m i + k * a) : ℝ) < ((2 : ℕ) ^ (i + k * p) : ℝ) := by
      push_cast
      rw [pow_add, pow_add, pow_mul', pow_mul']
      nlinarith [hk]
    exact_mod_cast this

/-! The multiplier walk and the carry -/

theorem prefixCarry_succ (t : ℕ) (x : ℕ → ℕ) :
    L6000.prefixCarry (t + 1) x = L6000.prefixCarry t x +
      if x t % 2 = 1 then Real.log (1 + 1 / (3 * (x t : ℝ))) else 0 := by
  unfold L6000.prefixCarry
  rw [range_add_one, filter_insert]
  split_ifs with h
  · rw [sum_insert (by simp), add_comm]
  · simp

/-- The exact orbit identity `2^t T^t(m) = 3^A_t(m) m exp(C_t)`, with `C_t`
the logarithmic +1 carry of the prefix. -/
theorem two_pow_mul_iterate_eq {m : ℕ} (hm : 0 < m) (t : ℕ) :
    (2 : ℝ) ^ t * (collatzT^[t] m : ℝ) =
      3 ^ oddCount m t * m * Real.exp (L6000.prefixCarry t (fun i => collatzT^[i] m)) := by
  induction t with
  | zero => simp [oddCount, L6000.prefixCarry]
  | succ k ih =>
    have hT := two_mul_collatzT (collatzT^[k] m)
    have hx : (0 : ℝ) < collatzT^[k] m := by exact_mod_cast iterate_pos hm k
    rw [oddCount_succ, prefixCarry_succ, Function.iterate_succ_apply', pow_succ]
    by_cases ho : collatzT^[k] m % 2 = 1
    · simp only [ho, ↓reduceIte] at hT ⊢
      have e : (2 : ℝ) * collatzT (collatzT^[k] m) = 3 * collatzT^[k] m + 1 := by
        exact_mod_cast hT
      rw [Real.exp_add, Real.exp_log (by positivity), pow_succ]
      calc (2 : ℝ) ^ k * 2 * (collatzT (collatzT^[k] m) : ℝ)
          = 2 ^ k * (3 * collatzT^[k] m + 1) := by rw [mul_assoc, e]
        _ = 3 * (2 ^ k * collatzT^[k] m) * (1 + 1 / (3 * collatzT^[k] m)) := by
            field_simp
        _ = _ := by rw [ih]; ring
    · simp only [ho, ↓reduceIte] at hT ⊢
      have e : (2 : ℝ) * collatzT (collatzT^[k] m) = collatzT^[k] m := by
        exact_mod_cast hT
      rw [add_zero, add_zero, mul_assoc, e, ih]

/-- On a divergent orbit the carry is uniformly bounded (claim L6000 at
`M = 1`), so `T^t(m) <= (3^A_t(m) / 2^t) m exp(K/3)`. -/
theorem iterate_le_coeff {m : ℕ} (hd : Diverges m) (hm : 0 < m) (t : ℕ) :
    (collatzT^[t] m : ℝ) ≤
      coeff m t * (m * Real.exp (L6000.reciprocalConst / 3)) := by
  have hprefix : L6000.IsDistinctPrefix t (fun i => collatzT^[i] m) :=
    ⟨fun i _ => iterate_pos hm i, fun i _ j _ h => hd.injective h,
      fun i _ => Function.iterate_succ_apply' _ _ _⟩
  have hC := L6000.carry hprefix le_rfl (fun i _ => by exact_mod_cast iterate_pos hm i)
  rw [Real.one_rpow, mul_one] at hC
  have hid := two_pow_mul_iterate_eq hm t
  have h2 : (0 : ℝ) < 2 ^ t := by positivity
  rw [coeff, div_mul_eq_mul_div, le_div_iff₀ h2, mul_comm, hid]
  have := Real.exp_le_exp.mpr hC
  calc (3 : ℝ) ^ oddCount m t * m * Real.exp (L6000.prefixCarry t fun i => collatzT^[i] m)
      ≤ 3 ^ oddCount m t * m * Real.exp (L6000.reciprocalConst / 3) := by gcongr
    _ = _ := by ring

/-- Divergence drives the coefficient walk to infinity. -/
theorem Diverges.tendsto_coeff {m : ℕ} (hd : Diverges m) (hm : 0 < m) :
    Tendsto (coeff m) atTop atTop := by
  have hB : (0 : ℝ) < m * Real.exp (L6000.reciprocalConst / 3) := by positivity
  have hx : Tendsto (fun t => (collatzT^[t] m : ℝ) / (m * Real.exp (L6000.reciprocalConst / 3)))
      atTop atTop :=
    (tendsto_natCast_atTop_atTop.comp hd).atTop_div_const hB
  refine tendsto_atTop_mono (fun t => ?_) hx
  rw [div_le_iff₀ hB]
  exact iterate_le_coeff hd hm t

theorem coeff_pos (y t : ℕ) : 0 < coeff y t := by
  unfold coeff; positivity

theorem coeff_zero (y : ℕ) : coeff y 0 = 1 := by
  simp [coeff, oddCount]

theorem coeff_add (m s t : ℕ) :
    coeff m (s + t) = coeff m s * coeff (collatzT^[s] m) t := by
  simp only [coeff, oddCount_add, pow_add]
  ring

theorem coeff_ne_one (y : ℕ) {t : ℕ} (ht : 1 ≤ t) : coeff y t ≠ 1 := by
  intro h
  rw [coeff, div_eq_one_iff_eq (by positivity)] at h
  have h' : 3 ^ oddCount y t = 2 ^ t := by exact_mod_cast h
  have h3 : (3 ^ oddCount y t) % 2 = 1 := by rw [Nat.pow_mod]; simp
  have h2 : (2 ^ t) % 2 = 0 := by
    obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
    simp [pow_succ]
  omega

/-- "every divergent orbit has a suffix all of whose nonempty coefficient
prefixes exceed one": the suffix starts at a global minimum of the walk. -/
theorem divergent_suffix {m : ℕ} (hd : Diverges m) :
    ∃ u : ℕ, ∀ t : ℕ, 1 ≤ t → 1 < coeff (collatzT^[u] m) t := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · obtain ⟨N, hN⟩ := eventually_atTop.mp (hd.eventually_gt_atTop 0)
    have := hN N le_rfl
    rw [iterate_zero_eq] at this
    exact absurd this (lt_irrefl 0)
  obtain ⟨N, hN⟩ := eventually_atTop.mp ((hd.tendsto_coeff hm).eventually_gt_atTop 1)
  obtain ⟨u, -, hu⟩ := exists_min_image (range (N + 1)) (coeff m) nonempty_range_add_one
  have hmin : ∀ t, coeff m u ≤ coeff m t := by
    intro t
    by_cases ht : t ≤ N
    · exact hu t (mem_range.mpr (by omega))
    · calc coeff m u ≤ coeff m 0 := hu 0 (mem_range.mpr (by omega))
        _ = 1 := coeff_zero m
        _ ≤ coeff m t := (hN t (by omega)).le
  refine ⟨u, fun t ht => lt_of_le_of_ne ?_ (coeff_ne_one _ ht).symm⟩
  have h := hmin (u + t)
  rw [coeff_add] at h
  have hu0 := coeff_pos m u
  nlinarith

/-! The claim -/

theorem claim : statement := by
  refine ⟨⟨fun h m hm => ?_, fun h m hm hd => ?_⟩,
    fun _ hd => divergent_suffix hd, fun _ hchi => diverges_of_chi_eq_top hchi⟩
  · rw [lt_top_iff_ne_top]
    exact fun hchi => h m hm (diverges_of_chi_eq_top hchi)
  · obtain ⟨u, hu⟩ := divergent_suffix hd
    obtain ⟨t, ht, hlt⟩ := (chi_lt_top_iff _).mp (h _ (iterate_pos hm u))
    have := hu t ht
    rw [coeff, one_lt_div (by positivity)] at this
    have : (2 : ℝ) ^ t < (3 : ℝ) ^ oddCount (collatzT^[u] m) t := this
    have h' : 2 ^ t < 3 ^ oddCount (collatzT^[u] m) t := by exact_mod_cast this
    omega

end Collatz.L6001
