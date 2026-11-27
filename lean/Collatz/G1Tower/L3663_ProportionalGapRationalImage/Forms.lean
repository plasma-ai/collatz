/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Forms.lean -- the integer
affine forms of arbitrary inputs and the dyadic lower value of the form at
L3650's bank: the second conjunct of claim L3663.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.TailSeries

namespace Collatz.L3663

open Polynomial Collatz.L3650 Filter Topology

variable {a : ℕ}

theorem Am_zero (a h m : ℕ) : Am a h m 0 = 0 := by simp [Am]

theorem Am_sum {ι : Type*} (a h m : ℕ) (s : Finset ι) (f : ι → Fld[X]) :
    Am a h m (∑ i ∈ s, f i) = ∑ i ∈ s, Am a h m (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [Am_zero]
  | insert x s hx ih => rw [Finset.sum_insert hx, Finset.sum_insert hx, Am_add, ih]

theorem Cm_zero (a : ℕ) (η : ℤ) (h m : ℕ) : Cm a η h m 0 = 0 := by simp [Cm, BU, Am]

theorem Cm_sum {ι : Type*} (a : ℕ) (η : ℤ) (h m : ℕ) (s : Finset ι) (f : ι → Fld[X]) :
    Cm a η h m (∑ i ∈ s, f i) = ∑ i ∈ s, Cm a η h m (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [Cm_zero]
  | insert x s hx ih => rw [Finset.sum_insert hx, Finset.sum_insert hx, Cm_add, ih]

theorem aeval_tt_sum (p : ℤ[X]) :
    ∃ z : ℕ → ℤ, (aeval tt p : Fld) = ∑ e ∈ Finset.range 20, ((z e : ℤ) : Fld) * tt ^ e := by
  have hg : (X ^ 20 - C 2 : ℤ[X]).Monic := monic_X_pow_sub_C (2 : ℤ) (by norm_num)
  have hdeg : (X ^ 20 - C 2 : ℤ[X]).natDegree = 20 := natDegree_X_pow_sub_C
  have hz : (aeval tt (X ^ 20 - C 2 : ℤ[X]) : Fld) = 0 := by
    simp only [map_sub, map_pow, aeval_X, aeval_C]
    rw [tt_pow_twenty]; simp
  have hp := modByMonic_add_div p (X ^ 20 - C 2 : ℤ[X])
  have h1 : (aeval tt p : Fld) = aeval tt (p %ₘ (X ^ 20 - C 2)) := by
    conv_lhs => rw [← hp]
    rw [map_add, map_mul, hz, zero_mul, add_zero]
  have hlt : (p %ₘ (X ^ 20 - C 2)).natDegree < 20 := by
    have := natDegree_modByMonic_lt p hg (fun h1 => by rw [h1] at hdeg; simp at hdeg)
    rwa [hdeg] at this
  refine ⟨fun e => (p %ₘ (X ^ 20 - C 2)).coeff e, ?_⟩
  rw [h1, aeval_eq_sum_range' hlt]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [zsmul_eq_mul]

theorem liftU_decomp (U : ℤ[X][X]) (ℓ : ℕ) (hU : U.natDegree ≤ ℓ) :
    ∃ z : ℕ → ℕ → ℤ, liftU U = ∑ j ∈ Finset.range (ℓ + 1), ∑ e ∈ Finset.range 20,
      C (((z j e : ℤ)) : Fld) * rowU e j := by
  choose z hz using fun j => aeval_tt_sum (U.coeff j)
  refine ⟨z, ?_⟩
  unfold liftU
  conv_lhs => rw [Polynomial.as_sum_range' U (ℓ + 1) (by omega)]
  rw [Polynomial.map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Polynomial.map_monomial, ← C_mul_X_pow_eq_monomial]
  have : ((↑(aeval tt : ℤ[X] →ₐ[ℤ] Fld) : ℤ[X] →+* Fld)) (U.coeff j) = aeval tt (U.coeff j) := rfl
  rw [this, hz j, map_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl fun e _ => ?_
  unfold rowU
  rw [map_mul, map_intCast]
  ring


/-- the integers inside `ℚ` -/
def ZQ : Subring ℚ := (Int.castRingHom ℚ).range

theorem mem_ZQ {x : ℚ} : x ∈ ZQ ↔ ∃ z : ℤ, (z : ℚ) = x := by
  unfold ZQ; rw [RingHom.mem_range]; rfl

theorem intCast_mem_ZQ (z : ℤ) : (z : ℚ) ∈ ZQ := mem_ZQ.2 ⟨z, rfl⟩

theorem coord_alg_zero (c : ℚ) : coord (algebraMap ℚ Fld c) 0 = c := by
  rw [← mono_zero_exp, coord_mono]; simp

theorem AmRow (a h m e j : ℕ) : Am a h m (rowU e j) = tt ^ e * Aj a h m j := by
  unfold rowU Aj; rw [Am_Cmul]

theorem CmRow (a : ℕ) (η : ℤ) (h m e j : ℕ) :
    Cm a η h m (rowU e j) = tt ^ e * Cm a η h m (X ^ j) := by
  unfold rowU; rw [Cm_Cmul]

theorem rowA_int (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (e j : ℕ) (hj : j ≤ ℓ) :
    (denomD a h ℓ m : ℚ) * coord (tt ^ e * Aj a h m j) 0 ∈ ZQ := by
  obtain ⟨z, hz⟩ := entry_int ha hη hh ℓ m hm e j hj 20 (by norm_num)
  unfold ratVec at hz
  rw [if_neg (by norm_num), if_neg (by norm_num), AU_row a h m ℓ j e hj hm] at hz
  exact mem_ZQ.2 ⟨z, hz.symm⟩

theorem rowC_int (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (e j : ℕ) (hj : j ≤ ℓ) :
    (denomD a h ℓ m : ℚ) * proj (tt ^ e * Cm a η h m (X ^ j)) ∈ ZQ := by
  obtain ⟨z, hz⟩ := entry_int ha hη hh ℓ m hm e j hj 19 (by norm_num)
  unfold ratVec at hz
  rw [if_neg (by norm_num), if_pos rfl, CU_row a η h m ℓ j e hj hm] at hz
  refine mem_ZQ.2 ⟨-z, ?_⟩
  push_cast; linarith

theorem form_int (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) (q : ℚ)
    (hq : AU a h m (liftU U) = algebraMap ℚ Fld q) :
    (denomD a h ℓ m : ℚ) * q ∈ ZQ ∧
      (denomD a h ℓ m : ℚ) * proj (CU a η h m (liftU U)) ∈ ZQ := by
  obtain ⟨z, hz⟩ := liftU_decomp U ℓ hU
  have hd := Pdeg_le a h m ℓ hm U hU
  have hAm : Am a h m (liftU U) = algebraMap ℚ Fld q := by
    rw [← AU_eq_Am a h m _ hd]; exact hq
  have hAm2 : Am a h m (liftU U) =
      ∑ j ∈ Finset.range (ℓ + 1), ∑ e ∈ Finset.range 20, ((z j e : ℤ) : Fld) *
        (tt ^ e * Aj a h m j) := by
    rw [hz, Am_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Am_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Am_Cmul, AmRow]
  have hCm2 : Cm a η h m (liftU U) =
      ∑ j ∈ Finset.range (ℓ + 1), ∑ e ∈ Finset.range 20, ((z j e : ℤ) : Fld) *
        (tt ^ e * Cm a η h m (X ^ j)) := by
    rw [hz, Cm_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Cm_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Cm_Cmul, CmRow]
  have hjl : ∀ j ∈ Finset.range (ℓ + 1), j ≤ ℓ := fun j hj => by
    rw [Finset.mem_range] at hj; omega
  constructor
  · have : q = ∑ j ∈ Finset.range (ℓ + 1), ∑ e ∈ Finset.range 20, (z j e : ℚ) *
        coord (tt ^ e * Aj a h m j) 0 := by
      rw [← coord_alg_zero q, ← hAm, hAm2, coord_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [coord_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [← map_intCast (algebraMap ℚ Fld), coord_smul]
    rw [this, Finset.mul_sum]
    refine sum_mem fun j hj => ?_
    rw [Finset.mul_sum]
    refine sum_mem fun e _ => ?_
    have := mul_mem (intCast_mem_ZQ (z j e)) (rowA_int ha hη hh ℓ m hm e j (hjl j hj))
    convert this using 1; ring
  · rw [CU_eq_Cm a η h m _ hd, hCm2, proj_sum, Finset.mul_sum]
    refine sum_mem fun j hj => ?_
    rw [proj_sum, Finset.mul_sum]
    refine sum_mem fun e _ => ?_
    rw [← map_intCast (algebraMap ℚ Fld), proj_smul]
    have := mul_mem (intCast_mem_ZQ (z j e)) (rowC_int ha hη hh ℓ m hm e j (hjl j hj))
    convert this using 1; ring


theorem intCeil_div20 (z : ℤ) : ⌈(z : ℚ) / 20⌉ = -((-z) / 20) := by
  rw [Int.ceil_eq_iff]
  constructor
  · rw [lt_div_iff₀ (by norm_num)]
    have : (-((-z) / 20) - 1) * 20 < z := by omega
    exact_mod_cast this
  · rw [div_le_iff₀ (by norm_num)]
    have : z ≤ -((-z) / 20) * 20 := by omega
    exact_mod_cast this

theorem lowerVal_eq (h ℓ m : ℕ) :
    lowerVal h ℓ m = (dExp h ℓ m : ℤ) - ((3 - nTail (2 * h + ℓ) (m + h + 1)) / 20) := by
  unfold lowerVal
  have : (26 * (((m + h + 1 : ℕ) : ℚ) * (((m + h + 1 : ℕ) : ℚ) - 1) / 2 -
        ((m + h + 1 : ℕ) : ℚ) * ((2 * h + ℓ : ℕ) : ℚ)) +
      275 * (((m + h + 1 : ℕ) : ℚ) - ((2 * h + ℓ : ℕ) : ℚ)) - 203) / 20 =
      ((nTail (2 * h + ℓ) (m + h + 1) - 3 : ℤ) : ℚ) / 20 := by
    unfold nTail; push_cast; ring
  rw [this, intCeil_div20]
  have : -(-(nTail (2 * h + ℓ) (m + h + 1) - 3)) = nTail (2 * h + ℓ) (m + h + 1) - 3 := by ring
  omega

theorem norm_denomD (ha : Odd a) (h ℓ m : ℕ) :
    ‖((denomD a h ℓ m : ℕ) : ℚ_[2])‖ = (2⁻¹ : ℝ) ^ (dExp h ℓ m) := by
  unfold denomD
  push_cast
  rw [norm_mul, norm_pow, norm_pow, norm_two, norm_odd ha]
  simp

theorem part2 (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) (q : ℚ)
    (hq : AU a h m (liftU U) = algebraMap ℚ Fld q) :
    ∃ p : ℤ × ℤ, IsForm a η h ℓ m U q p ∧
      ‖(p.1 : ℚ_[2]) * rho a η + (p.2 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(lowerVal h ℓ m)) := by
  obtain ⟨hA, hC⟩ := form_int ha hη hh ℓ m hm U hU q hq
  obtain ⟨z1, hz1⟩ := mem_ZQ.1 hA
  obtain ⟨z2, hz2⟩ := mem_ZQ.1 hC
  refine ⟨(z1, -z2), ⟨hq, hz1.symm ▸ rfl, ?_⟩, ?_⟩
  · push_cast; rw [hz2]; ring
  obtain ⟨hs, hid⟩ := tail_identity ha η hh ℓ m hm U hU q hq
  have hV : ((z1 : ℤ) : ℚ_[2]) * rho a η + ((-z2 : ℤ) : ℚ_[2]) =
      ((denomD a h ℓ m : ℕ) : ℚ_[2]) * ((η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
        ∑' κ, ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2])) := by
    rw [← hid]
    have e1 : ((z1 : ℤ) : ℚ_[2]) = ((denomD a h ℓ m : ℕ) : ℚ_[2]) * q := by
      have := congrArg (fun x : ℚ => (x : ℚ_[2])) hz1
      simpa using this
    have e2 : ((z2 : ℤ) : ℚ_[2]) = ((denomD a h ℓ m : ℕ) : ℚ_[2]) *
        ((proj (CU a η h m (liftU U)) : ℚ) : ℚ_[2]) := by
      have := congrArg (fun x : ℚ => (x : ℚ_[2])) hz2
      simpa using this
    push_cast
    rw [e1, e2]; ring
  rw [hV, norm_mul, norm_denomD ha, norm_mul, norm_mul, norm_eta hη, norm_inv, norm_pow,
    norm_odd ha, one_pow, inv_one, one_mul, one_mul]
  have hB : ‖∑' κ, ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ ((3 - nTail (2 * h + ℓ) (m + h + 1)) / 20) := by
    refine norm_tsum_le_of hs (by positivity) fun κ => ?_
    by_cases hκ : κ < h
    · rw [ck_eq ha _ (Pdeg_le a h m ℓ hm U hU) (by omega), eval_mul, eval_mul,
        eval_Hroot a h m (0 : Fin 2) (by omega) (by omega),
        eval_Hroot a h m (1 : Fin 2) (by omega) (by omega)]
      simp [proj, coord_zero]
      positivity
    · have hW := ck_W ha hh ℓ m hm U hU (k := m + 1 + κ) (by omega)
      have hmono : nTail (2 * h + ℓ) (m + h + 1) ≤ nTail (2 * h + ℓ) (m + 1 + κ) :=
        nTail_mono (by omega) (by omega)
      exact norm_proj_le (Wsub_anti hmono hW)
  calc (2⁻¹ : ℝ) ^ (dExp h ℓ m) * ‖∑' κ, ((proj (ck a m (Hpoly a h m * liftU U) (m + 1 + κ)) : ℚ) : ℚ_[2])‖
      ≤ (2⁻¹ : ℝ) ^ (dExp h ℓ m) * (2 : ℝ) ^ ((3 - nTail (2 * h + ℓ) (m + h + 1)) / 20) := by
        gcongr
    _ = (2 : ℝ) ^ (-(lowerVal h ℓ m)) := by
      rw [lowerVal_eq, inv_pow, ← zpow_natCast, ← zpow_neg, ← zpow_add₀ (by norm_num)]
      exact congrArg (fun e : ℤ => (2 : ℝ) ^ e) (by ring)

end Collatz.L3663
