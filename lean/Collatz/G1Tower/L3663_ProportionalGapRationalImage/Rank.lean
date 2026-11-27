/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Rank.lean -- nonvanishing of
`A_0` and of `W = A_1 C_0 - A_0 C_1` from the leading terms, two independent
integer forms, and the rank two of the integer image: the third conjunct of
claim L3663.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Forms

namespace Collatz.L3663

open Polynomial Collatz.L3650

variable {a : ℕ}

theorem sum_coord (x : Fld) :
    x = ∑ i ∈ Finset.range 20, algebraMap ℚ Fld (coord x i) * tt ^ i := by
  induction x using AdjoinRoot.induction_on with
  | ih p =>
    have hm := monic_X_pow_sub_C (2 : ℚ) (by norm_num : (20 : ℕ) ≠ 0)
    have hr : AdjoinRoot.modByMonicHom hm (AdjoinRoot.mk tPoly p) = p %ₘ tPoly :=
      AdjoinRoot.modByMonicHom_mk hm p
    have hdeg : (p %ₘ tPoly).natDegree < 20 := by
      have := natDegree_modByMonic_lt p hm (fun h1 => by
        have := congrArg natDegree h1
        rw [natDegree_X_pow_sub_C] at this; simp at this)
      rwa [natDegree_X_pow_sub_C] at this
    have h1 : AdjoinRoot.mk tPoly p = AdjoinRoot.mk tPoly (p %ₘ tPoly) :=
      (AdjoinRoot.mk_leftInverse hm (AdjoinRoot.mk tPoly p)).symm.trans (by rw [hr])
    conv_lhs => rw [h1, Polynomial.as_sum_range' (p %ₘ tPoly) 20 hdeg]
    rw [map_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← C_mul_X_pow_eq_monomial, map_mul, map_pow, AdjoinRoot.mk_C, AdjoinRoot.mk_X, coord_mk]
    rfl

theorem exists_proj_ne {W : Fld} (hW : W ≠ 0) : ∃ e < 20, proj (W * tt ^ e) ≠ 0 := by
  by_contra hcon0
  have hcon : ∀ e < 20, proj (W * tt ^ e) = 0 := fun e he => by
    by_contra hne; exact hcon0 ⟨e, he, hne⟩
  have h1 : W * W⁻¹ = 1 := mul_inv_cancel₀ hW
  have h2 := sum_coord W⁻¹
  have h3 : proj (W * W⁻¹) = ∑ i ∈ Finset.range 20, coord W⁻¹ i * proj (W * tt ^ i) := by
    conv_lhs => rw [h2]
    rw [Finset.mul_sum, proj_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [mul_left_comm, proj_smul]
  rw [h1, proj_one] at h3
  have : ∑ i ∈ Finset.range 20, coord W⁻¹ i * proj (W * tt ^ i) = 0 :=
    Finset.sum_eq_zero fun i hi => by rw [hcon i (Finset.mem_range.1 hi), mul_zero]
  rw [this] at h3
  exact one_ne_zero h3

theorem exists_int_poly (x : Fld) : ∃ (N : ℕ) (P : ℤ[X]), 0 < N ∧ aeval tt P = (N : Fld) * x := by
  obtain ⟨N, hN⟩ : ∃ N : ℕ, N = ∏ i ∈ Finset.range 20, (coord x i).den := ⟨_, rfl⟩
  have hex : ∀ i ∈ Finset.range 20, ∃ z : ℤ, (z : ℚ) = N * coord x i := by
    intro i hi
    obtain ⟨c, hc⟩ : (coord x i).den ∣ N := by
      rw [hN]; exact Finset.dvd_prod_of_mem (fun i => (coord x i).den) hi
    refine ⟨c * (coord x i).num, ?_⟩
    have h1 := Rat.mul_den_eq_num (coord x i)
    have hc' : (N : ℚ) = (coord x i).den * c := by exact_mod_cast hc
    rw [hc']; push_cast; rw [← h1]; ring
  choose! z hz using hex
  refine ⟨N, ∑ i ∈ Finset.range 20, C (z i) * X ^ i, by rw [hN]; exact Finset.prod_pos fun i _ => (coord x i).den_pos, ?_⟩
  rw [map_sum]
  conv_rhs => rw [sum_coord x, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [map_mul, aeval_C, aeval_X_pow, ← mul_assoc]
  congr 1
  rw [← map_natCast (algebraMap ℚ Fld), ← map_mul, ← hz i hi]
  simp


theorem unit_ne (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) (q : ℤ) (y : ℚ)
    (hy : DyQ y) : (η : ℚ) * 2 ^ q ≠ (a : ℚ) * y := by
  intro H
  obtain ⟨z, k, rfl⟩ := hy
  obtain ⟨M, hM⟩ : ∃ M : ℕ, q + ((k + (-q).toNat : ℕ) : ℤ) = M :=
    ⟨(q + ((k + (-q).toNat : ℕ) : ℤ)).toNat, by omega⟩
  set N : ℕ := k + (-q).toNat with hN
  have e1 : (2 : ℚ) ^ N * (2 : ℚ) ^ q = 2 ^ M := by
    rw [← zpow_natCast, ← zpow_add₀ (by norm_num), add_comm, hM, zpow_natCast]
  have e2 : (2 : ℚ) ^ N = 2 ^ (N - k) * 2 ^ k := by rw [← pow_add]; congr 1; omega
  have H2 : ((η * 2 ^ M : ℤ) : ℚ) = ((a * (z * 2 ^ (N - k)) : ℤ) : ℚ) := by
    push_cast
    rw [← e1]
    have : (η : ℚ) * (2 ^ N * 2 ^ q) = 2 ^ N * ((η : ℚ) * 2 ^ q) := by ring
    rw [this, H, e2]
    field_simp
  have H3 : η * 2 ^ M = (a : ℤ) * (z * 2 ^ (N - k)) := by exact_mod_cast H2
  have hcop2 : IsCoprime (a : ℤ) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    have : Nat.Coprime a 2 := Nat.coprime_two_right.2 ha
    exact_mod_cast this
  have hcopη : IsCoprime (a : ℤ) η := by
    rcases hη with rfl | rfl
    · exact isCoprime_one_right
    · exact isCoprime_one_right.neg_right
  have hcop : IsCoprime (a : ℤ) (η * 2 ^ M) := hcopη.mul_right hcop2.pow_right
  have hdvd : (a : ℤ) ∣ η * 2 ^ M := ⟨_, H3⟩
  have hu := hcop.isUnit_of_dvd' (dvd_refl _) hdvd
  rcases Int.isUnit_iff.1 hu with h1 | h1 <;> omega

theorem lead_diff (ha : a ≠ 0) {e1 f0 e0 f1 : ℤ} (hg : e1 + f0 + 1 ≤ e0 + f1)
    {c1 c0' c0 c1' s1 t0 s0 t1 : Fld} (hc1 : c1 ∈ Ssub) (hc0' : c0' ∈ Ssub) (hc0 : c0 ∈ Ssub)
    (hc1' : c1' ∈ Ssub) (hs1 : s1 ∈ Ssub) (ht0 : t0 ∈ Ssub) (hs0 : s0 ∈ Ssub) (ht1 : t1 ∈ Ssub)
    (h : mono ((a : ℚ) ^ e1) 0 * (c1 + mono (a : ℚ) 0 * s1) *
        (mono ((a : ℚ) ^ f0) 0 * (c0' + mono (a : ℚ) 0 * t0)) =
      mono ((a : ℚ) ^ e0) 0 * (c0 + mono (a : ℚ) 0 * s0) *
        (mono ((a : ℚ) ^ f1) 0 * (c1' + mono (a : ℚ) 0 * t1))) :
    ∃ σ ∈ Ssub, c1 * c0' = -(mono (a : ℚ) 0 * σ) := by
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha
  obtain ⟨g, hg'⟩ : ∃ g : ℕ, e0 + f1 = e1 + f0 + 1 + g := ⟨(e0 + f1 - (e1 + f0 + 1)).toNat, by omega⟩
  have hK : mono ((a : ℚ) ^ e0) 0 * mono ((a : ℚ) ^ f1) 0 =
      mono ((a : ℚ) ^ e1) 0 * mono ((a : ℚ) ^ f0) 0 * (mono (a : ℚ) 0 * mono ((a : ℚ) ^ g) 0) := by
    simp only [mono_mul, add_zero]
    congr 1
    rw [← zpow_add₀ ha', hg']
    simp only [zpow_add₀ ha', zpow_natCast, zpow_one]
    ring
  have hPQ : mono ((a : ℚ) ^ e1) 0 * mono ((a : ℚ) ^ f0) 0 ≠ 0 := by
    rw [mono_mul]
    exact mono_ne_zero (mul_ne_zero (zpow_ne_zero _ ha') (zpow_ne_zero _ ha')) _
  have h2 : (c1 + mono (a : ℚ) 0 * s1) * (c0' + mono (a : ℚ) 0 * t0) =
      mono (a : ℚ) 0 * mono ((a : ℚ) ^ g) 0 *
        ((c0 + mono (a : ℚ) 0 * s0) * (c1' + mono (a : ℚ) 0 * t1)) := by
    generalize mono ((a : ℚ) ^ e1) 0 = P at hK hPQ h
    generalize mono ((a : ℚ) ^ f0) 0 = Q at hK hPQ h
    generalize mono ((a : ℚ) ^ e0) 0 = R at hK h
    generalize mono ((a : ℚ) ^ f1) 0 = S at hK h
    generalize mono (a : ℚ) 0 = A at hK h ⊢
    generalize mono ((a : ℚ) ^ g) 0 = K at hK h ⊢
    have h3 : (P * Q) * ((c1 + A * s1) * (c0' + A * t0)) =
        (P * Q) * (A * K * ((c0 + A * s0) * (c1' + A * t1))) := by
      calc (P * Q) * ((c1 + A * s1) * (c0' + A * t0))
          = P * (c1 + A * s1) * (Q * (c0' + A * t0)) := by ring
        _ = R * (c0 + A * s0) * (S * (c1' + A * t1)) := h
        _ = (R * S) * ((c0 + A * s0) * (c1' + A * t1)) := by ring
        _ = _ := by rw [hK]; ring
    exact mul_left_cancel₀ hPQ h3
  have hA : mono (a : ℚ) 0 ∈ Ssub := by
    rw [mono_zero_exp]; exact algebraMap_mem_Ssub (by exact_mod_cast DyQ_int a)
  have hAg : mono ((a : ℚ) ^ g) 0 ∈ Ssub := by
    rw [mono_zero_exp]; exact algebraMap_mem_Ssub (DyQ_nat_pow a g)
  refine ⟨c1 * t0 + s1 * c0' + mono (a : ℚ) 0 * (s1 * t0) -
    mono ((a : ℚ) ^ g) 0 * ((c0 + mono (a : ℚ) 0 * s0) * (c1' + mono (a : ℚ) 0 * t1)), ?_, ?_⟩
  · refine sub_mem (add_mem (add_mem (Ssub_mul hc1 ht0) (Ssub_mul hs1 hc0'))
      (Ssub_mul hA (Ssub_mul hs1 ht0))) (Ssub_mul hAg (Ssub_mul (add_mem hc0 (Ssub_mul hA hs0))
        (add_mem hc1' (Ssub_mul hA ht1))))
  · linear_combination h2


theorem Aj_ne (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) (m j : ℕ) (hL : 2 * h + j ≤ m) :
    Aj a h m j ≠ 0 := by
  have ha0 : a ≠ 0 := by omega
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha0
  obtain ⟨s, hs, hA⟩ := Aj_lead ha hh m j hL
  intro H0
  rw [hA] at H0
  have h1 := (mul_eq_zero.1 H0).resolve_left (mono_ne_zero (zpow_ne_zero _ ha') _)
  set n : ℤ := -(26 * (T1 (2 * h + j) : ℤ)) with hn
  have h2 : tt ^ n = -(mono (a : ℚ) 0 * s) := eq_neg_of_add_eq_zero_left h1
  have h3 := congrArg (fun x => coord x ((n % 20).toNat)) h2
  simp only [tt_zpow_eq_mono, coord_neg, mono_zero_exp, coord_smul, coord_mono, if_true] at h3
  exact unit_ne ha ha3 (η := 1) (Or.inl rfl) (n / 20) (-coord s ((n % 20).toNat))
    (DyQ_neg (Ssub_coord hs _)) (by push_cast; linarith)

theorem W_ne (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (m : ℕ) (hL : 2 * h + 1 ≤ m) :
    Aj a h m 1 * Cm a η h m (X ^ 0) - Aj a h m 0 * Cm a η h m (X ^ 1) ≠ 0 := by
  have ha0 : a ≠ 0 := by omega
  intro H0
  have hEq : Aj a h m 1 * Cm a η h m (X ^ 0) = Aj a h m 0 * Cm a η h m (X ^ 1) := sub_eq_zero.1 H0
  obtain ⟨sA1, hsA1, hA1⟩ := Aj_lead ha hh m 1 hL
  obtain ⟨sA0, hsA0, hA0⟩ := Aj_lead ha hh m 0 (by omega)
  obtain ⟨sC0, hsC0, hC0⟩ := Cm_lead ha (η := η) hh m 0 (by omega)
  obtain ⟨sC1, hsC1, hC1⟩ := Cm_lead ha (η := η) hh m 1 hL
  have hEm : Emin h m 1 = Emin h m 0 + ((m : ℤ) + 11) := by unfold Emin; push_cast; ring
  have hT : T1 (2 * h + 1) = T1 (2 * h) + (2 * h + 1) := T1_succ (2 * h)
  have hge : (T1 (2 * h + 1) : ℤ) + (Emin h m 0 - 10) + 1 ≤ (T1 (2 * h + 0) : ℤ) + (Emin h m 1 - 10) := by
    rw [hEm]; simp only [add_zero]; rw [hT]; push_cast; omega
  rw [hA1, hC0, hA0, hC1] at hEq
  obtain ⟨σ, hσ, hrel⟩ := lead_diff ha0 hge (tt_zpow_mem_Ssub _)
    (Ssub_mul (algebraMap_mem_Ssub (DyQ_int η)) (ccLead_mem h m 0)) (tt_zpow_mem_Ssub _)
    (Ssub_mul (algebraMap_mem_Ssub (DyQ_int η)) (ccLead_mem h m 1)) hsA1 hsC0 hsA0 hsC1 hEq
  set n1 : ℤ := -(26 * (T1 (2 * h + 1) : ℤ)) with hn1
  set γ := gam h m 0 with hγ
  have hL2 : tt ^ n1 * (algebraMap ℚ Fld (η : ℚ) * ccLead h m 0) =
      algebraMap ℚ Fld (η : ℚ) * (mono 1 (n1 + γ) - mono 1 (n1 + γ - 6)) := by
    unfold ccLead
    rw [← hγ, tt_zpow_eq_mono]
    have e1 : mono (1 : ℚ) n1 * mono 1 γ = mono 1 (n1 + γ) := by rw [mono_mul]; simp
    have e2 : mono (1 : ℚ) n1 * mono 1 (γ - 6) = mono 1 (n1 + γ - 6) := by
      rw [mono_mul]; simp; ring_nf
    rw [← e1, ← e2]; ring
  rw [hL2] at hrel
  have h3 := congrArg (fun x => coord x (((n1 + γ) % 20).toNat)) hrel
  have hne : ((n1 + γ) % 20).toNat ≠ ((n1 + γ - 6) % 20).toNat := by omega
  simp only [coord_neg, mono_zero_exp, coord_smul, coord_sub, coord_mono, if_true, hne, if_false,
    sub_zero, mul_one, one_mul] at h3
  exact unit_ne ha ha3 hη ((n1 + γ) / 20) (-coord σ (((n1 + γ) % 20).toNat))
    (DyQ_neg (Ssub_coord hσ _)) (by push_cast; linarith)


theorem liftU_C_X (P0 P1 : ℤ[X]) :
    liftU (C P0 + C P1 * X) = C (aeval tt P0 : Fld) + C (aeval tt P1 : Fld) * X := by
  unfold liftU
  rw [Polynomial.map_add, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_C, Polynomial.map_X]
  rfl

theorem natDegree_C_X_le (P0 P1 : ℤ[X]) : (C P0 + C P1 * X : ℤ[X][X]).natDegree ≤ 1 := by
  refine (natDegree_add_le _ _).trans (max_le (by simp) ?_)
  exact (natDegree_C_mul_le _ _).trans natDegree_X_le

theorem Am_lin2 (a h m : ℕ) (u0 u1 : Fld) :
    Am a h m (C u0 + C u1 * X) = u0 * Aj a h m 0 + u1 * Aj a h m 1 := by
  rw [Am_add]
  have e0 : (C u0 : Fld[X]) = C u0 * X ^ 0 := by simp
  have e1 : (C u1 * X : Fld[X]) = C u1 * X ^ 1 := by simp
  rw [e0, e1, Am_Cmul, Am_Cmul]; rfl

theorem Cm_lin2 (a : ℕ) (η : ℤ) (h m : ℕ) (u0 u1 : Fld) :
    Cm a η h m (C u0 + C u1 * X) = u0 * Cm a η h m (X ^ 0) + u1 * Cm a η h m (X ^ 1) := by
  rw [Cm_add]
  have e0 : (C u0 : Fld[X]) = C u0 * X ^ 0 := by simp
  have e1 : (C u1 * X : Fld[X]) = C u1 * X ^ 1 := by simp
  rw [e0, e1, Cm_Cmul, Cm_Cmul]

theorem exists_form (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (ℓ m : ℕ)
    (hm : 2 * h + ℓ ≤ m) (U : ℤ[X][X]) (hU : U.natDegree ≤ ℓ) (q : ℚ)
    (hq : AU a h m (liftU U) = algebraMap ℚ Fld q) :
    ∃ p : ℤ × ℤ, IsForm a η h ℓ m U q p := by
  obtain ⟨hA, hC⟩ := form_int ha hη hh ℓ m hm U hU q hq
  obtain ⟨z1, hz1⟩ := mem_ZQ.1 hA
  obtain ⟨z2, hz2⟩ := mem_ZQ.1 hC
  refine ⟨(z1, -z2), hq, hz1.symm ▸ rfl, ?_⟩
  push_cast; rw [hz2]; ring


theorem denomD_pos (ha : Odd a) (h ℓ m : ℕ) : 0 < denomD a h ℓ m := by
  have : 0 < a := by rcases ha with ⟨k, rfl⟩; omega
  unfold denomD; positivity

theorem member1 (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m) (hℓ : 1 ≤ ℓ) :
    ∃ p ∈ integerImage a η h ℓ m, p.1 = 0 ∧ p.2 ≠ 0 := by
  obtain ⟨N0, P0, hN0, hP0⟩ := exists_int_poly (Aj a h m 0)
  obtain ⟨N1, P1, hN1, hP1⟩ := exists_int_poly (Aj a h m 1)
  have hW := W_ne ha ha3 hη hh m (by omega)
  obtain ⟨e, he, hpe⟩ := exists_proj_ne hW
  set U : ℤ[X][X] := C ((N0 : ℤ[X]) * P1 * X ^ e) + C (-((N1 : ℤ[X]) * P0 * X ^ e)) * X with hU
  have hUd : U.natDegree ≤ ℓ := (natDegree_C_X_le _ _).trans hℓ
  have hL : liftU U = C ((N0 : Fld) * (N1 * Aj a h m 1) * tt ^ e) +
      C (-((N1 : Fld) * (N0 * Aj a h m 0) * tt ^ e)) * X := by
    rw [hU, liftU_C_X]
    simp only [map_mul, map_neg, map_natCast, aeval_X_pow, aeval_X, hP0, hP1]
  have hd := Pdeg_le a h m ℓ hm U hUd
  have hAm : Am a h m (liftU U) = 0 := by
    rw [hL, Am_lin2]; ring
  have hq : AU a h m (liftU U) = algebraMap ℚ Fld 0 := by
    rw [AU_eq_Am a h m _ hd, hAm, map_zero]
  obtain ⟨p, hp⟩ := exists_form ha hη hh ℓ m hm U hUd 0 hq
  have hCU : CU a η h m (liftU U) = algebraMap ℚ Fld ((N0 : ℚ) * N1) *
      ((Aj a h m 1 * Cm a η h m (X ^ 0) - Aj a h m 0 * Cm a η h m (X ^ 1)) * tt ^ e) := by
    rw [CU_eq_Cm a η h m _ hd, hL, Cm_lin2]
    simp only [map_mul, map_natCast]
    ring
  obtain ⟨_, hp1, hp2⟩ := hp
  refine ⟨p, ⟨U, hUd, 0, ⟨hq, hp1, hp2⟩⟩, ?_, ?_⟩
  · have : (p.1 : ℚ) = 0 := by rw [hp1]; simp
    exact_mod_cast this
  · intro h0
    have h1 : (p.2 : ℚ) = 0 := by exact_mod_cast h0
    rw [hp2, hCU, proj_smul] at h1
    have hD : (0 : ℚ) < (denomD a h ℓ m : ℚ) := by exact_mod_cast denomD_pos ha h ℓ m
    have hN : (0 : ℚ) < (N0 : ℚ) * N1 := by
      have : (0 : ℚ) < N0 := by exact_mod_cast hN0
      have : (0 : ℚ) < N1 := by exact_mod_cast hN1
      positivity
    have : proj ((Aj a h m 1 * Cm a η h m (X ^ 0) - Aj a h m 0 * Cm a η h m (X ^ 1)) * tt ^ e) = 0 := by
      have h2 : -(denomD a h ℓ m : ℚ) * (((N0 : ℚ) * N1) * proj ((Aj a h m 1 * Cm a η h m (X ^ 0) -
        Aj a h m 0 * Cm a η h m (X ^ 1)) * tt ^ e)) = 0 := h1
      rcases mul_eq_zero.1 h2 with h3 | h3
      · linarith
      · rcases mul_eq_zero.1 h3 with h4 | h4
        · linarith
        · exact h4
    exact hpe this


theorem member2 (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m) :
    ∃ p ∈ integerImage a η h ℓ m, p.1 ≠ 0 := by
  have hA0 := Aj_ne ha ha3 hh m 0 (by omega)
  obtain ⟨N, P, hN, hP⟩ := exists_int_poly (Aj a h m 0)⁻¹
  have hUd : (C P : ℤ[X][X]).natDegree ≤ ℓ := by simp
  have hL : liftU (C P) = C (aeval tt P : Fld) := by
    unfold liftU; rw [Polynomial.map_C]; rfl
  have hd := Pdeg_le a h m ℓ hm (C P) hUd
  have hAm : Am a h m (liftU (C P)) = (N : Fld) := by
    rw [hL]
    have : (C (aeval tt P : Fld) : Fld[X]) = C (aeval tt P : Fld) * X ^ 0 := by simp
    rw [this, Am_Cmul, hP]
    show (N : Fld) * (Aj a h m 0)⁻¹ * Aj a h m 0 = N
    rw [mul_assoc, inv_mul_cancel₀ hA0, mul_one]
  have hq : AU a h m (liftU (C P)) = algebraMap ℚ Fld (N : ℚ) := by
    rw [AU_eq_Am a h m _ hd, hAm, map_natCast]
  obtain ⟨p, hp⟩ := exists_form ha hη hh ℓ m hm (C P) hUd (N : ℚ) hq
  refine ⟨p, ⟨C P, hUd, N, hp⟩, ?_⟩
  intro h0
  have h1 : (p.1 : ℚ) = 0 := by exact_mod_cast h0
  rw [hp.2.1] at h1
  have hD : (0 : ℚ) < (denomD a h ℓ m : ℚ) := by exact_mod_cast denomD_pos ha h ℓ m
  have hN' : (0 : ℚ) < N := by exact_mod_cast hN
  have : 0 < (denomD a h ℓ m : ℚ) * N := by positivity
  linarith

theorem rank_two (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (ℓ m : ℕ) (hm : 2 * h + ℓ ≤ m) (hℓ : 1 ≤ ℓ) :
    Module.finrank ℤ (Submodule.span ℤ (integerImage a η h ℓ m)) = 2 := by
  obtain ⟨p1, hp1, h10, h12⟩ := member1 ha ha3 hη hh ℓ m hm hℓ
  obtain ⟨p2, hp2, h21⟩ := member2 ha ha3 hη hh ℓ m hm
  have hli : LinearIndependent ℤ ![p1, p2] := by
    rw [LinearIndependent.pair_iff]
    intro s t hst
    have h1 : s • p1 + t • p2 = (0 : ℤ × ℤ) := hst
    have e1 : t * p2.1 = 0 := by
      have := congrArg Prod.fst h1
      simpa [h10] using this
    have ht : t = 0 := by
      rcases mul_eq_zero.1 e1 with h | h
      · exact h
      · exact absurd h h21
    subst ht
    have e2 : s * p1.2 = 0 := by
      have := congrArg Prod.snd h1
      simpa using this
    rcases mul_eq_zero.1 e2 with h | h
    · exact ⟨h, rfl⟩
    · exact absurd h h12
  have hlow : 2 ≤ Module.finrank ℤ (Submodule.span ℤ (integerImage a η h ℓ m)) := by
    have h1 : Module.finrank ℤ (Submodule.span ℤ (Set.range ![p1, p2])) = 2 := by
      rw [finrank_span_eq_card hli]; simp
    rw [← h1]
    refine Submodule.finrank_mono (Submodule.span_mono ?_)
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact hp1
    · exact hp2
  have hup : Module.finrank ℤ (Submodule.span ℤ (integerImage a η h ℓ m)) ≤ 2 := by
    have := Submodule.finrank_le (Submodule.span ℤ (integerImage a η h ℓ m))
    simpa using this
  omega

end Collatz.L3663
