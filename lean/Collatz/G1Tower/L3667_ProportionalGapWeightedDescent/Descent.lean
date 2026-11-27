/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Descent.lean -- the five
descent equations of claim L3667: the lattice `S_h`, the integer forms `Q_U` and
their dyadic value.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Statement
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Rank

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

theorem T0_add_ten (n : ℕ) : T0 (n + 10) = T0 n + 10 * n + 45 := by
  unfold T0
  rcases Nat.eq_zero_or_pos n with h0 | h0
  · subst h0; norm_num
  · obtain ⟨s, rfl⟩ : ∃ s, n = s + 1 := ⟨n - 1, by omega⟩
    have h2 : (s + 1 + 10) * (s + 1 + 10 - 1) = (s + 1) * (s + 1 - 1) +
        2 * (10 * (s + 1) + 45) := by
      simp only [Nat.add_sub_cancel]
      have : s + 1 + 10 - 1 = s + 10 := by omega
      rw [this]; ring
    rw [h2]; omega

/-- the exponent residues of the source terms lie in `E` -/
theorem res_mem (k : ℕ) :
    (26 * T0 k + 295 * k) % 20 = 0 ∨ (26 * T0 k + 295 * k) % 20 = 3 ∨
    (26 * T0 k + 295 * k) % 20 = 8 ∨ (26 * T0 k + 295 * k) % 20 = 11 ∨
    (26 * T0 k + 295 * k) % 20 = 15 ∨ (26 * T0 k + 295 * k) % 20 = 16 := by
  have key : ∀ q r : ℕ, (26 * T0 (r + 10 * q) + 295 * (r + 10 * q)) % 20 =
      (26 * T0 r + 295 * r) % 20 := by
    intro q r
    induction q with
    | zero => simp
    | succ q ih =>
      have : r + 10 * (q + 1) = (r + 10 * q) + 10 := by ring
      rw [this, T0_add_ten]
      omega
  have hk : k = k % 10 + 10 * (k / 10) := by omega
  rw [hk, key (k / 10) (k % 10)]
  have hr := Nat.mod_lt k (show 0 < 10 by norm_num)
  generalize k % 10 = r at hr ⊢
  interval_cases r <;> simp [T0]

theorem proj_mul_mono {A : Fld}
    (hA : ∀ e ∈ ({3, 8, 11, 15, 16} : Finset ℕ), proj (A * tt ^ e) = proj (tt ^ e) * proj A)
    (c : ℚ) (n : ℤ) (hn : n % 20 = 0 ∨ n % 20 = 3 ∨ n % 20 = 8 ∨ n % 20 = 11 ∨ n % 20 = 15 ∨
      n % 20 = 16) :
    proj (A * mono c n) = proj A * proj (mono c n) := by
  obtain ⟨e, he⟩ : ∃ e : ℕ, n % 20 = e := ⟨(n % 20).toNat, by omega⟩
  have hn' : n = (e : ℤ) + 20 * (n / 20) := by omega
  have hm : mono c n = algebraMap ℚ Fld (c * 2 ^ (n / 20)) * tt ^ e := by
    conv_lhs => rw [hn', mono_shift]
    unfold mono
    rw [zpow_natCast]
  rw [hm, ← mul_assoc, mul_comm A, mul_assoc, proj_smul, proj_smul]
  have h3 : e = 0 ∨ e = 3 ∨ e = 8 ∨ e = 11 ∨ e = 15 ∨ e = 16 := by omega
  rcases h3 with rfl | rfl | rfl | rfl | rfl | rfl
  · simp [proj_one]; ring
  all_goals
    rw [hA _ (by simp)]; ring

theorem proj_mul_theta {A : Fld}
    (hA : ∀ e ∈ ({3, 8, 11, 15, 16} : Finset ℕ), proj (A * tt ^ e) = proj (tt ^ e) * proj A)
    (a : ℕ) (s : Fin 2) (k : ℕ) :
    proj (A * thetaCoeff a s k) = proj A * proj (thetaCoeff a s k) := by
  have hres := res_mem k
  have hres' : ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) % 20 = 0 ∨
      ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) % 20 = 3 ∨
      ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) % 20 = 8 ∨
      ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) % 20 = 11 ∨
      ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) % 20 = 15 ∨
      ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) % 20 = 16 := by
    have e : (26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) = 26 * T0 k + 295 * k := rfl
    rw [e]; omega
  fin_cases s
  · show proj (A * thetaCoeff a 0 k) = proj A * proj (thetaCoeff a 0 k)
    rw [thetaCoeff_zero']
    exact proj_mul_mono hA _ _ (by
      have e : ((26 * T0 k + 295 * k : ℕ) : ℤ) = ((26 * (k * (k - 1) / 2 : ℕ) + 295 * k : ℕ) : ℤ) :=
        rfl
      rw [e]; exact hres')
  · show proj (A * thetaCoeff a 1 k) = proj A * proj (thetaCoeff a 1 k)
    rw [thetaCoeff_one]
    exact proj_mul_mono hA _ _ hres'

theorem proj_mul_Mk {A : Fld}
    (hA : ∀ e ∈ ({3, 8, 11, 15, 16} : Finset ℕ), proj (A * tt ^ e) = proj (tt ^ e) * proj A)
    (a k : ℕ) : proj (A * Mk a k) = proj A * proj (Mk a k) := by
  unfold Mk
  have h0 := proj_mul_theta hA a 0 k
  have h1 := proj_mul_theta hA a 1 k
  have h2 : proj (A * (mono (bb a) 0 * thetaCoeff a 1 k)) =
      proj A * proj (mono (bb a) 0 * thetaCoeff a 1 k) := by
    rw [mono_zero_exp, ← mul_assoc, mul_comm A, mul_assoc, proj_smul, proj_smul, h1]; ring
  rw [mul_sub, proj_sub, proj_sub, h0, h2]; ring

theorem tail_identity' {a : ℕ} (ha : Odd a) (η : ℤ) {h : ℕ} (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ)
    (hA : ∀ k, proj (Am a h m (liftU U) * Mk a k) = proj (Am a h m (liftU U)) * proj (Mk a k)) :
    Summable (fun κ => ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2])) ∧
    ((proj (Am a h m (liftU U)) : ℚ) : ℚ_[2]) * rho a η - ((proj (CU a η h m (liftU U)) : ℚ) : ℚ_[2]) =
      (η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
        ∑' κ, ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2]) := by
  have hd := Pdeg_le a h m ℓ hm U hU
  set P := Hpoly a h m * liftU U with hP
  set q : ℚ := proj (Am a h m (liftU U)) with hqdef
  set f : ℕ → ℕ → ℚ_[2] := fun i k => ((proj (Tc a P i * Mk a k) : ℚ) : ℚ_[2]) with hf
  have hsum : ∀ i ∈ Finset.range (m + 1), Summable (f i) := fun i hi =>
    summable_f ha h m U (by rw [Finset.mem_range] at hi; omega)
  -- the projection of `C_U`
  have hproj : proj (CU a η h m (liftU U)) = (η : ℚ) / (a : ℚ) ^ 10 *
      (∑ i ∈ Finset.range (m + 1), ∑ n ∈ Finset.range (m + 1 - i), proj (Tc a P i * Mk a n) +
        bb a * q) := by
    rw [CU_eq_Cm a η h m _ hd, Cm_expand, proj_smul, proj_add, proj_smul, ← hP, ← hqdef,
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
      rw [hqdef, ← hA k, Am_eq_Tc, Finset.sum_mul, proj_sum]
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



theorem DD_eq (a h : ℕ) : DD a h = denomD a h 2 (mm h) := by
  unfold DD denomD
  congr 1
  · congr 1
    unfold dd dExp mm
    congr 2
    push_cast; ring
  · congr 1
    unfold b0Exp mm
    have e1 : ((4 * h + 4) * (4 * h + 4 + 21) / 2 : ℕ) = 8 * h ^ 2 + 58 * h + 50 := by
      apply Nat.div_eq_of_eq_mul_left (by norm_num); ring
    rw [e1]
    have : (max 0 (((8 * h ^ 2 + 58 * h + 50 : ℕ) : ℤ) + 10 - 2 * h * ((4 * h + 4 : ℕ) + 11))) =
        ((28 * h + 60 : ℕ) : ℤ) := by
      rw [max_eq_right] <;> push_cast <;> nlinarith
    rw [this]; simp only [Int.toNat_natCast]

theorem KK_eq (h : ℕ) : KK h = lowerVal h 2 (mm h) := by
  unfold KK lowerVal mm
  have e : dExp h 2 (4 * h + 4) = dd h := by
    unfold dd dExp
    congr 2
    push_cast; ring
  rw [e]
  congr 1
  congr 1
  push_cast; ring

/-- the integral input with the coordinates `x` -/
noncomputable def Uint (x : Fin 3 × Fin 20 → ℤ) : ℤ[X][X] :=
  ∑ p : Fin 3 × Fin 20, C (C (x p) * X ^ (p.2 : ℕ)) * X ^ (p.1 : ℕ)

theorem liftU_Uint (x : Fin 3 × Fin 20 → ℤ) : liftU (Uint x) = uPoly x := by
  unfold liftU Uint uPoly
  rw [Polynomial.map_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  simp [Polynomial.map_mul]

theorem natDegree_Uint (x : Fin 3 × Fin 20 → ℤ) : (Uint x).natDegree ≤ 2 := by
  unfold Uint
  refine natDegree_sum_le_of_forall_le _ _ fun p _ => ?_
  refine (natDegree_C_mul_X_pow_le _ _).trans ?_
  have := p.1.isLt
  omega

theorem hA_of_mem {a h : ℕ} {x : Fin 3 × Fin 20 → ℤ} (hx : x ∈ Sh a h) (k : ℕ) :
    proj (Am a h (mm h) (liftU (Uint x)) * Mk a k) =
      proj (Am a h (mm h) (liftU (Uint x))) * proj (Mk a k) := by
  have hd := Pdeg_le a h (mm h) 2 (by unfold mm; omega) (Uint x) (natDegree_Uint x)
  have hAU : AU a h (mm h) (liftU (Uint x)) = Am a h (mm h) (liftU (Uint x)) :=
    AU_eq_Am a h (mm h) _ hd
  refine proj_mul_Mk (fun e he => ?_) a k
  have := hx e he
  unfold descentEq at this
  rwa [← liftU_Uint, hAU] at this

theorem value_bound {a : ℕ} (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    {x : Fin 3 × Fin 20 → ℤ} (hx : x ∈ Sh a h) {c : ℤ × ℤ} (hc : IsForm a η h x c) :
    ‖(c.1 : ℚ_[2]) * Collatz.L3650.rho a η + (c.2 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(KK h)) := by
  have hm : 2 * h + 2 ≤ mm h := by unfold mm; omega
  have hd := Pdeg_le a h (mm h) 2 hm (Uint x) (natDegree_Uint x)
  have hAU : AU a h (mm h) (liftU (Uint x)) = Am a h (mm h) (liftU (Uint x)) :=
    AU_eq_Am a h (mm h) _ hd
  obtain ⟨hs, hid⟩ := tail_identity' ha η 2 (mm h) hm (Uint x) (natDegree_Uint x) (hA_of_mem hx)
  obtain ⟨hc1, hc2⟩ := hc
  rw [← liftU_Uint] at hc1 hc2
  rw [hAU] at hc1
  have hV : (c.1 : ℚ_[2]) * rho a η + (c.2 : ℚ_[2]) =
      ((denomD a h 2 (mm h) : ℕ) : ℚ_[2]) * ((η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
        ∑' κ, ((proj (ck a (mm h) (Hpoly a h (mm h) * liftU (Uint x)) (mm h + 1 + κ)) : ℚ) :
          ℚ_[2])) := by
    rw [← hid]
    have e1 : (c.1 : ℚ_[2]) = ((denomD a h 2 (mm h) : ℕ) : ℚ_[2]) *
        ((proj (Am a h (mm h) (liftU (Uint x))) : ℚ) : ℚ_[2]) := by
      have h1 : (c.1 : ℚ) = (denomD a h 2 (mm h) : ℕ) *
          proj (Am a h (mm h) (liftU (Uint x))) := by rw [hc1, DD_eq]
      have := congrArg (fun y : ℚ => (y : ℚ_[2])) h1
      simpa using this
    have e2 : (c.2 : ℚ_[2]) = -(((denomD a h 2 (mm h) : ℕ) : ℚ_[2]) *
        ((proj (CU a η h (mm h) (liftU (Uint x))) : ℚ) : ℚ_[2])) := by
      have h1 : (c.2 : ℚ) = -((denomD a h 2 (mm h) : ℕ) : ℚ) *
          proj (CU a η h (mm h) (liftU (Uint x))) := by rw [hc2, DD_eq]
      have := congrArg (fun y : ℚ => (y : ℚ_[2])) h1
      simpa using this
    rw [e1, e2]; ring
  rw [hV, norm_mul, norm_denomD ha, norm_mul, norm_mul, norm_eta hη, norm_inv, norm_pow,
    norm_odd ha, one_pow, inv_one, one_mul, one_mul]
  have hB : ‖∑' κ, ((proj (ck a (mm h) (Hpoly a h (mm h) * liftU (Uint x)) (mm h + 1 + κ)) : ℚ) :
      ℚ_[2])‖ ≤ (2 : ℝ) ^ ((3 - nTail (2 * h + 2) (mm h + h + 1)) / 20) := by
    refine norm_tsum_le_of hs (by positivity) fun κ => ?_
    by_cases hκ : κ < h
    · rw [ck_eq ha _ hd (by omega), eval_mul, eval_mul,
        eval_Hroot a h (mm h) (0 : Fin 2) (by omega) (by omega),
        eval_Hroot a h (mm h) (1 : Fin 2) (by omega) (by omega)]
      simp [proj, coord_zero]
      positivity
    · have hW := ck_W ha hh 2 (mm h) hm (Uint x) (natDegree_Uint x) (k := mm h + 1 + κ)
        (by omega)
      have hmono : nTail (2 * h + 2) (mm h + h + 1) ≤ nTail (2 * h + 2) (mm h + 1 + κ) :=
        nTail_mono (by omega) (by omega)
      exact norm_proj_le (Wsub_anti hmono hW)
  calc (2⁻¹ : ℝ) ^ (dExp h 2 (mm h)) * ‖∑' κ, ((proj (ck a (mm h) (Hpoly a h (mm h) *
          liftU (Uint x)) (mm h + 1 + κ)) : ℚ) : ℚ_[2])‖
      ≤ (2⁻¹ : ℝ) ^ (dExp h 2 (mm h)) * (2 : ℝ) ^ ((3 - nTail (2 * h + 2) (mm h + h + 1)) / 20) := by
        gcongr
    _ = (2 : ℝ) ^ (-(KK h)) := by
      rw [KK_eq, lowerVal_eq, inv_pow, ← zpow_natCast, ← zpow_neg, ← zpow_add₀ (by norm_num)]
      exact congrArg (fun e : ℤ => (2 : ℝ) ^ e) (by ring)

theorem coord_int_row {a : ℕ} (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (e j ρ : ℕ) (hj : j ≤ 2) (hρ : ρ < 20) :
    (denomD a h 2 (mm h) : ℚ) * coord (tt ^ e * Aj a h (mm h) j) ρ ∈ ZQ := by
  obtain ⟨c, hc, hv⟩ := ratVec_row_coord a η h (mm h) 2 j e hj (by unfold mm; omega) ρ hρ
  obtain ⟨z, hz⟩ := entry_int ha hη hh 2 (mm h) (by unfold mm; omega) e j hj c hc
  rw [hv] at hz
  exact mem_ZQ.2 ⟨z, hz.symm⟩

theorem projA_int_row {a : ℕ} (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (e j : ℕ) (hj : j ≤ 2) :
    (denomD a h 2 (mm h) : ℚ) * proj (tt ^ e * Aj a h (mm h) j) ∈ ZQ := by
  unfold proj
  rw [Finset.mul_sum]
  refine sum_mem fun i hi => ?_
  have hw : projWeight i ∈ ZQ := by
    unfold projWeight
    split_ifs
    · exact one_mem _
    · exact mem_ZQ.2 ⟨2, by norm_num⟩
    · exact zero_mem _
  have := mul_mem hw (coord_int_row ha hη hh e j i hj (Finset.mem_range.1 hi))
  convert this using 1; ring

theorem uPoly_eq (x : Fin 3 × Fin 20 → ℤ) :
    uPoly x = ∑ p : Fin 3 × Fin 20, C (x p : Fld) * rowU (p.2 : ℕ) (p.1 : ℕ) := by
  unfold uPoly rowU
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [C_mul]; ring

theorem form_exists {a : ℕ} (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (x : Fin 3 × Fin 20 → ℤ) : ∃ c : ℤ × ℤ, IsForm a η h x c := by
  have hm : 2 * h + 2 ≤ mm h := by unfold mm; omega
  have hd := Pdeg_le a h (mm h) 2 hm (Uint x) (natDegree_Uint x)
  have hAU : AU a h (mm h) (uPoly x) = Am a h (mm h) (uPoly x) := by
    rw [← liftU_Uint]; exact AU_eq_Am a h (mm h) _ hd
  have hCU : CU a η h (mm h) (uPoly x) = Cm a η h (mm h) (uPoly x) := by
    rw [← liftU_Uint]; exact CU_eq_Cm a η h (mm h) _ hd
  have hj : ∀ p : Fin 3 × Fin 20, (p.1 : ℕ) ≤ 2 := fun p => by have := p.1.isLt; omega
  have hA : (DD a h : ℚ) * proj (AU a h (mm h) (uPoly x)) ∈ ZQ := by
    rw [hAU, uPoly_eq, Am_sum, proj_sum, Finset.mul_sum]
    refine sum_mem fun p _ => ?_
    rw [Am_Cmul, AmRow, ← map_intCast (algebraMap ℚ Fld), proj_smul, DD_eq]
    have := mul_mem (intCast_mem_ZQ (x p)) (projA_int_row ha hη hh p.2 p.1 (hj p))
    convert this using 1; ring
  have hC : (DD a h : ℚ) * proj (CU a η h (mm h) (uPoly x)) ∈ ZQ := by
    rw [hCU, uPoly_eq, Cm_sum, proj_sum, Finset.mul_sum]
    refine sum_mem fun p _ => ?_
    rw [Cm_Cmul, CmRow, ← map_intCast (algebraMap ℚ Fld), proj_smul, DD_eq]
    have := mul_mem (intCast_mem_ZQ (x p)) (rowC_int ha hη hh 2 (mm h) hm p.2 p.1 (hj p))
    convert this using 1; ring
  obtain ⟨z1, hz1⟩ := mem_ZQ.1 hA
  obtain ⟨z2, hz2⟩ := mem_ZQ.1 hC
  exact ⟨(z1, -z2), hz1, by push_cast; rw [hz2]; ring⟩

/-! The lattice `S_h` as the integer kernel of a `ℚ`-linear map of rank five. -/

/-- `proj` as a `ℚ`-linear map -/
noncomputable def projL : Fld →ₗ[ℚ] ℚ where
  toFun := proj
  map_add' := proj_add
  map_smul' c x := by
    simp only [RingHom.id_apply, smul_eq_mul]
    rw [Algebra.smul_def]
    exact proj_smul c x

/-- the input with rational coordinates `y` -/
noncomputable def uPolyQ (y : Fin 3 × Fin 20 → ℚ) : Fld[X] :=
  ∑ p : Fin 3 × Fin 20, C (algebraMap ℚ Fld (y p) * tt ^ (p.2 : ℕ)) * X ^ (p.1 : ℕ)

theorem uPolyQ_cast (x : Fin 3 × Fin 20 → ℤ) : uPolyQ (fun p => (x p : ℚ)) = uPoly x := by
  unfold uPolyQ uPoly
  simp

theorem uPolyQ_add (y z : Fin 3 × Fin 20 → ℚ) : uPolyQ (y + z) = uPolyQ y + uPolyQ z := by
  unfold uPolyQ
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun p _ => ?_
  simp [add_mul, C_add]

theorem uPolyQ_smul (c : ℚ) (y : Fin 3 × Fin 20 → ℚ) :
    uPolyQ (c • y) = C (algebraMap ℚ Fld c) * uPolyQ y := by
  unfold uPolyQ
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  simp only [Pi.smul_apply, smul_eq_mul, map_mul]
  ring

/-- `y ↦ A_U` as a `ℚ`-linear map -/
noncomputable def AQ (a h : ℕ) : (Fin 3 × Fin 20 → ℚ) →ₗ[ℚ] Fld where
  toFun y := Am a h (mm h) (uPolyQ y)
  map_add' y z := by rw [uPolyQ_add, Am_add]
  map_smul' c y := by rw [uPolyQ_smul, Am_Cmul]; simp [Algebra.smul_def]

/-- the `e`-th descent defect `π(A t^e) - π(t^e) π(A)` as a `ℚ`-linear map -/
noncomputable def defect (a h e : ℕ) : (Fin 3 × Fin 20 → ℚ) →ₗ[ℚ] ℚ :=
  (projL ∘ₗ (LinearMap.mulRight ℚ (tt ^ e)) ∘ₗ AQ a h) - proj (tt ^ e) • (projL ∘ₗ AQ a h)

/-- the five descent defects -/
noncomputable def Phi (a h : ℕ) : (Fin 3 × Fin 20 → ℚ) →ₗ[ℚ] (Fin 5 → ℚ) :=
  LinearMap.pi fun e => defect a h (![3, 8, 11, 15, 16] e)

theorem mem_Sh_iff (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) :
    x ∈ Sh a h ↔ Phi a h (fun p => (x p : ℚ)) = 0 := by
  have hm : 2 * h + 2 ≤ mm h := by unfold mm; omega
  have hd := Pdeg_le a h (mm h) 2 hm (Uint x) (natDegree_Uint x)
  have hAU : AU a h (mm h) (uPoly x) = Am a h (mm h) (uPoly x) := by
    rw [← liftU_Uint]; exact AU_eq_Am a h (mm h) _ hd
  unfold Sh
  simp only [Set.mem_ofPred_eq, Finset.mem_insert, Finset.mem_singleton]
  constructor
  · intro H
    ext i
    simp only [Phi, LinearMap.pi_apply, defect, LinearMap.sub_apply, LinearMap.comp_apply,
      LinearMap.smul_apply, Pi.zero_apply]
    have := H (![3, 8, 11, 15, 16] i) (by fin_cases i <;> simp)
    unfold descentEq at this
    rw [hAU] at this
    simp only [AQ, LinearMap.coe_mk, AddHom.coe_mk, uPolyQ_cast, LinearMap.mulRight_apply, projL,
      smul_eq_mul]
    change proj (Am a h (mm h) (uPoly x) * tt ^ _) -
      proj (tt ^ _) * proj (Am a h (mm h) (uPoly x)) = 0
    rw [this]; ring
  · intro H e he
    have hi : ∃ i : Fin 5, ![3, 8, 11, 15, 16] i = e := by
      rcases he with rfl | rfl | rfl | rfl | rfl
      exacts [⟨0, rfl⟩, ⟨1, rfl⟩, ⟨2, rfl⟩, ⟨3, rfl⟩, ⟨4, rfl⟩]
    obtain ⟨i, rfl⟩ := hi
    have := congrFun H i
    simp only [Phi, LinearMap.pi_apply, defect, LinearMap.sub_apply, LinearMap.comp_apply,
      LinearMap.smul_apply, Pi.zero_apply] at this
    simp only [AQ, LinearMap.coe_mk, AddHom.coe_mk, uPolyQ_cast, LinearMap.mulRight_apply, projL,
      smul_eq_mul] at this
    unfold descentEq
    rw [hAU]
    change proj (Am a h (mm h) (uPoly x) * tt ^ _) -
      proj (tt ^ _) * proj (Am a h (mm h) (uPoly x)) = 0 at this
    linarith

theorem AQ_surj {a : ℕ} (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) (Z : Fld) :
    ∃ y, AQ a h y = Z := by
  have hA0 := Aj_ne ha ha3 hh (mm h) 0 (by unfold mm; omega)
  set Y : Fld := Z * (Aj a h (mm h) 0)⁻¹ with hY
  refine ⟨fun p => if (p.1 : ℕ) = 0 then coord Y p.2 else 0, ?_⟩
  have h1 : uPolyQ (fun p : Fin 3 × Fin 20 => if (p.1 : ℕ) = 0 then coord Y p.2 else 0) = C Y := by
    unfold uPolyQ
    rw [Fintype.sum_prod_type, Fin.sum_univ_three]
    simp only [Fin.isValue, Fin.val_zero, ite_true, Fin.val_one, Fin.val_two, one_ne_zero,
      OfNat.ofNat_ne_zero, ite_false, map_zero, zero_mul, zero_mul, add_zero, pow_zero,
      mul_one, Finset.sum_const_zero]
    rw [← map_sum]
    congr 1
    conv_rhs => rw [sum_coord Y]
    exact Fin.sum_univ_eq_sum_range (fun i => algebraMap ℚ Fld (coord Y i) * tt ^ i) 20
  show Am a h (mm h) (uPolyQ _) = Z
  rw [h1]
  have : Am a h (mm h) (C Y) = Y * Aj a h (mm h) 0 := by
    have := Am_Cmul a h (mm h) Y (X ^ 0)
    simpa [Aj] using this
  rw [this, hY, mul_assoc, inv_mul_cancel₀ hA0, mul_one]

theorem coord_tt_pow {e : ℕ} (he : e < 20) (i : ℕ) :
    coord (tt ^ e) i = if i = e then 1 else 0 := by
  have h1 : (tt : Fld) ^ e = mono 1 (e : ℤ) := by
    rw [← tt_zpow_eq_mono, zpow_natCast]
  rw [h1, coord_mono]
  have : ((e : ℤ) % 20).toNat = e := by omega
  rw [this]
  simp [Int.ediv_eq_zero_of_lt (by omega : (0 : ℤ) ≤ e) (by omega : (e : ℤ) < 20)]

theorem coord_alg (q : ℚ) {i : ℕ} (hi : i ≠ 0) : coord (algebraMap ℚ Fld q) i = 0 := by
  rw [← mono_zero_exp, coord_mono]
  simp only [Int.reduceMod, Int.toNat_zero, Int.reduceDiv, zpow_zero, mul_one, ite_eq_right_iff]
  intro h0; exact absurd h0 hi

theorem Phi_surj {a : ℕ} (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) :
    LinearMap.range (Phi a h) = ⊤ := by
  rw [eq_top_iff]
  intro w _
  by_contra hw
  obtain ⟨f, hfw, hf⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hw inferInstance
  have hf' : ∀ y, f (Phi a h y) = 0 := fun y => by
    have : f (Phi a h y) ∈ (LinearMap.range (Phi a h)).map f := ⟨_, ⟨y, rfl⟩, rfl⟩
    rw [hf] at this; simpa using this
  set c : Fin 5 → ℚ := fun e => f (Pi.single e 1) with hc
  have hfc : ∀ v : Fin 5 → ℚ, f v = ∑ e, c e * v e := by
    intro v
    conv_lhs => rw [pi_eq_sum_univ v]
    rw [map_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [map_smul, smul_eq_mul, mul_comm]
    have : (Pi.single e (1 : ℚ) : Fin 5 → ℚ) = fun j => if e = j then 1 else 0 := by
      ext j; simp [Pi.single_apply, eq_comm]
    simp [hc, this]
  set E : Fin 5 → ℕ := ![3, 8, 11, 15, 16] with hE
  have hE20 : ∀ e, E e < 20 := fun e => by fin_cases e <;> simp [hE]
  set W : Fld := ∑ e : Fin 5, algebraMap ℚ Fld (c e) *
    (tt ^ E e - algebraMap ℚ Fld (proj (tt ^ E e))) with hW
  have hproj : ∀ Z : Fld, proj (Z * W) = ∑ e : Fin 5, c e * (proj (Z * tt ^ E e) -
      proj (tt ^ E e) * proj Z) := by
    intro Z
    rw [hW, Finset.mul_sum, proj_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [mul_left_comm, proj_smul, mul_sub, proj_sub, mul_comm Z (algebraMap ℚ Fld _), proj_smul]
  have hW0 : ∀ Z : Fld, proj (Z * W) = 0 := by
    intro Z
    obtain ⟨y, rfl⟩ := AQ_surj ha ha3 hh Z
    have := hf' y
    rw [hfc] at this
    rw [hproj]
    rw [← this]
    refine Finset.sum_congr rfl fun e _ => ?_
    simp [Phi, defect, projL, hE]
  have hWz : W = 0 := by
    by_contra hne
    obtain ⟨e, _, hne'⟩ := exists_proj_ne hne
    exact hne' (by rw [mul_comm]; exact hW0 _)
  have hEinj : Function.Injective E := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> simp [hE] at hij ⊢
  have hE0 : ∀ e, E e ≠ 0 := fun e => by fin_cases e <;> simp [hE]
  have hcz : ∀ e, c e = 0 := by
    intro i
    have := congrArg (fun x => coord x (E i)) hWz
    simp only [hW, coord_zero] at this
    rw [coord_sum] at this
    have hterm : ∀ e' : Fin 5, coord (algebraMap ℚ Fld (c e') *
        (tt ^ E e' - algebraMap ℚ Fld (proj (tt ^ E e')))) (E i) =
        if e' = i then c e' else 0 := by
      intro e'
      rw [coord_smul, sub_eq_add_neg, coord_add, coord_neg, coord_tt_pow (hE20 e'),
        coord_alg _ (hE0 i)]
      by_cases hee : e' = i
      · subst hee; simp
      · have : E i ≠ E e' := fun h' => hee (hEinj h').symm
        simp [this, hee]
    simp only [hterm] at this
    simpa using this
  apply hfw
  rw [hfc]
  exact Finset.sum_eq_zero fun e _ => by rw [hcz e, zero_mul]

theorem finrank_ker_Phi {a : ℕ} (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) :
    Module.finrank ℚ (LinearMap.ker (Phi a h)) = 55 := by
  have := LinearMap.finrank_range_add_finrank_ker (Phi a h)
  rw [Phi_surj ha ha3 hh, finrank_top] at this
  simp at this
  omega

/-- the coordinatewise cast of integer inputs -/
noncomputable def castQ : (Fin 3 × Fin 20 → ℤ) →ₗ[ℤ] (Fin 3 × Fin 20 → ℚ) :=
  LinearMap.pi fun p => (Int.castAddHom ℚ).toIntLinearMap ∘ₗ LinearMap.proj p

theorem castQ_apply (x : Fin 3 × Fin 20 → ℤ) : castQ x = fun p => (x p : ℚ) := rfl

/-- the lattice `S_h` as a submodule -/
noncomputable def ShM (a h : ℕ) : Submodule ℤ (Fin 3 × Fin 20 → ℤ) :=
  LinearMap.ker (((Phi a h).restrictScalars ℤ) ∘ₗ castQ)

theorem mem_ShM {a h : ℕ} {x : Fin 3 × Fin 20 → ℤ} : x ∈ ShM a h ↔ x ∈ Sh a h := by
  rw [mem_Sh_iff]
  simp [ShM, castQ_apply]

/-- the inclusion of `S_h` into the rational kernel -/
noncomputable def ShL (a h : ℕ) : ShM a h →ₗ[ℤ] LinearMap.ker (Phi a h) where
  toFun x := ⟨castQ x.1, by
    have := x.2
    simpa [ShM] using this⟩
  map_add' x y := by apply Subtype.ext; simp
  map_smul' n x := by
    apply Subtype.ext
    change castQ ((n • x : ShM a h) : Fin 3 × Fin 20 → ℤ) = n • castQ x.1
    rw [Submodule.coe_smul]
    exact map_zsmul castQ n x.1

theorem ShL_injective (a h : ℕ) : Function.Injective (ShL a h) := by
  intro x y hxy
  have := congrArg Subtype.val hxy
  apply Subtype.ext
  funext p
  have := congrFun this p
  simpa [ShL, castQ_apply] using this

theorem ShL_loc (a h : ℕ) : IsLocalizedModule (nonZeroDivisors ℤ) (ShL a h) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n
    rw [Module.End.isUnit_iff]
    have hn : (n : ℤ) ≠ 0 := nonZeroDivisors.coe_ne_zero n
    constructor
    · intro y z hyz
      simpa [Module.algebraMap_end_apply, hn] using hyz
    · intro y
      refine ⟨((n : ℤ) : ℚ)⁻¹ • y, ?_⟩
      simp only [Module.algebraMap_end_apply]
      rw [← Int.cast_smul_eq_zsmul ℚ, smul_smul, mul_inv_cancel₀ (by exact_mod_cast hn), one_smul]
  · intro y
    obtain ⟨b, hb⟩ := IsLocalization.exist_integer_multiples (nonZeroDivisors ℤ) (S := ℚ)
      Finset.univ (fun p : Fin 3 × Fin 20 => y.1 p)
    choose z hz using fun p => hb p (Finset.mem_univ p)
    have hzy : castQ z = ((b : ℤ) : ℚ) • y.1 := by
      funext p
      have := hz p
      simp only [eq_intCast] at this
      rw [castQ_apply]
      show (z p : ℚ) = ((b : ℤ) : ℚ) * y.1 p
      rw [this, zsmul_eq_mul]
    have hmem : z ∈ ShM a h := by
      have h0 := y.2
      have : Phi a h (castQ z) = 0 := by
        rw [hzy, map_smul]
        have : Phi a h y.1 = 0 := h0
        rw [this, smul_zero]
      simpa [ShM] using this
    refine ⟨(⟨z, hmem⟩, b), ?_⟩
    apply Subtype.ext
    simp only [ShL, LinearMap.coe_mk, AddHom.coe_mk]
    rw [Submonoid.smul_def]
    show ((b : ℤ) • y : LinearMap.ker (Phi a h)).1 = castQ z
    rw [hzy, ← Int.cast_smul_eq_zsmul ℚ]
    rfl
  · intro x y hxy
    exact ⟨1, by simp [ShL_injective a h hxy]⟩

theorem finrank_ShM {a : ℕ} (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) :
    Module.finrank ℤ (ShM a h) = 55 := by
  have := ShL_loc a h
  have h1 := IsLocalizedModule.finrank_eq (nonZeroDivisors ℤ) (ShL a h) le_rfl
  have h2 : Module.finrank ℚ (LinearMap.ker (Phi a h)) =
      Module.finrank ℤ (LinearMap.ker (Phi a h)) :=
    IsFractionRing.finrank_right_eq ℤ ℚ _
  rw [← h1, ← h2]
  exact finrank_ker_Phi ha ha3 hh

theorem Sh_eq_ShM (a h : ℕ) : Sh a h = (ShM a h : Set (Fin 3 × Fin 20 → ℤ)) :=
  Set.ext fun _ => mem_ShM.symm

theorem lattice_part {a : ℕ} (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) :
    ((Submodule.span ℤ (Sh a h) : Set (Fin 3 × Fin 20 → ℤ)) = Sh a h ∧
      (∀ (x : Fin 3 × Fin 20 → ℤ) (n : ℕ), 0 < n → n • x ∈ Sh a h → x ∈ Sh a h) ∧
      Module.finrank ℤ (Submodule.span ℤ (Sh a h)) = 55) := by
  have hspan : Submodule.span ℤ (Sh a h) = ShM a h := by
    rw [Sh_eq_ShM, Submodule.span_eq]
  refine ⟨by rw [hspan, Sh_eq_ShM], ?_, by rw [hspan]; exact finrank_ShM ha ha3 hh⟩
  intro x n hn hx
  rw [← mem_ShM] at hx ⊢
  have h0 : ((Phi a h).restrictScalars ℤ ∘ₗ castQ) (n • x) = 0 := hx
  simp only [map_nsmul, LinearMap.comp_apply] at h0
  have h1 : n • ((Phi a h).restrictScalars ℤ) (castQ x) = 0 := h0
  rcases smul_eq_zero.1 h1 with h2 | h2
  · omega
  · exact h2

end Collatz.L3667
