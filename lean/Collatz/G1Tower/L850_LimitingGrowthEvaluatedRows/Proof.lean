/-
Collatz/G1Tower/L850_LimitingGrowthEvaluatedRows/Proof.lean -- proof of
claim L850.

Wiki claim: wiki/theory/g1_tower/L850_limiting_growth_evaluated_rows (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus (section 3 of the card proof): with `alpha = log_2 3`,
  the potential `phi n = alpha * O_n - n` and the logarithmic error
  `errE` satisfy `log_2 X_n = phi n + errE n` (`ell_eq`); `X_n -> infinity`
  makes `errE` sublinear (`small_errors`), and the existence of the limit
  `d` turns this into the uniform profile `|log_2 X_n - d n|,
  |phi n - d n| <= delta^2 N + C` for `n <= N` (`profile`), with
  `0 <= d <= alpha - 1` (`limit_nonneg`, `limit_le`).
* Integral chronological contact and its price (section 1): the coefficient
  lemmas `polyP_coeff`, `polyQ_coeff`, `QF_coeff`, `P_coeff_props`,
  `Q_coeff_props` give integrality and the height `3^(O_u) sum |W_b|`;
  the contact rows are the integer matrix `Vm` (`row_eq`, `contact`), and
  the ordered integer box pigeonhole `box_kernel`/`box_exists` supplies a
  nonzero `W` with `|W_b| <= M`, the row exponents lying in a window of
  width `Delta` (`diff_bound`, `step_row`).
* Common-root removal (section 2): over `Z[X]`, division by `(z-2)^g`
  preserves the chronological 3-adic divisibility (`pow_dvd3`), does not
  increase the coefficient height (`pow_height`), and the weighted norm
  obeys the hockey-stick bound `binom(u-1,g)` (`wsum_step`, `wsum_pow`,
  `Phi_one`); `chrono_of_dvd` reconstructs the integral weights after
  dividing by `3^m`, and `remove_root` assembles the new row (contact,
  nonzero evaluated pair by maximality of `g`, heights, price).
* Uniform payment (section 4): `mf_bound` gives the odd content `m_g`
  uniformly in `g`, `choose_est` and `core_est` turn
  `binom(u-1,g) 2^(-(2+d)g)` into `(1 + 2^(-(2+d)))^u` and
  `(2^(1+d)+1/2)^u = 2^(2 gamma(d) u)`; `num_est` closes the exponent
  bookkeeping, and `main_row` packages the row with price at most
  `2^((gamma(d) + 8 delta) N)` and coefficient height at most
  `2^((alpha/2 + 9 delta) N)`.
* `claim` chooses `delta` from `eta` and `theta` and uses the numerics
  `gamma_le` (`gamma(d) <= 181/200 < 11/12`), `gamma_zero_le`
  (`gamma(0) <= 2/3 - 1/300`) and `alpha < 8/5`.
-/
import Collatz.G1Tower.L850_LimitingGrowthEvaluatedRows.Statement

section
open Filter Topology

namespace Collatz.L850

theorem orbitX_pos (ε : ℕ → Bool) (n : ℕ) : 0 < orbitX ε n := by
  induction n with
  | zero => simp [orbitX]
  | succ k ih =>
    simp only [orbitX]
    split_ifs <;> positivity

theorem orbitX_succ_true (ε : ℕ → Bool) (n : ℕ) (h : ε n = true) :
    ((orbitX ε (n + 1) : ℚ) : ℝ) = (3 * (orbitX ε n : ℝ) + 1) / 2 := by
  simp [orbitX, h]

theorem orbitX_succ_false (ε : ℕ → Bool) (n : ℕ) (h : ε n = false) :
    ((orbitX ε (n + 1) : ℚ) : ℝ) = (orbitX ε n : ℝ) / 2 := by
  simp [orbitX, h]

noncomputable def alpha : ℝ := Real.logb 2 3

theorem alpha_gt_one : 1 < alpha := by
  have := Real.logb_lt_logb (b := 2) (by norm_num) (by norm_num : (0:ℝ) < 2) (by norm_num : (2:ℝ) < 3)
  rwa [Real.logb_self_eq_one (by norm_num)] at this

theorem alpha_lt : alpha < 8 / 5 := by
  unfold alpha
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  by_contra h
  push Not at h
  have h5 : ((2:ℝ) ^ ((8:ℝ) / 5)) ^ (5:ℕ) = 256 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
  have := pow_le_pow_left₀ (by positivity) h 5
  rw [h5] at this
  norm_num at this

theorem three_pow_eq (k : ℕ) : (3 : ℝ) ^ k = (2 : ℝ) ^ (alpha * k) := by
  unfold alpha
  rw [Real.rpow_mul (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]
  simp

theorem oddCount_succ (ε : ℕ → Bool) (n : ℕ) :
    oddCount ε (n + 1) = oddCount ε n + if ε n = true then 1 else 0 := by
  unfold oddCount
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ]

noncomputable def phi (ε : ℕ → Bool) (n : ℕ) : ℝ := alpha * oddCount ε n - n

noncomputable def ell (ε : ℕ → Bool) (n : ℕ) : ℝ := Real.logb 2 (orbitX ε n : ℝ)

noncomputable def errE (ε : ℕ → Bool) (n : ℕ) : ℝ :=
  ∑ i ∈ Finset.range n, if ε i = true then Real.logb 2 (1 + 1 / (3 * (orbitX ε i : ℝ))) else 0

theorem phi_zero (ε : ℕ → Bool) : phi ε 0 = 0 := by simp [phi, oddCount]

theorem phi_succ (ε : ℕ → Bool) (n : ℕ) :
    phi ε (n + 1) = phi ε n + (if ε n = true then alpha else 0) - 1 := by
  unfold phi
  rw [oddCount_succ]
  split_ifs <;> push_cast <;> ring

theorem errE_succ (ε : ℕ → Bool) (n : ℕ) :
    errE ε (n + 1) = errE ε n +
      if ε n = true then Real.logb 2 (1 + 1 / (3 * (orbitX ε n : ℝ))) else 0 := by
  unfold errE; rw [Finset.sum_range_succ]

theorem ell_eq (ε : ℕ → Bool) (n : ℕ) : ell ε n = phi ε n + errE ε n := by
  induction n with
  | zero => simp [ell, phi_zero, errE, orbitX]
  | succ k ih =>
    rw [phi_succ, errE_succ]
    have hX := orbitX_pos ε k
    have hXr : (0:ℝ) < (orbitX ε k : ℝ) := by exact_mod_cast hX
    unfold ell at ih ⊢
    cases hε : ε k with
    | true =>
      rw [orbitX_succ_true ε k hε]
      have h1 : (3 * (orbitX ε k : ℝ) + 1) / 2 =
          3 * (orbitX ε k : ℝ) * (1 + 1 / (3 * (orbitX ε k : ℝ))) / 2 := by
        field_simp
      rw [h1, Real.logb_div (by positivity) (by norm_num), Real.logb_mul (by positivity) (by positivity),
        Real.logb_mul (by norm_num) (by positivity), Real.logb_self_eq_one (by norm_num)]
      simp only [ite_true]
      unfold alpha
      linarith
    | false =>
      rw [orbitX_succ_false ε k hε, Real.logb_div (by positivity) (by norm_num),
        Real.logb_self_eq_one (by norm_num)]
      simp
      linarith

theorem errE_nonneg (ε : ℕ → Bool) (n : ℕ) : 0 ≤ errE ε n := by
  unfold errE
  apply Finset.sum_nonneg
  intro i _
  split_ifs
  · apply Real.logb_nonneg (by norm_num)
    have : (0:ℝ) < (orbitX ε i : ℝ) := by exact_mod_cast orbitX_pos ε i
    have : 0 < 1 / (3 * (orbitX ε i : ℝ)) := by positivity
    linarith
  · exact le_rfl

theorem errE_le (ε : ℕ → Bool) (n : ℕ) :
    errE ε n ≤ ∑ i ∈ Finset.range n, 1 / (orbitX ε i : ℝ) := by
  unfold errE
  apply Finset.sum_le_sum
  intro i _
  have hX : (0:ℝ) < (orbitX ε i : ℝ) := by exact_mod_cast orbitX_pos ε i
  split_ifs
  · have hlog2 : (1:ℝ) / 2 < Real.log 2 := by have := Real.log_two_gt_d9; linarith
    have h1 : Real.log (1 + 1 / (3 * (orbitX ε i : ℝ))) ≤ 1 / (3 * (orbitX ε i : ℝ)) := by
      have := Real.log_le_sub_one_of_pos (x := 1 + 1 / (3 * (orbitX ε i : ℝ))) (by positivity)
      linarith
    unfold Real.logb
    rw [div_le_iff₀ (by linarith)]
    calc Real.log (1 + 1 / (3 * (orbitX ε i : ℝ)))
        ≤ 1 / (3 * (orbitX ε i : ℝ)) := h1
      _ = 1 / (3 * (orbitX ε i : ℝ)) * 1 := by ring
      _ ≤ 1 / (orbitX ε i : ℝ) * Real.log 2 := by
        have e : 1 / (3 * (orbitX ε i : ℝ)) = (1 / (orbitX ε i : ℝ)) / 3 := by field_simp
        have hy : 0 ≤ 1 / (orbitX ε i : ℝ) := by positivity
        rw [e]; nlinarith [mul_le_mul_of_nonneg_left hlog2.le hy]
  · positivity

end Collatz.L850

end

section
open Filter Topology

namespace Collatz.L850

theorem two_rpow_ge (δ : ℝ) (hδ : 0 < δ) :
    ∃ T0 : ℕ, ∀ T : ℕ, T0 ≤ T → (T : ℝ) + 1 ≤ (2 : ℝ) ^ (δ * T) := by
  set c : ℝ := δ * Real.log 2 with hc
  have hcpos : 0 < c := mul_pos hδ (Real.log_pos (by norm_num))
  refine ⟨⌈4 / c ^ 2⌉₊ + 1, fun T hT => ?_⟩
  have hT1 : (4 / c ^ 2 : ℝ) ≤ T := by
    have := Nat.le_ceil (4 / c ^ 2)
    have h2 : ((⌈4 / c ^ 2⌉₊ + 1 : ℕ) : ℝ) ≤ T := by exact_mod_cast hT
    push_cast at h2; linarith
  have hT0 : (1 : ℝ) ≤ T := by
    have : (1:ℝ) ≤ ((⌈4 / c ^ 2⌉₊ + 1 : ℕ) : ℝ) := by push_cast; have := Nat.cast_nonneg (α := ℝ) ⌈4 / c ^ 2⌉₊; linarith
    have h2 : ((⌈4 / c ^ 2⌉₊ + 1 : ℕ) : ℝ) ≤ T := by exact_mod_cast hT
    linarith
  have hexp : (2 : ℝ) ^ (δ * T) = Real.exp (c * T) := by
    rw [Real.rpow_def_of_pos (by norm_num)]; congr 1; rw [hc]; ring
  rw [hexp]
  have h1 := Real.quadratic_le_exp_of_nonneg (x := c * T) (by positivity)
  have h3 : 4 ≤ c ^ 2 * T := by
    have := mul_le_mul_of_nonneg_left hT1 (sq_nonneg c)
    rw [mul_div_cancel₀ _ (by positivity)] at this
    exact this
  nlinarith [mul_pos hcpos hcpos]

theorem small_errors (ε : ℕ → Bool) (hX : Tendsto (orbitX ε) atTop atTop) (δ : ℝ) (hδ : 0 < δ) :
    ∃ T0 : ℕ, ∀ T : ℕ, T0 ≤ T → ∀ n ≤ T, errE ε n ≤ δ * T ∧ -(δ * T) ≤ phi ε n := by
  have hXr : Tendsto (fun n => (orbitX ε n : ℝ)) atTop atTop := by
    rw [tendsto_atTop_atTop]
    intro b
    obtain ⟨i, hi⟩ := tendsto_atTop_atTop.mp hX ((⌈b⌉ : ℤ) : ℚ)
    refine ⟨i, fun a ha => ?_⟩
    have := hi a ha
    have h2 : (((⌈b⌉ : ℤ) : ℚ) : ℝ) ≤ (orbitX ε a : ℝ) := by exact_mod_cast this
    have h3 : (((⌈b⌉ : ℤ) : ℚ) : ℝ) = ((⌈b⌉ : ℤ) : ℝ) := by norm_cast
    rw [h3] at h2
    exact le_trans (Int.le_ceil b) h2
  have hinv : Tendsto (fun n => 1 / (orbitX ε n : ℝ)) atTop (𝓝 0) := by
    simp only [one_div]
    exact tendsto_inv_atTop_zero.comp hXr
  have hces := hinv.cesaro
  obtain ⟨n1, hn1⟩ := eventually_atTop.mp (hces.eventually (gt_mem_nhds hδ))
  obtain ⟨n0, hn0⟩ := eventually_atTop.mp (hXr.eventually_ge_atTop 1)
  refine ⟨max (max n1 1) ⌈(n0 : ℝ) / δ⌉₊, fun T hT n hn => ?_⟩
  have hT1 : n1 ≤ T := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hT
  have hT2 : 1 ≤ T := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hT
  have hT3 : (n0 : ℝ) / δ ≤ T := by
    have := le_trans (Nat.le_ceil _) (Nat.cast_le.mpr (le_trans (le_max_right _ _) hT))
    exact this
  have hTpos : (0 : ℝ) < T := by exact_mod_cast hT2
  have hS : ∑ i ∈ Finset.range T, 1 / (orbitX ε i : ℝ) ≤ δ * T := by
    have := hn1 T hT1
    have h2 : (T : ℝ)⁻¹ * ∑ i ∈ Finset.range T, 1 / (orbitX ε i : ℝ) < δ := this
    rw [inv_mul_lt_iff₀ hTpos] at h2
    linarith
  have hE : errE ε n ≤ δ * T := by
    refine le_trans (errE_le ε n) (le_trans ?_ hS)
    apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hn)
    intro i _ _
    have : (0:ℝ) < (orbitX ε i : ℝ) := by exact_mod_cast orbitX_pos ε i
    positivity
  refine ⟨hE, ?_⟩
  by_cases hnn : n0 ≤ n
  · have h1 : 0 ≤ ell ε n := Real.logb_nonneg (by norm_num) (hn0 n hnn)
    have := ell_eq ε n
    linarith
  · push Not at hnn
    have h1 : -(n : ℝ) ≤ phi ε n := by
      unfold phi
      have : 0 ≤ alpha * (oddCount ε n : ℝ) := mul_nonneg (by linarith [alpha_gt_one]) (Nat.cast_nonneg _)
      linarith
    have h2 : (n : ℝ) ≤ n0 := by exact_mod_cast hnn.le
    have h3 : (n0 : ℝ) ≤ δ * T := by
      rw [div_le_iff₀ hδ] at hT3; linarith
    linarith

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem box_kernel (u r : ℕ) (V : ℕ → ℕ → ℕ) (H : ℕ → ℕ)
    (hlt : ∏ h ∈ Finset.range r, (∑ i ∈ Finset.range u, V h i * H i + 1) <
      ∏ i ∈ Finset.range u, (H i + 1)) :
    ∃ W : Fin u → ℤ, W ≠ 0 ∧ (∀ i : Fin u, |W i| ≤ H i) ∧
      ∀ h < r, ∑ i : Fin u, (V h i : ℤ) * W i = 0 := by
  classical
  let R : ℕ → ℕ := fun h => ∑ i ∈ Finset.range u, V h i * H i
  have hR : ∀ (h : ℕ) (x : ∀ i : Fin u, Fin (H i + 1)),
      ∑ i : Fin u, V h i * (x i : ℕ) < R h + 1 := by
    intro h x
    have : ∑ i : Fin u, V h i * (x i : ℕ) ≤ ∑ i : Fin u, V h i * H i :=
      Finset.sum_le_sum (fun i _ => Nat.mul_le_mul_left _ (Nat.lt_succ_iff.mp (x i).2))
    have h2 : ∑ i : Fin u, V h i * H i = R h := Fin.sum_univ_eq_sum_range (fun i => V h i * H i) u
    omega
  let f : (∀ i : Fin u, Fin (H i + 1)) → (∀ h : Fin r, Fin (R h + 1)) :=
    fun x h => ⟨∑ i : Fin u, V h i * (x i : ℕ), hR h x⟩
  have hcard : Fintype.card (∀ h : Fin r, Fin (R h + 1)) <
      Fintype.card (∀ i : Fin u, Fin (H i + 1)) := by
    rw [Fintype.card_pi, Fintype.card_pi]
    simp only [Fintype.card_fin]
    rw [Fin.prod_univ_eq_prod_range (fun h => R h + 1) r,
      Fin.prod_univ_eq_prod_range (fun i => H i + 1) u]
    exact hlt
  obtain ⟨x, y, hxy, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  refine ⟨fun i => ((x i : ℕ) : ℤ) - ((y i : ℕ) : ℤ), ?_, ?_, ?_⟩
  · intro h0
    apply hxy
    funext i
    have := congrFun h0 i
    simp at this
    exact Fin.ext (by omega)
  · intro i
    have h1 := Nat.lt_succ_iff.mp (x i).2
    have h2 := Nat.lt_succ_iff.mp (y i).2
    show |((x i : ℕ) : ℤ) - ((y i : ℕ) : ℤ)| ≤ (H i : ℤ)
    rw [abs_le]; constructor <;> omega
  · intro h hh
    have := congrFun hf ⟨h, hh⟩
    have h3 : ∑ i : Fin u, V h i * (x i : ℕ) = ∑ i : Fin u, V h i * (y i : ℕ) := by
      simpa [f] using congrArg Fin.val this
    have h4 : ((∑ i : Fin u, V h i * (x i : ℕ) : ℕ) : ℤ) = ((∑ i : Fin u, V h i * (y i : ℕ) : ℕ) : ℤ) := by
      rw [h3]
    push_cast at h4
    simp only [mul_sub, Finset.sum_sub_distrib]
    linarith


end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem oddCount_mono (ε : ℕ → Bool) {b b' : ℕ} (h : b ≤ b') : oddCount ε b ≤ oddCount ε b' := by
  induction h with
  | refl => exact le_rfl
  | step _ ih =>
    rename_i m _
    show oddCount ε b ≤ oddCount ε (m + 1)
    have := oddCount_succ ε m
    split_ifs at this <;> omega

theorem oddCount_add_le (ε : ℕ → Bool) (b m : ℕ) : oddCount ε (b + m) ≤ oddCount ε b + m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [← add_assoc, oddCount_succ]
    split_ifs <;> omega

theorem seriesF_coeff (ε : ℕ → Bool) (N i : ℕ) :
    (seriesF ε N).coeff i =
      if i < N ∧ ε i = true then (1 : ℚ) / 3 ^ oddCount ε (i + 1) else 0 := by
  unfold seriesF
  rw [Polynomial.finsetSum_coeff]
  have : ∀ k ∈ Finset.range N,
      (if ε k = true then C ((1 : ℚ) / 3 ^ oddCount ε (k + 1)) * X ^ k else 0 : ℚ[X]).coeff i =
        if i = k then (if ε k = true then (1 : ℚ) / 3 ^ oddCount ε (k + 1) else 0) else 0 := by
    intro k _
    by_cases h : ε k = true
    · simp [h, Polynomial.coeff_C_mul_X_pow]
    · simp [h]
  rw [Finset.sum_congr rfl this, Finset.sum_ite_eq]
  by_cases h1 : i < N
  · by_cases h2 : ε i = true <;> simp [h1, h2]
  · simp [h1]

theorem polyP_coeff (ε : ℕ → Bool) (N u : ℕ) (W : Fin u → ℤ) (k : ℕ) :
    (polyP ε N u W).coeff k = if k < u then (polyQ ε u W * seriesF ε N).coeff k else 0 := by
  unfold polyP
  rw [Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

theorem polyQ_coeff (ε : ℕ → Bool) (u : ℕ) (W : Fin u → ℤ) (k : ℕ) :
    (polyQ ε u W).coeff k =
      ∑ i : Fin u, if k = u - (i + 1) then (3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ) else 0 := by
  unfold polyQ
  rw [Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]

theorem QF_coeff (ε : ℕ → Bool) (N u : ℕ) (W : Fin u → ℤ) (k : ℕ) :
    (polyQ ε u W * seriesF ε N).coeff k =
      ∑ i : Fin u, if u - (i + 1) ≤ k then
        ((3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ)) * (seriesF ε N).coeff (k - (u - (i + 1)))
      else 0 := by
  unfold polyQ
  rw [Finset.sum_mul, Polynomial.finsetSum_coeff]
  apply Finset.sum_congr rfl
  intro i _
  rw [mul_assoc, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow_mul']
  split_ifs <;> simp

theorem int_term (ε : ℕ → Bool) (N b j : ℕ) (hj : j + 1 ≤ b) (w : ℤ) :
    ∃ m : ℤ, ((3 : ℚ) ^ oddCount ε b * (w : ℚ)) * (seriesF ε N).coeff j = m ∧
      |(m : ℚ)| ≤ (3 : ℚ) ^ oddCount ε b * |(w : ℚ)| := by
  rw [seriesF_coeff]
  have hle : oddCount ε (j + 1) ≤ oddCount ε b := oddCount_mono ε hj
  have h3 : (0 : ℚ) < 3 ^ oddCount ε b := by positivity
  split_ifs with h
  · refine ⟨3 ^ (oddCount ε b - oddCount ε (j + 1)) * w, ?_, ?_⟩
    · have : (3 : ℚ) ^ oddCount ε b = 3 ^ (oddCount ε b - oddCount ε (j + 1)) * 3 ^ oddCount ε (j + 1) := by
        rw [← pow_add]; congr 1; omega
      rw [this]; push_cast; field_simp
    · push_cast
      rw [abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 3 ^ (oddCount ε b - oddCount ε (j + 1)))]
      apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
      exact pow_le_pow_right₀ (by norm_num) (Nat.sub_le _ _)
  · exact ⟨0, by simp, by simp⟩

theorem P_coeff_props (ε : ℕ → Bool) (N u : ℕ) (W : Fin u → ℤ) (k : ℕ) :
    (∃ m : ℤ, (polyP ε N u W).coeff k = m) ∧
      |(polyP ε N u W).coeff k| ≤ (3 : ℚ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℚ)| := by
  rw [polyP_coeff]
  split_ifs with hk
  · rw [QF_coeff]
    have key : ∀ i : Fin u, ∃ m : ℤ,
        (if u - (i + 1) ≤ k then ((3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ)) *
          (seriesF ε N).coeff (k - (u - (i + 1))) else 0) = m ∧
        |(m : ℚ)| ≤ (3 : ℚ) ^ oddCount ε u * |(W i : ℚ)| := by
      intro i
      have hi := i.2
      split_ifs with hc
      · obtain ⟨m, hm1, hm2⟩ := int_term ε N (i + 1) (k - (u - (i + 1))) (by omega) (W i)
        refine ⟨m, hm1, le_trans hm2 ?_⟩
        apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
        exact pow_le_pow_right₀ (by norm_num) (oddCount_mono ε (by omega))
      · exact ⟨0, by simp, by simp⟩
    choose m hm1 hm2 using key
    refine ⟨⟨∑ i, m i, ?_⟩, ?_⟩
    · rw [Finset.sum_congr rfl (fun i _ => hm1 i)]; push_cast; rfl
    · calc |∑ i : Fin u, _| ≤ ∑ i : Fin u, |(m i : ℚ)| := by
            rw [Finset.sum_congr rfl (fun i _ => hm1 i)]; exact Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ i : Fin u, (3 : ℚ) ^ oddCount ε u * |(W i : ℚ)| := Finset.sum_le_sum (fun i _ => hm2 i)
        _ = _ := by rw [Finset.mul_sum]
  · refine ⟨⟨0, by simp⟩, ?_⟩
    simp only [abs_zero]
    positivity

theorem Q_coeff_props (ε : ℕ → Bool) (u : ℕ) (W : Fin u → ℤ) (k : ℕ) :
    (∃ m : ℤ, (polyQ ε u W).coeff k = m) ∧
      |(polyQ ε u W).coeff k| ≤ (3 : ℚ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℚ)| := by
  rw [polyQ_coeff]
  have key : ∀ i : Fin u, ∃ m : ℤ,
      (if k = u - (i + 1) then (3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ) else 0) = m ∧
      |(m : ℚ)| ≤ (3 : ℚ) ^ oddCount ε u * |(W i : ℚ)| := by
    intro i
    have hi := i.2
    split_ifs with hc
    · refine ⟨3 ^ oddCount ε (i + 1) * W i, by push_cast; rfl, ?_⟩
      push_cast
      rw [abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 3 ^ oddCount ε (i + 1))]
      apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
      exact pow_le_pow_right₀ (by norm_num) (oddCount_mono ε (by omega))
    · exact ⟨0, by simp, by simp⟩
  choose m hm1 hm2 using key
  refine ⟨⟨∑ i, m i, ?_⟩, ?_⟩
  · rw [Finset.sum_congr rfl (fun i _ => hm1 i)]; push_cast; rfl
  · calc |∑ i : Fin u, _| ≤ ∑ i : Fin u, |(m i : ℚ)| := by
          rw [Finset.sum_congr rfl (fun i _ => hm1 i)]; exact Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i : Fin u, (3 : ℚ) ^ oddCount ε u * |(W i : ℚ)| := Finset.sum_le_sum (fun i _ => hm2 i)
      _ = _ := by rw [Finset.mul_sum]

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem polyP_degree (ε : ℕ → Bool) (N u : ℕ) (W : Fin u → ℤ) : (polyP ε N u W).degree < u := by
  rw [Polynomial.degree_lt_iff_coeff_zero]
  intro m hm
  rw [polyP_coeff, if_neg (by omega)]

theorem polyQ_degree (ε : ℕ → Bool) (u : ℕ) (W : Fin u → ℤ) : (polyQ ε u W).degree < u := by
  rw [Polynomial.degree_lt_iff_coeff_zero]
  intro m hm
  rw [polyQ_coeff]
  apply Finset.sum_eq_zero
  intro i _
  have := i.2
  rw [if_neg (by omega)]

theorem polyQ_ne_zero (ε : ℕ → Bool) (u : ℕ) (W : Fin u → ℤ) (hW : W ≠ 0) : polyQ ε u W ≠ 0 := by
  intro h0
  apply hW
  funext i
  have hc := polyQ_coeff ε u W (u - (i + 1))
  rw [h0, Polynomial.coeff_zero, Finset.sum_eq_single i] at hc
  · rw [if_pos rfl] at hc
    have h3 : (3 : ℚ) ^ oddCount ε (i + 1) ≠ 0 := by positivity
    have := (mul_eq_zero.mp hc.symm).resolve_left h3
    simpa using this
  · intro j _ hji
    have hj := j.2; have hi := i.2
    rw [if_neg]
    intro heq
    apply hji
    ext
    omega
  · simp


end Collatz.L850

end

section
open Polynomial Filter

namespace Collatz.L850

theorem oddCount_le (ε : ℕ → Bool) (n : ℕ) : oddCount ε n ≤ n := by
  unfold oddCount
  exact (Finset.card_filter_le _ _).trans (by simp)

theorem phi_le (ε : ℕ → Bool) (n : ℕ) : phi ε n ≤ (alpha - 1) * n := by
  unfold phi
  have h1 : (oddCount ε n : ℝ) ≤ n := by exact_mod_cast oddCount_le ε n
  nlinarith [alpha_gt_one]

theorem phi_ge (ε : ℕ → Bool) (n : ℕ) : -(n : ℝ) ≤ phi ε n := by
  unfold phi
  have : 0 ≤ alpha * (oddCount ε n : ℝ) := mul_nonneg (by linarith [alpha_gt_one]) (Nat.cast_nonneg _)
  linarith

end Collatz.L850

end

section
open Filter Topology

namespace Collatz.L850

theorem orbitX_real_tendsto (ε : ℕ → Bool) (hX : Tendsto (orbitX ε) atTop atTop) :
    Tendsto (fun n => (orbitX ε n : ℝ)) atTop atTop := by
  rw [tendsto_atTop_atTop]
  intro b
  obtain ⟨i, hi⟩ := tendsto_atTop_atTop.mp hX ((⌈b⌉ : ℤ) : ℚ)
  refine ⟨i, fun a ha => ?_⟩
  have := hi a ha
  have h2 : (((⌈b⌉ : ℤ) : ℚ) : ℝ) ≤ (orbitX ε a : ℝ) := by exact_mod_cast this
  have h3 : (((⌈b⌉ : ℤ) : ℚ) : ℝ) = ((⌈b⌉ : ℤ) : ℝ) := by norm_cast
  rw [h3] at h2
  exact le_trans (Int.le_ceil b) h2

theorem limit_nonneg (ε : ℕ → Bool) (hX : Tendsto (orbitX ε) atTop atTop) (d : ℝ)
    (hd : Tendsto (fun n : ℕ => Real.logb 2 (orbitX ε n : ℝ) / (n : ℝ)) atTop (𝓝 d)) :
    0 ≤ d := by
  obtain ⟨n0, hn0⟩ := eventually_atTop.mp ((orbitX_real_tendsto ε hX).eventually_ge_atTop 1)
  apply ge_of_tendsto hd
  filter_upwards [eventually_ge_atTop n0] with n hn
  exact div_nonneg (Real.logb_nonneg (by norm_num) (hn0 n hn)) (Nat.cast_nonneg _)

theorem profile (ε : ℕ → Bool) (hX : Tendsto (orbitX ε) atTop atTop) (d : ℝ)
    (hd : Tendsto (fun n : ℕ => Real.logb 2 (orbitX ε n : ℝ) / (n : ℝ)) atTop (𝓝 d))
    (δ : ℝ) (hδ : 0 < δ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∃ T0 : ℕ, ∀ N : ℕ, T0 ≤ N → ∀ n ≤ N,
      |ell ε n - d * n| ≤ δ * N + C ∧ |phi ε n - d * n| ≤ δ * N + C := by
  obtain ⟨T0, hT0⟩ := small_errors ε hX (δ / 2) (by positivity)
  have h1 := hd.eventually (Metric.ball_mem_nhds d (half_pos hδ))
  obtain ⟨n1, hn1⟩ := eventually_atTop.mp h1
  obtain ⟨C, hC0, hC⟩ : ∃ C : ℝ, 0 ≤ C ∧ ∀ n < n1, |ell ε n - d * n| ≤ C :=
    ⟨∑ n ∈ Finset.range n1, |ell ε n - d * n|, Finset.sum_nonneg (fun _ _ => abs_nonneg _),
      fun n hn => Finset.single_le_sum (f := fun n => |ell ε n - d * n|)
        (fun _ _ => abs_nonneg _) (Finset.mem_range.mpr hn)⟩
  refine ⟨C, hC0, T0, fun N hN n hn => ?_⟩
  have hNn : (n : ℝ) ≤ N := by exact_mod_cast hn
  have hNpos : (0 : ℝ) ≤ N := Nat.cast_nonneg _
  have hell : |ell ε n - d * n| ≤ δ / 2 * N + C := by
    by_cases hnn : n1 ≤ n
    · rcases Nat.eq_zero_or_pos n with h0 | hpos
      · subst h0
        simp [ell, orbitX]
        positivity
      · have h2 := hn1 n hnn
        rw [Real.dist_eq] at h2
        have hnR : (0 : ℝ) < n := by exact_mod_cast hpos
        have h3 : ell ε n - d * n = (ell ε n / n - d) * n := by field_simp
        rw [h3, abs_mul, abs_of_pos hnR]
        have h4 : |ell ε n / n - d| * n ≤ δ / 2 * n := mul_le_mul_of_nonneg_right h2.le hnR.le
        nlinarith
    · push Not at hnn
      have := hC n hnn
      nlinarith
  have herr := (hT0 N hN n hn).1
  have hE0 := errE_nonneg ε n
  have hphi := ell_eq ε n
  have hell' := abs_le.mp hell
  refine ⟨by nlinarith, ?_⟩
  rw [abs_le]
  constructor <;> nlinarith [hell'.1, hell'.2]

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

/-- The integer row matrix: row `h`, column index `i` (the card's column `b = i + 1`),
scaled by `3 ^ (O_(h+2) - O_1 + Δ)`. -/
def Vm (ε : ℕ → Bool) (Δ h i : ℕ) : ℕ :=
  if ε (i + 1 + h) = true then
    3 ^ ((oddCount ε (h + 2) - oddCount ε 1 + Δ) -
      (oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1)))
  else 0

theorem pow_row (ε : ℕ → Bool) (b h s : ℕ) (hs : oddCount ε (b + h + 1) - oddCount ε b ≤ s) :
    (3 : ℚ) ^ oddCount ε b * (1 / 3 ^ oddCount ε (b + h + 1)) * 3 ^ s =
      3 ^ (s - (oddCount ε (b + h + 1) - oddCount ε b)) := by
  have h1 : oddCount ε b ≤ oddCount ε (b + h + 1) := oddCount_mono ε (by omega)
  obtain ⟨a, ha⟩ : ∃ a, oddCount ε (b + h + 1) = oddCount ε b + a :=
    ⟨_, (Nat.add_sub_of_le h1).symm⟩
  rw [ha, Nat.add_sub_cancel_left] at hs ⊢
  have : (3 : ℚ) ^ s = 3 ^ (s - a) * 3 ^ a := by rw [← pow_add]; congr 1; omega
  rw [this, pow_add]
  field_simp

theorem row_eq (ε : ℕ → Bool) (Δ u r : ℕ) (W : Fin u → ℤ) (h : ℕ) (hh : h < r)
    (hs : ∀ i < u, oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1) ≤
      oddCount ε (h + 2) - oddCount ε 1 + Δ) :
    (polyQ ε u W * seriesF ε (u + r)).coeff (u + h) *
        3 ^ (oddCount ε (h + 2) - oddCount ε 1 + Δ) =
      ((∑ i : Fin u, (Vm ε Δ h i : ℤ) * W i : ℤ) : ℚ) := by
  rw [QF_coeff, Finset.sum_mul]
  push_cast
  apply Finset.sum_congr rfl
  intro i _
  have hi := i.2
  rw [if_pos (by omega), show u + h - (u - (i + 1)) = i + 1 + h by omega, seriesF_coeff]
  unfold Vm
  by_cases hε : ε (i + 1 + h) = true
  · rw [if_pos ⟨by omega, hε⟩, if_pos hε]
    have := pow_row ε (i + 1) h (oddCount ε (h + 2) - oddCount ε 1 + Δ) (hs i hi)
    push_cast
    calc (3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ) * (1 / 3 ^ oddCount ε (i + 1 + h + 1)) *
          3 ^ (oddCount ε (h + 2) - oddCount ε 1 + Δ)
        = ((3 : ℚ) ^ oddCount ε (i + 1) * (1 / 3 ^ oddCount ε (i + 1 + h + 1)) *
          3 ^ (oddCount ε (h + 2) - oddCount ε 1 + Δ)) * (W i : ℚ) := by ring
      _ = _ := by rw [this]
  · rw [if_neg (by tauto), if_neg hε]; simp

theorem contact (ε : ℕ → Bool) (Δ u r : ℕ) (W : Fin u → ℤ)
    (hs : ∀ h < r, ∀ i < u, oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1) ≤
      oddCount ε (h + 2) - oddCount ε 1 + Δ)
    (hW : ∀ h < r, ∑ i : Fin u, (Vm ε Δ h i : ℤ) * W i = 0) :
    (X : ℚ[X]) ^ (u + r) ∣ polyQ ε u W * seriesF ε (u + r) - polyP ε (u + r) u W := by
  rw [Polynomial.X_pow_dvd_iff]
  intro k hk
  rw [Polynomial.coeff_sub, polyP_coeff]
  by_cases hku : k < u
  · rw [if_pos hku]; simp
  · rw [if_neg hku]
    obtain ⟨h, rfl⟩ : ∃ h, k = u + h := ⟨k - u, by omega⟩
    have := row_eq ε Δ u r W h (by omega) (hs h (by omega))
    rw [hW h (by omega)] at this
    simp only [Int.cast_zero] at this
    have h3 : (3 : ℚ) ^ (oddCount ε (h + 2) - oddCount ε 1 + Δ) ≠ 0 := by positivity
    simp [(mul_eq_zero.mp this).resolve_right h3]

theorem box_exists (ε : ℕ → Bool) (u r Δ c : ℕ) (hu : 1 ≤ u) (hrc : r ≤ c * (u - r))
    (hV : ∀ h < r, ∀ i < u, Vm ε Δ h i ≤ 3 ^ (2 * Δ)) :
    ∃ W : Fin u → ℤ, W ≠ 0 ∧ (∀ i, |W i| ≤ (((2 * u * 3 ^ (2 * Δ)) ^ c : ℕ) : ℤ)) ∧
      ∀ h < r, ∑ i : Fin u, (Vm ε Δ h i : ℤ) * W i = 0 := by
  have hru : r ≤ u := by
    by_contra hcon
    have : u - r = 0 := by omega
    rw [this] at hrc
    omega
  set A : ℕ := 2 * u * 3 ^ (2 * Δ) with hA
  set M : ℕ := A ^ c with hM
  have hA1 : 1 ≤ A := by
    have : 0 < 3 ^ (2 * Δ) := by positivity
    rw [hA]; exact Nat.mul_pos (by omega) this
  have hM1 : 1 ≤ M := Nat.one_le_pow _ _ hA1
  apply (box_kernel u r (Vm ε Δ) (fun _ => M) ?_).imp
  · intro W hW
    exact ⟨hW.1, hW.2.1, hW.2.2⟩
  · have hfac : ∀ h ∈ Finset.range r, (∑ i ∈ Finset.range u, Vm ε Δ h i * M + 1) ≤ A * M := by
      intro h hh
      have h1 : ∑ i ∈ Finset.range u, Vm ε Δ h i * M ≤ ∑ i ∈ Finset.range u, 3 ^ (2 * Δ) * M := by
        apply Finset.sum_le_sum
        intro i hi
        exact Nat.mul_le_mul_right _ (hV h (Finset.mem_range.mp hh) i (Finset.mem_range.mp hi))
      have h2 : ∑ i ∈ Finset.range u, 3 ^ (2 * Δ) * M = u * (3 ^ (2 * Δ) * M) := by
        simp
      have h3 : 1 ≤ u * (3 ^ (2 * Δ) * M) := by
        have : 0 < 3 ^ (2 * Δ) := by positivity
        have : 0 < 3 ^ (2 * Δ) * M := by positivity
        nlinarith
      have h4 : A * M = 2 * (u * (3 ^ (2 * Δ) * M)) := by rw [hA]; ring
      omega
    have h5 : ∏ h ∈ Finset.range r, (∑ i ∈ Finset.range u, Vm ε Δ h i * M + 1) ≤ (A * M) ^ r := by
      have := Finset.prod_le_pow_card (Finset.range r) _ (A * M) hfac
      simpa using this
    have h6 : A ^ r ≤ M ^ (u - r) := by
      rw [hM, ← pow_mul]
      exact Nat.pow_le_pow_right hA1 hrc
    have h7 : (A * M) ^ r ≤ M ^ u := by
      rw [mul_pow]
      calc A ^ r * M ^ r ≤ M ^ (u - r) * M ^ r := Nat.mul_le_mul_right _ h6
        _ = M ^ u := by rw [← pow_add]; congr 1; omega
    have h8 : M ^ u < ∏ i ∈ Finset.range u, (M + 1) := by
      simp only [Finset.prod_const, Finset.card_range]
      exact Nat.pow_lt_pow_left (Nat.lt_succ_self M) (by omega)
    exact lt_of_le_of_lt (h5.trans h7) h8

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem coeff_mul_sub_zero (T' : ℤ[X]) : (T' * (X - C 2)).coeff 0 = -2 * T'.coeff 0 := by
  rw [Polynomial.mul_coeff_zero]; simp; ring

theorem coeff_mul_sub_succ (T' : ℤ[X]) (j : ℕ) :
    (T' * (X - C 2)).coeff (j + 1) = T'.coeff j - T'.coeff (j + 1) * 2 :=
  Polynomial.coeff_mul_X_sub_C

theorem div_dvd3 (e : ℕ → ℕ) (he : Antitone e) (T T' : ℤ[X]) (hT : T = T' * (X - C 2))
    (h3 : ∀ j, (3 : ℤ) ^ e j ∣ T.coeff j) : ∀ j, (3 : ℤ) ^ e j ∣ T'.coeff j := by
  have hcop : ∀ k : ℕ, IsCoprime ((3 : ℤ) ^ k) 2 := fun k =>
    (by norm_num [Int.isCoprime_iff_gcd_eq_one] : IsCoprime (3 : ℤ) 2).pow_left
  intro j
  induction j with
  | zero =>
    have h1 := h3 0
    rw [hT, coeff_mul_sub_zero] at h1
    have h2 : (3 : ℤ) ^ e 0 ∣ T'.coeff 0 * 2 := by
      have := dvd_neg.mpr h1
      have e1 : -(-2 * T'.coeff 0) = T'.coeff 0 * 2 := by ring
      rwa [e1] at this
    exact (hcop _).dvd_of_dvd_mul_right h2
  | succ j ih =>
    have h1 := h3 (j + 1)
    rw [hT, coeff_mul_sub_succ] at h1
    have h2 : (3 : ℤ) ^ e (j + 1) ∣ T'.coeff j := (pow_dvd_pow 3 (he (Nat.le_succ j))).trans ih
    have h4 : (3 : ℤ) ^ e (j + 1) ∣ T'.coeff (j + 1) * 2 := by
      have := dvd_sub h2 h1
      have e1 : T'.coeff j - (T'.coeff j - T'.coeff (j + 1) * 2) = T'.coeff (j + 1) * 2 := by ring
      rwa [e1] at this
    exact (hcop _).dvd_of_dvd_mul_right h4

theorem pow_dvd3 (e : ℕ → ℕ) (he : Antitone e) (g : ℕ) :
    ∀ T T' : ℤ[X], T = T' * (X - C 2) ^ g → (∀ j, (3 : ℤ) ^ e j ∣ T.coeff j) →
      ∀ j, (3 : ℤ) ^ e j ∣ T'.coeff j := by
  induction g with
  | zero => intro T T' hT h3; simpa [hT] using h3
  | succ g ih =>
    intro T T' hT h3
    have hT1 : T = (T' * (X - C 2) ^ g) * (X - C 2) := by rw [hT, pow_succ, mul_assoc]
    exact ih _ T' rfl (div_dvd3 e he T _ hT1 h3)

theorem abs_le_abs_add_abs_sub (a b : ℝ) : |b| ≤ |a| + |a - b| := by
  calc |b| = |a + (b - a)| := by ring_nf
    _ ≤ |a| + |b - a| := abs_add_le _ _
    _ = |a| + |a - b| := by rw [abs_sub_comm b a]

theorem div_height (H : ℝ) (T T' : ℤ[X]) (hT : T = T' * (X - C 2))
    (hH : ∀ j, |(T.coeff j : ℝ)| ≤ H) : ∀ j, |(T'.coeff j : ℝ)| ≤ H := by
  have hH0 : 0 ≤ H := (abs_nonneg _).trans (hH 0)
  intro j
  induction j with
  | zero =>
    have h1 := hH 0
    rw [hT, coeff_mul_sub_zero] at h1
    push_cast at h1
    rw [abs_mul] at h1
    norm_num at h1
    have := abs_nonneg ((T'.coeff 0 : ℝ))
    linarith
  | succ j ih =>
    have h1 := hH (j + 1)
    rw [hT, coeff_mul_sub_succ] at h1
    push_cast at h1
    have h2 : |(T'.coeff (j + 1) : ℝ) * 2| ≤
        |(T'.coeff j : ℝ)| + |(T'.coeff j : ℝ) - T'.coeff (j + 1) * 2| :=
      abs_le_abs_add_abs_sub _ _
    rw [abs_mul] at h2
    norm_num at h2
    linarith

theorem pow_height (H : ℝ) (g : ℕ) :
    ∀ T T' : ℤ[X], T = T' * (X - C 2) ^ g → (∀ j, |(T.coeff j : ℝ)| ≤ H) →
      ∀ j, |(T'.coeff j : ℝ)| ≤ H := by
  induction g with
  | zero => intro T T' hT hH; simpa [hT] using hH
  | succ g ih =>
    intro T T' hT hH
    have hT1 : T = (T' * (X - C 2) ^ g) * (X - C 2) := by rw [hT, pow_succ, mul_assoc]
    exact ih _ T' rfl (div_height H T _ hT1 hH)

theorem width_of_mul (w : ℕ) (T T' : ℤ[X]) (hT : T = T' * (X - C 2))
    (hw : ∀ j, w ≤ j → T.coeff j = 0) : ∀ j, w - 1 ≤ j → T'.coeff j = 0 := by
  by_contra hcon
  push Not at hcon
  obtain ⟨j, hj, hne⟩ := hcon
  have hT'0 : T' ≠ 0 := by rintro rfl; simp at hne
  have hX : (X - C (2 : ℤ)).Monic := monic_X_sub_C 2
  have hTne : T ≠ 0 := by rw [hT]; exact mul_ne_zero hT'0 hX.ne_zero
  have hdeg : T.natDegree = T'.natDegree + 1 := by
    rw [hT, natDegree_mul hT'0 hX.ne_zero, natDegree_X_sub_C]
  have hjd : j ≤ T'.natDegree := le_natDegree_of_ne_zero hne
  have h0 : T.coeff T.natDegree = 0 := hw _ (by omega)
  exact hTne (leadingCoeff_eq_zero.mp h0)

theorem pow_width (g w : ℕ) : ∀ T T' : ℤ[X], T = T' * (X - C 2) ^ g →
    (∀ j, w ≤ j → T.coeff j = 0) → ∀ j, w - g ≤ j → T'.coeff j = 0 := by
  induction g generalizing w with
  | zero => intro T T' hT hw; simpa [hT] using hw
  | succ g ih =>
    intro T T' hT hw
    have hT1 : T = (T' * (X - C 2) ^ g) * (X - C 2) := by rw [hT, pow_succ, mul_assoc]
    have := ih (w - 1) _ T' rfl (width_of_mul w T _ hT1 hw)
    intro j hj
    exact this j (by omega)

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

/-- `ξ(c) = X_c / 3^(O_c)`. -/
noncomputable def xi (ε : ℕ → Bool) (c : ℕ) : ℝ := (orbitX ε c : ℝ) / 3 ^ oddCount ε c

theorem xi_pos (ε : ℕ → Bool) (c : ℕ) : 0 < xi ε c := by
  have : (0 : ℝ) < (orbitX ε c : ℝ) := by exact_mod_cast orbitX_pos ε c
  unfold xi; positivity

theorem xi_step (ε : ℕ → Bool) (n : ℕ) : xi ε n / 2 ≤ xi ε (n + 1) := by
  have hX : (0 : ℝ) < (orbitX ε n : ℝ) := by exact_mod_cast orbitX_pos ε n
  have h3 : (0 : ℝ) < 3 ^ oddCount ε n := by positivity
  unfold xi
  rw [oddCount_succ]
  cases hε : ε n with
  | true =>
    rw [orbitX_succ_true ε n hε]
    simp only [ite_true, pow_succ]
    rw [div_div, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  | false =>
    rw [orbitX_succ_false ε n hε]
    simp only [Bool.false_eq_true, ite_false, add_zero]
    apply le_of_eq
    field_simp

theorem xi_le (ε : ℕ → Bool) {b c : ℕ} (h : b ≤ c) : xi ε b / 2 ^ (c - b) ≤ xi ε c := by
  induction h with
  | refl => simp
  | step hm ih =>
    rename_i m
    have h1 := xi_step ε m
    have hm' : b ≤ m := hm
    have h2 : m + 1 - b = (m - b) + 1 := by omega
    rw [h2, pow_succ, ← div_div]
    calc xi ε b / 2 ^ (m - b) / 2 ≤ xi ε m / 2 := by
          apply div_le_div_of_nonneg_right ih (by norm_num)
      _ ≤ _ := h1

/-- The weighted norm `∑_{j<w} φ(w-j) |T_j| ξ(w-j)` of a polynomial of width `w`. -/
noncomputable def wsum (ε : ℕ → Bool) (φ : ℕ → ℝ) (w : ℕ) (T : ℤ[X]) : ℝ :=
  ∑ j ∈ Finset.range w, φ (w - j) * (|(T.coeff j : ℝ)| * xi ε (w - j))

theorem coeff_bound_fwd (T T' : ℤ[X]) (hT : T = T' * (X - C 2)) (j : ℕ) :
    |(T'.coeff j : ℝ)| ≤ ∑ i ∈ Finset.range (j + 1), |(T.coeff i : ℝ)| / 2 ^ (j + 1 - i) := by
  induction j with
  | zero =>
    have h0 := coeff_mul_sub_zero T'
    rw [← hT] at h0
    have h1 : (T.coeff 0 : ℝ) = -2 * T'.coeff 0 := by exact_mod_cast h0
    simp only [zero_add, Finset.range_one, Finset.sum_singleton, Nat.sub_zero, pow_one]
    rw [h1, abs_mul]
    norm_num
  | succ j ih =>
    have h1 := coeff_mul_sub_succ T' j
    rw [← hT] at h1
    have h2 : (T.coeff (j + 1) : ℝ) = T'.coeff j - T'.coeff (j + 1) * 2 := by exact_mod_cast h1
    have h3 : |(T'.coeff (j + 1) : ℝ)| * 2 ≤ |(T'.coeff j : ℝ)| + |(T.coeff (j + 1) : ℝ)| := by
      have : (T'.coeff (j + 1) : ℝ) * 2 = T'.coeff j - T.coeff (j + 1) := by linarith
      calc |(T'.coeff (j + 1) : ℝ)| * 2 = |(T'.coeff (j + 1) : ℝ) * 2| := by
            rw [abs_mul]; norm_num
        _ = |(T'.coeff j : ℝ) - T.coeff (j + 1)| := by rw [this]
        _ ≤ _ := abs_sub _ _
    rw [Finset.sum_range_succ]
    have h4 : ∑ i ∈ Finset.range (j + 1), |(T.coeff i : ℝ)| / 2 ^ (j + 1 + 1 - i) =
        (∑ i ∈ Finset.range (j + 1), |(T.coeff i : ℝ)| / 2 ^ (j + 1 - i)) / 2 := by
      rw [Finset.sum_div]
      apply Finset.sum_congr rfl
      intro i hi
      have : j + 1 + 1 - i = (j + 1 - i) + 1 := by
        have := Finset.mem_range.mp hi; omega
      rw [this, pow_succ]; field_simp
    rw [h4]
    simp only [show j + 1 + 1 - (j + 1) = 1 by omega, pow_one]
    linarith

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem wsum_step (ε : ℕ → Bool) (φ : ℕ → ℝ) (hφ : ∀ c, 0 ≤ φ c) (w : ℕ) (T T' : ℤ[X])
    (hT : T = T' * (X - C 2)) :
    wsum ε φ (w - 1) T' ≤ wsum ε (fun c => ∑ b ∈ Finset.Ico 1 c, φ b) w T := by
  have hper : ∀ j ∈ Finset.range (w - 1),
      φ (w - 1 - j) * (|(T'.coeff j : ℝ)| * xi ε (w - 1 - j)) ≤
        ∑ i ∈ Finset.range (j + 1), φ (w - 1 - j) * (|(T.coeff i : ℝ)| * xi ε (w - i)) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    rw [← Finset.mul_sum]
    apply mul_le_mul_of_nonneg_left _ (hφ _)
    have h1 := coeff_bound_fwd T T' hT j
    have hxi := (xi_pos ε (w - 1 - j)).le
    calc |(T'.coeff j : ℝ)| * xi ε (w - 1 - j)
        ≤ (∑ i ∈ Finset.range (j + 1), |(T.coeff i : ℝ)| / 2 ^ (j + 1 - i)) * xi ε (w - 1 - j) :=
          mul_le_mul_of_nonneg_right h1 hxi
      _ = ∑ i ∈ Finset.range (j + 1), |(T.coeff i : ℝ)| * (xi ε (w - 1 - j) / 2 ^ (j + 1 - i)) := by
          rw [Finset.sum_mul]
          apply Finset.sum_congr rfl
          intro i _
          ring
      _ ≤ ∑ i ∈ Finset.range (j + 1), |(T.coeff i : ℝ)| * xi ε (w - i) := by
          apply Finset.sum_le_sum
          intro i hi
          have hi' := Finset.mem_range.mp hi
          apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
          have := xi_le ε (b := w - 1 - j) (c := w - i) (by omega)
          have e : w - i - (w - 1 - j) = j + 1 - i := by omega
          rwa [e] at this
  calc wsum ε φ (w - 1) T'
      = ∑ j ∈ Finset.range (w - 1), φ (w - 1 - j) * (|(T'.coeff j : ℝ)| * xi ε (w - 1 - j)) := rfl
    _ ≤ ∑ j ∈ Finset.range (w - 1),
          ∑ i ∈ Finset.range (j + 1), φ (w - 1 - j) * (|(T.coeff i : ℝ)| * xi ε (w - i)) :=
        Finset.sum_le_sum hper
    _ = ∑ i ∈ Finset.range (w - 1), ∑ j ∈ Finset.Ico i (w - 1),
          φ (w - 1 - j) * (|(T.coeff i : ℝ)| * xi ε (w - i)) := by
        simp only [Finset.range_eq_Ico]
        exact (Finset.sum_Ico_Ico_comm 0 (w - 1)
          (fun i j => φ (w - 1 - j) * (|(T.coeff i : ℝ)| * xi ε (w - i)))).symm
    _ = ∑ i ∈ Finset.range (w - 1), (∑ b ∈ Finset.Ico 1 (w - i), φ b) *
          (|(T.coeff i : ℝ)| * xi ε (w - i)) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [← Finset.sum_mul]
        congr 1
        have := Finset.sum_Ico_reflect φ i (m := w - 1) (n := w - 1) (by omega)
        rw [this, show w - 1 + 1 - (w - 1) = 1 by omega,
          show w - 1 + 1 - i = w - i by have := Finset.mem_range.mp hi; omega]
    _ ≤ ∑ i ∈ Finset.range w, (∑ b ∈ Finset.Ico 1 (w - i), φ b) *
          (|(T.coeff i : ℝ)| * xi ε (w - i)) := by
        apply Finset.sum_le_sum_of_subset_of_nonneg
        · exact Finset.range_mono (Nat.sub_le w 1)
        · intro i _ _
          have := xi_pos ε (w - i)
          have : 0 ≤ ∑ b ∈ Finset.Ico 1 (w - i), φ b := Finset.sum_nonneg (fun b _ => hφ b)
          positivity
    _ = wsum ε (fun c => ∑ b ∈ Finset.Ico 1 c, φ b) w T := rfl

/-- Iterated hockey-stick weights. -/
noncomputable def Phi (φ : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0 => φ
  | k + 1 => fun c => ∑ b ∈ Finset.Ico 1 c, Phi φ k b

theorem Phi_nonneg (φ : ℕ → ℝ) (hφ : ∀ c, 0 ≤ φ c) (k : ℕ) : ∀ c, 0 ≤ Phi φ k c := by
  induction k with
  | zero => exact hφ
  | succ k ih => intro c; exact Finset.sum_nonneg (fun b _ => ih b)

theorem wsum_pow (ε : ℕ → Bool) (φ : ℕ → ℝ) (hφ : ∀ c, 0 ≤ φ c) (k : ℕ) :
    ∀ (w : ℕ) (T T' : ℤ[X]), T = T' * (X - C 2) ^ k →
      wsum ε φ (w - k) T' ≤ wsum ε (Phi φ k) w T := by
  induction k with
  | zero => intro w T T' hT; simp [hT, Phi]
  | succ k ih =>
    intro w T T' hT
    have hT1 : T = (T' * (X - C 2) ^ k) * (X - C 2) := by rw [hT, pow_succ, mul_assoc]
    have h1 := ih (w - 1) (T' * (X - C 2) ^ k) T' rfl
    have h2 := wsum_step ε (Phi φ k) (Phi_nonneg φ hφ k) w T _ hT1
    have e : w - 1 - k = w - (k + 1) := by omega
    rw [e] at h1
    exact h1.trans h2

theorem sum_range_choose_succ (k : ℕ) : ∀ n : ℕ,
    ∑ j ∈ Finset.range n, (j.choose k : ℝ) = (n.choose (k + 1) : ℝ) := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, Nat.choose_succ_succ]
    push_cast; ring

theorem Phi_one (k : ℕ) : ∀ c : ℕ, Phi (fun _ => (1 : ℝ)) k c = ((c - 1).choose k : ℝ) := by
  induction k with
  | zero => intro c; simp [Phi]
  | succ k ih =>
    intro c
    simp only [Phi]
    rw [Finset.sum_congr rfl (fun b _ => ih b)]
    have : ∑ b ∈ Finset.Ico 1 c, (((b - 1).choose k : ℕ) : ℝ) =
        ∑ j ∈ Finset.range (c - 1), ((j.choose k : ℕ) : ℝ) := by
      rw [Finset.sum_Ico_eq_sum_range]
      apply Finset.sum_congr rfl
      intro j _
      simp
    rw [this, sum_range_choose_succ]

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem lift_int (p : ℚ[X]) (h : ∀ k, ∃ m : ℤ, p.coeff k = m) :
    ∃ Z : ℤ[X], Z.map (Int.castRingHom ℚ) = p := by
  have : p ∈ Polynomial.lifts (Int.castRingHom ℚ) := by
    rw [Polynomial.lifts_iff_coeff_lifts]
    intro n
    obtain ⟨m, hm⟩ := h n
    exact ⟨m, by simp [hm]⟩
  exact (Polynomial.mem_lifts p).mp this

theorem polyQ_coeff_lt (ε : ℕ → Bool) (v : ℕ) (W : Fin v → ℤ) (k : ℕ) (hk : k < v) :
    (polyQ ε v W).coeff k =
      (3 : ℚ) ^ oddCount ε (v - k) * (W ⟨v - 1 - k, by omega⟩ : ℚ) := by
  rw [polyQ_coeff, Finset.sum_eq_single (⟨v - 1 - k, by omega⟩ : Fin v)]
  · have h1 : k = v - ((v - 1 - k : ℕ) + 1) := by omega
    have h2 : v - 1 - k + 1 = v - k := by omega
    simp only [h2]
    rw [if_pos (by omega)]
  · intro j _ hj
    rw [if_neg]
    intro heq
    apply hj
    ext
    have := j.2
    simp only
    omega
  · simp

theorem polyQ_coeff_ge (ε : ℕ → Bool) (v : ℕ) (W : Fin v → ℤ) (k : ℕ) (hk : v ≤ k) :
    (polyQ ε v W).coeff k = 0 :=
  Polynomial.coeff_eq_zero_of_degree_lt (lt_of_lt_of_le (polyQ_degree ε v W) (by exact_mod_cast hk))

theorem polyP_coeff_ge (ε : ℕ → Bool) (N v : ℕ) (W : Fin v → ℤ) (k : ℕ) (hk : v ≤ k) :
    (polyP ε N v W).coeff k = 0 :=
  Polynomial.coeff_eq_zero_of_degree_lt (lt_of_lt_of_le (polyP_degree ε N v W) (by exact_mod_cast hk))

theorem polyQ_zero (ε : ℕ → Bool) (v : ℕ) : polyQ ε v (0 : Fin v → ℤ) = 0 := by
  simp [polyQ]

theorem chrono_of_dvd (ε : ℕ → Bool) (v m : ℕ) (T : ℤ[X]) (hw : ∀ j, v ≤ j → T.coeff j = 0)
    (hd : ∀ j, j < v → (3 : ℤ) ^ (oddCount ε (v - j) + m) ∣ T.coeff j) :
    ∃ W : Fin v → ℤ, (∀ i : Fin v, T.coeff (v - (i + 1)) = 3 ^ (oddCount ε (i + 1) + m) * W i) ∧
      C ((3 : ℚ) ^ m) * polyQ ε v W = T.map (Int.castRingHom ℚ) := by
  have key : ∀ i : Fin v, ∃ w : ℤ, T.coeff (v - (i + 1)) = 3 ^ (oddCount ε (i + 1) + m) * w := by
    intro i
    have hi := i.2
    obtain ⟨w, hw'⟩ := hd (v - (i + 1)) (by omega)
    have e : v - (v - ((i : ℕ) + 1)) = (i : ℕ) + 1 := by omega
    rw [e] at hw'
    exact ⟨w, hw'⟩
  choose W hW using key
  refine ⟨W, hW, ?_⟩
  ext k
  rw [Polynomial.coeff_C_mul, Polynomial.coeff_map]
  by_cases hk : k < v
  · rw [polyQ_coeff_lt ε v W k hk]
    have h1 := hW ⟨v - 1 - k, by omega⟩
    have e2 : v - 1 - k + 1 = v - k := by omega
    have e3 : v - (v - k) = k := by omega
    simp only [e2, e3] at h1
    simp only [eq_intCast]
    rw [h1]
    push_cast
    ring
  · push Not at hk
    rw [polyQ_coeff_ge ε v W k hk, hw k hk]
    simp

theorem wsum_eq_range (ε : ℕ → Bool) (φ : ℕ → ℝ) (w : ℕ) (T : ℤ[X]) :
    wsum ε φ w T =
      ∑ i ∈ Finset.range w, φ (i + 1) * (|(T.coeff (w - 1 - i) : ℝ)| * xi ε (i + 1)) := by
  unfold wsum
  rw [← Finset.sum_range_reflect (fun i => φ (i + 1) * (|(T.coeff (w - 1 - i) : ℝ)| * xi ε (i + 1))) w]
  apply Finset.sum_congr rfl
  intro j hj
  have hj' := Finset.mem_range.mp hj
  have e1 : w - 1 - j + 1 = w - j := by omega
  have e2 : w - 1 - (w - 1 - j) = j := by omega
  simp only [e1, e2]

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

theorem price_eq (ε : ℕ → Bool) (v m : ℕ) (T : ℤ[X]) (W : Fin v → ℤ)
    (hW : ∀ i : Fin v, T.coeff (v - (i + 1)) = 3 ^ (oddCount ε (i + 1) + m) * W i) :
    ∑ i : Fin v, |(W i : ℝ)| * (orbitX ε (i + 1) : ℝ) =
      (1 / 3 ^ m) * wsum ε (fun _ => (1 : ℝ)) v T := by
  rw [wsum_eq_range, Finset.mul_sum]
  rw [← Fin.sum_univ_eq_sum_range
    (fun i : ℕ => 1 / (3 : ℝ) ^ m * ((1 : ℝ) * (|(T.coeff (v - 1 - i) : ℝ)| * xi ε (i + 1)))) v]
  apply Finset.sum_congr rfl
  intro i _
  have h1 := hW i
  have e : v - 1 - (i : ℕ) = v - ((i : ℕ) + 1) := by omega
  rw [e, h1]
  push_cast
  rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 3 ^ (oddCount ε (i + 1) + m))]
  unfold xi
  have h3 : (0 : ℝ) < 3 ^ oddCount ε (i + 1) := by positivity
  rw [pow_add]
  field_simp

theorem wsum_Phi_le (ε : ℕ → Bool) (g u : ℕ) (T : ℤ[X]) :
    wsum ε (Phi (fun _ => (1 : ℝ)) g) u T ≤ ((u - 1).choose g : ℝ) * wsum ε (fun _ => (1 : ℝ)) u T := by
  rw [wsum_eq_range, wsum_eq_range, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have hi' := Finset.mem_range.mp hi
  rw [Phi_one g (i + 1)]
  simp only [Nat.add_sub_cancel, one_mul]
  have h1 : (i.choose g : ℝ) ≤ ((u - 1).choose g : ℝ) := by
    exact_mod_cast Nat.choose_le_choose g (by omega : i ≤ u - 1)
  have h2 : 0 ≤ |(T.coeff (u - 1 - i) : ℝ)| * xi ε (i + 1) :=
    mul_nonneg (abs_nonneg _) (xi_pos ε _).le
  exact mul_le_mul_of_nonneg_right h1 h2

theorem coprime_pow (N g : ℕ) : IsCoprime ((X : ℚ[X]) ^ N) ((X - C 2) ^ g) := by
  have h : IsCoprime (X : ℚ[X]) (X - C 2) := by
    have := isCoprime_X_sub_C_of_isUnit_sub (a := (0 : ℚ)) (b := 2) (by simp)
    simpa using this
  exact h.pow

end Collatz.L850

end

section
open Polynomial

namespace Collatz.L850

set_option maxHeartbeats 1600000 in
theorem remove_root (ε : ℕ → Bool) (N u : ℕ) (hu : 1 ≤ u) (huN : u ≤ N) (W : Fin u → ℤ)
    (hW : W ≠ 0)
    (hcont : (X : ℚ[X]) ^ N ∣ polyQ ε u W * seriesF ε N - polyP ε N u W)
    (mf : ℕ → ℕ)
    (hmf : ∀ g t, 1 ≤ t → t + g ≤ u → mf g + oddCount ε t ≤ oddCount ε (t + g))
    (H : ℝ) (hHQ : ∀ k, |((polyQ ε u W).coeff k : ℝ)| ≤ H)
    (hHP : ∀ k, |((polyP ε N u W).coeff k : ℝ)| ≤ H) :
    ∃ g : ℕ, g + 1 ≤ u ∧ ∃ W' : Fin (u - g) → ℤ, W' ≠ 0 ∧
      (X : ℚ[X]) ^ N ∣ polyQ ε (u - g) W' * seriesF ε N - polyP ε N (u - g) W' ∧
      ¬ ((polyP ε N (u - g) W').eval 2 = 0 ∧ (polyQ ε (u - g) W').eval 2 = 0) ∧
      (∀ k, |((polyP ε N (u - g) W').coeff k : ℝ)| ≤ H) ∧
      (∀ k, |((polyQ ε (u - g) W').coeff k : ℝ)| ≤ H) ∧
      price ε (u - g) W' ≤ ((u - 1).choose g : ℝ) / (2 ^ g * 3 ^ mf g) * price ε u W := by
  -- integral lifts
  obtain ⟨Qz, hQz⟩ := lift_int (polyQ ε u W) (fun k => (Q_coeff_props ε u W k).1)
  obtain ⟨Pz, hPz⟩ := lift_int (polyP ε N u W) (fun k => (P_coeff_props ε N u W k).1)
  have hQzc : ∀ k, ((Qz.coeff k : ℤ) : ℚ) = (polyQ ε u W).coeff k := by
    intro k; rw [← hQz, Polynomial.coeff_map]; rfl
  have hPzc : ∀ k, ((Pz.coeff k : ℤ) : ℚ) = (polyP ε N u W).coeff k := by
    intro k; rw [← hPz, Polynomial.coeff_map]; rfl
  have hQw : ∀ j, u ≤ j → Qz.coeff j = 0 := by
    intro j hj
    have := hQzc j
    rw [polyQ_coeff_ge ε u W j hj] at this
    exact_mod_cast this
  have hPw : ∀ j, u ≤ j → Pz.coeff j = 0 := by
    intro j hj
    have := hPzc j
    rw [polyP_coeff_ge ε N u W j hj] at this
    exact_mod_cast this
  have hQne : Qz ≠ 0 := by
    intro h0
    apply polyQ_ne_zero ε u W hW
    rw [← hQz, h0]; simp
  have hQk : ∀ k (hk : k < u), Qz.coeff k =
      3 ^ oddCount ε (u - k) * W ⟨u - 1 - k, by omega⟩ := by
    intro k hk
    have := hQzc k
    rw [polyQ_coeff_lt ε u W k hk] at this
    exact_mod_cast this
  have hQ3 : ∀ j, (3 : ℤ) ^ oddCount ε (u - j) ∣ Qz.coeff j := by
    intro j
    by_cases hj : j < u
    · rw [hQk j hj]; exact dvd_mul_right _ _
    · rw [hQw j (by omega)]; exact dvd_zero _
  have hQrep : ∀ i : Fin u, Qz.coeff (u - (i + 1)) = 3 ^ (oddCount ε (i + 1) + 0) * W i := by
    intro i
    have hi := i.2
    rw [hQk (u - (i + 1)) (by omega)]
    have e1 : u - (u - ((i : ℕ) + 1)) = (i : ℕ) + 1 := by omega
    have hfin : (⟨u - 1 - (u - ((i : ℕ) + 1)), by omega⟩ : Fin u) = i := by
      ext; simp only; omega
    rw [hfin, e1]; simp
  -- the maximal common root multiplicity at 2
  have hQdeg : Qz.natDegree < u := by
    have : Qz.natDegree ≤ u - 1 :=
      natDegree_le_iff_coeff_eq_zero.mpr (fun m hm => hQw m (by omega))
    omega
  have hGoodBdd : ∀ g : ℕ, ((X - C 2) ^ g ∣ Qz) → g < u := by
    intro g hg
    have := Monic.natDegree_le_of_dvd ((monic_X_sub_C (2 : ℤ)).pow g) hQne hg
    rw [(monic_X_sub_C (2 : ℤ)).natDegree_pow, natDegree_X_sub_C, mul_one] at this
    omega
  obtain ⟨g, hg, hg'⟩ : ∃ g : ℕ, ((X - C 2 : ℤ[X]) ^ g ∣ Qz ∧ (X - C 2 : ℤ[X]) ^ g ∣ Pz) ∧
      ¬ ((X - C 2 : ℤ[X]) ^ (g + 1) ∣ Qz ∧ (X - C 2 : ℤ[X]) ^ (g + 1) ∣ Pz) := by
    by_contra hcon
    push Not at hcon
    have hall : ∀ g : ℕ, ((X - C 2 : ℤ[X]) ^ g ∣ Qz ∧ (X - C 2 : ℤ[X]) ^ g ∣ Pz) := by
      intro g
      induction g with
      | zero => exact ⟨by simp, by simp⟩
      | succ g ih => exact hcon g ih
    have := hGoodBdd u (hall u).1
    omega
  have hgu : g + 1 ≤ u := hGoodBdd g hg.1
  obtain ⟨⟨Tq, hTq⟩, ⟨Tp, hTp⟩⟩ := hg
  rw [mul_comm] at hTq hTp
  have hroots : ¬ (Tq.eval 2 = 0 ∧ Tp.eval 2 = 0) := by
    rintro ⟨h1, h2⟩
    apply hg'
    obtain ⟨a, ha⟩ := (dvd_iff_isRoot (p := Tq) (a := (2 : ℤ))).mpr h1
    obtain ⟨b, hb⟩ := (dvd_iff_isRoot (p := Tp) (a := (2 : ℤ))).mpr h2
    exact ⟨⟨a, by rw [hTq, ha]; ring⟩, ⟨b, by rw [hTp, hb]; ring⟩⟩
  have hTqne : Tq ≠ 0 := by
    rintro rfl; apply hQne; rw [hTq]; simp
  -- widths and chronological divisibility
  have hTqw : ∀ j, u - g ≤ j → Tq.coeff j = 0 := pow_width g u Qz Tq hTq hQw
  have hTpw : ∀ j, u - g ≤ j → Tp.coeff j = 0 := pow_width g u Pz Tp hTp hPw
  have he : Antitone (fun j => oddCount ε (u - j)) := fun a b hab => oddCount_mono ε (by omega)
  have hTq3 := pow_dvd3 (fun j => oddCount ε (u - j)) he g Qz Tq hTq hQ3
  have hTq3' : ∀ j, j < u - g → (3 : ℤ) ^ (oddCount ε (u - g - j) + mf g) ∣ Tq.coeff j := by
    intro j hj
    refine (pow_dvd_pow 3 ?_).trans (hTq3 j)
    have := hmf g (u - g - j) (by omega) (by omega)
    have e : u - g - j + g = u - j := by omega
    rw [e] at this
    show oddCount ε (u - g - j) + mf g ≤ oddCount ε (u - j)
    omega
  obtain ⟨W', hW'rep, hW'poly⟩ := chrono_of_dvd ε (u - g) (mf g) Tq hTqw hTq3'
  refine ⟨g, hgu, W', ?_⟩
  have hmapQ : polyQ ε u W = Tq.map (Int.castRingHom ℚ) * (X - C 2) ^ g := by
    rw [← hQz, hTq, Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_sub,
      Polynomial.map_X, Polynomial.map_C]
    simp
  have hmapP : polyP ε N u W = Tp.map (Int.castRingHom ℚ) * (X - C 2) ^ g := by
    rw [← hPz, hTp, Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_sub,
      Polynomial.map_X, Polynomial.map_C]
    simp
  have hcont1 : (X : ℚ[X]) ^ N ∣
      Tq.map (Int.castRingHom ℚ) * seriesF ε N - Tp.map (Int.castRingHom ℚ) := by
    have h1 : (X : ℚ[X]) ^ N ∣ (Tq.map (Int.castRingHom ℚ) * seriesF ε N -
        Tp.map (Int.castRingHom ℚ)) * (X - C 2) ^ g := by
      have e : polyQ ε u W * seriesF ε N - polyP ε N u W =
          (Tq.map (Int.castRingHom ℚ) * seriesF ε N - Tp.map (Int.castRingHom ℚ)) *
            (X - C 2) ^ g := by
        rw [hmapQ, hmapP]; ring
      rwa [e] at hcont
    exact (coprime_pow N g).dvd_of_dvd_mul_right h1
  have hcont2 : (X : ℚ[X]) ^ N ∣ C ((3 : ℚ) ^ mf g) * polyQ ε (u - g) W' * seriesF ε N -
      Tp.map (Int.castRingHom ℚ) := by
    rw [hW'poly]; exact hcont1
  have hP'rep : C ((3 : ℚ) ^ mf g) * polyP ε N (u - g) W' = Tp.map (Int.castRingHom ℚ) := by
    ext k
    have h5 : (Tp.map (Int.castRingHom ℚ)).coeff k = ((Tp.coeff k : ℤ) : ℚ) := by
      rw [coeff_map]; rfl
    rw [coeff_C_mul, h5]
    by_cases hk : k < u - g
    · rw [polyP_coeff, if_pos hk]
      have hkN : k < N := by omega
      have := (X_pow_dvd_iff.mp hcont2) k hkN
      rw [coeff_sub, mul_assoc, coeff_C_mul, h5] at this
      linarith
    · rw [polyP_coeff_ge ε N (u - g) W' k (by omega), hTpw k (by omega)]; simp
  have h3unit : IsUnit (C ((3 : ℚ) ^ mf g)) :=
    Polynomial.isUnit_C.mpr (IsUnit.mk0 _ (by positivity))
  have hQ'ne : polyQ ε (u - g) W' ≠ 0 := by
    intro h0
    rw [h0, mul_zero] at hW'poly
    apply hTqne
    exact Polynomial.map_injective (Int.castRingHom ℚ) (RingHom.injective_int _)
      (by rw [← hW'poly]; simp)
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro h0
    apply hQ'ne
    rw [h0]; exact polyQ_zero ε _
  · have h4 : C ((3 : ℚ) ^ mf g) * (polyQ ε (u - g) W' * seriesF ε N - polyP ε N (u - g) W') =
        C ((3 : ℚ) ^ mf g) * polyQ ε (u - g) W' * seriesF ε N - Tp.map (Int.castRingHom ℚ) := by
      rw [mul_sub, hP'rep]; ring
    rw [← h3unit.dvd_mul_left, h4]
    exact hcont2
  · rintro ⟨hP0, hQ0⟩
    apply hroots
    have e1 := congrArg (Polynomial.eval (2 : ℚ)) hP'rep
    have e2 := congrArg (Polynomial.eval (2 : ℚ)) hW'poly
    rw [eval_mul, eval_C, hP0, mul_zero] at e1
    rw [eval_mul, eval_C, hQ0, mul_zero] at e2
    have e3 := eval_intCast_map (Int.castRingHom ℚ) Tp 2
    have e4 := eval_intCast_map (Int.castRingHom ℚ) Tq 2
    simp only [Int.cast_ofNat, eq_intCast] at e3 e4
    rw [e3] at e1
    rw [e4] at e2
    exact ⟨by exact_mod_cast e2.symm, by exact_mod_cast e1.symm⟩
  · -- height of P'
    have hPb : ∀ j, |((Pz.coeff j : ℤ) : ℝ)| ≤ H := by
      intro j
      have := hHP j
      rw [← hPzc j] at this
      simpa using this
    have hTpb := pow_height H g Pz Tp hTp hPb
    intro k
    have h1 : (3 : ℚ) ^ mf g * (polyP ε N (u - g) W').coeff k = ((Tp.coeff k : ℤ) : ℚ) := by
      have := Polynomial.ext_iff.mp hP'rep k
      rw [coeff_C_mul, coeff_map] at this
      simpa only [eq_intCast] using this
    have h2 : (3 : ℝ) ^ mf g * (((polyP ε N (u - g) W').coeff k : ℚ) : ℝ) = (Tp.coeff k : ℝ) := by
      exact_mod_cast h1
    have h3 : (1 : ℝ) ≤ 3 ^ mf g := one_le_pow₀ (by norm_num)
    have h4 : |(3 : ℝ) ^ mf g * (((polyP ε N (u - g) W').coeff k : ℚ) : ℝ)| ≤ H := by
      rw [h2]; exact hTpb k
    rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 3 ^ mf g)] at h4
    nlinarith [abs_nonneg (((polyP ε N (u - g) W').coeff k : ℚ) : ℝ)]
  · -- height of Q'
    have hQb : ∀ j, |((Qz.coeff j : ℤ) : ℝ)| ≤ H := by
      intro j
      have := hHQ j
      rw [← hQzc j] at this
      simpa using this
    have hTqb := pow_height H g Qz Tq hTq hQb
    intro k
    have h1 : (3 : ℚ) ^ mf g * (polyQ ε (u - g) W').coeff k = ((Tq.coeff k : ℤ) : ℚ) := by
      have := Polynomial.ext_iff.mp hW'poly k
      rw [coeff_C_mul, coeff_map] at this
      simpa only [eq_intCast] using this
    have h2 : (3 : ℝ) ^ mf g * (((polyQ ε (u - g) W').coeff k : ℚ) : ℝ) = (Tq.coeff k : ℝ) := by
      exact_mod_cast h1
    have h3 : (1 : ℝ) ≤ 3 ^ mf g := one_le_pow₀ (by norm_num)
    have h4 : |(3 : ℝ) ^ mf g * (((polyQ ε (u - g) W').coeff k : ℚ) : ℝ)| ≤ H := by
      rw [h2]; exact hTqb k
    rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 3 ^ mf g)] at h4
    nlinarith [abs_nonneg (((polyQ ε (u - g) W').coeff k : ℚ) : ℝ)]
  · -- price
    have hS' := price_eq ε (u - g) (mf g) Tq W' hW'rep
    have hS := price_eq ε u 0 Qz W hQrep
    have hws := wsum_pow ε (fun _ => (1 : ℝ)) (fun _ => zero_le_one) g u Qz Tq hTq
    have hws2 := wsum_Phi_le ε g u Qz
    have h2 : (2 : ℝ) ^ u = 2 ^ (u - g) * 2 ^ g := by rw [← pow_add]; congr 1; omega
    have h3 : (0 : ℝ) < 3 ^ mf g := by positivity
    have h4 : (0 : ℝ) < 2 ^ (u - g) := by positivity
    unfold price
    rw [hS', hS, h2]
    have h5 : wsum ε (fun _ => (1 : ℝ)) (u - g) Tq ≤
        ((u - 1).choose g : ℝ) * wsum ε (fun _ => (1 : ℝ)) u Qz := hws.trans hws2
    have h6 : (2 : ℝ) ^ (u - g) * (1 / 3 ^ mf g * wsum ε (fun _ => (1 : ℝ)) (u - g) Tq) ≤
        (2 : ℝ) ^ (u - g) * (1 / 3 ^ mf g * (((u - 1).choose g : ℝ) *
          wsum ε (fun _ => (1 : ℝ)) u Qz)) := by
      apply mul_le_mul_of_nonneg_left _ h4.le
      apply mul_le_mul_of_nonneg_left h5 (by positivity)
    refine h6.trans (le_of_eq ?_)
    simp only [pow_zero, div_one]
    field_simp

end Collatz.L850

end

section
open Filter Topology

namespace Collatz.L850

theorem limit_le (ε : ℕ → Bool) (hX : Tendsto (orbitX ε) atTop atTop) (d : ℝ)
    (hd : Tendsto (fun n : ℕ => Real.logb 2 (orbitX ε n : ℝ) / (n : ℝ)) atTop (𝓝 d)) :
    d ≤ alpha - 1 := by
  by_contra hcon
  push Not at hcon
  have hδ : 0 < (d - (alpha - 1)) / 2 := by linarith
  obtain ⟨C, hC0, T0, hP⟩ := profile ε hX d hd ((d - (alpha - 1)) / 2) hδ
  set N : ℕ := max T0 ⌈C / ((d - (alpha - 1)) / 2)⌉₊ + 1 with hN
  have hN1 : T0 ≤ N := by
    have := le_max_left T0 ⌈C / ((d - (alpha - 1)) / 2)⌉₊
    omega
  have hN2 : C / ((d - (alpha - 1)) / 2) < N := by
    have h1 := Nat.le_ceil (C / ((d - (alpha - 1)) / 2))
    have h2 : ⌈C / ((d - (alpha - 1)) / 2)⌉₊ ≤ max T0 ⌈C / ((d - (alpha - 1)) / 2)⌉₊ :=
      le_max_right _ _
    have h3 : ((⌈C / ((d - (alpha - 1)) / 2)⌉₊ : ℕ) : ℝ) ≤
        ((max T0 ⌈C / ((d - (alpha - 1)) / 2)⌉₊ : ℕ) : ℝ) := by exact_mod_cast h2
    rw [hN, Nat.cast_add, Nat.cast_one]
    linarith
  have h1 := (hP N hN1 N le_rfl).2
  have h2 := phi_le ε N
  rw [abs_le] at h1
  rw [div_lt_iff₀ hδ] at hN2
  nlinarith [h1.1, h1.2]

theorem gamma_nonneg (d : ℝ) (hd : 0 ≤ d) : 0 ≤ gamma d := by
  unfold gamma
  apply mul_nonneg (by norm_num)
  apply Real.logb_nonneg (by norm_num)
  have : (1 : ℝ) ≤ 2 ^ (1 + d) := Real.one_le_rpow (by norm_num) (by linarith)
  linarith

theorem gamma_le (d : ℝ) (hd : d ≤ alpha - 1) : gamma d ≤ 181 / 200 := by
  unfold gamma
  have h1 : (2 : ℝ) ^ (1 + d) ≤ 3 := by
    calc (2 : ℝ) ^ (1 + d) ≤ 2 ^ alpha :=
          Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
      _ = 3 := by
          unfold alpha
          rw [Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]
  have h2 : Real.logb 2 ((2 : ℝ) ^ (1 + d) + 1 / 2) ≤ 181 / 100 := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by positivity)]
    have h3 : (7 / 2 : ℝ) ≤ 2 ^ ((181 : ℝ) / 100) := by
      have h4 : ((2 : ℝ) ^ ((181 : ℝ) / 100)) ^ (100 : ℕ) = 2 ^ 181 := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
      refine le_of_pow_le_pow_left₀ (n := 100) (by norm_num) (by positivity) ?_
      rw [h4]; norm_num
    linarith
  linarith

theorem gamma_zero_le : gamma 0 ≤ 2 / 3 - 1 / 300 := by
  unfold gamma
  have h : Real.logb 2 ((2 : ℝ) ^ (1 + (0 : ℝ)) + 1 / 2) ≤ 199 / 150 := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by positivity)]
    have h3 : (5 / 2 : ℝ) ≤ 2 ^ ((199 : ℝ) / 150) := by
      have h4 : ((2 : ℝ) ^ ((199 : ℝ) / 150)) ^ (150 : ℕ) = 2 ^ 199 := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
      refine le_of_pow_le_pow_left₀ (n := 150) (by norm_num) (by positivity) ?_
      rw [h4]; norm_num
    have : (2 : ℝ) ^ (1 + (0 : ℝ)) + 1 / 2 = 5 / 2 := by norm_num
    rw [this]; exact h3
  linarith

end Collatz.L850

end

section
open Filter Topology

namespace Collatz.L850

theorem alpha_O_bound (ε : ℕ → Bool) (d τ : ℝ) (N : ℕ)
    (hprof : ∀ n ≤ N, |phi ε n - d * n| ≤ τ) (n : ℕ) (hn : n ≤ N) :
    |alpha * oddCount ε n - (1 + d) * n| ≤ τ := by
  have := hprof n hn
  unfold phi at this
  have e : alpha * (oddCount ε n : ℝ) - n - d * n = alpha * oddCount ε n - (1 + d) * n := by ring
  rwa [e] at this

theorem diff_bound (ε : ℕ → Bool) (d τ : ℝ) (N : ℕ)
    (hprof : ∀ n ≤ N, |phi ε n - d * n| ≤ τ) (b b' h : ℕ)
    (hb : b + h + 1 ≤ N) (hb' : b' + h + 1 ≤ N) :
    |(((oddCount ε (b + h + 1) : ℝ) - oddCount ε b) -
        ((oddCount ε (b' + h + 1) : ℝ) - oddCount ε b'))| ≤ 4 * τ := by
  have h1 := alpha_O_bound ε d τ N hprof (b + h + 1) hb
  have h2 := alpha_O_bound ε d τ N hprof b (by omega)
  have h3 := alpha_O_bound ε d τ N hprof (b' + h + 1) hb'
  have h4 := alpha_O_bound ε d τ N hprof b' (by omega)
  rw [abs_le] at h1 h2 h3 h4
  have hα := alpha_gt_one
  have hτ : 0 ≤ τ := by
    have := hprof 0 (Nat.zero_le _)
    exact (abs_nonneg _).trans this
  rw [abs_le]
  push_cast at h1 h2 h3 h4
  constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2, h3.1, h3.2, h4.1, h4.2]

end Collatz.L850

end

section
open Filter Topology Polynomial

namespace Collatz.L850

theorem step_row (ε : ℕ → Bool) (d δ C : ℝ) (hδ : 0 < δ) (hδ1 : δ ≤ 1 / 2400) (hC : 0 ≤ C)
    (N : ℕ)
    (hprof : ∀ n ≤ N, |phi ε n - d * n| ≤ δ ^ 2 * N + C)
    (hN2 : 2 ≤ δ * N) :
    ∃ u c Δ : ℕ, 1 ≤ u ∧ u < N ∧ (u : ℝ) ≤ N / 2 + δ * N + 3 / 2 ∧ 1 ≤ c ∧
      4 * δ * c ≤ 1 + 4 * δ ∧ (Δ : ℝ) ≤ 4 * (δ ^ 2 * N + C) + 1 ∧
      ∃ W : Fin u → ℤ, W ≠ 0 ∧ (∀ i, |W i| ≤ (((2 * u * 3 ^ (2 * Δ)) ^ c : ℕ) : ℤ)) ∧
        (X : ℚ[X]) ^ N ∣ polyQ ε u W * seriesF ε N - polyP ε N u W := by
  have hNR : (4800 : ℝ) ≤ N := by
    have : δ * N ≤ (1 / 2400) * N := mul_le_mul_of_nonneg_right hδ1 (Nat.cast_nonneg _)
    linarith
  have hτ : 0 ≤ δ ^ 2 * N + C := by positivity
  obtain ⟨a, ha⟩ : ∃ a : ℕ, a = ⌈δ * N⌉₊ := ⟨_, rfl⟩
  have ha1 : δ * N ≤ a := by rw [ha]; exact Nat.le_ceil _
  have ha2 : (a : ℝ) < δ * N + 1 := by rw [ha]; exact Nat.ceil_lt_add_one (by positivity)
  obtain ⟨u, hu⟩ : ∃ u : ℕ, u = (N + 1) / 2 + a := ⟨_, rfl⟩
  have hu1 : N + 2 * a ≤ 2 * u := by omega
  have hu2 : 2 * u ≤ N + 1 + 2 * a := by omega
  have hu1R : (N : ℝ) + 2 * a ≤ 2 * u := by exact_mod_cast hu1
  have hu2R : (2 * u : ℝ) ≤ N + 1 + 2 * a := by exact_mod_cast hu2
  have haR2 : (2 : ℝ) ≤ a := by linarith
  have ha2' : 2 ≤ a := by exact_mod_cast haR2
  have huN : u < N := by
    have : (2 * u : ℝ) < 2 * N := by
      have : δ * N ≤ (1 / 2400) * N := mul_le_mul_of_nonneg_right hδ1 (Nat.cast_nonneg _)
      linarith
    have : 2 * u < 2 * N := by exact_mod_cast this
    omega
  obtain ⟨r, hr⟩ : ∃ r : ℕ, r = N - u := ⟨_, rfl⟩
  have hur : u + r = N := by omega
  have hsr : u - r = 2 * u - N := by omega
  have hs2 : 2 * a ≤ u - r := by omega
  have hspos : 0 < u - r := by omega
  obtain ⟨c, hc⟩ : ∃ c : ℕ, c = r / (u - r) + 1 := ⟨_, rfl⟩
  have hrc : r ≤ c * (u - r) := by
    have := Nat.lt_mul_div_succ r hspos
    rw [hc]; nlinarith
  have hc1 : 1 ≤ c := by rw [hc]; exact Nat.le_add_left _ _
  have hcs : (c - 1) * (u - r) ≤ r := by
    have := Nat.div_mul_le_self r (u - r)
    have e : c - 1 = r / (u - r) := by rw [hc]; simp
    rw [e]; exact this
  have hc4 : 4 * δ * c ≤ 1 + 4 * δ := by
    have h1 : ((c : ℝ) - 1) * ((u - r : ℕ) : ℝ) ≤ r := by
      have : ((c - 1 : ℕ) : ℝ) * ((u - r : ℕ) : ℝ) ≤ r := by exact_mod_cast hcs
      rwa [Nat.cast_sub hc1, Nat.cast_one] at this
    have h2 : (2 * a : ℝ) ≤ ((u - r : ℕ) : ℝ) := by exact_mod_cast hs2
    have h3 : (2 * r : ℝ) ≤ N := by
      have : 2 * r ≤ N := by omega
      exact_mod_cast this
    have hc1R : (1 : ℝ) ≤ c := by exact_mod_cast hc1
    have h4 : ((c : ℝ) - 1) * (2 * (δ * N)) ≤ N / 2 := by
      have h5 : ((c : ℝ) - 1) * (2 * (δ * N)) ≤ ((c : ℝ) - 1) * ((u - r : ℕ) : ℝ) :=
        mul_le_mul_of_nonneg_left (by linarith) (by linarith)
      linarith
    by_contra hcon
    push Not at hcon
    nlinarith
  obtain ⟨Δ, hΔ⟩ : ∃ Δ : ℕ, Δ = ⌈4 * (δ ^ 2 * N + C)⌉₊ := ⟨_, rfl⟩
  have hΔ1 : 4 * (δ ^ 2 * N + C) ≤ Δ := by rw [hΔ]; exact Nat.le_ceil _
  have hΔ2 : (Δ : ℝ) ≤ 4 * (δ ^ 2 * N + C) + 1 := by
    rw [hΔ]; exact (Nat.ceil_lt_add_one (by positivity)).le
  -- ranges of the row exponents
  have hrange : ∀ h < r, ∀ i < u,
      oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1) ≤
        oddCount ε (h + 2) - oddCount ε 1 + Δ ∧
      oddCount ε (h + 2) - oddCount ε 1 ≤
        (oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1)) + Δ := by
    intro h hh i hi
    have hd := diff_bound ε d (δ ^ 2 * N + C) N hprof (i + 1) 1 h (by omega) (by omega)
    have m1 : oddCount ε (i + 1) ≤ oddCount ε (i + 1 + h + 1) := oddCount_mono ε (by omega)
    have m2 : oddCount ε 1 ≤ oddCount ε (1 + h + 1) := oddCount_mono ε (by omega)
    have e : 1 + h + 1 = h + 2 := by omega
    rw [e] at m2 hd
    rw [abs_le] at hd
    have c1 : ((oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1) : ℕ) : ℝ) =
        (oddCount ε (i + 1 + h + 1) : ℝ) - oddCount ε (i + 1) := by push_cast [m1]; ring
    have c2 : ((oddCount ε (h + 2) - oddCount ε 1 : ℕ) : ℝ) =
        (oddCount ε (h + 2) : ℝ) - oddCount ε 1 := by push_cast [m2]; ring
    constructor
    · have : ((oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1) : ℕ) : ℝ) ≤
          ((oddCount ε (h + 2) - oddCount ε 1 + Δ : ℕ) : ℝ) := by
        push_cast; rw [c1, c2] at *; push_cast at *; linarith [hd.2]
      exact_mod_cast this
    · have : ((oddCount ε (h + 2) - oddCount ε 1 : ℕ) : ℝ) ≤
          (((oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1)) + Δ : ℕ) : ℝ) := by
        push_cast; rw [c1, c2] at *; push_cast at *; linarith [hd.1]
      exact_mod_cast this
  have hV : ∀ h < r, ∀ i < u, Vm ε Δ h i ≤ 3 ^ (2 * Δ) := by
    intro h hh i hi
    obtain ⟨_, h2⟩ := hrange h hh i hi
    unfold Vm
    split_ifs
    · exact Nat.pow_le_pow_right (by norm_num) (by omega)
    · exact Nat.zero_le _
  obtain ⟨W, hW0, hWM, hWc⟩ := box_exists ε u r Δ c (by omega) hrc hV
  refine ⟨u, c, Δ, by omega, huN, ?_, hc1, hc4, hΔ2, W, hW0, hWM, ?_⟩
  · linarith
  · have := contact ε Δ u r W (fun h hh i hi => (hrange h hh i hi).1) hWc
    rwa [hur] at this

end Collatz.L850

end

section
namespace Collatz.L850

theorem num_est (γ δ C c Δ u N α : ℝ) (hγ0 : 0 ≤ γ) (hγ1 : γ ≤ 1) (hδ : 0 < δ)
    (hδ1 : δ ≤ 1 / 2400) (hC : 0 ≤ C) (hc1 : 1 ≤ c) (hc4 : 4 * δ * c ≤ 1 + 4 * δ)
    (hΔ : Δ ≤ 4 * (δ ^ 2 * N + C) + 1) (hu : u ≤ N / 2 + δ * N + 3 / 2)
    (hα1 : 1 < α) (hα2 : α < 8 / 5) (hN2 : 2 ≤ δ * N)
    (hN5 : 5 + 3 * C + (5 + 16 * C) / (2 * δ) ≤ 2 * δ * N) :
    2 * γ * u + 3 * (δ ^ 2 * N + C) + α + c * (1 + δ ^ 2 * N + 2 * α * Δ) + δ ^ 2 * N ≤
        (γ + 8 * δ) * N ∧
      α * u + δ ^ 2 * N + c * (1 + δ ^ 2 * N + 2 * α * Δ) ≤ (α / 2 + 9 * δ) * N := by
  have hN0 : 0 ≤ N := by nlinarith
  set K : ℝ := (5 + 16 * C) / (2 * δ) with hK
  have hK0 : 0 ≤ K := by positivity
  have hKe : K * (2 * δ) = 5 + 16 * C := by rw [hK]; field_simp
  have hc2 : c * (2 * δ) ≤ 1 := by nlinarith
  have hcK : c * (5 + 16 * C) ≤ K := by
    rw [← hKe]; nlinarith
  have hcδ : c * δ ≤ 1 / 4 + δ := by nlinarith
  have hc0 : 0 ≤ c := by linarith
  have hδ2N : δ ^ 2 * N ≤ δ * N / 2400 := by nlinarith
  set y : ℝ := δ * N with hy
  have hy0 : 0 ≤ y := by nlinarith
  have e1 : δ ^ 2 * N = δ * y := by rw [hy]; ring
  -- bound on Z
  have hZ : c * (1 + δ ^ 2 * N + 2 * α * Δ) ≤ K + (1 + 8 * α) * ((1 / 4 + δ) * y) := by
    have h1 : c * (1 + δ ^ 2 * N + 2 * α * Δ) ≤
        c * (1 + δ ^ 2 * N + 2 * α * (4 * (δ ^ 2 * N + C) + 1)) := by
      apply mul_le_mul_of_nonneg_left _ hc0
      have : 2 * α * Δ ≤ 2 * α * (4 * (δ ^ 2 * N + C) + 1) :=
        mul_le_mul_of_nonneg_left hΔ (by linarith)
      linarith
    have h2 : c * (1 + δ ^ 2 * N + 2 * α * (4 * (δ ^ 2 * N + C) + 1)) =
        c * (1 + 2 * α * (4 * C + 1)) + (1 + 8 * α) * ((c * δ) * y) := by
      rw [e1]; ring
    have h3 : c * (1 + 2 * α * (4 * C + 1)) ≤ K := by
      have : c * (1 + 2 * α * (4 * C + 1)) ≤ c * (5 + 16 * C) := by
        apply mul_le_mul_of_nonneg_left _ hc0
        nlinarith
      linarith
    have h4 : (1 + 8 * α) * ((c * δ) * y) ≤ (1 + 8 * α) * ((1 / 4 + δ) * y) := by
      apply mul_le_mul_of_nonneg_left _ (by linarith)
      exact mul_le_mul_of_nonneg_right hcδ hy0
    linarith
  have hZ2 : K + (1 + 8 * α) * ((1 / 4 + δ) * y) ≤ K + 3.5 * y := by
    have h1 : (1 + 8 * α) * (1 / 4 + δ) ≤ 3.5 := by nlinarith
    have h2 : (1 + 8 * α) * ((1 / 4 + δ) * y) = ((1 + 8 * α) * (1 / 4 + δ)) * y := by ring
    have h3 : ((1 + 8 * α) * (1 / 4 + δ)) * y ≤ 3.5 * y := mul_le_mul_of_nonneg_right h1 hy0
    linarith
  have hN5' : 5 + 3 * C + K ≤ 2 * y := by rw [hy]; linarith
  have e2 : (γ + 8 * δ) * N = γ * N + 8 * y := by rw [hy]; ring
  have e3 : (α / 2 + 9 * δ) * N = α / 2 * N + 9 * y := by rw [hy]; ring
  have hδ2N' : δ ^ 2 * N ≤ y / 2400 := by rw [hy]; exact hδ2N
  constructor
  · have h5 : 2 * γ * u ≤ γ * N + 2 * y + 3 := by
      have h5a : 2 * γ * u ≤ 2 * γ * (N / 2 + y + 3 / 2) :=
        mul_le_mul_of_nonneg_left hu (by linarith)
      have h6 : 2 * γ * (N / 2 + y + 3 / 2) = γ * N + 2 * γ * y + 3 * γ := by ring
      have h6b : γ * y ≤ y := by nlinarith
      linarith
    rw [e2]
    linarith
  · have h5 : α * u ≤ α * (N / 2 + y + 3 / 2) := mul_le_mul_of_nonneg_left hu (by linarith)
    have h6 : α * (N / 2 + y + 3 / 2) = α / 2 * N + α * y + 3 / 2 * α := by ring
    have h7 : α * y ≤ 1.6 * y := by nlinarith
    rw [e3]
    linarith

end Collatz.L850

end

section
namespace Collatz.L850

theorem core_est (d : ℝ) (u : ℕ) :
    (1 + (2 : ℝ) ^ (-(2 + d))) ^ u * ((2 : ℝ) ^ u * (2 : ℝ) ^ (d * u)) =
      (2 : ℝ) ^ (2 * gamma d * u) := by
  have h1 : (2 : ℝ) ^ u * (2 : ℝ) ^ (d * u) = ((2 : ℝ) ^ (1 + d)) ^ u := by
    rw [← Real.rpow_natCast (2 : ℝ) u, ← Real.rpow_natCast ((2 : ℝ) ^ (1 + d)) u,
      ← Real.rpow_mul (by norm_num), ← Real.rpow_add (by norm_num)]
    congr 1; ring
  have h2 : (2 : ℝ) ^ (1 + d) * (1 + (2 : ℝ) ^ (-(2 + d))) = (2 : ℝ) ^ (1 + d) + 1 / 2 := by
    have : (2 : ℝ) ^ (1 + d) * (2 : ℝ) ^ (-(2 + d)) = 1 / 2 := by
      rw [← Real.rpow_add (by norm_num)]
      have : 1 + d + -(2 + d) = (-1 : ℝ) := by ring
      rw [this, Real.rpow_neg_one]; norm_num
    rw [mul_add, mul_one, this]
  have h3 : (2 : ℝ) ^ (2 * gamma d) = (2 : ℝ) ^ (1 + d) + 1 / 2 := by
    unfold gamma
    have : 2 * ((1 / 2 : ℝ) * Real.logb 2 ((2 : ℝ) ^ (1 + d) + 1 / 2)) =
        Real.logb 2 ((2 : ℝ) ^ (1 + d) + 1 / 2) := by ring
    rw [this, Real.rpow_logb (by norm_num) (by norm_num) (by positivity)]
  rw [h1, ← mul_pow, mul_comm, h2, ← h3, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]

theorem choose_est (d τ : ℝ) (g u m : ℕ) (hg : g + 1 ≤ u)
    (hm : (1 + d) * g - 2 * τ - alpha ≤ alpha * m) :
    ((u - 1).choose g : ℝ) / (2 ^ g * 3 ^ m) ≤
      (1 + (2 : ℝ) ^ (-(2 + d))) ^ u * (2 : ℝ) ^ (2 * τ + alpha) := by
  set x : ℝ := (2 : ℝ) ^ (-(2 + d)) with hx
  have hx0 : 0 < x := by positivity
  have h3 : (3 : ℝ) ^ m = (2 : ℝ) ^ (alpha * m) := three_pow_eq m
  have h2g : (2 : ℝ) ^ g = (2 : ℝ) ^ ((g : ℝ)) := (Real.rpow_natCast 2 g).symm
  have hden : (2 : ℝ) ^ (((2 + d) * g - 2 * τ - alpha)) ≤ 2 ^ g * 3 ^ m := by
    rw [h3, h2g, ← Real.rpow_add (by norm_num)]
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    linarith
  have hxg : x ^ g = (2 : ℝ) ^ (-((2 + d) * g)) := by
    rw [hx, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    congr 1; ring
  have hbin : ((u - 1).choose g : ℝ) * x ^ g ≤ (1 + x) ^ (u - 1) := by
    rw [add_comm, add_pow]
    have := Finset.single_le_sum (f := fun k => x ^ k * 1 ^ (u - 1 - k) * ((u - 1).choose k : ℝ))
      (fun k _ => by positivity) (Finset.mem_range.mpr (by omega : g < u - 1 + 1))
    simp only [one_pow, mul_one] at this ⊢
    linarith
  have hpos : (0 : ℝ) < 2 ^ g * 3 ^ m := by positivity
  rw [div_le_iff₀ hpos]
  have h4 : ((u - 1).choose g : ℝ) ≤ (1 + x) ^ (u - 1) * (2 : ℝ) ^ ((2 + d) * g) := by
    have h5 : (2 : ℝ) ^ ((2 + d) * g) * x ^ g = 1 := by
      rw [hxg, ← Real.rpow_add (by norm_num)]; simp
    have h6 : (0 : ℝ) < (2 : ℝ) ^ ((2 + d) * g) := by positivity
    have : ((u - 1).choose g : ℝ) = ((u - 1).choose g : ℝ) * x ^ g * (2 : ℝ) ^ ((2 + d) * g) := by
      calc ((u - 1).choose g : ℝ) = ((u - 1).choose g : ℝ) * ((2 : ℝ) ^ ((2 + d) * g) * x ^ g) := by
            rw [h5, mul_one]
        _ = _ := by ring
    rw [this]
    exact mul_le_mul_of_nonneg_right hbin h6.le
  have h7 : (1 + x) ^ (u - 1) ≤ (1 + x) ^ u :=
    pow_le_pow_right₀ (by linarith) (by omega)
  have h8 : (2 : ℝ) ^ ((2 + d) * g) = (2 : ℝ) ^ (((2 + d) * g - 2 * τ - alpha)) * (2 : ℝ) ^ (2 * τ + alpha) := by
    rw [← Real.rpow_add (by norm_num)]; congr 1; ring
  calc ((u - 1).choose g : ℝ) ≤ (1 + x) ^ (u - 1) * (2 : ℝ) ^ ((2 + d) * g) := h4
    _ ≤ (1 + x) ^ u * (2 : ℝ) ^ ((2 + d) * g) :=
        mul_le_mul_of_nonneg_right h7 (by positivity)
    _ = (1 + x) ^ u * (2 : ℝ) ^ (2 * τ + alpha) *
          (2 : ℝ) ^ (((2 + d) * g - 2 * τ - alpha)) := by rw [h8]; ring
    _ ≤ (1 + x) ^ u * (2 : ℝ) ^ (2 * τ + alpha) * (2 ^ g * 3 ^ m) :=
        mul_le_mul_of_nonneg_left hden (by positivity)

end Collatz.L850

end

section
open Filter Topology Polynomial

namespace Collatz.L850

theorem mf_bound (ε : ℕ → Bool) (d τ : ℝ) (N u : ℕ) (huN : u ≤ N)
    (hprof : ∀ n ≤ N, |phi ε n - d * n| ≤ τ) (g t : ℕ) (ht : t + g ≤ u) :
    ⌊((1 + d) * g - 2 * τ) / alpha⌋₊ + oddCount ε t ≤ oddCount ε (t + g) := by
  have hα := alpha_gt_one
  have h1 := alpha_O_bound ε d τ N hprof (t + g) (by omega)
  have h2 := alpha_O_bound ε d τ N hprof t (by omega)
  rw [abs_le] at h1 h2
  push_cast at h1 h2
  have hmono : oddCount ε t ≤ oddCount ε (t + g) := oddCount_mono ε (by omega)
  have key : (⌊((1 + d) * g - 2 * τ) / alpha⌋₊ : ℝ) ≤
      (oddCount ε (t + g) : ℝ) - oddCount ε t := by
    by_cases hx : 0 ≤ ((1 + d) * g - 2 * τ) / alpha
    · have h3 := Nat.floor_le hx
      refine h3.trans ?_
      rw [div_le_iff₀ (by linarith)]
      nlinarith [h1.1, h1.2, h2.1, h2.2]
    · push Not at hx
      rw [Nat.floor_of_nonpos hx.le]
      simp only [Nat.cast_zero, sub_nonneg]
      exact_mod_cast hmono
  have : ((⌊((1 + d) * g - 2 * τ) / alpha⌋₊ + oddCount ε t : ℕ) : ℝ) ≤
      (oddCount ε (t + g) : ℝ) := by
    push_cast; linarith
  exact_mod_cast this

end Collatz.L850

end

section
open Filter Topology Polynomial

namespace Collatz.L850

theorem pow_le_two_rpow (A e : ℝ) (c : ℕ) (hA0 : 0 ≤ A) (hA : A ≤ (2 : ℝ) ^ e) :
    A ^ c ≤ (2 : ℝ) ^ ((c : ℝ) * e) := by
  calc A ^ c ≤ ((2 : ℝ) ^ e) ^ c := pow_le_pow_left₀ hA0 hA c
    _ = (2 : ℝ) ^ ((c : ℝ) * e) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm]

set_option maxHeartbeats 1600000 in
theorem main_row (ε : ℕ → Bool) (d : ℝ) (hd0 : 0 ≤ d) (hdκ : d ≤ alpha - 1)
    (δ C : ℝ) (hδ : 0 < δ) (hδ1 : δ ≤ 1 / 2400) (hC : 0 ≤ C) (N : ℕ)
    (hprof : ∀ n ≤ N, |ell ε n - d * n| ≤ δ ^ 2 * N + C ∧ |phi ε n - d * n| ≤ δ ^ 2 * N + C)
    (hN2 : 2 ≤ δ * N) (hN4 : (N : ℝ) + 1 ≤ (2 : ℝ) ^ (δ ^ 2 * N))
    (hN5 : 5 + 3 * C + (5 + 16 * C) / (2 * δ) ≤ 2 * δ * N) :
    ∃ v : ℕ, 1 ≤ v ∧ v < N ∧ (v : ℝ) ≤ N / 2 + δ * N + 2 ∧ ∃ W : Fin v → ℤ, W ≠ 0 ∧
      (X : ℚ[X]) ^ N ∣ polyQ ε v W * seriesF ε N - polyP ε N v W ∧
      ¬ ((polyP ε N v W).eval 2 = 0 ∧ (polyQ ε v W).eval 2 = 0) ∧
      (∀ k, |((polyP ε N v W).coeff k : ℝ)| ≤ (2 : ℝ) ^ ((alpha / 2 + 9 * δ) * N)) ∧
      (∀ k, |((polyQ ε v W).coeff k : ℝ)| ≤ (2 : ℝ) ^ ((alpha / 2 + 9 * δ) * N)) ∧
      price ε v W ≤ (2 : ℝ) ^ ((gamma d + 8 * δ) * N) := by
  have hα1 := alpha_gt_one
  have hα2 := alpha_lt
  obtain ⟨u, c, Δ, hu1, huN, huR, hc1, hc4, hΔ, W, hW0, hWM, hcont⟩ :=
    step_row ε d δ C hδ hδ1 hC N (fun n hn => (hprof n hn).2) hN2
  have hτ0 : 0 ≤ δ ^ 2 * N + C := by
    have : (0 : ℝ) ≤ N := by nlinarith
    positivity
  have hN0 : (0 : ℝ) ≤ N := by nlinarith
  have hΔ0 : (0 : ℝ) ≤ Δ := Nat.cast_nonneg _
  have hcR : (1 : ℝ) ≤ c := by exact_mod_cast hc1
  have huR1 : (1 : ℝ) ≤ u := by exact_mod_cast hu1
  have huN' : (u : ℝ) ≤ N := by exact_mod_cast huN.le
  -- the size of the weights
  obtain ⟨Mr, hMrdef⟩ : ∃ Mr : ℝ, Mr = (((2 * u * 3 ^ (2 * Δ)) ^ c : ℕ) : ℝ) := ⟨_, rfl⟩
  have hMr0 : 0 ≤ Mr := by rw [hMrdef]; exact Nat.cast_nonneg _
  have hWr : ∀ i, |(W i : ℝ)| ≤ Mr := by
    intro i
    have := hWM i
    rw [hMrdef]
    have h2 : |(W i : ℝ)| ≤ ((((2 * u * 3 ^ (2 * Δ)) ^ c : ℕ) : ℤ) : ℝ) := by
      rw [← Int.cast_abs]; exact_mod_cast this
    simpa using h2
  have hMr : Mr ≤ (2 : ℝ) ^ ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ)) := by
    have hA : (2 : ℝ) * u * 3 ^ (2 * Δ) ≤ (2 : ℝ) ^ (1 + δ ^ 2 * N + 2 * alpha * Δ) := by
      have h3 : (3 : ℝ) ^ (2 * Δ) = (2 : ℝ) ^ (alpha * ((2 * Δ : ℕ) : ℝ)) := three_pow_eq _
      rw [h3, Real.rpow_add (by norm_num), Real.rpow_add (by norm_num)]
      have h4 : (2 : ℝ) * u * (2 : ℝ) ^ (alpha * ((2 * Δ : ℕ) : ℝ)) ≤
          2 * (2 : ℝ) ^ (δ ^ 2 * N) * (2 : ℝ) ^ (2 * alpha * Δ) := by
        have e : alpha * ((2 * Δ : ℕ) : ℝ) = 2 * alpha * Δ := by push_cast; ring
        rw [e]
        have : (u : ℝ) ≤ (2 : ℝ) ^ (δ ^ 2 * N) := by linarith
        have h5 : (0 : ℝ) ≤ (2 : ℝ) ^ (2 * alpha * Δ) := by positivity
        nlinarith
      simpa [Real.rpow_one] using h4
    rw [hMrdef]
    push_cast
    exact pow_le_two_rpow _ _ c (by positivity) hA
  have hsumW : ∑ i : Fin u, |(W i : ℝ)| ≤ u * Mr := by
    calc ∑ i : Fin u, |(W i : ℝ)| ≤ ∑ i : Fin u, Mr := Finset.sum_le_sum (fun i _ => hWr i)
      _ = u * Mr := by simp
  have h3u : (3 : ℝ) ^ oddCount ε u ≤ 3 ^ u := pow_le_pow_right₀ (by norm_num) (oddCount_le ε u)
  have hcoefQ : ∀ k, |((polyQ ε u W).coeff k : ℝ)| ≤ (3 : ℝ) ^ u * (u * Mr) := by
    intro k
    have h1 := (Q_coeff_props ε u W k).2
    have h1' : |((polyQ ε u W).coeff k : ℝ)| ≤
        (3 : ℝ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℝ)| := by exact_mod_cast h1
    refine h1'.trans ?_
    exact mul_le_mul h3u hsumW (Finset.sum_nonneg (fun i _ => abs_nonneg _)) (by positivity)
  have hcoefP : ∀ k, |((polyP ε N u W).coeff k : ℝ)| ≤ (3 : ℝ) ^ u * (u * Mr) := by
    intro k
    have h1 := (P_coeff_props ε N u W k).2
    have h1' : |((polyP ε N u W).coeff k : ℝ)| ≤
        (3 : ℝ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℝ)| := by exact_mod_cast h1
    refine h1'.trans ?_
    exact mul_le_mul h3u hsumW (Finset.sum_nonneg (fun i _ => abs_nonneg _)) (by positivity)
  -- price of the original row
  have hX : ∀ i : Fin u, (orbitX ε (i + 1) : ℝ) ≤ (2 : ℝ) ^ (d * u + (δ ^ 2 * N + C)) := by
    intro i
    have hi := i.2
    have hXpos : (0 : ℝ) < (orbitX ε ((i : ℕ) + 1) : ℝ) := by exact_mod_cast orbitX_pos ε _
    have hXe : (orbitX ε ((i : ℕ) + 1) : ℝ) = (2 : ℝ) ^ (ell ε ((i : ℕ) + 1)) := by
      unfold ell; rw [Real.rpow_logb (by norm_num) (by norm_num) hXpos]
    rw [hXe]
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    have h1 := (abs_le.mp (hprof ((i : ℕ) + 1) (by omega)).1).2
    have h2 : ((i : ℕ) + 1 : ℝ) ≤ u := by exact_mod_cast hi
    push_cast at h1
    nlinarith
  have hprice0 : price ε u W ≤
      (2 : ℝ) ^ u * (Mr * (u * (2 : ℝ) ^ (d * u + (δ ^ 2 * N + C)))) := by
    unfold price
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    calc ∑ i : Fin u, |(W i : ℝ)| * (orbitX ε (i + 1) : ℝ)
        ≤ ∑ i : Fin u, Mr * (2 : ℝ) ^ (d * u + (δ ^ 2 * N + C)) := by
          apply Finset.sum_le_sum
          intro i _
          exact mul_le_mul (hWr i) (hX i) (by
            have : (0 : ℝ) < (orbitX ε ((i : ℕ) + 1) : ℝ) := by exact_mod_cast orbitX_pos ε _
            exact this.le) hMr0
      _ = _ := by simp; ring
  -- remove common roots
  obtain ⟨g, hgu, W', hW'0, hcont', hev, hP', hQ', hprice'⟩ := remove_root ε N u hu1 huN.le W hW0
    hcont (fun g => ⌊((1 + d) * g - 2 * (δ ^ 2 * N + C)) / alpha⌋₊)
    (fun g t _ ht => mf_bound ε d _ N u huN.le (fun n hn => (hprof n hn).2) g t ht)
    ((3 : ℝ) ^ u * (u * Mr)) hcoefQ hcoefP
  have hγ0 := gamma_nonneg d hd0
  have hγ1 : gamma d ≤ 1 := by have := gamma_le d hdκ; linarith
  obtain ⟨hnum1, hnum2⟩ := num_est (gamma d) δ C c Δ u N alpha hγ0 hγ1 hδ hδ1 hC hcR hc4 hΔ huR
    hα1 hα2 hN2 hN5
  have huP : (u : ℝ) ≤ (2 : ℝ) ^ (δ ^ 2 * N) := by linarith
  -- coefficient height
  have hH : (3 : ℝ) ^ u * (u * Mr) ≤ (2 : ℝ) ^ ((alpha / 2 + 9 * δ) * N) := by
    have h3 : (3 : ℝ) ^ u = (2 : ℝ) ^ (alpha * u) := three_pow_eq u
    have h4 : (u : ℝ) * Mr ≤ (2 : ℝ) ^ (δ ^ 2 * N) *
        (2 : ℝ) ^ ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ)) :=
      mul_le_mul huP hMr hMr0 (by positivity)
    calc (3 : ℝ) ^ u * (u * Mr) ≤ (2 : ℝ) ^ (alpha * u) * ((2 : ℝ) ^ (δ ^ 2 * N) *
          (2 : ℝ) ^ ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ))) := by
          rw [h3]; exact mul_le_mul_of_nonneg_left h4 (by positivity)
      _ = (2 : ℝ) ^ (alpha * u + (δ ^ 2 * N + (c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ))) := by
          rw [Real.rpow_add (by norm_num), Real.rpow_add (by norm_num)]
      _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  -- price
  have hm : (1 + d) * g - 2 * (δ ^ 2 * N + C) - alpha ≤
      alpha * (⌊((1 + d) * g - 2 * (δ ^ 2 * N + C)) / alpha⌋₊ : ℕ) := by
    have h := Nat.lt_floor_add_one (((1 + d) * g - 2 * (δ ^ 2 * N + C)) / alpha)
    rw [div_lt_iff₀ (by linarith)] at h
    nlinarith
  have hfac := choose_est d (δ ^ 2 * N + C) g u _ hgu hm
  have hpr_nonneg : 0 ≤ price ε u W := by
    unfold price
    apply mul_nonneg (by positivity)
    apply Finset.sum_nonneg
    intro i _
    have : (0 : ℝ) < (orbitX ε ((i : ℕ) + 1) : ℝ) := by exact_mod_cast orbitX_pos ε _
    positivity
  have hFpos : 0 ≤ (1 + (2 : ℝ) ^ (-(2 + d))) ^ u * (2 : ℝ) ^ (2 * (δ ^ 2 * N + C) + alpha) := by
    positivity
  have hprice1 : price ε (u - g) W' ≤
      (1 + (2 : ℝ) ^ (-(2 + d))) ^ u * (2 : ℝ) ^ (2 * (δ ^ 2 * N + C) + alpha) *
        ((2 : ℝ) ^ u * (Mr * (u * (2 : ℝ) ^ (d * u + (δ ^ 2 * N + C))))) := by
    refine hprice'.trans ?_
    exact mul_le_mul hfac hprice0 hpr_nonneg hFpos
  have hF : (1 + (2 : ℝ) ^ (-(2 + d))) ^ u * (2 : ℝ) ^ (2 * (δ ^ 2 * N + C) + alpha) *
        ((2 : ℝ) ^ u * (Mr * (u * (2 : ℝ) ^ (d * u + (δ ^ 2 * N + C))))) =
      (2 : ℝ) ^ (2 * gamma d * u) * (2 : ℝ) ^ (3 * (δ ^ 2 * N + C) + alpha) * (Mr * u) := by
    have e : (2 : ℝ) ^ (2 * (δ ^ 2 * N + C) + alpha) * (2 : ℝ) ^ (δ ^ 2 * N + C) =
        (2 : ℝ) ^ (3 * (δ ^ 2 * N + C) + alpha) := by
      rw [← Real.rpow_add (by norm_num)]; congr 1; ring
    rw [← core_est d u, ← e, Real.rpow_add (by norm_num) (d * u)]
    ring
  have hMu : Mr * u ≤ (2 : ℝ) ^ ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ)) *
      (2 : ℝ) ^ (δ ^ 2 * N) := mul_le_mul hMr huP (by positivity) (by positivity)
  have hprice2 : price ε (u - g) W' ≤ (2 : ℝ) ^ ((gamma d + 8 * δ) * N) := by
    refine hprice1.trans ?_
    rw [hF]
    calc (2 : ℝ) ^ (2 * gamma d * u) * (2 : ℝ) ^ (3 * (δ ^ 2 * N + C) + alpha) * (Mr * u)
        ≤ (2 : ℝ) ^ (2 * gamma d * u) * (2 : ℝ) ^ (3 * (δ ^ 2 * N + C) + alpha) *
          ((2 : ℝ) ^ ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ)) * (2 : ℝ) ^ (δ ^ 2 * N)) :=
          mul_le_mul_of_nonneg_left hMu (by positivity)
      _ = (2 : ℝ) ^ (2 * gamma d * u + (3 * (δ ^ 2 * N + C) + alpha) +
            ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ) + δ ^ 2 * N)) := by
          rw [Real.rpow_add (by norm_num) (2 * gamma d * u + (3 * (δ ^ 2 * N + C) + alpha)),
            Real.rpow_add (by norm_num) (2 * gamma d * u),
            Real.rpow_add (by norm_num) ((c : ℝ) * (1 + δ ^ 2 * N + 2 * alpha * Δ))]
      _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  refine ⟨u - g, by omega, by omega, ?_, W', hW'0, hcont', hev, ?_, ?_, hprice2⟩
  · have : ((u - g : ℕ) : ℝ) ≤ u := by exact_mod_cast Nat.sub_le u g
    linarith
  · intro k; exact (hP' k).trans hH
  · intro k; exact (hQ' k).trans hH

end Collatz.L850

end

section
open Filter Topology Polynomial

namespace Collatz.L850

set_option maxHeartbeats 1600000 in
theorem claim : statement := by
  intro ε hX d hd η hη θ hθ
  have hd0 := limit_nonneg ε hX d hd
  have hdκ := limit_le ε hX d hd
  have hα1 := alpha_gt_one
  have hα2 := alpha_lt
  obtain ⟨δ, hδdef⟩ : ∃ δ : ℝ, δ = min (min (η / 2) (θ / 8)) (1 / 2400) := ⟨_, rfl⟩
  have hδ : 0 < δ := by rw [hδdef]; positivity
  have hδ1 : δ ≤ 1 / 2400 := by rw [hδdef]; exact min_le_right _ _
  have hδ2 : δ ≤ η / 2 := by rw [hδdef]; exact (min_le_left _ _).trans (min_le_left _ _)
  have hδ3 : 8 * δ ≤ θ := by
    have : δ ≤ θ / 8 := by rw [hδdef]; exact (min_le_left _ _).trans (min_le_right _ _)
    linarith
  obtain ⟨C, hC0, T0, hprof⟩ := profile ε hX d hd (δ ^ 2) (by positivity)
  obtain ⟨T1, hT1⟩ := two_rpow_ge (δ ^ 2) (by positivity)
  rw [eventually_atTop]
  refine ⟨max (max T0 T1) (max ⌈2 / δ⌉₊ (max ⌈(5 + 3 * C + (5 + 16 * C) / (2 * δ)) / (2 * δ)⌉₊
    ⌈4 / η⌉₊)), fun N hN => ?_⟩
  simp only [max_le_iff] at hN
  obtain ⟨⟨hN0, hN1⟩, hN2, hN3, hN4⟩ := hN
  have hNR : (0 : ℝ) ≤ N := Nat.cast_nonneg _
  have e2 : 2 ≤ δ * N := by
    have h := (Nat.le_ceil (2 / δ)).trans (by exact_mod_cast hN2 : ((⌈2 / δ⌉₊ : ℕ) : ℝ) ≤ N)
    rw [div_le_iff₀ hδ] at h; linarith
  have e4 : 5 + 3 * C + (5 + 16 * C) / (2 * δ) ≤ 2 * δ * N := by
    have h := (Nat.le_ceil _).trans (by exact_mod_cast hN3 :
      ((⌈(5 + 3 * C + (5 + 16 * C) / (2 * δ)) / (2 * δ)⌉₊ : ℕ) : ℝ) ≤ N)
    rw [div_le_iff₀ (by positivity)] at h; linarith
  have e5 : 4 / η ≤ N := (Nat.le_ceil _).trans (by exact_mod_cast hN4)
  rw [div_le_iff₀ hη] at e5
  have e3 : (N : ℝ) + 1 ≤ (2 : ℝ) ^ (δ ^ 2 * N) := hT1 N hN1
  obtain ⟨v, hv1, hvN, hvR, W, hW0, hcont, hev, hP, hQ, hpr⟩ :=
    main_row ε d hd0 hdκ δ C hδ hδ1 hC0 N (fun n hn => hprof N hN0 n hn) e2 e3 e4
  have hγ := gamma_le d hdκ
  have hγ0 := gamma_nonneg d hd0
  have hh : (alpha / 2 + 9 * δ) * N ≤ (5 : ℝ) * N / 6 := by nlinarith
  refine ⟨v, hv1, hvN, ?_, W, hW0, fun k => (P_coeff_props ε N v W k).1,
    fun k => (Q_coeff_props ε v W k).1, polyQ_ne_zero ε v W hW0, hcont, hev, ?_, ?_, ?_, ?_, ?_⟩
  · nlinarith
  · intro k
    exact (hP k).trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) hh)
  · intro k
    exact (hQ k).trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) hh)
  · refine hpr.trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) ?_)
    nlinarith
  · refine hpr.trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) ?_)
    nlinarith
  · intro h0
    refine hpr.trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) ?_)
    subst h0
    have := gamma_zero_le
    nlinarith

end Collatz.L850

end
