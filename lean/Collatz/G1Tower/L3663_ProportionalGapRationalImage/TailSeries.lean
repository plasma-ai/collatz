/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/TailSeries.lean -- the tail
identity `q rho - pi(C_U) = eta a^(-10) sum_k pi(c_(m+1+k))` for an admissible
input `U`, with the regrouping of the double series.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Series

namespace Collatz.L3663

open Polynomial Collatz.L3650 Filter Topology

variable {a : ℕ}

theorem proj_sum {ι : Type*} (s : Finset ι) (f : ι → Fld) :
    proj (∑ i ∈ s, f i) = ∑ i ∈ s, proj (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [proj, coord_zero]
  | insert x s hx ih => rw [Finset.sum_insert hx, Finset.sum_insert hx, proj_add, ih]

/-- the `i`-th term `P_i r^{-i(i+1)/2}` -/
noncomputable def Tc (a : ℕ) (P : Fld[X]) (i : ℕ) : Fld := P.coeff i * rInvPow a (T1 i)

theorem Am_eq_Tc (a h m : ℕ) (U : Fld[X]) :
    Am a h m U = ∑ i ∈ Finset.range (m + 1), Tc a (Hpoly a h m * U) i := rfl

theorem Cm_expand (a : ℕ) (η : ℤ) (h m : ℕ) (U : Fld[X]) :
    Cm a η h m U = algebraMap ℚ Fld ((η : ℚ) / (a : ℚ) ^ 10) *
      (∑ i ∈ Finset.range (m + 1), Tc a (Hpoly a h m * U) i *
          ∑ n ∈ Finset.range (m + 1 - i), Mk a n +
        algebraMap ℚ Fld (bb a) * Am a h m U) := by
  unfold Cm
  congr 1
  unfold BU Mk Tc
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, mono_zero_exp]
  unfold T1
  ring

theorem norm_tsum_le_of {f : ℕ → ℚ_[2]} (hf : Summable f) {B : ℝ} (hB : 0 ≤ B)
    (h : ∀ n, ‖f n‖ ≤ B) : ‖∑' n, f n‖ ≤ B := by
  have := hf.hasSum.tendsto_sum_nat.norm
  exact le_of_tendsto' this fun n =>
    IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg hB fun i _ => h i

theorem norm_proj_le {N : ℤ} {x : Fld} (hx : x ∈ Wsub N) :
    ‖((proj x : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ ((3 - N) / 20) := by
  rw [Padic.eq_padicNorm]
  have := norm_le_of_B20 (proj_B20 hx)
  have h2 : ((padicNorm 2 (proj x) : ℚ) : ℝ) ≤ (((2 : ℚ) ^ ((3 - N) / 20) : ℚ) : ℝ) := by
    exact_mod_cast this
  simpa using h2


theorem T1_mono {i m : ℕ} (hi : i ≤ m) : T1 i ≤ T1 m := by
  unfold T1
  exact Nat.div_le_div_right (Nat.mul_le_mul hi (by omega))

theorem Pcoeff_W (ha : Odd a) (h m : ℕ) (U : ℤ[X][X]) (i : ℕ) :
    (Hpoly a h m * liftU U).coeff i ∈ Wsub (-Wsum h m) := by
  rw [coeff_mul]
  refine sum_mem fun x _ => ?_
  have h1 := Hcoeff_W ha h m x.1
  have h2 : (liftU U).coeff x.2 ∈ Wsub 0 := by
    unfold liftU
    rw [coeff_map]
    exact aeval_tt_W _
  have hle : -Wsum h m ≤ -(52 * (h : ℤ) * m + 26 * h ^ 2 + 596 * h) +
      (x.1 : ℤ) * (26 * ((m : ℤ) + 1) + 275) := by
    unfold Wsum; nlinarith [Nat.zero_le x.1, Nat.zero_le m]
  have := Wsub_mul (Wsub_anti hle h1) h2
  rwa [add_zero] at this

theorem Tc_W (ha : Odd a) (h m : ℕ) (U : ℤ[X][X]) {i : ℕ} (hi : i ≤ m) :
    Tc a (Hpoly a h m * liftU U) i ∈ Wsub (-Wsum h m - 26 * (T1 m : ℤ)) := by
  unfold Tc
  have := Wsub_mul (Pcoeff_W ha h m U i) (rInvPow_W ha (T1 i))
  refine Wsub_anti ?_ this
  have : (T1 i : ℤ) ≤ T1 m := by exact_mod_cast T1_mono hi
  linarith

theorem norm_f_le {N : ℤ} {k : ℕ} {x : Fld} (hx : x ∈ Wsub (N + (13 * (k : ℤ) ^ 2 + 262 * k - 200))) :
    ‖((proj x : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ ((203 - N) / 20) * (1 / 2) ^ k := by
  refine (norm_proj_le hx).trans ?_
  have h1 : (3 - (N + (13 * (k : ℤ) ^ 2 + 262 * k - 200))) / 20 ≤ (203 - N) / 20 - k := by
    have : (0 : ℤ) ≤ 13 * (k : ℤ) ^ 2 + 242 * k := by positivity
    omega
  calc (2 : ℝ) ^ ((3 - (N + (13 * (k : ℤ) ^ 2 + 262 * k - 200))) / 20)
      ≤ (2 : ℝ) ^ ((203 - N) / 20 - k) := zpow_le_zpow_right₀ (by norm_num) h1
    _ = _ := by
      rw [zpow_sub₀ (by norm_num), zpow_natCast, div_eq_mul_inv, one_div, inv_pow]

theorem summable_f (ha : Odd a) (h m : ℕ) (U : ℤ[X][X]) {i : ℕ} (hi : i ≤ m) :
    Summable (fun k => ((proj (Tc a (Hpoly a h m * liftU U) i * Mk a k) : ℚ) : ℚ_[2])) := by
  refine Summable.of_norm_bounded
    (g := fun k => (2 : ℝ) ^ ((203 - (-Wsum h m - 26 * (T1 m : ℤ))) / 20) * (1 / 2) ^ k)
    (summable_geometric_two.mul_left _) fun k => ?_
  exact norm_f_le (Wsub_mul (Tc_W ha h m U hi) (Mk_ord ha k))

theorem proj_one : proj (1 : Fld) = 1 := by
  rw [← mono_one, proj_mono]; simp [projWeight]

theorem proj_alg (c : ℚ) : proj (algebraMap ℚ Fld c) = c := by
  have := proj_smul c 1
  rw [mul_one, proj_one, mul_one] at this
  exact this


theorem tail_identity (ha : Odd a) (η : ℤ) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m)
    (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) (q : ℚ)
    (hq : AU a h m (liftU U) = algebraMap ℚ Fld q) :
    Summable (fun κ => ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2])) ∧
    (q : ℚ_[2]) * rho a η - ((proj (CU a η h m (liftU U)) : ℚ) : ℚ_[2]) =
      (η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
        ∑' κ, ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2]) := by
  have hd := Pdeg_le a h m ℓ hm U hU
  set P := Hpoly a h m * liftU U with hP
  have hAm : Am a h m (liftU U) = algebraMap ℚ Fld q := by
    rw [← AU_eq_Am a h m _ hd]; exact hq
  set f : ℕ → ℕ → ℚ_[2] := fun i k => ((proj (Tc a P i * Mk a k) : ℚ) : ℚ_[2]) with hf
  have hsum : ∀ i ∈ Finset.range (m + 1), Summable (f i) := fun i hi =>
    summable_f ha h m U (by rw [Finset.mem_range] at hi; omega)
  -- the projection of `C_U`
  have hproj : proj (CU a η h m (liftU U)) = (η : ℚ) / (a : ℚ) ^ 10 *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), proj (Tc a P i * Mk a n) +
        bb a * q) := by
    rw [CU_eq_Cm a η h m _ hd, Cm_expand, proj_smul, proj_add, proj_smul, ← hP, hAm, proj_alg,
      proj_sum]
    congr 2
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, proj_sum]
  obtain ⟨hsν, hρ⟩ := rho_formula ha (η := η)
  -- `q σ = ∑_i ∑'_k f i k`
  have hσ : (q : ℚ_[2]) * ∑' k, ((proj (Mk a k) : ℚ) : ℚ_[2]) =
      ∑ i ∈ Finset.range (m + 1), ∑' k, f i k := by
    rw [← tsum_mul_left, ← Summable.tsum_finsetSum hsum]
    refine tsum_congr fun k => ?_
    have h1 : (q : ℚ) * proj (Mk a k) = ∑ i ∈ Finset.range (m + 1), proj (Tc a P i * Mk a k) := by
      rw [← proj_smul, ← hAm, Am_eq_Tc, Finset.sum_mul, proj_sum]
    have h2 := congrArg (fun x : ℚ => (x : ℚ_[2])) h1
    simp only [Rat.cast_mul, Rat.cast_sum] at h2
    exact h2
  -- the shift of the tail
  have hshift : ∀ i ∈ Finset.range (m + 1), ∑' k, f i k - ∑ n ∈ Finset.range (m + 1 - i), f i n =
      ∑' κ, f i (κ + (m + 1 - i)) := by
    intro i hi
    have := (hsum i hi).sum_add_tsum_nat_add (m + 1 - i)
    rw [← this]; ring
  have hswap : ∑ i ∈ Finset.range (m + 1), ∑' κ, f i (κ + (m + 1 - i)) =
      ∑' κ, ∑ i ∈ Finset.range (m + 1), f i (κ + (m + 1 - i)) := by
    rw [Summable.tsum_finsetSum]
    intro i hi
    exact (summable_nat_add_iff (m + 1 - i)).2 (hsum i hi)
  have hck : ∀ κ, ∑ i ∈ Finset.range (m + 1), f i (κ + (m + 1 - i)) =
      ((proj (ck a m P (m + 1 + κ)) : ℚ) : ℚ_[2]) := by
    intro κ
    unfold ck
    rw [proj_sum]
    push_cast
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mem_range] at hi
    have : m + 1 + κ - i = κ + (m + 1 - i) := by omega
    rw [this]; rfl
  have hsg : Summable (fun κ => ((proj (ck a m P (m + 1 + κ)) : ℚ) : ℚ_[2])) := by
    simp only [← hck]
    exact summable_sum fun i hi => (summable_nat_add_iff (m + 1 - i)).2 (hsum i hi)
  refine ⟨hsg, ?_⟩
  have key : (q : ℚ_[2]) * (∑' k, ((proj (Mk a k) : ℚ) : ℚ_[2])) -
      ∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n =
      ∑' κ, ((proj (ck a m P (m + 1 + κ)) : ℚ) : ℚ_[2]) := by
    rw [hσ, ← tsum_congr hck, ← hswap, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl hshift
  have hcast : ((proj (CU a η h m (liftU U)) : ℚ) : ℚ_[2]) = (η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), f i n +
        ((bb a : ℚ) : ℚ_[2]) * q) := by
    rw [hproj]
    push_cast
    simp only [hf]
    ring
  rw [hρ, hcast, ← key]
  ring

end Collatz.L3663
