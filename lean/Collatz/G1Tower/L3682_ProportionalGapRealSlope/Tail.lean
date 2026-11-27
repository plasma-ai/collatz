/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Tail.lean -- the real tail majorant
with the one-norm of the input and free moduli `r_+`, `z_+`: the proof of claim
L3667's majorant (1) with the input norm `‖u‖_1` in place of the largest coordinate.
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Bank

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

variable {a : ℕ}

theorem oneNorm_nonneg (x : Fin 3 × Fin 20 → ℤ) : 0 ≤ oneNorm x :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem abs_le_oneNorm (x : Fin 3 × Fin 20 → ℤ) (p : Fin 3 × Fin 20) : |(x p : ℝ)| ≤ oneNorm x :=
  Finset.single_le_sum (f := fun p => |(x p : ℝ)|) (fun _ _ => abs_nonneg _) (Finset.mem_univ p)

theorem tnorm_Ueval_le1 (x : Fin 3 × Fin 20 → ℤ) {v : Fld} (hv : 1 ≤ tnorm v) :
    tnorm ((uPoly x).eval v) ≤ 2 * oneNorm x * tnorm v ^ 2 := by
  unfold uPoly
  rw [eval_finsetSum]
  refine (tnorm_sum_le _ _).trans ?_
  have hterm : ∀ p : Fin 3 × Fin 20, tnorm (eval v (C ((x p : Fld) * tt ^ (p.2 : ℕ)) *
      X ^ (p.1 : ℕ))) ≤ |(x p : ℝ)| * (2 * tnorm v ^ 2) := by
    intro p
    simp only [eval_mul, eval_C, eval_pow, eval_X]
    rw [← map_intCast (algebraMap ℚ Fld), mul_assoc]
    refine (tnorm_smul_le _ _).trans ?_
    have h1 : tnorm (tt ^ (p.2 : ℕ) * v ^ (p.1 : ℕ)) ≤ 2 * tnorm v ^ 2 := by
      refine (tnorm_mul_le _ _).trans ?_
      rw [tnorm_tt_pow]
      have := tv_pow_le_two (n := p.2) (by have := p.2.isLt; omega)
      have h2 : tnorm (v ^ (p.1 : ℕ)) ≤ tnorm v ^ 2 :=
        (tnorm_pow_le _ _).trans (pow_le_pow_right₀ hv (by have := p.1.isLt; omega))
      exact mul_le_mul this h2 (tnorm_nonneg _) (by norm_num)
    push_cast
    exact mul_le_mul_of_nonneg_left h1 (abs_nonneg _)
  refine (Finset.sum_le_sum fun p _ => hterm p).trans (le_of_eq ?_)
  rw [← Finset.sum_mul]
  unfold oneNorm
  ring

/-- The bound on the tail coefficient `c_k` for `k ≥ m + h + 1`, with free moduli
`r_+`, `z_+`. -/
theorem tnorm_ck_le' (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (x : Fin 3 × Fin 20 → ℤ) {k : ℕ}
    (hk : mm h + h + 1 ≤ k) {rP zP : ℝ} (hr : tnorm (rr a) ≤ rP) (hr1 : rP ≤ 1)
    (hz : ∀ s, tnorm (zSrc a s) ≤ zP) :
    tnorm (ck a (mm h) (Hpoly a h (mm h) * uPoly x) k) ≤
      (1 + bb a) * (2 * oneNorm x * (9 / 4 : ℝ) ^ (2 * h)) *
        (rP ^ (5 * (h * (h + 1) / 2)) * zP ^ (k - (2 * h + 2))) := by
  have hd : (Hpoly a h (mm h) * uPoly x).natDegree ≤ mm h := by
    rw [← liftU_Uint]; exact Pdeg_le a h (mm h) 2 (by unfold mm; omega) (Uint x) (natDegree_Uint x)
  rw [ck_eq ha _ hd (by omega), mono_zero_exp]
  set K : ℝ := 2 * oneNorm x * (9 / 4 : ℝ) ^ (2 * h) with hK
  set Z : ℝ := rP ^ (5 * (h * (h + 1) / 2)) * zP ^ (k - (2 * h + 2)) with hZ
  have hB := oneNorm_nonneg x
  have hrP0 : 0 ≤ rP := (tnorm_nonneg _).trans hr
  have hzP0 : 0 ≤ zP := (tnorm_nonneg _).trans (hz 0)
  have key : ∀ s : Fin 2, tnorm (thetaCoeff a s k *
      (Hpoly a h (mm h) * uPoly x).eval (rootVal a k s)) ≤ K * Z := by
    intro s
    have hv1 := one_le_tnorm_rootVal ha3 k s
    have hH := tnorm_Heval_le ha3 h (mm h) hk s
    have hU := tnorm_Ueval_le1 x hv1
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
      have h1 : tnorm (rr a ^ N) ≤ rP ^ (5 * (h * (h + 1) / 2)) :=
        (tnorm_pow_le _ _).trans ((pow_le_pow_left₀ (tnorm_nonneg _) hr N).trans
          (pow_le_pow_of_le_one hrP0 hr1 hN0))
      have h2 : tnorm (zSrc a s ^ (k - (2 * h + 2))) ≤ zP ^ (k - (2 * h + 2)) :=
        (tnorm_pow_le _ _).trans (pow_le_pow_left₀ (tnorm_nonneg _) (hz s) _)
      exact mul_le_mul h1 h2 (tnorm_nonneg _) (by positivity)
    set V := tnorm (rootVal a k s)
    have hV0 : 0 ≤ V := tnorm_nonneg _
    rw [eval_mul]
    calc tnorm (thetaCoeff a s k * ((Hpoly a h (mm h)).eval (rootVal a k s) *
          (uPoly x).eval (rootVal a k s)))
        ≤ tnorm (thetaCoeff a s k) * (tnorm ((Hpoly a h (mm h)).eval (rootVal a k s)) *
          tnorm ((uPoly x).eval (rootVal a k s))) :=
          (tnorm_mul_le _ _).trans (mul_le_mul_of_nonneg_left (tnorm_mul_le _ _) (tnorm_nonneg _))
      _ ≤ tnorm (thetaCoeff a s k) * ((9 / 4 * V) ^ (2 * h) * (2 * oneNorm x * V ^ 2)) :=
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

/-- The real value bound with free moduli. -/
theorem value_real (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ}
    {x : Fin 3 × Fin 20 → ℤ} (hx : x ∈ Sh a h) {c : ℤ × ℤ} (hc : IsForm a η h x c)
    {rP zP : ℝ} (hr : tnorm (rr a) ≤ rP) (hr1 : rP ≤ 1) (hz : ∀ s, tnorm (zSrc a s) ≤ zP)
    (hz1 : zP < 1) :
    |(c.1 : ℝ) * rhoR a η + c.2| ≤ (DD a h : ℝ) * (1 / (a : ℝ) ^ 10 *
      (2 * ((1 + bb a) * (2 * oneNorm x * (9 / 4 : ℝ) ^ (2 * h)) *
        (rP ^ (5 * (h * (h + 1) / 2)) * zP ^ (3 * h + 3))) * (1 - zP)⁻¹)) := by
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
  set K : ℝ := 2 * oneNorm x * (9 / 4 : ℝ) ^ (2 * h) with hK
  set R0 : ℝ := rP ^ (5 * (h * (h + 1) / 2)) with hR0
  have hrP0 : 0 ≤ rP := (tnorm_nonneg _).trans hr
  have hz0 : 0 ≤ zP := (tnorm_nonneg _).trans (hz 0)
  have hb := bb_pos ha3
  have hK0 : 0 ≤ K := by rw [hK]; have := oneNorm_nonneg x; positivity
  have hR00 : 0 ≤ R0 := by rw [hR0]; positivity
  have hS : S = ∑' j, F (j + h) := by
    rw [hSdef, ← hs.sum_add_tsum_nat_add h, Finset.sum_eq_zero fun κ hκ => by
      simp only [hF]; rw [ck_vanish ha h x (Finset.mem_range.1 hκ), proj_zero']; simp, zero_add]
  have hFj : ∀ j, |F (j + h)| ≤ 2 * ((1 + bb a) * K * (R0 * zP ^ (3 * h + 3))) * zP ^ j := by
    intro j
    refine (abs_proj_le _).trans ?_
    have := tnorm_ck_le' ha ha3 x (h := h) (k := mm h + 1 + (j + h)) (by omega) hr hr1 hz
    rw [show mm h + 1 + (j + h) - (2 * h + 2) = 3 * h + 3 + j by unfold mm; omega, pow_add] at this
    rw [← hK, ← hR0] at this
    calc 2 * tnorm (ck a (mm h) (Hpoly a h (mm h) * uPoly x) (mm h + 1 + (j + h)))
        ≤ 2 * ((1 + bb a) * K * (R0 * (zP ^ (3 * h + 3) * zP ^ j))) := by linarith
      _ = _ := by ring
  have hg := (summable_geometric_of_lt_one hz0 hz1).mul_left
    (2 * ((1 + bb a) * K * (R0 * zP ^ (3 * h + 3))))
  have hFs : Summable (fun j => |F (j + h)|) :=
    Summable.of_nonneg_of_le (fun j => abs_nonneg _) hFj hg
  have hSb : |S| ≤ 2 * ((1 + bb a) * K * (R0 * zP ^ (3 * h + 3))) * (1 - zP)⁻¹ := by
    rw [hS]
    calc |∑' j, F (j + h)| ≤ ∑' j, |F (j + h)| := by
          have hn := norm_tsum_le_tsum_norm (f := fun j => F (j + h))
            (by simp only [Real.norm_eq_abs]; exact hFs)
          simp only [Real.norm_eq_abs] at hn
          exact hn
      _ ≤ ∑' j, 2 * ((1 + bb a) * K * (R0 * zP ^ (3 * h + 3))) * zP ^ j :=
          Summable.tsum_le_tsum hFj hFs hg
      _ = _ := by rw [tsum_mul_left, tsum_geometric_of_lt_one hz0 hz1]
  have hη1 : |(η : ℝ)| = 1 := by rcases hη with rfl | rfl <;> simp
  rw [hV, abs_mul, abs_mul, abs_div, hη1, abs_pow, Nat.abs_cast, Nat.abs_cast]
  have hD : (0 : ℝ) ≤ (DD a h : ℝ) := by positivity
  have ha10 : (0 : ℝ) < (a : ℝ) ^ 10 := by positivity
  gcongr

end Collatz.L3682
