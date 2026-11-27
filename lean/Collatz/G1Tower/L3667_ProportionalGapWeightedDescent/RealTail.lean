/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/RealTail.lean -- the real
reset series `ρ_ℝ`, the real tail identity and the rational majorant `R_h(B)` of
claim L3667.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Norm

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

variable {a : ℕ}

/-! The omitted source terms. -/

theorem T0_tail {h k : ℕ} (hk : 5 * h + 5 ≤ k) : k * (2 * h + 2) + 5 * (h * (h + 1) / 2) ≤ T0 k := by
  have e1 := two_T0 k
  have e2 : 2 * (h * (h + 1) / 2) = h * (h + 1) := by
    exact Nat.two_mul_div_two_of_even (Nat.even_mul_succ_self h)
  obtain ⟨j, rfl⟩ : ∃ j, k = 5 * h + 5 + j := ⟨k - (5 * h + 5), by omega⟩
  have e3 : 5 * h + 5 + j - 1 = 5 * h + 4 + j := by omega
  rw [e3] at e1
  nlinarith

/-- The bound on the tail coefficient `c_k` for `k ≥ m + h + 1 = 5h + 5`. -/
theorem tnorm_ck_le (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (x : Fin 3 × Fin 20 → ℤ) {k : ℕ}
    (hk : mm h + h + 1 ≤ k) :
    tnorm (ck a (mm h) (Hpoly a h (mm h) * uPoly x) k) ≤
      (1 + bb a) * (120 * coordMax x * (9 / 4 : ℝ) ^ (2 * h)) *
        ((5 / (2 * a) : ℝ) ^ (5 * (h * (h + 1) / 2)) *
          ((2 : ℝ) ^ 14 / (a : ℝ) ^ 10) ^ (k - (2 * h + 2))) := by
  have hd : (Hpoly a h (mm h) * uPoly x).natDegree ≤ mm h := by
    rw [← liftU_Uint]; exact Pdeg_le a h (mm h) 2 (by unfold mm; omega) (Uint x) (natDegree_Uint x)
  rw [ck_eq ha _ hd (by omega), mono_zero_exp]
  set K : ℝ := 120 * coordMax x * (9 / 4 : ℝ) ^ (2 * h) with hK
  set Z : ℝ := (5 / (2 * a) : ℝ) ^ (5 * (h * (h + 1) / 2)) *
    ((2 : ℝ) ^ 14 / (a : ℝ) ^ 10) ^ (k - (2 * h + 2)) with hZ
  have hB := coordMax_nonneg x
  have key : ∀ s : Fin 2, tnorm (thetaCoeff a s k *
      (Hpoly a h (mm h) * uPoly x).eval (rootVal a k s)) ≤ K * Z := by
    intro s
    have hv1 := one_le_tnorm_rootVal ha3 k s
    have hH := tnorm_Heval_le ha3 h (mm h) hk s
    have hU := tnorm_Ueval_le x hv1
    have hT := T0_tail (h := h) (k := k) (by unfold mm at hk; omega)
    obtain ⟨N, hN⟩ : ∃ N, T0 k = N + k * (2 * h + 2) := ⟨T0 k - k * (2 * h + 2), by omega⟩
    have hN0 : 5 * (h * (h + 1) / 2) ≤ N := by omega
    have hid := theta_mul_root_pow ha3 s hN (M := k - (2 * h + 2)) (by unfold mm at hk; omega)
    have hmono : tnorm (thetaCoeff a s k) * tnorm (rootVal a k s) ^ (2 * h + 2) =
        tnorm (rr a ^ N * zSrc a s ^ (k - (2 * h + 2))) := by
      rw [← tnorm_pow_mono (isMono_rootVal ha3 k s),
        ← tnorm_mul_mono (isMono_theta a s k) ((isMono_rootVal ha3 k s).pow _), hid]
    have hRZ : tnorm (rr a ^ N * zSrc a s ^ (k - (2 * h + 2))) ≤ Z := by
      refine (tnorm_mul_le _ _).trans ?_
      have hr1 := tnorm_rr_le ha3
      have hrp := rplus_le ha3
      have hr0 : (0 : ℝ) ≤ 5 / (2 * a) := by positivity
      have h1 : tnorm (rr a ^ N) ≤ (5 / (2 * a) : ℝ) ^ (5 * (h * (h + 1) / 2)) :=
        (tnorm_pow_le _ _).trans ((pow_le_pow_left₀ (tnorm_nonneg _) hr1 N).trans
          (pow_le_pow_of_le_one hr0 (hrp.trans (by norm_num)) hN0))
      have h2 : tnorm (zSrc a s ^ (k - (2 * h + 2))) ≤
          ((2 : ℝ) ^ 14 / (a : ℝ) ^ 10) ^ (k - (2 * h + 2)) :=
        (tnorm_pow_le _ _).trans (pow_le_pow_left₀ (tnorm_nonneg _) (tnorm_zSrc_le ha3 s) _)
      exact mul_le_mul h1 h2 (tnorm_nonneg _) (by positivity)
    set V := tnorm (rootVal a k s)
    have hV0 : 0 ≤ V := tnorm_nonneg _
    rw [eval_mul]
    calc tnorm (thetaCoeff a s k * ((Hpoly a h (mm h)).eval (rootVal a k s) *
          (uPoly x).eval (rootVal a k s)))
        ≤ tnorm (thetaCoeff a s k) * (tnorm ((Hpoly a h (mm h)).eval (rootVal a k s)) *
          tnorm ((uPoly x).eval (rootVal a k s))) :=
          (tnorm_mul_le _ _).trans (mul_le_mul_of_nonneg_left (tnorm_mul_le _ _) (tnorm_nonneg _))
      _ ≤ tnorm (thetaCoeff a s k) * ((9 / 4 * V) ^ (2 * h) * (120 * coordMax x * V ^ 2)) :=
          mul_le_mul_of_nonneg_left (mul_le_mul hH hU (tnorm_nonneg _) (by positivity))
            (tnorm_nonneg _)
      _ = K * (tnorm (thetaCoeff a s k) * V ^ (2 * h + 2)) := by rw [hK]; ring
      _ ≤ K * Z := by
          rw [hmono]
          exact mul_le_mul_of_nonneg_left hRZ (by rw [hK]; positivity)
  refine (tnorm_sub_le _ _).trans ?_
  have h0 := key 0
  have h1 := (tnorm_smul_le (bb a) _).trans (mul_le_mul_of_nonneg_left (key 1) (abs_nonneg _))
  rw [abs_of_pos (bb_pos ha3)] at h1
  linarith

/-! The real series. -/

theorem proj_Mk_eq (a k : ℕ) :
    proj (Mk a k) = proj (thetaCoeff a 0 k) - bb a * proj (thetaCoeff a 1 k) := by
  unfold Mk; rw [proj_sub, mono_zero_exp, proj_smul]

theorem zplus_lt_one (ha3 : 3 ≤ a) : 2 ^ 14 / (a : ℝ) ^ 10 < 1 :=
  (zplus_le ha3).trans_lt (by norm_num)

theorem abs_projMul_le (ha3 : 3 ≤ a) (y : Fld) (k : ℕ) :
    |((proj (y * Mk a k) : ℚ) : ℝ)| ≤
      2 * tnorm y * (1 + bb a) * ((2 : ℝ) ^ 14 / (a : ℝ) ^ 10) ^ k := by
  refine (abs_proj_le _).trans ?_
  have := (tnorm_mul_le y (Mk a k)).trans
    (mul_le_mul_of_nonneg_left (tnorm_Mk_le ha3 k) (tnorm_nonneg _))
  calc 2 * tnorm (y * Mk a k) ≤ 2 * (tnorm y * ((1 + bb a) * (2 ^ 14 / (a : ℝ) ^ 10) ^ k)) := by
        linarith
    _ = _ := by ring

theorem summable_projMul (ha3 : 3 ≤ a) (y : Fld) :
    Summable (fun k => ((proj (y * Mk a k) : ℚ) : ℝ)) :=
  Summable.of_norm_bounded ((summable_geometric_of_lt_one (zplus_pos a ha3).le
    (zplus_lt_one ha3)).mul_left (2 * tnorm y * (1 + bb a)))
    (fun k => by rw [Real.norm_eq_abs]; exact (abs_projMul_le ha3 y k).trans (le_of_eq (by ring)))

theorem summable_projMk (ha3 : 3 ≤ a) : Summable (fun k => ((proj (Mk a k) : ℚ) : ℝ)) := by
  simpa using summable_projMul ha3 1

theorem rhoR_eq (a : ℕ) (η : ℤ) :
    rhoR a η = (η : ℝ) / (a : ℝ) ^ 10 * (∑' k, ((proj (Mk a k) : ℚ) : ℝ) + (bb a : ℝ)) := by
  unfold rhoR
  congr 2
  exact tsum_congr fun k => by rw [proj_Mk_eq]

theorem abs_rhoR_lt (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) : |rhoR a η| < 1 := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3
  have hb := bb_pos ha3
  set z : ℝ := 2 ^ 14 / (a : ℝ) ^ 10 with hz
  have hz0 : 0 ≤ z := (zplus_pos a ha3).le
  have hz1 : z ≤ 1 / 3 := zplus_le ha3
  have hs := summable_projMk ha3 (a := a)
  have hg := summable_geometric_of_lt_one hz0 (zplus_lt_one ha3)
  have hbound : |∑' k, ((proj (Mk a k) : ℚ) : ℝ)| ≤ 3 * (1 + bb a) := by
    have h1 : ∀ k, |((proj (Mk a k) : ℚ) : ℝ)| ≤ 2 * (1 + bb a) * z ^ k := fun k => by
      have := abs_projMul_le ha3 1 k
      rw [one_mul, tnorm_one, ← hz] at this
      linarith
    have hs' : Summable (fun k => |((proj (Mk a k) : ℚ) : ℝ)|) :=
      Summable.of_nonneg_of_le (fun k => abs_nonneg _) h1 (hg.mul_left _)
    calc |∑' k, ((proj (Mk a k) : ℚ) : ℝ)| ≤ ∑' k, |((proj (Mk a k) : ℚ) : ℝ)| := by
          have hn := norm_tsum_le_tsum_norm (f := fun k => ((proj (Mk a k) : ℚ) : ℝ))
            (by simp only [Real.norm_eq_abs]; exact hs')
          simp only [Real.norm_eq_abs] at hn
          exact hn
      _ ≤ ∑' k, 2 * (1 + bb a) * z ^ k := Summable.tsum_le_tsum h1 hs' (hg.mul_left _)
      _ = 2 * (1 + bb a) * (1 - z)⁻¹ := by rw [tsum_mul_left, tsum_geometric_of_lt_one hz0 (by linarith)]
      _ ≤ 2 * (1 + bb a) * (3 / 2) := by
          gcongr
          rw [inv_le_comm₀ (by linarith) (by norm_num)]
          linarith
      _ = 3 * (1 + bb a) := by ring
  rw [rhoR_eq, abs_mul, abs_div, abs_pow, Nat.abs_cast]
  have hη1 : |(η : ℝ)| = 1 := by rcases hη with rfl | rfl <;> simp
  rw [hη1]
  have ha10 : (3 : ℝ) ^ 10 ≤ (a : ℝ) ^ 10 := pow_le_pow_left₀ (by norm_num) h3 10
  have hbb : ((bb a : ℚ) : ℝ) = (a : ℝ) ^ 10 / 1024 := by unfold bb; push_cast; ring
  have habs : |∑' k, ((proj (Mk a k) : ℚ) : ℝ) + ((bb a : ℚ) : ℝ)| ≤ 3 + 4 * ((bb a : ℚ) : ℝ) :=
    (abs_add_le _ _).trans (by rw [abs_of_pos hb]; linarith)
  rw [one_div_mul_eq_div, div_lt_one (by positivity)]
  rw [hbb] at habs ⊢
  linarith

/-- The real tail identity `π(A) ρ_ℝ - π(C) = η a^(-10) ∑_(k > m) π(c_k)`. -/
theorem tail_real (ha3 : 3 ≤ a) (η : ℤ) (h m : ℕ) (U : Fld[X])
    (hd : (Hpoly a h m * U).natDegree ≤ m)
    (hA : ∀ k, proj (Am a h m U * Mk a k) = proj (Am a h m U) * proj (Mk a k)) :
    Summable (fun κ => ((proj (ck a m (Hpoly a h m * U) (m + 1 + κ)) : ℚ) : ℝ)) ∧
    ((proj (Am a h m U) : ℚ) : ℝ) * rhoR a η - ((proj (CU a η h m U) : ℚ) : ℝ) =
      (η : ℝ) / (a : ℝ) ^ 10 *
        ∑' κ, ((proj (ck a m (Hpoly a h m * U) (m + 1 + κ)) : ℚ) : ℝ) := by
  set P := Hpoly a h m * U with hP
  set q : ℚ := proj (Am a h m U) with hqdef
  set f : ℕ → ℕ → ℝ := fun i k => ((proj (Tc a P i * Mk a k) : ℚ) : ℝ) with hf
  have hsum : ∀ i, Summable (f i) := fun i => summable_projMul ha3 _
  -- the projection of `C_U`
  have hproj : proj (CU a η h m U) = (η : ℚ) / (a : ℚ) ^ 10 *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), proj (Tc a P i * Mk a n) +
        bb a * q) := by
    rw [CU_eq_Cm a η h m _ hd, Cm_expand, proj_smul, proj_add, proj_smul, ← hP, ← hqdef,
      proj_sum]
    congr 2
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, proj_sum]
  -- `q σ = ∑_i ∑'_k f i k`
  have hσ : (q : ℝ) * ∑' k, ((proj (Mk a k) : ℚ) : ℝ) =
      ∑ i ∈ Finset.range (m + 1), ∑' k, f i k := by
    rw [← tsum_mul_left, ← Summable.tsum_finsetSum fun i _ => hsum i]
    refine tsum_congr fun k => ?_
    have h1 : (q : ℚ) * proj (Mk a k) = ∑ i ∈ Finset.range (m + 1), proj (Tc a P i * Mk a k) := by
      rw [hqdef, ← hA k, Am_eq_Tc, Finset.sum_mul, proj_sum]
    have h2 := congrArg (fun x : ℚ => (x : ℝ)) h1
    simp only [Rat.cast_mul, Rat.cast_sum] at h2
    exact h2
  -- the shift of the tail
  have hshift : ∀ i ∈ Finset.range (m + 1), ∑' k, f i k - ∑ n ∈ Finset.range (m + 1 - i), f i n =
      ∑' κ, f i (κ + (m + 1 - i)) := by
    intro i _
    have := (hsum i).sum_add_tsum_nat_add (m + 1 - i)
    rw [← this]; ring
  have hswap : ∑ i ∈ Finset.range (m + 1), ∑' κ, f i (κ + (m + 1 - i)) =
      ∑' κ, ∑ i ∈ Finset.range (m + 1), f i (κ + (m + 1 - i)) := by
    rw [Summable.tsum_finsetSum]
    intro i _
    exact (summable_nat_add_iff (m + 1 - i)).2 (hsum i)
  have hck : ∀ κ, ∑ i ∈ Finset.range (m + 1), f i (κ + (m + 1 - i)) =
      ((proj (ck a m P (m + 1 + κ)) : ℚ) : ℝ) := by
    intro κ
    unfold ck
    rw [proj_sum]
    push_cast
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mem_range] at hi
    have : m + 1 + κ - i = κ + (m + 1 - i) := by omega
    rw [this]; rfl
  have hsg : Summable (fun κ => ((proj (ck a m P (m + 1 + κ)) : ℚ) : ℝ)) := by
    simp only [← hck]
    exact summable_sum fun i _ => (summable_nat_add_iff (m + 1 - i)).2 (hsum i)
  refine ⟨hsg, ?_⟩
  have key : (q : ℝ) * (∑' k, ((proj (Mk a k) : ℚ) : ℝ)) -
      ∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n =
      ∑' κ, ((proj (ck a m P (m + 1 + κ)) : ℚ) : ℝ) := by
    rw [hσ, ← tsum_congr hck, ← hswap, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl hshift
  have hcast : ((proj (CU a η h m U) : ℚ) : ℝ) = (η : ℝ) / (a : ℝ) ^ 10 *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n +
        ((bb a : ℚ) : ℝ) * q) := by
    rw [hproj]
    push_cast
    simp only [hf]
  rw [rhoR_eq, hcast, ← key]
  ring

/-! The real-tail majorant (1). -/

theorem proj_zero' : proj (0 : Fld) = 0 := by simp [proj, coord_zero]

theorem natDegree_HuPoly (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) :
    (Hpoly a h (mm h) * uPoly x).natDegree ≤ mm h := by
  rw [← liftU_Uint]; exact Pdeg_le a h (mm h) 2 (by unfold mm; omega) (Uint x) (natDegree_Uint x)

/-- `c_k = 0` for `m < k ≤ m + h`. -/
theorem ck_vanish (ha : Odd a) (h : ℕ) (x : Fin 3 × Fin 20 → ℤ) {κ : ℕ} (hκ : κ < h) :
    ck a (mm h) (Hpoly a h (mm h) * uPoly x) (mm h + 1 + κ) = 0 := by
  rw [ck_eq ha _ (natDegree_HuPoly a h x) (by omega), eval_mul, eval_mul,
    eval_Hroot a h (mm h) (0 : Fin 2) (by omega) (by omega),
    eval_Hroot a h (mm h) (1 : Fin 2) (by omega) (by omega)]
  simp

theorem real_part (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ}
    {x : Fin 3 × Fin 20 → ℤ} (hx : x ∈ Sh a h) {c : ℤ × ℤ} (hc : IsForm a η h x c) :
    |(c.1 : ℝ) * rhoR a η + c.2| ≤ Rmaj a h (coordMax x) ∧
      |(c.1 : ℝ)| + |(c.2 : ℝ)| ≤ 2 * |(c.1 : ℝ)| + Rmaj a h (coordMax x) := by
  have hd := natDegree_HuPoly a h x
  have hAU : AU a h (mm h) (uPoly x) = Am a h (mm h) (uPoly x) := AU_eq_Am a h (mm h) _ hd
  have hA : ∀ k, proj (Am a h (mm h) (uPoly x) * Mk a k) =
      proj (Am a h (mm h) (uPoly x)) * proj (Mk a k) := by
    have := hA_of_mem hx; rwa [liftU_Uint] at this
  obtain ⟨hs, hid⟩ := tail_real ha3 η h (mm h) (uPoly x) hd hA
  obtain ⟨hc1, hc2⟩ := hc
  rw [hAU] at hc1
  set F : ℕ → ℝ := fun κ => ((proj (ck a (mm h) (Hpoly a h (mm h) * uPoly x) (mm h + 1 + κ)) :
    ℚ) : ℝ) with hF
  set S := ∑' κ, F κ with hSdef
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3
  have hV : (c.1 : ℝ) * rhoR a η + c.2 = (DD a h : ℝ) * ((η : ℝ) / (a : ℝ) ^ 10 * S) := by
    rw [← hid]
    have e1 := congrArg (fun y : ℚ => (y : ℝ)) hc1
    have e2 := congrArg (fun y : ℚ => (y : ℝ)) hc2
    push_cast at e1 e2
    rw [e1, e2]; ring
  -- the tail sum
  set K : ℝ := 120 * coordMax x * (9 / 4 : ℝ) ^ (2 * h) with hK
  set R0 : ℝ := (5 / (2 * a) : ℝ) ^ (5 * (h * (h + 1) / 2)) with hR0
  set z : ℝ := (2 : ℝ) ^ 14 / (a : ℝ) ^ 10 with hz
  have hz0 : 0 ≤ z := (zplus_pos a ha3).le
  have hz1 : z < 1 := zplus_lt_one ha3
  have hb := bb_pos ha3
  have hK0 : 0 ≤ K := by rw [hK]; have := coordMax_nonneg x; positivity
  have hR00 : 0 ≤ R0 := by rw [hR0]; positivity
  have hS : S = ∑' j, F (j + h) := by
    rw [hSdef, ← hs.sum_add_tsum_nat_add h, Finset.sum_eq_zero fun κ hκ => by
      simp only [hF]; rw [ck_vanish ha h x (Finset.mem_range.1 hκ), proj_zero']; simp, zero_add]
  have hFj : ∀ j, |F (j + h)| ≤ 2 * ((1 + bb a) * K * (R0 * z ^ (3 * h + 3))) * z ^ j := by
    intro j
    refine (abs_proj_le _).trans ?_
    have := tnorm_ck_le ha ha3 x (h := h) (k := mm h + 1 + (j + h)) (by omega)
    rw [show mm h + 1 + (j + h) - (2 * h + 2) = 3 * h + 3 + j by unfold mm; omega, pow_add] at this
    rw [← hK, ← hR0, ← hz] at this
    calc 2 * tnorm (ck a (mm h) (Hpoly a h (mm h) * uPoly x) (mm h + 1 + (j + h)))
        ≤ 2 * ((1 + bb a) * K * (R0 * (z ^ (3 * h + 3) * z ^ j))) := by linarith
      _ = _ := by ring
  have hg := (summable_geometric_of_lt_one hz0 hz1).mul_left
    (2 * ((1 + bb a) * K * (R0 * z ^ (3 * h + 3))))
  have hFs : Summable (fun j => |F (j + h)|) :=
    Summable.of_nonneg_of_le (fun j => abs_nonneg _) hFj hg
  have hSb : |S| ≤ 2 * ((1 + bb a) * K * (R0 * z ^ (3 * h + 3))) * (1 - z)⁻¹ := by
    rw [hS]
    calc |∑' j, F (j + h)| ≤ ∑' j, |F (j + h)| := by
          have hn := norm_tsum_le_tsum_norm (f := fun j => F (j + h))
            (by simp only [Real.norm_eq_abs]; exact hFs)
          simp only [Real.norm_eq_abs] at hn
          exact hn
      _ ≤ ∑' j, 2 * ((1 + bb a) * K * (R0 * z ^ (3 * h + 3))) * z ^ j :=
          Summable.tsum_le_tsum hFj hFs hg
      _ = _ := by rw [tsum_mul_left, tsum_geometric_of_lt_one hz0 hz1]
  have hη1 : |(η : ℝ)| = 1 := by rcases hη with rfl | rfl <;> simp
  have hbb : ((bb a : ℚ) : ℝ) = ((a : ℝ) / 2) ^ 10 := by unfold bb; push_cast; ring
  have hmain : |(c.1 : ℝ) * rhoR a η + c.2| ≤ Rmaj a h (coordMax x) := by
    rw [hV, abs_mul, abs_mul, abs_div, hη1, abs_pow, Nat.abs_cast, Nat.abs_cast]
    have hD : (0 : ℝ) ≤ (DD a h : ℝ) := by positivity
    have ha10 : (0 : ℝ) < (a : ℝ) ^ 10 := by positivity
    calc (DD a h : ℝ) * (1 / (a : ℝ) ^ 10 * |S|)
        ≤ (DD a h : ℝ) * (1 / (a : ℝ) ^ 10 *
          (2 * ((1 + bb a) * K * (R0 * z ^ (3 * h + 3))) * (1 - z)⁻¹)) := by gcongr
      _ = Rmaj a h (coordMax x) := by
          unfold Rmaj
          rw [hbb, hK, hR0, hz]
          ring
  refine ⟨hmain, ?_⟩
  have hρ := abs_rhoR_lt ha3 hη
  have h2 : |(c.2 : ℝ)| ≤ |(c.1 : ℝ) * rhoR a η + c.2| + |(c.1 : ℝ)| := by
    have e : (c.2 : ℝ) = ((c.1 : ℝ) * rhoR a η + c.2) - (c.1 : ℝ) * rhoR a η := by ring
    calc |(c.2 : ℝ)| = |((c.1 : ℝ) * rhoR a η + c.2) - (c.1 : ℝ) * rhoR a η| := by rw [← e]
      _ ≤ |(c.1 : ℝ) * rhoR a η + c.2| + |(c.1 : ℝ) * rhoR a η| := abs_sub _ _
      _ ≤ _ := by
        rw [abs_mul]
        have := abs_nonneg (c.1 : ℝ)
        nlinarith
  linarith

end Collatz.L3667
