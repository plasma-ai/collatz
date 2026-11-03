/-
Collatz/G1Tower/L849_ChronologicalHeightSupplier/Proof.lean -- proof of
claim L849.

Wiki claim: wiki/theory/g1_tower/L849_chronological_height_supplier (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus: with `alpha = log_2 3`, the potential
  `phi n = alpha * O_n - n` and the logarithmic error `errE` satisfy
  `log_2 X_n = phi n + errE n` (`ell_eq`); `X_n -> infinity` makes the
  error terms eventually small (`small_errors`).
* Profile selection: `select_scale` picks arbitrarily large `T` and a
  slope `d < 3/5` at which `phi` attains its upper growth rate up to an
  `epsilon * T` error; the window `u = floor((1 - x) T)`, `r = T - u`
  with `x = (1 + d) / (29/5 - 3 d)` gives the `(3/5)N - 2 <= u <=
  (24/29)N + 2` range for `N = T`.
* Deficit sum and counting: `deficit_sum` (with `chain_down`, `tri_sum`,
  `sum_q`) turns the clipped profile into a positive volume surplus, and
  `counting` converts it, through the numerics `num_F`, `num_r_le`,
  `num_surplus`, `row_exp` and the integer row matrix `Vm`, into the
  pigeonhole hypothesis of `box_kernel`.
* Box kernel: `box_kernel` (pigeonhole on the images of the ordered
  integer box) gives a nonzero `W : Fin u -> Z` with `|W_b| <= 2^(g b)`
  killing the `r` contact rows (`row_eq`, `contact`).
* Polynomial bookkeeping: `polyP_coeff`, `polyQ_coeff`, `QF_coeff`
  identify coefficients; `P_coeff_props` and `Q_coeff_props` give
  integrality and the coefficient bound `3^(O_u) * sum |W_b|`;
  `polyP_degree`, `polyQ_degree` and `polyQ_ne_zero` give the degree
  bounds and `Q != 0`; the contact rows give divisibility by `z^N`.
* `claim` composes these: `W_sum_le` bounds `sum |W_b|`, giving the
  weighted height bound `2^(N-u-N/400)` and, with `three_pow_eq` and
  `oddCount_le`, the coefficient bound `2^(2N)`.
-/
import Collatz.G1Tower.L849_ChronologicalHeightSupplier.Statement

section
open Filter Topology

namespace Collatz.L849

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

end Collatz.L849

end

section
open Filter Topology

namespace Collatz.L849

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

theorem select_scale (φ : ℕ → ℝ) (κ ε : ℝ) (hκ : 0 ≤ κ) (hε : 0 < ε)
    (hup : ∀ n : ℕ, φ n ≤ κ * n) (hlow : ∀ n : ℕ, -(n : ℝ) ≤ φ n)
    (T1 : ℕ) (hT1 : ∀ T : ℕ, T1 ≤ T → -(ε * T) ≤ φ T) (T0 : ℕ) :
    ∃ T : ℕ, T0 ≤ T ∧ T1 ≤ T ∧ ∃ d : ℝ, 0 ≤ d ∧ d ≤ κ ∧
      (∀ n ≤ T, φ n ≤ d * n + ε * T) ∧ d * T - ε * T ≤ φ T := by
  set ρ : ℕ → ℝ := fun n => φ n / n with hρ
  have hρup : ∀ n, ρ n ≤ κ := by
    intro n
    rcases Nat.eq_zero_or_pos n with h | h
    · simp [hρ, h, hκ]
    · simp only [hρ]
      rw [div_le_iff₀ (by exact_mod_cast h)]
      exact hup n
  have hρlow : ∀ n, -1 ≤ ρ n := by
    intro n
    rcases Nat.eq_zero_or_pos n with h | h
    · simp [hρ, h]
    · simp only [hρ]
      rw [le_div_iff₀ (by exact_mod_cast h)]
      have := hlow n; linarith
  have hbdd : IsBoundedUnder (· ≤ ·) atTop ρ := isBoundedUnder_of ⟨κ, hρup⟩
  have hcob : IsCoboundedUnder (· ≤ ·) atTop ρ :=
    (isBoundedUnder_of ⟨-1, hρlow⟩ : IsBoundedUnder (· ≥ ·) atTop ρ).isCoboundedUnder_le
  set s := limsup ρ atTop with hs
  have hev := eventually_lt_of_limsup_lt (show s < s + ε / 2 by linarith) hbdd
  obtain ⟨n1, hn1⟩ := eventually_atTop.mp hev
  have hfreq := frequently_lt_of_lt_limsup hcob (show s - ε / 2 < s by linarith)
  rw [frequently_atTop] at hfreq
  obtain ⟨T, hTge, hTρ⟩ :=
    hfreq (max (max T0 T1) (max (max n1 1) ⌈κ * n1 / ε⌉₊))
  have hTa : T0 ≤ T := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hTge
  have hTb : T1 ≤ T := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hTge
  have hTc : n1 ≤ T := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) (le_trans (le_max_right _ _) hTge)
  have hTd : 1 ≤ T := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) (le_trans (le_max_right _ _) hTge)
  have hTe : κ * n1 / ε ≤ T :=
    le_trans (Nat.le_ceil _) (Nat.cast_le.mpr (le_trans (le_max_right _ _) (le_trans (le_max_right _ _) hTge)))
  have hTpos : (0 : ℝ) < T := by exact_mod_cast hTd
  have hTe' : κ * n1 ≤ ε * T := by
    rw [div_le_iff₀ hε] at hTe; linarith
  refine ⟨T, hTa, hTb, max (φ T / T) 0, le_max_right _ _, ?_, ?_, ?_⟩
  · apply max_le _ hκ
    have := hρup T; simpa [hρ] using this
  · intro n hn
    have hρT : ρ T ≤ max (φ T / T) 0 := le_max_left _ _
    have hd0 : 0 ≤ max (φ T / T) 0 := le_max_right _ _
    have hnR : (n : ℝ) ≤ T := by exact_mod_cast hn
    by_cases hn1' : n1 ≤ n
    · have h1 := hn1 n hn1'
      rcases Nat.eq_zero_or_pos n with h | h
      · subst h
        have : φ 0 ≤ κ * (0:ℕ) := hup 0
        simp at this ⊢
        nlinarith
      · have hnpos : (0 : ℝ) < n := by exact_mod_cast h
        have h2 : φ n = ρ n * n := by simp only [hρ]; field_simp
        have h3 : ρ n ≤ max (φ T / T) 0 + ε := by
          have : s - ε / 2 < ρ T := hTρ
          linarith
        rw [h2]
        nlinarith [mul_le_mul_of_nonneg_right h3 hnpos.le, mul_le_mul_of_nonneg_left hnR hε.le]
    · push Not at hn1'
      have hn1R : (n : ℝ) ≤ n1 := by exact_mod_cast hn1'.le
      have := hup n
      nlinarith [mul_nonneg hd0 (Nat.cast_nonneg n : (0:ℝ) ≤ n), mul_le_mul_of_nonneg_left hn1R hκ]
  · by_cases hneg : 0 ≤ φ T / T
    · rw [max_eq_left hneg, div_mul_cancel₀ _ hTpos.ne']
      nlinarith
    · push Not at hneg
      rw [max_eq_right hneg.le]
      have := hT1 T hTb
      linarith

end Collatz.L849

end

section

namespace Collatz.L849

theorem tri_sum (H a : ℝ) (m : ℕ) :
    ∑ j ∈ Finset.range (m + 1), (H - a * j) = (m + 1) * H - a * (m * (m + 1) / 2) := by
  induction m with
  | zero => simp
  | succ k ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

theorem chain_down (V : ℕ → ℝ) (T : ℕ) (a : ℝ) (hstep : ∀ n < T, V n - a ≤ V (n + 1))
    (p : ℕ) : ∀ j : ℕ, p + j ≤ T → V p - a * j ≤ V (p + j) := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ k ih =>
    intro h
    have h1 := ih (by omega)
    have h2 := hstep (p + k) (by omega)
    rw [← add_assoc]; push_cast; linarith

theorem deficit_sum (V : ℕ → ℝ) (T u r : ℕ) (a w H : ℝ) (p : ℕ)
    (huT : u + r = T) (ha : 0 < a) (hw : 0 ≤ w)
    (hnn : ∀ n ≤ T, 0 ≤ V n) (h0 : V 0 = 0)
    (hstep : ∀ n < T, V n - a ≤ V (n + 1))
    (hT : V T ≤ w) (hpT : p ≤ T) (hp : V p = H) :
    (r : ℝ) * H - a * r ^ 2 - H / 2 - r * w ≤ ∑ b ∈ Finset.range (u + 1), V b := by
  have hH0 : 0 ≤ H := hp ▸ hnn p hpT
  have hr0 : (0:ℝ) ≤ r := Nat.cast_nonneg r
  have hdown : H - a * ((T - p : ℕ) : ℝ) ≤ w := by
    have := chain_down V T a hstep p (T - p) (by omega)
    rw [show p + (T - p) = T by omega] at this
    rw [hp] at this
    linarith
  have hdown' : H - a * ((T:ℝ) - p) ≤ w := by
    rw [Nat.cast_sub hpT] at hdown; exact hdown
  have hsum_nn : 0 ≤ ∑ b ∈ Finset.range (u + 1), V b :=
    Finset.sum_nonneg (fun b hb => hnn b (by simp at hb; omega))
  by_cases hc : H - w ≤ a * r
  · nlinarith [mul_le_mul_of_nonneg_left hc hr0]
  · push Not at hc
    set x0 : ℝ := (H - w) / a - r with hx0
    have hax : H - w = a * (x0 + r) := by rw [hx0]; field_simp; ring
    have hx0pos : 0 < x0 := by
      by_contra hneg
      push Not at hneg
      nlinarith
    set m : ℕ := ⌊x0⌋₊ with hm
    have hm1 : (m : ℝ) ≤ x0 := Nat.floor_le hx0pos.le
    have hm2 : x0 < m + 1 := Nat.lt_floor_add_one x0
    have hTu : (u : ℝ) = T - r := by
      have : ((u + r : ℕ) : ℝ) = T := by rw [huT]
      push_cast at this; linarith
    have hpm : (p : ℝ) + m ≤ u := by
      have : a * ((T:ℝ) - p) ≥ a * (x0 + r) := by nlinarith
      have h3 : (T:ℝ) - p ≥ x0 + r := le_of_mul_le_mul_left this ha
      linarith
    have hpm' : p + m ≤ u := by exact_mod_cast hpm
    have hp1 : 1 ≤ p := by
      by_contra hp0
      have : p = 0 := by omega
      subst this
      rw [h0] at hp
      subst hp
      nlinarith
    have hsub : Finset.Ico p (p + m + 1) ⊆ Finset.range (u + 1) := by
      intro b hb; simp at hb ⊢; omega
    have h1 : ∑ b ∈ Finset.Ico p (p + m + 1), V b ≤ ∑ b ∈ Finset.range (u + 1), V b :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub
        (fun b hb _ => hnn b (by simp at hb; omega))
    rw [Finset.sum_Ico_eq_sum_range] at h1
    have h2 : ∑ j ∈ Finset.range (p + m + 1 - p), (H - a * (j:ℝ)) ≤
        ∑ j ∈ Finset.range (p + m + 1 - p), V (p + j) := by
      apply Finset.sum_le_sum
      intro j hj
      simp at hj
      have := chain_down V T a hstep p j (by omega)
      rw [hp] at this; exact this
    rw [show p + m + 1 - p = m + 1 by omega, tri_sum] at h2
    rw [show p + m + 1 - p = m + 1 by omega] at h1
    -- algebra
    have hstuff : 0 ≤ (m + 1 : ℝ) * (x0 + r) - m * (m + 1) / 2 - r * x0 + (x0 + r) / 2 := by
      rcases Nat.eq_zero_or_pos m with h | h
      · have hx1 : x0 < 1 := by have := hm2; rw [h] at this; simpa using this
        rw [h]; push_cast; nlinarith [mul_nonneg hr0 (by linarith : (0:ℝ) ≤ 3/2 - x0)]
      · have : (1:ℝ) ≤ m := by exact_mod_cast h
        nlinarith [mul_nonneg (Nat.cast_nonneg m : (0:ℝ) ≤ m) (sub_nonneg.2 this)]
    nlinarith [mul_nonneg ha.le hstuff]


theorem sum_q (L d : ℝ) (hd : 0 ≤ d) (r u : ℕ) (hru : r ≤ u) :
    (r : ℝ) * (L - d * r) + (u - r) * L - d * ((u * (u + 1) - r * (r + 1)) / 2)
      ≤ ∑ i ∈ Finset.range u, min (L - d * r) (L - d * (i + 1)) := by
  induction u, hru using Nat.le_induction with
  | base =>
    have : ∑ i ∈ Finset.range r, min (L - d * r) (L - d * (i + 1)) = ∑ i ∈ Finset.range r, (L - d * r) := by
      apply Finset.sum_congr rfl
      intro i hi
      simp at hi
      have : (i:ℝ) + 1 ≤ r := by exact_mod_cast hi
      apply min_eq_left
      nlinarith
    rw [this]; simp; nlinarith
  | succ n hn ih =>
    rw [Finset.sum_range_succ]
    have : min (L - d * r) (L - d * ((n:ℕ) + 1)) = L - d * ((n:ℝ) + 1) := by
      apply min_eq_right
      have : (r:ℝ) ≤ n := by exact_mod_cast hn
      nlinarith
    rw [this]
    push_cast
    nlinarith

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

end Collatz.L849

end

section
open Polynomial

namespace Collatz.L849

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

end Collatz.L849

end

section
open Polynomial

namespace Collatz.L849

/-- The integer row matrix: row `h`, column index `i` (the card's column `b = i + 1`). -/
def Vm (ε : ℕ → Bool) (h i : ℕ) : ℕ :=
  if ε (i + 1 + h) = true then
    3 ^ ((h + 1) - (oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1)))
  else 0

theorem pow_row (ε : ℕ → Bool) (b h : ℕ) :
    (3 : ℚ) ^ oddCount ε b * (1 / 3 ^ oddCount ε (b + h + 1)) * 3 ^ (h + 1) =
      3 ^ ((h + 1) - (oddCount ε (b + h + 1) - oddCount ε b)) := by
  have h1 : oddCount ε b ≤ oddCount ε (b + h + 1) := oddCount_mono ε (by omega)
  have h2 : oddCount ε (b + h + 1) ≤ oddCount ε b + (h + 1) := oddCount_add_le ε b (h + 1)
  obtain ⟨a, ha⟩ : ∃ a, oddCount ε (b + h + 1) = oddCount ε b + a := ⟨_, (Nat.add_sub_of_le h1).symm⟩
  have ha2 : a ≤ h + 1 := by omega
  rw [ha, Nat.add_sub_cancel_left]
  have : (3 : ℚ) ^ (h + 1) = 3 ^ (h + 1 - a) * 3 ^ a := by rw [← pow_add]; congr 1; omega
  rw [this, pow_add]
  field_simp

theorem row_eq (ε : ℕ → Bool) (u r : ℕ) (W : Fin u → ℤ) (h : ℕ) (hh : h < r) :
    (polyQ ε u W * seriesF ε (u + r)).coeff (u + h) * 3 ^ (h + 1) =
      ((∑ i : Fin u, (Vm ε h i : ℤ) * W i : ℤ) : ℚ) := by
  rw [QF_coeff, Finset.sum_mul]
  push_cast
  apply Finset.sum_congr rfl
  intro i _
  have hi := i.2
  rw [if_pos (by omega), show u + h - (u - (i + 1)) = i + 1 + h by omega, seriesF_coeff]
  unfold Vm
  by_cases hε : ε (i + 1 + h) = true
  · rw [if_pos ⟨by omega, hε⟩, if_pos hε]
    have := pow_row ε (i + 1) h
    push_cast
    calc (3 : ℚ) ^ oddCount ε (i + 1) * (W i : ℚ) * (1 / 3 ^ oddCount ε (i + 1 + h + 1)) * 3 ^ (h + 1)
        = ((3 : ℚ) ^ oddCount ε (i + 1) * (1 / 3 ^ oddCount ε (i + 1 + h + 1)) * 3 ^ (h + 1)) * (W i : ℚ) := by ring
      _ = _ := by rw [this]
  · rw [if_neg (by tauto), if_neg hε]; simp

theorem contact (ε : ℕ → Bool) (u r : ℕ) (W : Fin u → ℤ)
    (hW : ∀ h < r, ∑ i : Fin u, (Vm ε h i : ℤ) * W i = 0) :
    (X : ℚ[X]) ^ (u + r) ∣ polyQ ε u W * seriesF ε (u + r) - polyP ε (u + r) u W := by
  rw [Polynomial.X_pow_dvd_iff]
  intro k hk
  rw [Polynomial.coeff_sub, polyP_coeff]
  by_cases hku : k < u
  · rw [if_pos hku]; simp
  · rw [if_neg hku]
    obtain ⟨h, rfl⟩ : ∃ h, k = u + h := ⟨k - u, by omega⟩
    have := row_eq ε u r W h (by omega)
    rw [hW h (by omega)] at this
    simp only [Int.cast_zero] at this
    have h3 : (3 : ℚ) ^ (h + 1) ≠ 0 := by positivity
    simp [(mul_eq_zero.mp this).resolve_right h3]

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

end Collatz.L849

end

section

namespace Collatz.L849

theorem num_F (d T r : ℝ) (hd0 : 0 ≤ d) (hd1 : d ≤ 3 / 5) (hT : 2000 ≤ T)
    (hr1 : (1 + d) * T ≤ (29 / 5 - 3 * d) * r)
    (hr2 : (29 / 5 - 3 * d) * r ≤ (1 + d) * T + (29 / 5 - 3 * d)) :
    (79 / 23200) * T ^ 2 ≤
      (T - 2 * r) * (r - T / 200 - d * T / 2) - (3 / 2) * (3 / 5 - d) * r ^ 2 := by
  set D : ℝ := 29 / 5 - 3 * d with hD
  have hDpos : 4 ≤ D := by rw [hD]; linarith
  have hDle : D ≤ 29 / 5 := by rw [hD]; linarith
  set r0 : ℝ := (1 + d) * T / D with hr0def
  have hr0 : D * r0 = (1 + d) * T := by rw [hr0def]; field_simp
  have hθ0 : 0 ≤ r - r0 := by
    by_contra hneg
    push Not at hneg
    nlinarith
  have hθ1 : r - r0 ≤ 1 := by
    by_contra hneg
    push Not at hneg
    nlinarith
  have hr0nn : 0 ≤ r0 := by rw [hr0def]; positivity
  -- F(r) - F(r0)
  have hF : (T - 2 * r) * (r - T / 200 - d * T / 2) - (3 / 2) * (3 / 5 - d) * r ^ 2 =
      (T - 2 * r0) * (r0 - T / 200 - d * T / 2) - (3 / 2) * (3 / 5 - d) * r0 ^ 2 +
        (r - r0) * (T / 100 - D * (r - r0) / 2) := by
    rw [hD] at hr0 ⊢
    linear_combination (-(r - r0)) * hr0
  have hθ2 : 0 ≤ (r - r0) * (T / 100 - D * (r - r0) / 2) := by
    apply mul_nonneg hθ0
    nlinarith
  -- F(r0)
  have hp : 39 / 400 ≤ (1 + d) ^ 2 - d * D := by
    rw [hD]; nlinarith [sq_nonneg (d - 19 / 40)]
  have hy : D * ((1 + d) * r0 - d * T) = ((1 + d) ^ 2 - d * D) * T := by
    linear_combination (1 + d) * hr0
  have hypos : 0 ≤ (1 + d) * r0 - d * T := by
    by_contra hneg
    push Not at hneg
    nlinarith
  have hy2 : 39 / 2320 * T ≤ (1 + d) * r0 - d * T := by
    nlinarith
  have hG : (T - 2 * r0) * (r0 - T / 200 - d * T / 2) - (3 / 2) * (3 / 5 - d) * r0 ^ 2 =
      T / 2 * ((1 + d) * r0 - d * T) - (1 / 200) * T * (T - 2 * r0) := by
    rw [hD] at hr0
    linear_combination (-(r0) / 2 * 1) * hr0 + 0 * hr0
  nlinarith

theorem num_r_le (d T r : ℝ) (hd0 : 0 ≤ d) (hd1 : d ≤ 3 / 5) (hT : 2000 ≤ T)
    (hr2 : (29 / 5 - 3 * d) * r ≤ (1 + d) * T + (29 / 5 - 3 * d)) : r ≤ 2 / 5 * T + 1 := by
  by_contra hneg
  push Not at hneg
  nlinarith

theorem num_surplus (d T r H : ℝ) (hd0 : 0 ≤ d) (hd1 : d ≤ 3 / 5) (hT : 2000 ≤ T)
    (hr1 : (1 + d) * T ≤ (29 / 5 - 3 * d) * r)
    (hr2 : (29 / 5 - 3 * d) * r ≤ (1 + d) * T + (29 / 5 - 3 * d))
    (hH0 : 0 ≤ H) (hH : H ≤ 2 * T) :
    (3 / 5 - d) * (r * (r + 1) / 2) + r * ((r - T / 200 - d * r) + H + 2 * (T / 10000)) ≤
      (r * H - (3 / 5 - d) * r ^ 2 - H / 2 - r * (T / 10000)) +
      (r * (r - T / 200 - d * r) + ((T - r) - r) * (r - T / 200) -
        d * (((T - r) * ((T - r) + 1) - r * (r + 1)) / 2)) := by
  have hF := num_F d T r hd0 hd1 hT hr1 hr2
  have hr := num_r_le d T r hd0 hd1 hT hr2
  have hr0 : 0 ≤ r := by
    by_contra hneg
    push Not at hneg
    nlinarith
  have h1 : d * (T - 2 * r) ≤ 3 / 5 * T := by nlinarith
  have h1' : 0 ≤ d * (T - 2 * r) := by
    apply mul_nonneg hd0; nlinarith
  have h2 : (3 / 5 - d) * r ≤ 3 / 5 * T := by nlinarith
  have h3 : r * (T / 10000) ≤ T ^ 2 / 20000 := by nlinarith
  have h4 : 2000 * T ≤ T ^ 2 := by nlinarith
  nlinarith

end Collatz.L849

end

section
open Polynomial

namespace Collatz.L849

theorem sum_succ_cast (r : ℕ) : ∑ h ∈ Finset.range r, ((h : ℝ) + 1) = r * (r + 1) / 2 := by
  induction r with
  | zero => simp
  | succ k ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

theorem row_exp (A x h' O O' d B H g T10 phib phin psib psin : ℝ)
    (hA : A < 8 / 5) (hh1 : 0 ≤ h')
    (e1 : phin = A * O' - (x + 1 + h' + 1)) (e2 : phib = A * O - (x + 1))
    (h1 : g ≤ B + d * (x + 1) - psib) (h2 : psin ≤ phin)
    (h3 : d * (x + 1 + h' + 1) - psin ≤ H) (h4 : phib - psib ≤ T10) :
    A * ((h' + 1) - (O' - O)) + g ≤ (3 / 5 - d) * (h' + 1) + B + H + T10 := by
  nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ 3 / 5 - (A - 1)) (by linarith : (0 : ℝ) ≤ h' + 1)]

set_option maxHeartbeats 1600000 in
theorem counting (ε : ℕ → Bool) (T u r : ℕ) (huT : u + r = T) (d : ℝ)
    (hd0 : 0 ≤ d) (hdlt : d < 3 / 5) (hT : 2000 ≤ T)
    (hr1 : (1 + d) * T ≤ (29 / 5 - 3 * d) * r)
    (hr2 : (29 / 5 - 3 * d) * r ≤ (1 + d) * T + (29 / 5 - 3 * d))
    (hpow : (T : ℝ) + 1 ≤ (2 : ℝ) ^ ((T : ℝ) / 10000))
    (hstar : ∀ n ≤ T, phi ε n ≤ d * n + (T : ℝ) / 10000)
    (hTend : d * T - (T : ℝ) / 10000 ≤ phi ε T)
    (hlow : ∀ n ≤ T, -((T : ℝ) / 10000) ≤ phi ε n) :
    ∃ g : ℕ → ℝ,
      (∀ b, 1 ≤ b → b ≤ u → g b + phi ε b ≤ (r - (T : ℝ) / 200) + (T : ℝ) / 10000 ∧
        g b ≤ (r - (T : ℝ) / 200) + (T : ℝ) / 10000) ∧
      ∃ W : Fin u → ℤ, W ≠ 0 ∧ (∀ i : Fin u, |W i| ≤ ((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℤ)) ∧
        ∀ h < r, ∑ i : Fin u, (Vm ε h i : ℤ) * W i = 0 := by
  have hκ : alpha < 8 / 5 := alpha_lt
  have hTR : (2000 : ℝ) ≤ T := by exact_mod_cast hT
  have hTpos : (0 : ℝ) < T := by linarith
  have hu : (u : ℝ) = T - r := by
    have : ((u + r : ℕ) : ℝ) = T := by rw [huT]
    push_cast at this; linarith
  have hr_le := num_r_le d T r hd0 hdlt.le hTR hr2
  have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg r
  have hru : r ≤ u := by
    have : (r : ℝ) ≤ u := by rw [hu]; linarith
    exact_mod_cast this
  have hu1 : 1 ≤ u := by
    have : (1 : ℝ) ≤ u := by rw [hu]; linarith
    exact_mod_cast this
  -- the clipped profile
  set ψ : ℕ → ℝ := fun n => min (phi ε n) (d * n) with hψ
  set Vt : ℕ → ℝ := fun n => d * n - ψ n with hVt
  have hV1 : ∀ n, 0 ≤ Vt n := fun n => by
    simp only [hVt, hψ]; linarith [min_le_right (phi ε n) (d * n)]
  have hV2 : Vt 0 = 0 := by simp [hVt, hψ, phi_zero]
  have hV3 : ∀ n < T, Vt n - (3 / 5 - d) ≤ Vt (n + 1) := by
    intro n _
    have h1 := phi_succ ε n
    have h2 : phi ε (n + 1) ≤ phi ε n + 3 / 5 := by
      rw [h1]; split_ifs <;> linarith
    have h3 : min (phi ε (n + 1)) (d * ((n : ℝ) + 1)) ≤ min (phi ε n) (d * n) + 3 / 5 := by
      rcases le_total (phi ε n) (d * n) with h | h
      · rw [min_eq_left h]
        exact le_trans (min_le_left _ _) h2
      · rw [min_eq_right h]
        have := min_le_right (phi ε (n + 1)) (d * ((n : ℝ) + 1))
        nlinarith
    simp only [hVt, hψ]
    push_cast
    linarith
  have hV4 : Vt T ≤ (T : ℝ) / 10000 := by
    simp only [hVt, hψ]
    rcases le_total (phi ε T) (d * T) with h | h
    · rw [min_eq_left h]; linarith
    · rw [min_eq_right h]; linarith
  have hψlow : ∀ n ≤ T, -((T : ℝ) / 10000) ≤ ψ n := by
    intro n hn
    simp only [hψ]
    apply le_min (hlow n hn)
    have : 0 ≤ d * (n : ℝ) := by positivity
    linarith
  have hV5 : ∀ n ≤ T, Vt n ≤ 2 * T := by
    intro n hn
    have h1 := hψlow n hn
    have h2 : (n : ℝ) ≤ T := by exact_mod_cast hn
    simp only [hVt]
    nlinarith
  obtain ⟨p, hpmem, hpmax⟩ := Finset.exists_max_image (Finset.range (T + 1)) Vt ⟨0, by simp⟩
  have hpT : p ≤ T := by have := Finset.mem_range.1 hpmem; omega
  have hVH : ∀ n ≤ T, Vt n ≤ Vt p := fun n hn => hpmax n (Finset.mem_range.2 (by omega))
  set H : ℝ := Vt p with hH
  have hH0 : 0 ≤ H := hV1 p
  have hH2 : H ≤ 2 * T := hV5 p hpT
  have hdef := deficit_sum Vt T u r (3 / 5 - d) ((T : ℝ) / 10000) H p huT (by linarith)
    (by positivity) (fun n _ => hV1 n) hV2 hV3 hV4 hpT rfl
  set L : ℝ := (r : ℝ) - (T : ℝ) / 200 with hL
  set B : ℝ := L - d * r with hB
  have hB0 : 0 ≤ B := by
    simp only [hB, hL]
    nlinarith
  set g : ℕ → ℝ := fun b => min (B + d * b) L - ψ b with hg
  have hgle : ∀ b : ℕ, g b ≤ B + d * b - ψ b := fun b => by
    simp only [hg]; linarith [min_le_left (B + d * b) L]
  have hgL' : ∀ b : ℕ, g b ≤ L - ψ b := fun b => by
    simp only [hg]; linarith [min_le_right (B + d * b) L]
  have hφψ : ∀ b ≤ T, phi ε b - ψ b ≤ (T : ℝ) / 10000 := by
    intro b hb
    simp only [hψ]
    rcases le_total (phi ε b) (d * b) with h | h
    · rw [min_eq_left h, sub_self]; positivity
    · rw [min_eq_right h]; linarith [hstar b hb]
  have hgphi : ∀ b ≤ T, g b + phi ε b ≤ L + (T : ℝ) / 10000 := by
    intro b hb
    linarith [hgL' b, hφψ b hb]
  have hgL : ∀ b ≤ T, g b ≤ L + (T : ℝ) / 10000 := by
    intro b hb
    linarith [hgL' b, hψlow b hb]
  have hrow : ∀ h < r, ∀ i < u,
      (Vm ε h i : ℝ) * ((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℝ) ≤
        (2 : ℝ) ^ ((3 / 5 - d) * ((h : ℝ) + 1) + B + H + (T : ℝ) / 10000) := by
    intro h hh i hi
    by_cases hε : ε (i + 1 + h) = true
    · have hVm : Vm ε h i =
          3 ^ ((h + 1) - (oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1))) := by
        unfold Vm; rw [if_pos hε]
      have hO1 : oddCount ε (i + 1) ≤ oddCount ε (i + 1 + h + 1) :=
        oddCount_mono ε (by omega)
      have hO2 : oddCount ε (i + 1 + h + 1) ≤ oddCount ε (i + 1) + (h + 1) := by
        have := oddCount_add_le ε (i + 1) (h + 1)
        rwa [show i + 1 + (h + 1) = i + 1 + h + 1 by omega] at this
      have hcast : ((((h + 1) - (oddCount ε (i + 1 + h + 1) - oddCount ε (i + 1)) : ℕ)) : ℝ) =
          ((h : ℝ) + 1) - ((oddCount ε (i + 1 + h + 1) : ℝ) - (oddCount ε (i + 1) : ℝ)) := by
        rw [Nat.cast_sub (by omega), Nat.cast_sub hO1]; push_cast; ring
      have hV : (Vm ε h i : ℝ) = (2 : ℝ) ^ (alpha * (((h : ℝ) + 1) -
          ((oddCount ε (i + 1 + h + 1) : ℝ) - (oddCount ε (i + 1) : ℝ)))) := by
        rw [hVm, Nat.cast_pow, Nat.cast_ofNat, three_pow_eq, hcast]
      have hn : i + 1 + h + 1 ≤ T := by omega
      have hb : i + 1 ≤ T := by omega
      have hfl : ((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℝ) ≤ (2 : ℝ) ^ g (i + 1) :=
        Nat.floor_le (by positivity)
      have hexp : alpha * (((h : ℝ) + 1) -
          ((oddCount ε (i + 1 + h + 1) : ℝ) - (oddCount ε (i + 1) : ℝ))) + g (i + 1) ≤
          (3 / 5 - d) * ((h : ℝ) + 1) + B + H + (T : ℝ) / 10000 := by
        have e1 : phi ε (i + 1 + h + 1) =
            alpha * (oddCount ε (i + 1 + h + 1) : ℝ) - ((i : ℝ) + 1 + h + 1) := by
          unfold phi; push_cast; ring
        have e2 : phi ε (i + 1) = alpha * (oddCount ε (i + 1) : ℝ) - ((i : ℝ) + 1) := by
          unfold phi; push_cast; ring
        have h1 := hgle (i + 1)
        have h2 : ψ (i + 1 + h + 1) ≤ phi ε (i + 1 + h + 1) := min_le_left _ _
        have h3 : Vt (i + 1 + h + 1) ≤ H := hVH _ hn
        have h4 := hφψ (i + 1) hb
        have h3' : Vt (i + 1 + h + 1) = d * ((i + 1 + h + 1 : ℕ) : ℝ) - ψ (i + 1 + h + 1) := rfl
        push_cast at h3' h1 h4
        have hh1 : (0 : ℝ) ≤ (h : ℝ) + 1 := by positivity
        exact row_exp alpha (i : ℝ) (h : ℝ) _ _ d B H _ ((T : ℝ) / 10000) _ _ _ _ hκ
          (by positivity) e1 e2 h1 h2 (by rw [← h3']; exact h3) h4
      rw [hV]
      calc (2 : ℝ) ^ (alpha * (((h : ℝ) + 1) -
            ((oddCount ε (i + 1 + h + 1) : ℝ) - (oddCount ε (i + 1) : ℝ)))) *
            ((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℝ)
          ≤ (2 : ℝ) ^ (alpha * (((h : ℝ) + 1) -
            ((oddCount ε (i + 1 + h + 1) : ℝ) - (oddCount ε (i + 1) : ℝ)))) *
            (2 : ℝ) ^ g (i + 1) :=
            mul_le_mul_of_nonneg_left hfl (by positivity)
        _ = (2 : ℝ) ^ (alpha * (((h : ℝ) + 1) -
            ((oddCount ε (i + 1 + h + 1) : ℝ) - (oddCount ε (i + 1) : ℝ))) + g (i + 1)) :=
            (Real.rpow_add (by norm_num) _ _).symm
        _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) hexp
    · have : Vm ε h i = 0 := by unfold Vm; rw [if_neg hε]
      rw [this]; simp; positivity
  set m : ℕ → ℝ := fun h => (3 / 5 - d) * ((h : ℝ) + 1) + B + H + (T : ℝ) / 10000 with hm
  have hm0 : ∀ h : ℕ, 0 ≤ m h := fun h => by
    simp only [hm]
    have : 0 ≤ (3 / 5 - d) * ((h : ℝ) + 1) := mul_nonneg (by linarith) (by positivity)
    have : (0 : ℝ) ≤ (T : ℝ) / 10000 := by positivity
    linarith
  have hR : ∀ h < r, ((∑ i ∈ Finset.range u, Vm ε h i * ⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℝ) + 1 ≤
      (2 : ℝ) ^ ((T : ℝ) / 10000 + m h) := by
    intro h hh
    have h1 : ((∑ i ∈ Finset.range u, Vm ε h i * ⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℝ) ≤
        u * (2 : ℝ) ^ (m h) := by
      push_cast
      calc _ ≤ ∑ i ∈ Finset.range u, (2 : ℝ) ^ (m h) :=
            Finset.sum_le_sum (fun i hi => hrow h hh i (Finset.mem_range.1 hi))
        _ = _ := by simp
    have h2 : (1 : ℝ) ≤ (2 : ℝ) ^ (m h) := Real.one_le_rpow (by norm_num) (hm0 h)
    have h3 : (u : ℝ) + 1 ≤ (2 : ℝ) ^ ((T : ℝ) / 10000) := by rw [hu]; linarith
    rw [Real.rpow_add (by norm_num)]
    nlinarith
  have hsumm : ∑ h ∈ Finset.range r, ((T : ℝ) / 10000 + m h) =
      (3 / 5 - d) * ((r : ℝ) * (r + 1) / 2) + r * (B + H + 2 * ((T : ℝ) / 10000)) := by
    have : ∀ h ∈ Finset.range r, (T : ℝ) / 10000 + m h =
        (3 / 5 - d) * ((h : ℝ) + 1) + (B + H + 2 * ((T : ℝ) / 10000)) := by
      intro h _; simp only [hm]; ring
    rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, ← Finset.mul_sum, sum_succ_cast,
      Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hgsplit : ∀ i : ℕ, g (i + 1) = Vt (i + 1) + min (L - d * r) (L - d * ((i : ℝ) + 1)) := by
    intro i
    simp only [hg, hVt]
    push_cast
    have key : min (B + d * ((i : ℝ) + 1)) L = min B (L - d * ((i : ℝ) + 1)) + d * ((i : ℝ) + 1) := by
      rcases le_total B (L - d * ((i : ℝ) + 1)) with h | h
      · rw [min_eq_left h, min_eq_left (by linarith)]
      · rw [min_eq_right h, min_eq_right (by linarith)]; ring
    rw [key]
    have hBe : B = L - d * r := hB
    rw [hBe]; ring
  have hVsum : ∑ i ∈ Finset.range u, Vt (i + 1) = ∑ b ∈ Finset.range (u + 1), Vt b := by
    rw [Finset.sum_range_succ']; simp [hV2]
  have hq := sum_q L d hd0 r u hru
  have hsumg : (3 / 5 - d) * ((r : ℝ) * (r + 1) / 2) + r * (B + H + 2 * ((T : ℝ) / 10000)) ≤
      ∑ i ∈ Finset.range u, g (i + 1) := by
    have hnum := num_surplus d T r H hd0 hdlt.le hTR hr1 hr2 hH0 hH2
    rw [Finset.sum_congr rfl (fun i _ => hgsplit i), Finset.sum_add_distrib, hVsum]
    rw [hu] at hq
    have hBe : B = L - d * r := hB
    have hLe : L = (r : ℝ) - (T : ℝ) / 200 := hL
    rw [hBe] at ⊢
    rw [hLe] at hq ⊢
    nlinarith
  have hlt : ∏ h ∈ Finset.range r, (∑ i ∈ Finset.range u, Vm ε h i * ⌊(2 : ℝ) ^ g (i + 1)⌋₊ + 1) <
      ∏ i ∈ Finset.range u, (⌊(2 : ℝ) ^ g (i + 1)⌋₊ + 1) := by
    have hA : (((∏ h ∈ Finset.range r,
        (∑ i ∈ Finset.range u, Vm ε h i * ⌊(2 : ℝ) ^ g (i + 1)⌋₊ + 1) : ℕ)) : ℝ) ≤
        ∏ h ∈ Finset.range r, (2 : ℝ) ^ ((T : ℝ) / 10000 + m h) := by
      rw [Nat.cast_prod]
      apply Finset.prod_le_prod₀ (fun h _ => by positivity)
      intro h hh
      rw [Nat.cast_add, Nat.cast_one]
      exact hR h (Finset.mem_range.1 hh)
    have hB2 : ∏ h ∈ Finset.range r, (2 : ℝ) ^ ((T : ℝ) / 10000 + m h) =
        (2 : ℝ) ^ (∑ h ∈ Finset.range r, ((T : ℝ) / 10000 + m h)) :=
      (Real.rpow_sum_of_pos (by norm_num) _ _).symm
    have hC : ∏ i ∈ Finset.range u, (2 : ℝ) ^ g (i + 1) = (2 : ℝ) ^ (∑ i ∈ Finset.range u, g (i + 1)) :=
      (Real.rpow_sum_of_pos (by norm_num) _ _).symm
    have hD : ∏ i ∈ Finset.range u, (2 : ℝ) ^ g (i + 1) <
        ∏ i ∈ Finset.range u, (((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℝ) + 1) :=
      Finset.prod_lt_prod_of_nonempty₀ (fun i _ => by positivity)
        (fun i _ => Nat.lt_floor_add_one _) ⟨0, Finset.mem_range.2 (by omega)⟩
    have hE : (2 : ℝ) ^ (∑ h ∈ Finset.range r, ((T : ℝ) / 10000 + m h)) ≤
        (2 : ℝ) ^ (∑ i ∈ Finset.range u, g (i + 1)) :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) (by rw [hsumm]; exact hsumg)
    have := lt_of_le_of_lt (hA.trans (hB2 ▸ hE)) (hC ▸ hD)
    exact_mod_cast this
  obtain ⟨W, hW1, hW2, hW3⟩ := box_kernel u r (Vm ε) (fun i => ⌊(2 : ℝ) ^ g (i + 1)⌋₊) hlt
  exact ⟨g, fun b hb1 hb2 => ⟨hgphi b (by omega), hgL b (by omega)⟩, W, hW1, hW2, hW3⟩

end Collatz.L849

end

section
open Polynomial Filter

namespace Collatz.L849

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

theorem W_sum_le (u : ℕ) (W : Fin u → ℤ) (g : ℕ → ℝ) (M : ℝ)
    (hW : ∀ i : Fin u, |W i| ≤ ((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℤ))
    (hg : ∀ i : Fin u, g (i + 1) ≤ M) :
    ∑ i : Fin u, |(W i : ℝ)| ≤ u * (2 : ℝ) ^ M := by
  have h1 : ∀ i : Fin u, |(W i : ℝ)| ≤ (2 : ℝ) ^ M := by
    intro i
    have h2 : |(W i : ℝ)| ≤ (((⌊(2 : ℝ) ^ g (i + 1)⌋₊ : ℕ) : ℤ) : ℝ) := by
      rw [← Int.cast_abs]; exact_mod_cast hW i
    refine le_trans h2 ?_
    refine le_trans ?_ (Real.rpow_le_rpow_of_exponent_le (by norm_num) (hg i))
    push_cast
    exact Nat.floor_le (by positivity)
  calc ∑ i : Fin u, |(W i : ℝ)| ≤ ∑ i : Fin u, (2 : ℝ) ^ M := Finset.sum_le_sum (fun i _ => h1 i)
    _ = _ := by simp

set_option maxHeartbeats 1600000 in
theorem claim : statement := by
  intro ε hX N0
  have hκ0 : (0 : ℝ) ≤ alpha - 1 := by linarith [alpha_gt_one]
  have hκ : alpha < 8 / 5 := alpha_lt
  obtain ⟨Ts, hTs⟩ := small_errors ε hX (1 / 10000) (by norm_num)
  obtain ⟨Tp, hTp⟩ := two_rpow_ge (1 / 10000) (by norm_num)
  obtain ⟨T, hTN0, hTTs, d, hd0, hdκ, hstar, hTend⟩ :=
    select_scale (phi ε) (alpha - 1) (1 / 10000) hκ0 (by norm_num) (phi_le ε) (phi_ge ε) Ts
      (fun T hT => (hTs T hT T le_rfl).2) (max N0 (max Tp (max Ts 2000)))
  simp only [max_le_iff] at hTN0
  obtain ⟨hN0, hTp', hTs', hT2000⟩ := hTN0
  have e0 : ∀ x : ℝ, (1 / 10000 : ℝ) * x = x / 10000 := fun x => by ring
  have hTR : (2000 : ℝ) ≤ T := by exact_mod_cast hT2000
  have hTpos : (0 : ℝ) < T := by linarith
  have hdlt : d < 3 / 5 := by linarith
  set D : ℝ := 29 / 5 - 3 * d with hD
  have hD4 : 4 < D := by rw [hD]; linarith
  set x : ℝ := (1 + d) / D with hxdef
  have hx : D * x = 1 + d := by rw [hxdef]; field_simp
  have hx1 : x ≤ 2 / 5 := by
    rw [hxdef, div_le_iff₀ (by linarith)]; rw [hD]; linarith
  have hx2 : 5 / 29 ≤ x := by
    rw [hxdef, le_div_iff₀ (by linarith)]; rw [hD]; linarith
  obtain ⟨u, hu⟩ : ∃ u : ℕ, u = ⌊(1 - x) * T⌋₊ := ⟨_, rfl⟩
  have hfl1 : (u : ℝ) ≤ (1 - x) * T := by
    rw [hu]; exact Nat.floor_le (by nlinarith)
  have hfl2 : (1 - x) * T < u + 1 := by rw [hu]; exact Nat.lt_floor_add_one _
  have huT' : u ≤ T := by
    have : (u : ℝ) ≤ T := by nlinarith
    exact_mod_cast this
  obtain ⟨r, hr⟩ : ∃ r : ℕ, u + r = T := ⟨T - u, by omega⟩
  have hrR : (r : ℝ) = T - u := by
    have : ((u + r : ℕ) : ℝ) = T := by rw [hr]
    push_cast at this; linarith
  have hr1 : (1 + d) * T ≤ (29 / 5 - 3 * d) * r := by
    have h1 : D * (x * T) ≤ D * r := by
      apply mul_le_mul_of_nonneg_left _ (by linarith)
      rw [hrR]; nlinarith
    have h2 : D * (x * T) = (1 + d) * T := by rw [← hx]; ring
    rw [← hD]; linarith
  have hr2 : (29 / 5 - 3 * d) * r ≤ (1 + d) * T + (29 / 5 - 3 * d) := by
    have h1 : D * r ≤ D * (x * T + 1) := by
      apply mul_le_mul_of_nonneg_left _ (by linarith)
      rw [hrR]; nlinarith
    have h2 : D * (x * T + 1) = (1 + d) * T + D := by rw [mul_add, ← mul_assoc, hx]; ring
    rw [← hD]; linarith
  have hpow : (T : ℝ) + 1 ≤ (2 : ℝ) ^ ((T : ℝ) / 10000) := by
    have := hTp T hTp'; rwa [e0] at this
  have hstar' : ∀ n ≤ T, phi ε n ≤ d * n + (T : ℝ) / 10000 := by
    intro n hn; have := hstar n hn; rwa [e0] at this
  have hTend' : d * T - (T : ℝ) / 10000 ≤ phi ε T := by
    have := hTend; rwa [e0] at this
  have hlow' : ∀ n ≤ T, -((T : ℝ) / 10000) ≤ phi ε n := by
    intro n hn; have := (hTs T hTs' n hn).2; rwa [e0] at this
  obtain ⟨g, hg1, W, hW0, hW1, hW2⟩ := counting ε T u r hr d hd0 hdlt hT2000 hr1 hr2 hpow hstar'
    hTend' hlow'
  have hu1 : 1 ≤ u := by
    have : (1 : ℝ) ≤ u := by nlinarith
    exact_mod_cast this
  have huP : (u : ℝ) + 1 ≤ (2 : ℝ) ^ ((T : ℝ) / 10000) := by
    have : (u : ℝ) ≤ T := by exact_mod_cast huT'
    linarith
  -- bound on the weights |W_i| ≤ 2^g
  set M : ℝ := (r : ℝ) - T / 200 + T / 10000 with hM
  have hWsum : ∑ i : Fin u, |(W i : ℝ)| ≤ u * (2 : ℝ) ^ M :=
    W_sum_le u W g M hW1 (fun i => (hg1 (i + 1) (by omega) i.2).2)
  have hcoef : (3 : ℝ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℝ)| ≤ (2 : ℝ) ^ (2 * T) := by
    have h3 : (3 : ℝ) ^ oddCount ε u ≤ (2 : ℝ) ^ ((8 / 5 : ℝ) * u) := by
      calc (3 : ℝ) ^ oddCount ε u ≤ 3 ^ u :=
            pow_le_pow_right₀ (by norm_num) (oddCount_le ε u)
        _ = (2 : ℝ) ^ (alpha * u) := three_pow_eq u
        _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num)
            (by nlinarith [Nat.cast_nonneg (α := ℝ) u])
    have h4 : (u : ℝ) * (2 : ℝ) ^ M ≤ (2 : ℝ) ^ ((T : ℝ) / 10000 + M) := by
      rw [Real.rpow_add (by norm_num) ((T : ℝ) / 10000) M]
      have : (0 : ℝ) ≤ (2 : ℝ) ^ M := by positivity
      nlinarith
    have h5 : (2 : ℝ) ^ ((8 / 5 : ℝ) * u) * (2 : ℝ) ^ ((T : ℝ) / 10000 + M) ≤
        (2 : ℝ) ^ (2 * T) := by
      rw [← Real.rpow_add (by norm_num)]
      have : (2 : ℝ) ^ (2 * T) = (2 : ℝ) ^ (((2 * T : ℕ) : ℝ)) := (Real.rpow_natCast _ _).symm
      rw [this]
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
      rw [hM]; push_cast
      nlinarith
    calc (3 : ℝ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℝ)|
        ≤ (2 : ℝ) ^ ((8 / 5 : ℝ) * u) * ((u : ℝ) * (2 : ℝ) ^ M) :=
          mul_le_mul h3 hWsum (Finset.sum_nonneg (fun i _ => abs_nonneg _)) (by positivity)
      _ ≤ (2 : ℝ) ^ ((8 / 5 : ℝ) * u) * (2 : ℝ) ^ ((T : ℝ) / 10000 + M) :=
          mul_le_mul_of_nonneg_left h4 (by positivity)
      _ ≤ _ := h5
  refine ⟨T, hN0, u, ?_, ?_, W, hW0, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · exact fun k => (P_coeff_props ε T u W k).1
  · exact fun k => (Q_coeff_props ε u W k).1
  · exact polyQ_ne_zero ε u W hW0
  · exact polyP_degree ε T u W
  · exact polyQ_degree ε u W
  · have := contact ε u r W hW2
    rwa [hr] at this
  · -- weighted sum
    have hterm : ∀ i : Fin u, |(W i : ℝ)| * (orbitX ε (i + 1) : ℝ) ≤
        (2 : ℝ) ^ (M + (T : ℝ) / 10000) := by
      intro i
      have hb1 : 1 ≤ (i : ℕ) + 1 := by omega
      have hb2 : (i : ℕ) + 1 ≤ u := i.2
      obtain ⟨hga, hgb⟩ := hg1 ((i : ℕ) + 1) hb1 hb2
      have hbT : (i : ℕ) + 1 ≤ T := by omega
      have hell : ell ε ((i : ℕ) + 1) ≤ phi ε ((i : ℕ) + 1) + (T : ℝ) / 10000 := by
        rw [ell_eq]
        have := (hTs T hTs' _ hbT).1
        rw [e0] at this
        linarith
      have hXpos : (0 : ℝ) < (orbitX ε ((i : ℕ) + 1) : ℝ) := by
        exact_mod_cast orbitX_pos ε _
      have hXe : (orbitX ε ((i : ℕ) + 1) : ℝ) = (2 : ℝ) ^ (ell ε ((i : ℕ) + 1)) := by
        unfold ell; rw [Real.rpow_logb (by norm_num) (by norm_num) hXpos]
      have hWb : |(W i : ℝ)| ≤ (2 : ℝ) ^ g ((i : ℕ) + 1) := by
        have h2 : |(W i : ℝ)| ≤ (((⌊(2 : ℝ) ^ g ((i : ℕ) + 1)⌋₊ : ℕ) : ℤ) : ℝ) := by
          rw [← Int.cast_abs]; exact_mod_cast hW1 i
        refine le_trans h2 ?_
        push_cast
        exact Nat.floor_le (by positivity)
      calc |(W i : ℝ)| * (orbitX ε ((i : ℕ) + 1) : ℝ)
          ≤ (2 : ℝ) ^ g ((i : ℕ) + 1) * (2 : ℝ) ^ (ell ε ((i : ℕ) + 1)) := by
            rw [← hXe]; exact mul_le_mul_of_nonneg_right hWb hXpos.le
        _ = (2 : ℝ) ^ (g ((i : ℕ) + 1) + ell ε ((i : ℕ) + 1)) := (Real.rpow_add (by norm_num) _ _).symm
        _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by rw [hM]; linarith)
    calc ∑ i : Fin u, |(W i : ℝ)| * (orbitX ε ((i : ℕ) + 1) : ℝ)
        ≤ ∑ i : Fin u, (2 : ℝ) ^ (M + (T : ℝ) / 10000) := Finset.sum_le_sum (fun i _ => hterm i)
      _ = u * (2 : ℝ) ^ (M + (T : ℝ) / 10000) := by simp
      _ ≤ (2 : ℝ) ^ ((T : ℝ) / 10000) * (2 : ℝ) ^ (M + (T : ℝ) / 10000) := by
          apply mul_le_mul_of_nonneg_right _ (by positivity); linarith
      _ = (2 : ℝ) ^ ((T : ℝ) / 10000 + (M + (T : ℝ) / 10000)) := (Real.rpow_add (by norm_num) _ _).symm
      _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by rw [hM]; nlinarith)
  · intro k
    have h1 := (P_coeff_props ε T u W k).2
    have h1' : |((polyP ε T u W).coeff k : ℝ)| ≤
        (3 : ℝ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℝ)| := by exact_mod_cast h1
    exact le_trans h1' hcoef
  · intro k
    have h1 := (Q_coeff_props ε u W k).2
    have h1' : |((polyQ ε u W).coeff k : ℝ)| ≤
        (3 : ℝ) ^ oddCount ε u * ∑ i : Fin u, |(W i : ℝ)| := by exact_mod_cast h1
    exact le_trans h1' hcoef

end Collatz.L849

end
