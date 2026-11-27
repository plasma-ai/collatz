/-
Collatz/ModelsComputation/L10435_FixedCutCompleteCompanionBound/Proof.lean --
proof of claim L10435.

Wiki claim: wiki/theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Reduction to the energy: `g_n + kappa^4 E_n` is an integral of a product of
  cumulative functions, hence nonnegative, and `E_n >= 0`, so L10432's exact
  identity gives `(R_n^[47])_+ <= E_{n+2}^[47] + L_n^[47]` (`Rpos_le`).
* Companion bound: the pair-kernel expansion of `E_n^[47]` (L10432's
  `ECut_eq_sum`) drops its nonpositive terminal term, the kernel satisfies
  `max(t,u)^(-2) <= t^(-3/4) u^(-5/4)` (`max_kernel_le`), every companion has
  `w <= (9/8)^n` (`wt_le`) and `theta >= l`, and
  `sum l^(-5/4) <= 5` over distinct positive integers (`sum_rpow_le_five`),
  so `E_n^[47] <= C_n` with the envelope
  `C_n = (45/2)(9/8)^n sum_{m in M_4} lambda_n(m)` (`ECut_le`).
* The cycle tail: the sixteen sources `M_4 = {2, 5, ..., 47}` satisfy
  `x_70 = x_68` and `o_70 = o_68 + 1` (`cycle_data`, by kernel computation),
  so `C_{n+2} = (243/256) C_n` from depth 68 on (`Cn_tail`).
* The numerics: the finite sum of `C_j` for `2 <= j < 68`, the geometric
  tail and the `kappa < 487/500` leakage series are compared with `4730649`
  exactly in the rationals (`numeric_bound`), giving the partial-sum bound
  (`partial_bound`) and the claim.
-/
import Collatz.ModelsComputation.L10435_FixedCutCompleteCompanionBound.Statement
import Collatz.ModelsComputation.L10432_SourceCutEnergyIdentity.Proof

namespace Collatz.L10435

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429 Collatz.L10430 Collatz.L10432

/-! The convergent series `sum l^(-5/4) <= 5` -/

theorem step_ineq (u v : ℝ) (hv : 0 < v) (hvu : v < u) (h : u ^ 4 = v ^ 4 + 1) :
    (u⁻¹) ^ 5 ≤ 4 * (v⁻¹ - u⁻¹) := by
  have hu : 0 < u := hv.trans hvu
  have key : v ≤ 4 * u ^ 4 * (u - v) := by
    have h1 : (u - v) * ((u + v) * (u ^ 2 + v ^ 2)) = 1 := by nlinarith
    have h2 : v * ((u + v) * (u ^ 2 + v ^ 2)) ≤ 4 * u ^ 4 := by
      have a1 : v * (u + v) ≤ u * (2 * u) := by nlinarith
      have a2 : u ^ 2 + v ^ 2 ≤ 2 * u ^ 2 := by nlinarith
      calc v * ((u + v) * (u ^ 2 + v ^ 2)) = (v * (u + v)) * (u ^ 2 + v ^ 2) := by ring
        _ ≤ (u * (2 * u)) * (2 * u ^ 2) := by
          apply mul_le_mul a1 a2 (by positivity) (by positivity)
        _ = 4 * u ^ 4 := by ring
    have h4 : 0 ≤ u - v := by linarith
    calc v = (u - v) * (v * ((u + v) * (u ^ 2 + v ^ 2))) := by linear_combination (-v) * h1
      _ ≤ (u - v) * (4 * u ^ 4) := mul_le_mul_of_nonneg_left h2 h4
      _ = 4 * u ^ 4 * (u - v) := by ring
  rw [inv_pow, show 4 * (v⁻¹ - u⁻¹) = 4 * (u - v) / (u * v) by field_simp, inv_eq_one_div,
    div_le_div_iff₀ (by positivity) (by positivity)]
  calc 1 * (u * v) = u * v := by ring
    _ ≤ u * (4 * u ^ 4 * (u - v)) := mul_le_mul_of_nonneg_left key hu.le
    _ = 4 * (u - v) * u ^ 5 := by ring

theorem rpow_quarter_pow4 {x : ℝ} (hx : 0 ≤ x) : (x ^ ((1 : ℝ) / 4)) ^ 4 = x := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hx]; norm_num

theorem rpow_neg_five_quarter {x : ℝ} (hx : 0 < x) :
    x ^ (-((5 : ℝ) / 4)) = ((x ^ ((1 : ℝ) / 4))⁻¹) ^ 5 := by
  rw [inv_pow, ← Real.rpow_natCast, ← Real.rpow_mul hx.le, ← Real.rpow_neg hx.le]
  norm_num

theorem rpow_neg_quarter {x : ℝ} (hx : 0 < x) :
    x ^ (-((1 : ℝ) / 4)) = (x ^ ((1 : ℝ) / 4))⁻¹ := by
  rw [Real.rpow_neg hx.le]

theorem partial_rpow (N : ℕ) :
    ∑ j ∈ Finset.range (N + 1), ((j : ℝ) + 1) ^ (-((5 : ℝ) / 4)) ≤
      5 - 4 * ((N : ℝ) + 1) ^ (-((1 : ℝ) / 4)) := by
  induction N with
  | zero => norm_num
  | succ N ih =>
    rw [Finset.sum_range_succ]
    have hN : (0 : ℝ) < (N : ℝ) + 1 := by positivity
    have hN2 : (0 : ℝ) < (N : ℝ) + 1 + 1 := by positivity
    have hv : 0 < ((N : ℝ) + 1) ^ ((1 : ℝ) / 4) := by positivity
    have hvu : ((N : ℝ) + 1) ^ ((1 : ℝ) / 4) < (((N + 1 : ℕ) : ℝ) + 1) ^ ((1 : ℝ) / 4) := by
      apply Real.rpow_lt_rpow hN.le (by push_cast; linarith) (by norm_num)
    have hs := step_ineq ((((N + 1 : ℕ) : ℝ) + 1) ^ ((1 : ℝ) / 4))
      (((N : ℝ) + 1) ^ ((1 : ℝ) / 4)) hv hvu (by
        rw [rpow_quarter_pow4 (by positivity), rpow_quarter_pow4 hN.le]; push_cast; ring)
    rw [← rpow_neg_five_quarter (by positivity)] at hs
    rw [← rpow_neg_quarter hN, ← rpow_neg_quarter (by positivity)] at hs
    have e : ((((N + 1 : ℕ) : ℝ)) + 1) = (((N + 1 : ℕ) : ℝ) + 1) := rfl
    linarith

theorem sum_rpow_le_five (s : Finset ℕ) (hs : ∀ j ∈ s, 1 ≤ j) :
    ∑ j ∈ s, (j : ℝ) ^ (-((5 : ℝ) / 4)) ≤ 5 := by
  obtain ⟨N, hN⟩ : ∃ N, ∀ j ∈ s, j ≤ N := ⟨s.sup id, fun j hj => Finset.le_sup (f := id) hj⟩
  have hsub : s ⊆ (Finset.range N).image (fun x : ℕ => x + 1) := by
    intro j hj
    rw [Finset.mem_image]
    exact ⟨j - 1, Finset.mem_range.mpr (by have := hs j hj; have := hN j hj; omega),
      by have := hs j hj; omega⟩
  have h1 : ∑ j ∈ s, (j : ℝ) ^ (-((5 : ℝ) / 4)) ≤
      ∑ j ∈ (Finset.range N).image (fun x : ℕ => x + 1), (j : ℝ) ^ (-((5 : ℝ) / 4)) :=
    Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
  rw [Finset.sum_image (fun a _ b _ h => by simpa using h)] at h1
  refine h1.trans ?_
  rcases N with _ | N
  · simp
  · have := partial_rpow N
    have h4 : 0 ≤ ((N : ℝ) + 1) ^ (-((1 : ℝ) / 4)) := by positivity
    have e : ∑ j ∈ Finset.range (N + 1), (((j + 1 : ℕ) : ℝ)) ^ (-((5 : ℝ) / 4)) =
        ∑ j ∈ Finset.range (N + 1), ((j : ℝ) + 1) ^ (-((5 : ℝ) / 4)) := by
      push_cast; rfl
    rw [e]; linarith

/-! The kernel inequality and the companion weights -/

theorem max_kernel_le {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    1 / (max a b) ^ 2 ≤ a ^ (-((3 : ℝ) / 4)) * b ^ (-((5 : ℝ) / 4)) := by
  have hc : 0 < max a b := lt_max_of_lt_left ha
  have h1 : (max a b) ^ (-((3 : ℝ) / 4)) ≤ a ^ (-((3 : ℝ) / 4)) :=
    Real.rpow_le_rpow_of_nonpos ha (le_max_left a b) (by norm_num)
  have h2 : (max a b) ^ (-((5 : ℝ) / 4)) ≤ b ^ (-((5 : ℝ) / 4)) :=
    Real.rpow_le_rpow_of_nonpos hb (le_max_right a b) (by norm_num)
  have e : 1 / (max a b) ^ 2 =
      (max a b) ^ (-((3 : ℝ) / 4)) * (max a b) ^ (-((5 : ℝ) / 4)) := by
    rw [← Real.rpow_add hc, show -((3 : ℝ) / 4) + -((5 : ℝ) / 4) = -((2 : ℕ) : ℝ) by norm_num,
      Real.rpow_neg hc.le, Real.rpow_natCast, one_div]
  rw [e]
  exact mul_le_mul h1 h2 (by positivity) (by positivity)

theorem oddCount_le (m n : ℕ) : oddCount m n ≤ n := by
  unfold oddCount
  exact (Finset.card_filter_le _ _).trans (by simp)

theorem wt_le (m n : ℕ) : wt m n ≤ (9 / 8 : ℝ) ^ n := by
  rw [wt_eq]
  have h3 : 1 ≤ (3 : ℝ) ^ ((1 : ℝ) / 4) := Real.one_le_rpow (by norm_num) (by norm_num)
  have ha4 := rpow_quarter_pow4 (x := (3 : ℝ)) (by norm_num)
  have hb4 : ((2 : ℝ) ^ (-((1 : ℝ) / 4))) ^ 4 = 1 / 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hb0 : 0 ≤ (2 : ℝ) ^ (-((1 : ℝ) / 4)) := by positivity
  generalize (3 : ℝ) ^ ((1 : ℝ) / 4) = a at h3 ha4 ⊢
  generalize (2 : ℝ) ^ (-((1 : ℝ) / 4)) = b at hb4 hb0 ⊢
  have hq : a * b < 9 / 8 := by
    have h4 : (a * b) ^ 4 < (9 / 8 : ℝ) ^ 4 := by
      rw [mul_pow, ha4, hb4]; norm_num
    exact lt_of_pow_lt_pow_left₀ 4 (by norm_num) h4
  calc a ^ oddCount m n * b ^ n ≤ a ^ n * b ^ n :=
        mul_le_mul_of_nonneg_right (pow_le_pow_right₀ h3 (oddCount_le m n)) (pow_nonneg hb0 n)
    _ = (a * b) ^ n := (mul_pow a b n).symm
    _ ≤ (9 / 8 : ℝ) ^ n := pow_le_pow_left₀ (mul_nonneg (by linarith) hb0) hq.le n

theorem wt_nonneg (m n : ℕ) : 0 ≤ wt m n :=
  Real.rpow_nonneg (lam_pos m n).le _

theorem wt_theta_le {m : ℕ} (hm : 0 < m) (n : ℕ) :
    wt m n * theta m n ^ (-((3 : ℝ) / 4)) ≤ lam m n := by
  have hl := lam_pos m n
  have hx : (1 : ℝ) ≤ orbit m n := by exact_mod_cast orbit_pos hm n
  have hθ : (theta m n)⁻¹ = lam m n / orbit m n := by
    unfold theta; rw [inv_div]
  have h1 : theta m n ^ (-((3 : ℝ) / 4)) ≤ lam m n ^ ((3 : ℝ) / 4) := by
    rw [Real.rpow_neg (theta_pos hm n).le, ← Real.inv_rpow (theta_pos hm n).le, hθ]
    apply Real.rpow_le_rpow (by positivity) _ (by norm_num)
    rw [div_le_iff₀ (by linarith)]
    nlinarith
  calc wt m n * theta m n ^ (-((3 : ℝ) / 4)) ≤ wt m n * lam m n ^ ((3 : ℝ) / 4) :=
        mul_le_mul_of_nonneg_left h1 (wt_nonneg _ _)
    _ = lam m n := by
      unfold wt
      rw [← Real.rpow_add hl]; norm_num

/-! The energy bound `E_n^[47] <= C_n` -/

/-- The envelope `C_n = (45/2)(9/8)^n sum_{m in M_4} lambda_n(m)`. -/
noncomputable def Cn (n : ℕ) : ℝ :=
  45 / 2 * (9 / 8 : ℝ) ^ n * ∑ m ∈ M 4, lam m n

theorem term_le {n B i j : ℕ} (hi : i ∈ M n) (_hj : j ∈ M n) :
    kappa ^ (2 * n) * (cutW n B i * muWt n j * pairKer (tn n i) (tn n j)) ≤
      if i ≤ B then 9 / 2 * (wt i n * (wt j n / (max (theta i n) (theta j n)) ^ 2)) else 0 := by
  by_cases hB : i ≤ B
  · simp only [hB, ite_true]
    have hc : cutW n B i = muWt n i := by unfold cutW; simp [hB]
    have hP : 0 < max (theta i n) (theta j n) :=
      lt_max_of_lt_left (theta_pos (pos_of_mem_M hi) n)
    have hw1 : 0 ≤ wt i n := wt_nonneg _ _
    have hw2 : 0 ≤ wt j n := wt_nonneg _ _
    have e1 : kappa ^ (2 * n) * (muWt n i * muWt n j) =
        (kappa ^ n * muWt n i) * (kappa ^ n * muWt n j) := by ring
    unfold pairKer
    rw [hc, ← mul_assoc, e1, kernel_eq, kappa_mul_muWt, kappa_mul_muWt]
    have e2 : wt i n / 2 ^ n * (wt j n / 2 ^ n) *
        ((9 * (2 ^ n) ^ 2 / max (theta i n) (theta j n) ^ 2 - 1) / 2) =
        9 / 2 * (wt i n * (wt j n / (max (theta i n) (theta j n)) ^ 2)) -
          wt i n * wt j n / (2 * (2 ^ n) ^ 2) := by
      field_simp
    rw [e2]
    have : 0 ≤ wt i n * wt j n / (2 * (2 ^ n) ^ 2) := by positivity
    linarith
  · simp only [hB, ite_false]
    have hc : cutW n B i = 0 := by unfold cutW; simp [hB]
    rw [hc]; simp

theorem inner_le {n i : ℕ} (hi : i ∈ M n) :
    ∑ j ∈ M n, wt j n / (max (theta i n) (theta j n)) ^ 2 ≤
      5 * (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) := by
  have hi0 := pos_of_mem_M hi
  have hθi := theta_pos hi0 n
  have hterm : ∀ j ∈ M n, wt j n / (max (theta i n) (theta j n)) ^ 2 ≤
      (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) * (j : ℝ) ^ (-((5 : ℝ) / 4)) := by
    intro j hj
    have hj0 := pos_of_mem_M hj
    have hθj := theta_pos hj0 n
    have hk := max_kernel_le hθi hθj
    have hjθ : (j : ℝ) ≤ theta j n := m_le_theta hj0 n
    have hjpos : (0 : ℝ) < j := by exact_mod_cast hj0
    have h5 : theta j n ^ (-((5 : ℝ) / 4)) ≤ (j : ℝ) ^ (-((5 : ℝ) / 4)) :=
      Real.rpow_le_rpow_of_nonpos hjpos hjθ (by norm_num)
    have hw : 0 ≤ wt j n := wt_nonneg _ _
    have hA : 0 ≤ theta i n ^ (-((3 : ℝ) / 4)) := by positivity
    calc wt j n / (max (theta i n) (theta j n)) ^ 2
        = wt j n * (1 / (max (theta i n) (theta j n)) ^ 2) := by ring
      _ ≤ (9 / 8 : ℝ) ^ n * (theta i n ^ (-((3 : ℝ) / 4)) * theta j n ^ (-((5 : ℝ) / 4))) :=
        mul_le_mul (wt_le j n) hk (by positivity) (by positivity)
      _ ≤ (9 / 8 : ℝ) ^ n * (theta i n ^ (-((3 : ℝ) / 4)) * (j : ℝ) ^ (-((5 : ℝ) / 4))) := by
        gcongr
      _ = (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) * (j : ℝ) ^ (-((5 : ℝ) / 4)) := by ring
  calc ∑ j ∈ M n, wt j n / (max (theta i n) (theta j n)) ^ 2
      ≤ ∑ j ∈ M n, (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) *
          (j : ℝ) ^ (-((5 : ℝ) / 4)) := Finset.sum_le_sum hterm
    _ = (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) *
          ∑ j ∈ M n, (j : ℝ) ^ (-((5 : ℝ) / 4)) := by rw [← Finset.mul_sum]
    _ ≤ (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) * 5 := by
        apply mul_le_mul_of_nonneg_left
        · exact sum_rpow_le_five _ (fun j hj => pos_of_mem_M hj)
        · positivity
    _ = 5 * (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)) := by ring

theorem cut_sub (n : ℕ) : (M n).filter (fun m => m ≤ 47) ⊆ M 4 := by
  intro m hm
  rw [Finset.mem_filter] at hm
  obtain ⟨k, hk, rfl⟩ := mem_M.mp hm.1
  rw [mem_M]
  exact ⟨k, by omega, rfl⟩

theorem ECut_le (n : ℕ) : ECut n 47 ≤ Cn n := by
  rw [ECut_eq_sum, Finset.mul_sum]
  have h1 : ∀ i ∈ M n, kappa ^ (2 * n) * ∑ j ∈ M n,
      cutW n 47 i * muWt n j * pairKer (tn n i) (tn n j) ≤
      if i ≤ 47 then 9 / 2 * (wt i n * ∑ j ∈ M n,
        (wt j n / (max (theta i n) (theta j n)) ^ 2)) else 0 := by
    intro i hi
    rw [Finset.mul_sum]
    by_cases hB : i ≤ 47
    · simp only [hB, ite_true]
      calc ∑ j ∈ M n, kappa ^ (2 * n) *
            (cutW n 47 i * muWt n j * pairKer (tn n i) (tn n j))
          ≤ ∑ j ∈ M n, 9 / 2 * (wt i n * (wt j n /
              (max (theta i n) (theta j n)) ^ 2)) := by
            apply Finset.sum_le_sum
            intro j hj
            have := term_le (B := 47) hi hj
            simpa only [hB, ite_true] using this
        _ = 9 / 2 * (wt i n * ∑ j ∈ M n, wt j n / (max (theta i n) (theta j n)) ^ 2) := by
            rw [← Finset.mul_sum, ← Finset.mul_sum]
    · simp only [hB, ite_false]
      apply Finset.sum_nonpos
      intro j hj
      have := term_le (B := 47) hi hj
      simpa only [hB, ite_false] using this
  refine (Finset.sum_le_sum h1).trans ?_
  rw [← Finset.sum_filter]
  have h2 : ∀ i ∈ (M n).filter (fun m => m ≤ 47),
      9 / 2 * (wt i n * ∑ j ∈ M n, (wt j n / (max (theta i n) (theta j n)) ^ 2)) ≤
        45 / 2 * (9 / 8 : ℝ) ^ n * lam i n := by
    intro i hi
    rw [Finset.mem_filter] at hi
    have hi0 := pos_of_mem_M hi.1
    have hw : 0 ≤ wt i n := wt_nonneg _ _
    have h3 := inner_le hi.1
    have h4 := wt_theta_le hi0 n
    calc 9 / 2 * (wt i n * ∑ j ∈ M n, (wt j n / (max (theta i n) (theta j n)) ^ 2))
        ≤ 9 / 2 * (wt i n * (5 * (9 / 8 : ℝ) ^ n * theta i n ^ (-((3 : ℝ) / 4)))) := by
          gcongr
      _ = 45 / 2 * (9 / 8 : ℝ) ^ n * (wt i n * theta i n ^ (-((3 : ℝ) / 4))) := by ring
      _ ≤ 45 / 2 * (9 / 8 : ℝ) ^ n * lam i n := by gcongr
  refine (Finset.sum_le_sum h2).trans ?_
  rw [← Finset.mul_sum]
  unfold Cn
  have : ∑ i ∈ (M n).filter (fun m => m ≤ 47), lam i n ≤ ∑ i ∈ M 4, lam i n :=
    Finset.sum_le_sum_of_subset_of_nonneg (cut_sub n) (fun _ _ _ => (lam_pos _ _).le)
  gcongr

/-! The reduction to the energy and the cycle tail -/

theorem ECut_nonneg (n B : ℕ) : 0 ≤ ECut n B := by
  unfold ECut
  apply mul_nonneg (pow_nonneg kappa_nonneg _)
  apply intervalIntegral.integral_nonneg (by norm_num)
  intro t ht
  have h1 := stateCdf_nonneg (muCut n B) t
  have h2 := stateCdf_nonneg (muState n) t
  have h3 : 0 ≤ t := ht.1
  positivity

theorem gCut_add_nonneg (n B : ℕ) : 0 ≤ gCut n B + kappa ^ 4 * ECut n B := by
  unfold gCut
  rw [sub_add_cancel]
  apply mul_nonneg (pow_nonneg kappa_nonneg _)
  apply intervalIntegral.integral_nonneg (by norm_num)
  intro t ht
  have h1 := stateCdf_nonneg (J (J (muCut n B))) t
  have h2 := stateCdf_nonneg (J (J (muState n))) t
  have h3 : 0 ≤ t := ht.1
  positivity

theorem Cn_nonneg (n : ℕ) : 0 ≤ Cn n := by
  unfold Cn
  have : 0 ≤ ∑ m ∈ M 4, lam m n := Finset.sum_nonneg fun m _ => (lam_pos m n).le
  positivity

theorem Rpos_le (n : ℕ) :
    max (RCut n 47) 0 ≤ Cn (n + 2) + 15 / 2 * kappa ^ (2 * n + 4) := by
  have hid := identity n 47
  have hL := LCut_le n 47
  have hE := ECut_le (n + 2)
  have hE0 := ECut_nonneg n 47
  have hg := gCut_add_nonneg n 47
  have hk4 : kappa ^ 4 ≤ 1 := pow_le_one₀ kappa_nonneg kappa_lt_one.le
  have hkE : kappa ^ 4 * ECut n 47 ≤ ECut n 47 := by nlinarith
  have hC := Cn_nonneg (n + 2)
  have hk : 0 ≤ kappa ^ (2 * n + 4) := pow_nonneg kappa_nonneg _
  apply max_le
  · linarith
  · linarith

theorem cycle_data : ∀ m ∈ M 4, orbit m 70 = orbit m 68 ∧ oddCount m 70 = oddCount m 68 + 1 := by
  decide +kernel

theorem Cn_tail {n : ℕ} (hn : 68 ≤ n) : Cn (n + 2) = 243 / 256 * Cn n := by
  have hlam : ∀ m ∈ M 4, lam m (n + 2) = 3 / 4 * lam m n := by
    intro m hm
    obtain ⟨h1, h2⟩ := cycle_data m hm
    have h3 := oddCount_shift (m := m) (i := 68) (p := 2) h1 n hn
    simp only [show (68 : ℕ) + 2 = 70 from rfl] at h3
    have h4 : oddCount m (n + 2) = oddCount m n + 1 := by rw [h3]; omega
    unfold lam
    rw [h4, pow_succ, pow_succ, pow_succ]
    field_simp
    ring
  unfold Cn
  rw [Finset.sum_congr rfl hlam, ← Finset.mul_sum]
  rw [pow_add]
  ring

/-! The numerical comparison in the rationals -/

/-- `lambda_n(m) = 3^{o_n} / 2^n` as a rational. -/
def lamQ (m n : ℕ) : ℚ := 3 ^ oddCount m n / 2 ^ n

/-- The envelope `C_n` as a rational. -/
def CnQ (n : ℕ) : ℚ := 45 / 2 * (9 / 8 : ℚ) ^ n * ∑ m ∈ M 4, lamQ m n

theorem numeric_bound : ∑ j ∈ Finset.range 66, CnQ (j + 2) + (CnQ 68 + CnQ 69) * (256 / 13) +
    15 / 2 * (487 / 500 : ℚ) ^ 4 / (1 - (487 / 500 : ℚ) ^ 2) < 4730649 := by
  decide +kernel

theorem lam_cast (m n : ℕ) : lam m n = ((lamQ m n : ℚ) : ℝ) := by
  unfold lam lamQ; push_cast; rfl

theorem Cn_cast (n : ℕ) : Cn n = ((CnQ n : ℚ) : ℝ) := by
  unfold Cn CnQ; push_cast; simp only [lam_cast]

theorem numeric_real : ∑ j ∈ Finset.range 66, Cn (j + 2) + (Cn 68 + Cn 69) * (256 / 13) +
    15 / 2 * (487 / 500 : ℝ) ^ 4 / (1 - (487 / 500 : ℝ) ^ 2) < 4730649 := by
  have h := numeric_bound
  have h' : ((∑ j ∈ Finset.range 66, CnQ (j + 2) + (CnQ 68 + CnQ 69) * (256 / 13) +
      15 / 2 * (487 / 500 : ℚ) ^ 4 / (1 - (487 / 500 : ℚ) ^ 2) : ℚ) : ℝ) <
      ((4730649 : ℚ) : ℝ) := by exact_mod_cast h
  push_cast at h'
  simpa only [Cn_cast] using h'

/-! The leakage series and the partial sums -/

theorem kappa_lt_rho : kappa < 487 / 500 := by
  have ha4 := rpow_quarter_pow4 (x := (3 : ℝ)) (by norm_num)
  have hb4 : ((2 : ℝ) ^ (-((1 : ℝ) / 4))) ^ 4 = 1 / 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  have ha0 : 0 ≤ (3 : ℝ) ^ ((1 : ℝ) / 4) := by positivity
  have hb0 : 0 ≤ (2 : ℝ) ^ (-((1 : ℝ) / 4)) := by positivity
  unfold kappa
  generalize (3 : ℝ) ^ ((1 : ℝ) / 4) = a at ha4 ha0 ⊢
  generalize (2 : ℝ) ^ (-((1 : ℝ) / 4)) = b at hb4 hb0 ⊢
  have ha : a < 13161 / 10000 :=
    lt_of_pow_lt_pow_left₀ 4 (by norm_num) (by rw [ha4]; norm_num)
  have hb : b < 841 / 1000 :=
    lt_of_pow_lt_pow_left₀ 4 (by norm_num) (by rw [hb4]; norm_num)
  nlinarith

theorem leak_sum_le (N : ℕ) :
    ∑ n ∈ Finset.range N, 15 / 2 * kappa ^ (2 * n + 4) ≤
      15 / 2 * (487 / 500 : ℝ) ^ 4 / (1 - (487 / 500 : ℝ) ^ 2) := by
  have hρ : (0 : ℝ) < 1 - (487 / 500 : ℝ) ^ 2 := by norm_num
  have h1 : ∀ n ∈ Finset.range N, 15 / 2 * kappa ^ (2 * n + 4) ≤
      15 / 2 * (487 / 500 : ℝ) ^ 4 * ((487 / 500 : ℝ) ^ 2) ^ n := by
    intro n _
    have : kappa ^ (2 * n + 4) ≤ (487 / 500 : ℝ) ^ (2 * n + 4) :=
      pow_le_pow_left₀ kappa_nonneg kappa_lt_rho.le _
    calc 15 / 2 * kappa ^ (2 * n + 4) ≤ 15 / 2 * (487 / 500 : ℝ) ^ (2 * n + 4) := by gcongr
      _ = 15 / 2 * (487 / 500 : ℝ) ^ 4 * ((487 / 500 : ℝ) ^ 2) ^ n := by
        rw [pow_add, pow_mul]; ring
  refine (Finset.sum_le_sum h1).trans ?_
  rw [← Finset.mul_sum, geom_sum_eq (by norm_num)]
  have hx : (0 : ℝ) ≤ ((487 / 500 : ℝ) ^ 2) ^ N := by positivity
  have hx1 : ((487 / 500 : ℝ) ^ 2) ^ N ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have e : (((487 / 500 : ℝ) ^ 2) ^ N - 1) / ((487 / 500 : ℝ) ^ 2 - 1) =
      (1 - ((487 / 500 : ℝ) ^ 2) ^ N) / (1 - (487 / 500 : ℝ) ^ 2) := by
    rw [← neg_sub, ← neg_sub (1 : ℝ), neg_div_neg_eq]
  rw [e]
  have h2 : (1 - ((487 / 500 : ℝ) ^ 2) ^ N) / (1 - (487 / 500 : ℝ) ^ 2) ≤
      1 / (1 - (487 / 500 : ℝ) ^ 2) := by
    apply div_le_div_of_nonneg_right _ hρ.le
    linarith
  calc 15 / 2 * (487 / 500 : ℝ) ^ 4 *
        ((1 - ((487 / 500 : ℝ) ^ 2) ^ N) / (1 - (487 / 500 : ℝ) ^ 2))
      ≤ 15 / 2 * (487 / 500 : ℝ) ^ 4 * (1 / (1 - (487 / 500 : ℝ) ^ 2)) := by gcongr
    _ = 15 / 2 * (487 / 500 : ℝ) ^ 4 / (1 - (487 / 500 : ℝ) ^ 2) := by rw [mul_one_div]

/-- `a_n = C_{n+2}`. -/
noncomputable def an (n : ℕ) : ℝ := Cn (n + 2)

theorem an_step {n : ℕ} (hn : 66 ≤ n) : an (n + 2) = 243 / 256 * an n :=
  Cn_tail (n := n + 2) (by omega)

theorem an_tail (k e : ℕ) : an (66 + 2 * k + e) = (243 / 256 : ℝ) ^ k * an (66 + e) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show 66 + 2 * (k + 1) + e = (66 + 2 * k + e) + 2 by ring, an_step (by omega), ih, pow_succ]
    ring

theorem an_nonneg (n : ℕ) : 0 ≤ an n := Cn_nonneg _

theorem an_sum_le (k : ℕ) :
    ∑ n ∈ Finset.range (66 + 2 * k), an n ≤
      ∑ n ∈ Finset.range 66, an n + (an 66 + an 67) * (256 / 13) := by
  have key : ∀ k : ℕ, ∑ n ∈ Finset.range (66 + 2 * k), an n =
      ∑ n ∈ Finset.range 66, an n +
        (an 66 + an 67) * (256 / 13) * (1 - (243 / 256 : ℝ) ^ k) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [show 66 + 2 * (k + 1) = (66 + 2 * k) + 1 + 1 by ring, Finset.sum_range_succ,
        Finset.sum_range_succ, ih]
      have h1 := an_tail k 0
      have h2 := an_tail k 1
      simp only [add_zero] at h1
      rw [show 66 + 2 * k + 1 = 66 + 2 * k + 1 from rfl] at h2
      rw [h1, h2, pow_succ]
      ring
  rw [key k]
  have h0 : 0 ≤ (243 / 256 : ℝ) ^ k := by positivity
  have h1 := an_nonneg 66
  have h2 := an_nonneg 67
  nlinarith

theorem partial_bound (N : ℕ) :
    ∑ n ∈ Finset.range N, max (RCut n 47) 0 ≤
      ∑ j ∈ Finset.range 66, Cn (j + 2) + (Cn 68 + Cn 69) * (256 / 13) +
        15 / 2 * (487 / 500 : ℝ) ^ 4 / (1 - (487 / 500 : ℝ) ^ 2) := by
  have h1 : ∑ n ∈ Finset.range N, max (RCut n 47) 0 ≤
      ∑ n ∈ Finset.range N, an n + ∑ n ∈ Finset.range N, 15 / 2 * kappa ^ (2 * n + 4) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun n _ => Rpos_le n
  have h2 : ∑ n ∈ Finset.range N, an n ≤ ∑ n ∈ Finset.range (66 + 2 * N), an n :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
      (fun n _ _ => an_nonneg n)
  have h3 := an_sum_le N
  have h4 := leak_sum_le N
  have e1 : ∑ n ∈ Finset.range 66, an n = ∑ j ∈ Finset.range 66, Cn (j + 2) := rfl
  have e2 : an 66 = Cn 68 := rfl
  have e3 : an 67 = Cn 69 := rfl
  rw [e1, e2, e3] at h3
  linarith

theorem claim : statement := by
  have hnn : ∀ n, 0 ≤ max (RCut n 47) 0 := fun n => le_max_right _ _
  have hlt := numeric_real
  refine ⟨?_, ?_, ?_⟩
  · exact summable_of_sum_range_le hnn partial_bound
  · exact lt_of_le_of_lt (Real.tsum_le_of_sum_range_le hnn partial_bound) hlt
  · intro r K hr
    have hB : Bsum 47 r K < 4730649 := by
      unfold Bsum
      have hinj : Set.InjOn (fun j : ℕ => r + 2 * j) (Finset.range K : Set ℕ) := by
        intro a _ b _ h
        simp only at h
        omega
      calc ∑ j ∈ Finset.range K, RCut (r + 2 * j) 47
          ≤ ∑ j ∈ Finset.range K, max (RCut (r + 2 * j) 47) 0 :=
            Finset.sum_le_sum fun j _ => le_max_left _ _
        _ = ∑ n ∈ (Finset.range K).image (fun j : ℕ => r + 2 * j), max (RCut n 47) 0 :=
            (Finset.sum_image (f := fun n => max (RCut n 47) 0) hinj).symm
        _ ≤ ∑ n ∈ Finset.range (2 * K + 1), max (RCut n 47) 0 := by
            apply Finset.sum_le_sum_of_subset_of_nonneg _ (fun n _ _ => hnn n)
            intro n hn
            rw [Finset.mem_image] at hn
            obtain ⟨j, hj, rfl⟩ := hn
            rw [Finset.mem_range] at hj ⊢
            omega
        _ < 4730649 := lt_of_le_of_lt (partial_bound _) hlt
    refine ⟨hB, ?_⟩
    unfold Pdebt
    linarith

end Collatz.L10435
