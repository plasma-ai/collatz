/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Matrix.lean -- integrality
of all matrix entries after clearing `D`, and exactness of `D` (the dyadic
leading coordinate of `A_ell`, the `a`-adic unit coordinate of `C_0`): the
first conjunct of claim L3663.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Rows

namespace Collatz.L3663

open Polynomial

variable {a : ℕ}

theorem AU_row (a h m ℓ j e : ℕ) (hj : j ≤ ℓ) (hm : 2 * h + ℓ ≤ m) :
    AU a h m (rowU e j) = tt ^ e * Aj a h m j := by
  have hd : (Hpoly a h m * rowU e j).natDegree ≤ m := by
    refine natDegree_HU_le a h m j _ ?_ (by omega)
    unfold rowU; exact natDegree_C_mul_X_pow_le _ _
  rw [AU_eq_Am a h m _ hd]
  unfold rowU Aj
  rw [Am_Cmul]

theorem CU_row (a : ℕ) (η : ℤ) (h m ℓ j e : ℕ) (hj : j ≤ ℓ) (hm : 2 * h + ℓ ≤ m) :
    CU a η h m (rowU e j) = tt ^ e * Cm a η h m (X ^ j) := by
  have hd : (Hpoly a h m * rowU e j).natDegree ≤ m := by
    refine natDegree_HU_le a h m j _ ?_ (by omega)
    unfold rowU; exact natDegree_C_mul_X_pow_le _ _
  rw [CU_eq_Cm a η h m _ hd]
  unfold rowU
  rw [Cm_Cmul]

theorem coord_proj_weight (i : ℕ) : projWeight i = 0 ∨ projWeight i = 1 ∨ projWeight i = 2 := by
  unfold projWeight; split_ifs <;> simp

theorem proj_B20 {n : ℤ} {x : Fld} (hx : x ∈ Wsub n) : B20 (proj x) (3 - n) := by
  unfold proj
  have key : ∀ k : ℕ, B20 (∑ i ∈ Finset.range k, projWeight i * coord x i) (3 - n) := by
    intro k
    induction k with
    | zero => simpa using B20_zero _
    | succ k ih =>
      rw [Finset.sum_range_succ]
      refine B20_add ih ?_
      have hc := Wsub_coord hx k
      unfold projWeight
      by_cases h1 : k = 0 ∨ k = 3
      · rw [if_pos h1, one_mul]
        refine B20_mono hc ?_
        rcases h1 with rfl | rfl <;> simp
      · rw [if_neg h1]
        by_cases h2 : k = 8 ∨ k = 11 ∨ k = 15 ∨ k = 16
        · rw [if_pos h2]
          have := B20_mul (B20_two_zpow 1) hc
          rw [zpow_one] at this
          refine B20_mono this ?_
          rcases h2 with rfl | rfl | rfl | rfl <;> omega
        · rw [if_neg h2, zero_mul]; exact B20_zero _
  exact key 20

theorem norm_le_of_B20 {q : ℚ} {e : ℤ} (h : B20 q e) : padicNorm 2 q ≤ (2 : ℚ) ^ (e / 20) := by
  by_cases hq : q = 0
  · subst hq; simp; positivity
  · rw [padicNorm.eq_zpow_of_nonzero hq]
    unfold B20 at h
    rw [padicNorm.eq_zpow_of_nonzero hq, ← zpow_natCast, ← zpow_mul] at h
    have h2 := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℚ) < 2)).1 h
    apply zpow_le_zpow_right₀ (by norm_num)
    push_cast at h2
    omega


theorem padicNorm_odd_zpow (ha : Odd a) (e : ℤ) : padicNorm 2 ((a : ℚ) ^ e) = 1 := by
  rcases Int.eq_nat_or_neg e with ⟨n, rfl | rfl⟩
  · rw [zpow_natCast, padicNorm_odd_pow ha]
  · rw [zpow_neg, zpow_natCast]
    exact padicNorm_odd_pow_inv ha n

theorem int_of (ha : Odd a) (d b0 : ℕ) (e : ℤ) (he : -(b0 : ℤ) ≤ e) (q : ℚ) (hq : DyQ q)
    (hn : padicNorm 2 ((a : ℚ) ^ e * q) ≤ (2 : ℚ) ^ (d : ℤ)) :
    ∃ z : ℤ, ((2 ^ d * a ^ b0 : ℕ) : ℚ) * ((a : ℚ) ^ e * q) = z := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  obtain ⟨z0, k, rfl⟩ := hq
  obtain ⟨c, hc⟩ : ∃ c : ℕ, (b0 : ℤ) + e = c := ⟨((b0 : ℤ) + e).toNat, by omega⟩
  have hac : (a : ℚ) ^ b0 * (a : ℚ) ^ e = (a : ℚ) ^ c := by
    rw [← zpow_natCast, ← zpow_add₀ ha', hc, zpow_natCast]
  have hnorm : padicNorm 2 ((z0 : ℚ)) * 2 ^ k ≤ 2 ^ d := by
    rw [padicNorm.mul, padicNorm_odd_zpow ha, one_mul, padicNorm.div] at hn
    have h2 := padicNorm_two_zpow (k : ℤ)
    rw [zpow_natCast] at h2
    rw [h2, zpow_neg, zpow_natCast, div_inv_eq_mul] at hn
    simpa using hn
  by_cases hk : k ≤ d
  · refine ⟨2 ^ (d - k) * a ^ c * z0, ?_⟩
    push_cast
    have : (2 : ℚ) ^ d = 2 ^ (d - k) * 2 ^ k := by rw [← pow_add]; congr 1; omega
    calc ((2 : ℚ) ^ d * (a : ℚ) ^ b0) * ((a : ℚ) ^ e * (z0 / 2 ^ k))
        = (2 ^ d / 2 ^ k) * ((a : ℚ) ^ b0 * (a : ℚ) ^ e) * z0 := by field_simp
      _ = _ := by rw [hac, this]; field_simp
  · have hk' : (2 : ℚ) ^ k = 2 ^ d * 2 ^ (k - d) := by rw [← pow_add]; congr 1; omega
    have hkd : ((2 ^ (k - d) : ℕ) : ℤ) ∣ z0 := by
      rw [padicNorm.dvd_iff_norm_le (p := 2)]
      have h3 : padicNorm 2 (z0 : ℚ) ≤ 2 ^ d / 2 ^ k := by
        rw [le_div_iff₀ (by positivity)]; exact hnorm
      have h4 : (2 : ℚ) ^ d / 2 ^ k = ((2 : ℚ) ^ (k - d))⁻¹ := by rw [hk']; field_simp
      have h5 := h3.trans (le_of_eq h4)
      simpa [zpow_neg, zpow_natCast] using h5
    obtain ⟨w, hw⟩ := hkd
    refine ⟨a ^ c * w, ?_⟩
    have hw' : (z0 : ℚ) = 2 ^ (k - d) * w := by exact_mod_cast hw
    rw [hw']
    push_cast
    calc ((2 : ℚ) ^ d * (a : ℚ) ^ b0) * ((a : ℚ) ^ e * (2 ^ (k - d) * w / 2 ^ k))
        = ((a : ℚ) ^ b0 * (a : ℚ) ^ e) * (2 ^ d * 2 ^ (k - d) / 2 ^ k) * w := by field_simp
      _ = _ := by rw [hac, ← hk']; field_simp


theorem proj_smul (c : ℚ) (x : Fld) : proj (algebraMap ℚ Fld c * x) = c * proj x := by
  unfold proj
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [coord_smul]; ring

theorem DyQ_projWeight (i : ℕ) : DyQ (projWeight i) := by
  rcases coord_proj_weight i with h | h | h <;> rw [h]
  · exact DyQ_zero
  · exact DyQ_one
  · exact DyQ_two

theorem proj_DyQ {x : Fld} (hx : x ∈ Ssub) : DyQ (proj x) := by
  unfold proj
  exact DyQ_sum _ _ fun i _ => DyQ_mul (DyQ_projWeight i) (Ssub_coord hx i)

theorem InA_exists {e : ℤ} {x : Fld} (hx : InA a e x) :
    ∃ s ∈ Ssub, x = algebraMap ℚ Fld ((a : ℚ) ^ e) * s := by
  obtain ⟨s, hs, rfl⟩ := hx
  exact ⟨s, hs, by rw [mono_zero_exp]⟩

theorem tt_pow_W (e : ℕ) {n : ℤ} {x : Fld} (hx : x ∈ Wsub n) : tt ^ e * x ∈ Wsub n := by
  have h1 : tt ^ e ∈ Wsub (e : ℤ) := by
    have : tt ^ e = mono 1 (e : ℤ) := by rw [← tt_zpow_eq_mono, zpow_natCast]
    rw [this]
    exact mono_mem_Wsub (by unfold B20; simp)
  have := Wsub_mul h1 hx
  exact Wsub_anti (by omega) this

theorem tt_pow_Ssub (e : ℕ) : tt ^ e ∈ Ssub := by
  have := tt_zpow_mem_Ssub (e : ℤ)
  rwa [zpow_natCast] at this

theorem ceil_div20 (X : ℕ) (hX : 1 ≤ X) : ⌈((X : ℕ) : ℚ) / 20⌉₊ = (X + 19) / 20 := by
  rw [Nat.ceil_eq_iff (by omega)]
  constructor
  · rw [lt_div_iff₀ (by norm_num)]
    exact_mod_cast (by omega : ((X + 19) / 20 - 1) * 20 < X)
  · rw [div_le_iff₀ (by norm_num)]
    exact_mod_cast (by omega : X ≤ (X + 19) / 20 * 20)

theorem dExp_eq {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ) :
    dExp h ℓ m = (52 * h * m + 26 * h ^ 2 + 596 * h + 13 * ℓ * (ℓ + 1) + 19) / 20 := by
  unfold dExp
  rw [ceil_div20 _ (by nlinarith)]


theorem LeadA_InA {e : ℤ} {c x : Fld} (hc : c ∈ Ssub) (hx : LeadA a e c x) : InA a e x := by
  obtain ⟨s, hs, rfl⟩ := hx
  have hA : mono (a : ℚ) 0 ∈ Ssub := by
    rw [mono_zero_exp]; exact algebraMap_mem_Ssub (by exact_mod_cast DyQ_int a)
  exact ⟨c + mono (a : ℚ) 0 * s, add_mem hc (Ssub_mul hA hs), rfl⟩

theorem coord_int (ha : Odd a) {d b0 : ℕ} {X E : ℤ} {x : Fld} (hxA : InA a E x)
    (hxW : x ∈ Wsub (-X)) (hE : -(b0 : ℤ) ≤ E) (i : ℕ) (hd : ((i : ℤ) + X) / 20 ≤ d) :
    ∃ z : ℤ, ((2 ^ d * a ^ b0 : ℕ) : ℚ) * coord x i = z := by
  obtain ⟨s, hs, hx⟩ := InA_exists hxA
  have hn := norm_le_of_B20 (Wsub_coord hxW i)
  rw [sub_neg_eq_add] at hn
  rw [hx, coord_smul] at hn ⊢
  refine int_of ha d b0 E hE (coord s i) (Ssub_coord hs i) (hn.trans ?_)
  exact zpow_le_zpow_right₀ (by norm_num) hd

theorem proj_int (ha : Odd a) {d b0 : ℕ} {X E : ℤ} {x : Fld} (hxA : InA a E x)
    (hxW : x ∈ Wsub (-X)) (hE : -(b0 : ℤ) ≤ E) (hd : (3 + X) / 20 ≤ d) :
    ∃ z : ℤ, ((2 ^ d * a ^ b0 : ℕ) : ℚ) * proj x = z := by
  obtain ⟨s, hs, hx⟩ := InA_exists hxA
  have hn := norm_le_of_B20 (proj_B20 hxW)
  rw [sub_neg_eq_add] at hn
  rw [hx, proj_smul] at hn ⊢
  refine int_of ha d b0 E hE (proj s) (proj_DyQ hs) (hn.trans ?_)
  exact zpow_le_zpow_right₀ (by norm_num) hd

theorem Emin_mono (h m : ℕ) {j : ℕ} : Emin h m 0 ≤ Emin h m j := by
  unfold Emin
  push_cast
  nlinarith [Nat.zero_le j, Nat.zero_le m]

theorem b0Exp_cast (h m : ℕ) : -((b0Exp h m : ℕ) : ℤ) ≤ Emin h m 0 - 10 := by
  unfold b0Exp Emin
  push_cast
  simp only [add_zero]
  omega


theorem dExp_int {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ) :
    ((dExp h ℓ m : ℕ) : ℤ) = (Wsum h m + 13 * ℓ * (ℓ + 1) + 19) / 20 := by
  rw [dExp_eq hh]
  have : ((52 * h * m + 26 * h ^ 2 + 596 * h + 13 * ℓ * (ℓ + 1) + 19 : ℕ) : ℤ) =
      Wsum h m + 13 * ℓ * (ℓ + 1) + 19 := by unfold Wsum; push_cast; ring
  rw [Int.natCast_div, this]; rfl

theorem d_bound {h : ℕ} (hh : 1 ≤ h) (ℓ m k : ℕ) (hk : k ≤ 19) :
    ((k : ℤ) + (Wsum h m + 13 * ℓ * (ℓ + 1))) / 20 ≤ (dExp h ℓ m : ℕ) := by
  rw [dExp_int hh]
  generalize Wsum h m + 13 * (ℓ : ℤ) * (ℓ + 1) = X
  omega

theorem nj_ge (h m : ℕ) {j ℓ : ℕ} (hj : j ≤ ℓ) : -(Wsum h m + 13 * ℓ * (ℓ + 1)) ≤ nj h m j := by
  unfold nj
  have : (j : ℤ) ≤ ℓ := by exact_mod_cast hj
  nlinarith [Nat.zero_le j]

theorem entry_int (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (e j : ℕ) (hj : j ≤ ℓ) (c : ℕ) (hc : c < 21) :
    ∃ z : ℤ, ((denomD a h ℓ m : ℕ) : ℚ) * ratVec a η h m (rowU e j) c = z := by
  have hjm : 2 * h + j ≤ m := by omega
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have hdi := dExp_int hh ℓ m
  have hAW : tt ^ e * Aj a h m j ∈ Wsub (-(Wsum h m + 13 * ℓ * (ℓ + 1))) :=
    tt_pow_W e (Wsub_anti (nj_ge h m hj) (Aj_W ha h m j (by omega)))
  have hCW : tt ^ e * Cm a η h m (X ^ j) ∈ Wsub (-(Wsum h m + 13 * ℓ * (ℓ + 1))) :=
    tt_pow_W e (Wsub_anti (nj_ge h m hj) (Cm_Xj_W ha hη h m j))
  have hAI : InA a (T1 (2 * h + j) : ℤ) (tt ^ e * Aj a h m j) := by
    have := InA_mul_Ssub (LeadA_InA (tt_zpow_mem_Ssub _) (Aj_lead ha hh m j hjm)) (tt_pow_Ssub e)
    rwa [mul_comm (Aj a h m j)] at this
  have hCI : InA a (Emin h m j - 10) (tt ^ e * Cm a η h m (X ^ j)) := by
    have := InA_mul_Ssub (LeadA_InA (Ssub_mul (algebraMap_mem_Ssub (DyQ_int η)) (ccLead_mem h m j))
      (Cm_lead ha hh m j hjm)) (tt_pow_Ssub e)
    rwa [mul_comm (Cm a η h m (X ^ j))] at this
  have hb := b0Exp_cast h m
  have hEm := Emin_mono h m (j := j)
  unfold ratVec denomD
  rw [AU_row a h m ℓ j e hj hm, CU_row a η h m ℓ j e hj hm]
  split_ifs with h1 h2
  · exact coord_int ha hAI hAW (by have := Int.natCast_nonneg (T1 (2 * h + j)); omega) (c + 1)
      (d_bound hh ℓ m _ (by omega))
  · obtain ⟨z, hz⟩ := proj_int ha hCI hCW (by linarith) (by simpa using d_bound hh ℓ m 3 (by omega))
    exact ⟨-z, by rw [mul_neg, hz]; simp⟩
  · exact coord_int ha hAI hAW (by have := Int.natCast_nonneg (T1 (2 * h + j)); omega) 0
      (by simpa using d_bound hh ℓ m 0 (by omega))


theorem proj_add (x y : Fld) : proj (x + y) = proj x + proj y := by
  unfold proj
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by rw [coord_add]; ring

theorem ratVec_row_coord (a : ℕ) (η : ℤ) (h m ℓ j e : ℕ) (hj : j ≤ ℓ) (hm : 2 * h + ℓ ≤ m)
    (ρ : ℕ) (hρ : ρ < 20) : ∃ c < 21, ratVec a η h m (rowU e j) c =
      coord (tt ^ e * Aj a h m j) ρ := by
  by_cases h0 : ρ = 0
  · refine ⟨20, by norm_num, ?_⟩
    unfold ratVec
    rw [AU_row a h m ℓ j e hj hm, h0]
    simp
  · refine ⟨ρ - 1, by omega, ?_⟩
    unfold ratVec
    rw [AU_row a h m ℓ j e hj hm]
    rw [if_pos (by omega)]
    congr 1; omega

theorem two_exact (ha : Odd a) (η : ℤ) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m) :
    ∃ c < 21, padicNorm 2 (ratVec a η h m (rowU 0 ℓ) c) = (2 : ℚ) ^ ((dExp h ℓ m : ℕ) : ℤ) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have hdi := dExp_int hh ℓ m
  obtain ⟨R, hR, hA⟩ := Aj_split ha h m ℓ (by omega)
  have hTe := Tj_exact ha h m ℓ
  have hT1 := two_T1_int ℓ
  set X : ℤ := Wsum h m + 13 * ℓ * (ℓ + 1) with hX
  have hnj : nj h m ℓ = -X := by unfold nj; rw [hX]; ring
  set ρ : ℕ := ((-X) % 20).toNat with hρ
  have hρ20 : ρ < 20 := by omega
  obtain ⟨c, hc, hcv⟩ := ratVec_row_coord a η h m ℓ ℓ 0 le_rfl hm ρ hρ20
  refine ⟨c, hc, ?_⟩
  rw [hcv, pow_zero, one_mul, hA, coord_add, hTe, coord_mono]
  have hn : (-(Wsum h m + 20 * h : ℤ) - 26 * (T1 ℓ : ℤ)) = -X - 20 * h := by
    rw [hX]; push_cast at hT1 ⊢; nlinarith
  rw [hn]
  have hρ' : ((-X - 20 * h) % 20).toNat = ρ := by rw [hρ]; congr 1; omega
  rw [if_pos hρ'.symm]
  have hnT : padicNorm 2 ((∏ p ∈ rootSet h m, rootCoef a p) * (a : ℚ) ^ (T1 ℓ) *
      2 ^ ((-X - 20 * h) / 20)) = (2 : ℚ) ^ ((dExp h ℓ m : ℕ) : ℤ) := by
    rw [padicNorm.mul, padicNorm.mul, prod_rootCoef_norm ha, padicNorm_odd_pow ha,
      padicNorm_two_zpow, mul_one, ← zpow_add₀ (by norm_num)]
    congr 1
    rw [hdi]; omega
  have hRn : padicNorm 2 (coord R ρ) ≤ (2 : ℚ) ^ (((dExp h ℓ m : ℕ) : ℤ) - 1) := by
    refine (norm_le_of_B20 (Wsub_coord hR ρ)).trans (zpow_le_zpow_right₀ (by norm_num) ?_)
    rw [hnj, hdi]; omega
  have hne : padicNorm 2 ((∏ p ∈ rootSet h m, rootCoef a p) * (a : ℚ) ^ (T1 ℓ) *
      2 ^ ((-X - 20 * h) / 20)) ≠ padicNorm 2 (coord R ρ) := by
    rw [hnT]
    intro heq
    have h1 : (2 : ℚ) ^ (((dExp h ℓ m : ℕ) : ℤ) - 1) < (2 : ℚ) ^ ((dExp h ℓ m : ℕ) : ℤ) :=
      zpow_lt_zpow_right₀ (by norm_num) (by omega)
    linarith
  have h2 : (2 : ℚ) ^ (((dExp h ℓ m : ℕ) : ℤ) - 1) < (2 : ℚ) ^ ((dExp h ℓ m : ℕ) : ℤ) :=
    zpow_lt_zpow_right₀ (by norm_num) (by omega)
  rw [padicNorm.add_eq_max_of_ne hne, hnT]
  exact max_eq_left (hRn.trans h2.le)


theorem odd_exact (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) (β : ℤ) (q : ℤ) (y : ℚ)
    (hy : DyQ y) (D' : ℕ) (z : ℤ)
    (hz : (D' : ℚ) * (-((a : ℚ) ^ β * ((η : ℚ) * 2 ^ q + a * y))) = z) :
    a ^ (-β).toNat ∣ D' := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  by_cases hβ : 0 ≤ β
  · have : (-β).toNat = 0 := by omega
    rw [this]; simp
  obtain ⟨c, hc⟩ : ∃ c : ℕ, β = -(c : ℤ) := ⟨(-β).toNat, by omega⟩
  have hcn : (-β).toNat = c := by omega
  rw [hcn]
  obtain ⟨z0, k, rfl⟩ := hy
  obtain ⟨M, hM⟩ : ∃ M : ℕ, q + ((k + (-q).toNat : ℕ) : ℤ) = M := ⟨(q + ((k + (-q).toNat : ℕ) : ℤ)).toNat, by omega⟩
  set N : ℕ := k + (-q).toNat with hN
  have hUq : (((η * 2 ^ M + a * z0 * 2 ^ (N - k) : ℤ)) : ℚ) =
      2 ^ N * ((η : ℚ) * 2 ^ q + a * (z0 / 2 ^ k)) := by
    have e1 : (2 : ℚ) ^ N * (2 : ℚ) ^ q = 2 ^ M := by
      rw [← zpow_natCast, ← zpow_add₀ (by norm_num), add_comm, hM, zpow_natCast]
    have e2 : (2 : ℚ) ^ N = 2 ^ (N - k) * 2 ^ k := by rw [← pow_add]; congr 1; omega
    push_cast
    rw [← e1]
    rw [e2]; field_simp
  rw [hc, zpow_neg, zpow_natCast] at hz
  have hz2 : ((D' : ℤ) : ℚ) * ((η * 2 ^ M + a * z0 * 2 ^ (N - k) : ℤ) : ℚ) =
      ((-z * 2 ^ N * (a : ℤ) ^ c : ℤ) : ℚ) := by
    rw [hUq]
    push_cast
    have : (D' : ℚ) * (-(((a : ℚ) ^ c)⁻¹ * ((η : ℚ) * 2 ^ q + a * (z0 / 2 ^ k)))) = z := hz
    field_simp at this ⊢
    linarith
  have hz3 : (D' : ℤ) * (η * 2 ^ M + a * z0 * 2 ^ (N - k)) = -z * 2 ^ N * (a : ℤ) ^ c := by
    exact_mod_cast hz2
  have hdvd : ((a : ℤ) ^ c) ∣ (D' : ℤ) * (η * 2 ^ M + a * z0 * 2 ^ (N - k)) :=
    ⟨-z * 2 ^ N, by rw [hz3]; ring⟩
  have hcop2 : IsCoprime (a : ℤ) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    have : Nat.Coprime a 2 := Nat.coprime_two_right.2 ha
    exact_mod_cast this
  have hcopη : IsCoprime (a : ℤ) η := by
    rcases hη with rfl | rfl
    · exact isCoprime_one_right
    · exact isCoprime_one_right.neg_right
  have hcop : IsCoprime (a : ℤ) (η * 2 ^ M + a * (z0 * 2 ^ (N - k))) := by
    have h1 : IsCoprime (a : ℤ) (η * 2 ^ M) := hcopη.mul_right (hcop2.pow_right)
    have := h1.add_mul_left_right (z0 * 2 ^ (N - k))
    exact this
  have hdvd2 : ((a : ℤ) ^ c) ∣ (D' : ℤ) := by
    refine IsCoprime.dvd_of_dvd_mul_right (z := η * 2 ^ M + a * z0 * 2 ^ (N - k)) ?_ hdvd
    have := hcop.pow_left (m := c)
    rwa [mul_assoc]
  exact_mod_cast hdvd2


theorem proj_neg (x : Fld) : proj (-x) = -proj x := by
  unfold proj
  rw [← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun i _ => by rw [coord_neg]; ring

theorem proj_sub (x y : Fld) : proj (x - y) = proj x - proj y := by
  rw [sub_eq_add_neg, proj_add, proj_neg]; ring

theorem proj_mono (c : ℚ) (n : ℤ) :
    proj (mono c n) = projWeight ((n % 20).toNat) * (c * 2 ^ (n / 20)) := by
  unfold proj
  simp only [coord_mono, mul_ite, mul_zero]
  rw [Finset.sum_ite_eq' (Finset.range 20) ((n % 20).toNat)]
  rw [if_pos (by simp; omega)]

theorem odd_witness (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) :
    ∃ e < 20, ∃ q : ℤ, ∃ y : ℚ, DyQ y ∧
      ratVec a η h m (rowU e 0) 19 =
        -((a : ℚ) ^ (Emin h m 0 - 10) * ((η : ℚ) * 2 ^ q + a * y)) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  obtain ⟨s, hs, hC⟩ := Cm_lead ha (η := η) hh m 0 (by omega)
  set γ := gam h m 0 with hγ
  obtain ⟨e, he20, heq⟩ : ∃ e : ℕ, e < 20 ∧ (γ + e) % 20 = 0 :=
    ⟨((-γ) % 20).toNat, by omega, by omega⟩
  obtain ⟨q, hq⟩ : ∃ q : ℤ, γ + e = 20 * q := ⟨(γ + e) / 20, by omega⟩
  refine ⟨e, he20, q, proj (tt ^ e * s), proj_DyQ (Ssub_mul (tt_pow_Ssub e) hs), ?_⟩
  unfold ratVec
  rw [if_neg (by norm_num), if_pos rfl, CU_row a η h m ℓ 0 e (by omega) hm, hC]
  have h1 : tt ^ e * (mono ((a : ℚ) ^ (Emin h m 0 - 10)) 0 *
      (algebraMap ℚ Fld (η : ℚ) * ccLead h m 0 + mono (a : ℚ) 0 * s)) =
      algebraMap ℚ Fld ((a : ℚ) ^ (Emin h m 0 - 10)) *
        (algebraMap ℚ Fld (η : ℚ) * (mono 1 ((γ + e : ℤ)) - mono 1 ((γ + e : ℤ) - 6)) +
          algebraMap ℚ Fld (a : ℚ) * (tt ^ e * s)) := by
    have : (tt : Fld) ^ e = mono 1 (e : ℤ) := by rw [← tt_zpow_eq_mono, zpow_natCast]
    rw [mono_zero_exp, mono_zero_exp]
    unfold ccLead
    rw [← hγ]
    rw [this]
    have e1 : mono (1 : ℚ) (e : ℤ) * mono 1 γ = mono 1 (γ + e) := by
      rw [mono_mul, add_comm]; simp
    have e2 : mono (1 : ℚ) (e : ℤ) * mono 1 (γ - 6) = mono 1 (γ + e - 6) := by
      rw [mono_mul, add_comm]; simp; ring_nf
    rw [← e1, ← e2]; ring
  rw [h1, proj_smul, proj_add, proj_smul, proj_smul, proj_sub, proj_mono, proj_mono]
  have n1 : ((γ + e : ℤ) % 20).toNat = 0 := by omega
  have n2 : ((γ + e : ℤ) - 6) % 20 = 14 := by omega
  have n3 : (γ + e : ℤ) / 20 = q := by omega
  rw [n1, n2, n3]
  have w0 : projWeight 0 = 1 := by simp [projWeight]
  have w14 : projWeight (Int.toNat 14) = 0 := by simp [projWeight]
  rw [w0, w14]
  ring


theorem b0Exp_eq (h m : ℕ) : b0Exp h m = (-(Emin h m 0 - 10)).toNat := by
  unfold b0Exp Emin
  push_cast
  simp only [add_zero]
  omega

theorem part1 (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (D' : ℕ) :
    (∀ e < 20, ∀ j ≤ ℓ, ∀ c < 21,
        ∃ z : ℤ, (D' : ℚ) * ratVec a η h m (rowU e j) c = z) ↔ denomD a h ℓ m ∣ D' := by
  constructor
  · intro H
    -- the 2-part
    have h2 : 2 ^ dExp h ℓ m ∣ D' := by
      obtain ⟨c, hc, hn⟩ := two_exact ha η hh ℓ m hm
      obtain ⟨z, hz⟩ := H 0 (by norm_num) ℓ le_rfl c hc
      have h1 : padicNorm 2 ((D' : ℚ)) * (2 : ℚ) ^ ((dExp h ℓ m : ℕ) : ℤ) ≤ 1 := by
        rw [← hn, ← padicNorm.mul, hz]
        exact padicNorm.of_int z
      have h3 : padicNorm 2 ((D' : ℤ) : ℚ) ≤ (2 : ℚ) ^ (-(dExp h ℓ m : ℤ)) := by
        rw [zpow_neg, ← one_div, le_div_iff₀ (by positivity)]
        exact h1
      have := (padicNorm.dvd_iff_norm_le (p := 2) (n := dExp h ℓ m) (z := (D' : ℤ))).2 (by simpa using h3)
      exact_mod_cast this
    -- the odd part
    have h3 : a ^ b0Exp h m ∣ D' := by
      obtain ⟨e, he, q, y, hy, hv⟩ := odd_witness ha hη hh ℓ m hm
      obtain ⟨z, hz⟩ := H e he 0 (Nat.zero_le _) 19 (by norm_num)
      rw [hv] at hz
      rw [b0Exp_eq]
      exact odd_exact ha hη _ q y hy D' z hz
    exact Nat.Coprime.mul_dvd_of_dvd_of_dvd ((Nat.coprime_two_left.2 ha).pow _ _) h2 h3
  · rintro ⟨k, rfl⟩ e he j hj c hc
    obtain ⟨z, hz⟩ := entry_int ha hη hh ℓ m hm e j hj c hc
    exact ⟨k * z, by rw [Nat.cast_mul, mul_assoc, mul_left_comm, hz]; push_cast; ring⟩

end Collatz.L3663
