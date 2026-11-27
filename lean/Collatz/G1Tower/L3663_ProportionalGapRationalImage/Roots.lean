/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Roots.lean -- the roots
`r^(-k)/z_s` of `H` as monomials, the coefficient bounds of `H = ∏ (v - root)`
in the 2-adic and `a`-adic filtrations, the exact constant coefficient, the
cheapest root and the three top coefficients of `H`.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Basic

namespace Collatz.L3663

open Polynomial

variable {a : ℕ}

theorem ring_inverse_eq (x : Fld) : Ring.inverse x = x⁻¹ := congrFun Ring.inverse_eq_inv' x

theorem rr_eq : rr a = mono ((a : ℚ)⁻¹) 26 := by simp [rr, mono]

theorem z0_eq : z0 a = mono (((a : ℚ) ^ 11)⁻¹) 295 := by simp [z0, mono]

theorem z1_eq : z1 a = mono (((a : ℚ) ^ 11)⁻¹ * ((a : ℚ) / 2)) 295 := by
  have := mono_mul (((a : ℚ) ^ 11)⁻¹) ((a : ℚ) / 2) 295 0
  rw [mono_zero_exp] at this
  rw [z1, z0_eq]; simpa using this

theorem zSrc_zero : zSrc a 0 = z0 a := by simp [zSrc]

theorem zSrc_one : zSrc a 1 = z1 a := by simp [zSrc]

theorem rInvPow_eq (ha : a ≠ 0) (p : ℕ) : rInvPow a p = mono ((a : ℚ) ^ p) (-(26 * p)) := by
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha
  unfold rInvPow
  rw [ring_inverse_eq, rr_eq, mono_pow, mono_inv]
  congr 1
  rw [inv_pow, inv_inv]

theorem rootVal_zero (ha : a ≠ 0) (k : ℕ) :
    rootVal a k 0 = mono ((a : ℚ) ^ (k + 11)) (-(26 * k + 295)) := by
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha
  unfold rootVal
  rw [ring_inverse_eq, zSrc_zero, rr_eq, z0_eq, mono_pow, mono_mul, mono_inv]
  congr 1
  rw [mul_inv, inv_pow, inv_inv, inv_inv, pow_add]

theorem rootVal_one (ha : a ≠ 0) (k : ℕ) :
    rootVal a k 1 = mono (2 * (a : ℚ) ^ (k + 10)) (-(26 * k + 295)) := by
  have ha' : (a : ℚ) ≠ 0 := by exact_mod_cast ha
  unfold rootVal
  rw [ring_inverse_eq, zSrc_one, rr_eq, z1_eq, mono_pow, mono_mul, mono_inv]
  congr 1
  simp only [mul_inv, inv_pow, inv_inv, inv_div]
  field_simp
  ring

theorem tri_two_mul (n : ℕ) : 2 * (n * (n - 1) / 2) = n * (n - 1) := by
  have : Even (n * (n - 1)) := by
    rcases n with _ | n
    · simp
    · simpa [mul_comm] using Nat.even_mul_succ_self n
  obtain ⟨r, hr⟩ := this
  omega

theorem thetaCoeff_zero (n : ℕ) :
    thetaCoeff a 0 n = mono (((a : ℚ) ^ (n * (n - 1) / 2 + 11 * n))⁻¹)
      ((26 * (n * (n - 1) / 2 : ℕ) + 295 * n : ℕ)) := by
  unfold thetaCoeff
  rw [zSrc_zero, rr_eq, z0_eq, mono_pow, mono_pow, mono_mul]
  congr 1
  rw [pow_add, mul_inv, inv_pow, inv_pow, ← pow_mul]

theorem thetaCoeff_one (n : ℕ) :
    thetaCoeff a 1 n = mono (((a : ℚ) ^ (n * (n - 1) / 2 + 11 * n))⁻¹ * ((a : ℚ) / 2) ^ n)
      ((26 * (n * (n - 1) / 2 : ℕ) + 295 * n : ℕ)) := by
  unfold thetaCoeff
  rw [zSrc_one, rr_eq, z1_eq, mono_pow, mono_pow, mono_mul]
  congr 1
  rw [pow_add, mul_inv, mul_pow, inv_pow (((a : ℚ) ^ 11)), pow_mul, mul_assoc, inv_pow]


theorem Wsub_idx {n n' : ℤ} {x : Fld} (h : n = n') (hx : x ∈ Wsub n) : x ∈ Wsub n' := h ▸ hx

theorem InA_idx {e e' : ℤ} {x : Fld} (h : e = e') (hx : InA a e x) : InA a e' x := h ▸ hx

theorem prod_mono {ι : Type*} (s : Finset ι) (c : ι → ℚ) (n : ι → ℤ) :
    ∏ x ∈ s, mono (c x) (n x) = mono (∏ x ∈ s, c x) (∑ x ∈ s, n x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [mono_one]
  | insert x s hx ih => rw [Finset.prod_insert hx, Finset.prod_insert hx, Finset.sum_insert hx, ih,
      mono_mul]

theorem coeff_prod_Wsub {ι : Type*} [DecidableEq ι] (T : Finset ι) (ρ : ι → Fld) (w : ι → ℤ)
    (u : ℤ) (hρ : ∀ x ∈ T, ρ x ∈ Wsub (-w x)) (hu : ∀ x ∈ T, u ≤ w x) (i : ℕ) :
    (∏ x ∈ T, (X - C (ρ x))).coeff i ∈ Wsub (-(∑ x ∈ T, w x) + i * u) := by
  induction T using Finset.induction_on generalizing i with
  | empty =>
    simp only [Finset.prod_empty, Finset.sum_empty, coeff_one]
    split_ifs with h
    · subst h; exact Wsub_idx (by simp) Wsub_one
    · exact zero_mem _
  | insert y T hy ih =>
    have ih' := ih (fun x hx => hρ x (Finset.mem_insert_of_mem hx))
      (fun x hx => hu x (Finset.mem_insert_of_mem hx))
    have hρy := hρ y (Finset.mem_insert_self _ _)
    have huy := hu y (Finset.mem_insert_self _ _)
    rw [Finset.prod_insert hy, Finset.sum_insert hy, sub_mul, coeff_sub, coeff_C_mul]
    cases i with
    | zero =>
      rw [coeff_X_mul_zero]
      refine sub_mem (zero_mem _) (Wsub_idx ?_ (Wsub_mul hρy (ih' 0)))
      push_cast; ring
    | succ i =>
      rw [coeff_X_mul]
      refine sub_mem (Wsub_anti ?_ (ih' i)) (Wsub_idx ?_ (Wsub_mul hρy (ih' (i + 1))))
      · push_cast; linarith
      · push_cast; ring

theorem coeff_prod_InA (ha : a ≠ 0) {ι : Type*} [DecidableEq ι] (T : Finset ι) (ρ : ι → Fld)
    (u : ℕ) (hρ : ∀ x ∈ T, InA a u (ρ x)) (i : ℕ) :
    InA a (((T.card - i : ℕ) : ℤ) * u) ((∏ x ∈ T, (X - C (ρ x))).coeff i) := by
  induction T using Finset.induction_on generalizing i with
  | empty =>
    simp only [Finset.prod_empty, coeff_one, Finset.card_empty]
    split_ifs with h
    · subst h; exact InA_idx (by simp) (InA_of_Ssub Ssub_one)
    · exact InA_zero ha _
  | insert y T hy ih =>
    have ih' := ih (fun x hx => hρ x (Finset.mem_insert_of_mem hx))
    have hρy := hρ y (Finset.mem_insert_self _ _)
    rw [Finset.prod_insert hy, sub_mul, coeff_sub, coeff_C_mul, Finset.card_insert_of_notMem hy]
    cases i with
    | zero =>
      rw [coeff_X_mul_zero]
      refine InA_sub (InA_zero ha _) (InA_idx ?_ (InA_mul ha hρy (ih' 0)))
      simp only [Nat.sub_zero]; push_cast; ring
    | succ i =>
      rw [coeff_X_mul]
      refine InA_sub (InA_idx (by rw [Nat.add_sub_add_right]) (ih' i)) ?_
      by_cases hi : i + 1 ≤ T.card
      · refine InA_idx ?_ (InA_mul ha hρy (ih' (i + 1)))
        have : T.card + 1 - (i + 1) = (T.card - (i + 1)) + 1 := by omega
        rw [this]; push_cast; ring
      · refine InA_mono_exp ha ?_ (InA_mul ha hρy (ih' (i + 1)))
        have h0 : T.card + 1 - (i + 1) = 0 := by omega
        rw [h0]
        have h1 : T.card - (i + 1) = 0 := by omega
        rw [h1]; simp


theorem padicNorm_odd_pow {a : ℕ} (ha : Odd a) (n : ℕ) : padicNorm 2 ((a : ℚ) ^ n) = 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, padicNorm.mul, ih, one_mul]
    have : ¬ 2 ∣ a := by
      rcases ha with ⟨k, rfl⟩; omega
    exact (padicNorm.nat_eq_one_iff a).2 this

theorem B20_odd_pow {a : ℕ} (ha : Odd a) (n : ℕ) {e : ℤ} (he : 0 ≤ e) : B20 ((a : ℚ) ^ n) e := by
  unfold B20
  rw [padicNorm_odd_pow ha, one_pow]
  exact one_le_zpow₀ (by norm_num) he

/-- the pair `(s, k)` indexing the roots of `H` -/
def rootSet (h m : ℕ) : Finset (Fin 2 × ℕ) := Finset.univ ×ˢ Finset.Icc (m + 1) (m + h)

theorem Hpoly_eq (a h m : ℕ) :
    Hpoly a h m = ∏ p ∈ rootSet h m, (X - C (rootVal a p.2 p.1)) := by
  unfold Hpoly rootSet; rw [Finset.prod_product]

theorem card_rootSet (h m : ℕ) : (rootSet h m).card = 2 * h := by
  unfold rootSet; simp

/-- `-ord₂` of the root `(s, k)` -/
def rootW (p : Fin 2 × ℕ) : ℤ := 26 * p.2 + (if p.1 = 0 then 295 else 275)

/-- the coefficient of the root monomial -/
def rootCoef (a : ℕ) (p : Fin 2 × ℕ) : ℚ :=
  if p.1 = 0 then (a : ℚ) ^ (p.2 + 11) else 2 * (a : ℚ) ^ (p.2 + 10)

theorem rootVal_eq (ha : a ≠ 0) (p : Fin 2 × ℕ) :
    rootVal a p.2 p.1 = mono (rootCoef a p) (-(26 * p.2 + 295)) := by
  rcases p with ⟨s, k⟩
  fin_cases s
  · simp [rootCoef, rootVal_zero ha]
  · simp [rootCoef, rootVal_one ha]

theorem rootVal_mem_W (ha : Odd a) (p : Fin 2 × ℕ) : rootVal a p.2 p.1 ∈ Wsub (-rootW p) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [rootVal_eq ha0]
  apply mono_mem_Wsub
  unfold rootCoef rootW
  split_ifs with h0
  · refine B20_odd_pow ha _ (by omega)
  · have h1 := B20_mul (B20_two_zpow 1) (B20_odd_pow ha (p.2 + 10) (le_refl 0))
    simp only [zpow_one, mul_neg, mul_one] at h1
    refine B20_mono h1 ?_
    omega

theorem sum_Icc_range (f : ℕ → ℤ) (m h : ℕ) :
    ∑ k ∈ Finset.Icc (m + 1) (m + h), f k = ∑ i ∈ Finset.range h, f (m + 1 + i) := by
  have : Finset.Icc (m + 1) (m + h) = Finset.Ico (m + 1) (m + 1 + h) := by
    ext x; simp; omega
  rw [this, Finset.sum_Ico_eq_sum_range]; simp

theorem sum_range_lin (c d : ℤ) (h : ℕ) :
    2 * ∑ i ∈ Finset.range h, (c + d * i) = 2 * c * h + d * (h * (h - 1)) := by
  induction h with
  | zero => simp
  | succ h ih => rw [Finset.sum_range_succ, mul_add, ih]; push_cast; ring


theorem rootW_sum (h m : ℕ) :
    ∑ p ∈ rootSet h m, rootW p = 52 * h * m + 26 * h ^ 2 + 596 * h := by
  unfold rootSet
  rw [Finset.sum_product, Fin.sum_univ_two]
  simp only [rootW, Fin.isValue, if_true, Fin.one_eq_zero_iff, OfNat.ofNat_ne_one, if_false]
  rw [sum_Icc_range (fun k => 26 * (k : ℤ) + 295), sum_Icc_range (fun k => 26 * (k : ℤ) + 275)]
  have e0 := sum_range_lin (26 * (m + 1) + 295) 26 h
  have e1 := sum_range_lin (26 * (m + 1) + 275) 26 h
  have c0 : ∑ i ∈ Finset.range h, (26 * ((m + 1 + i : ℕ) : ℤ) + 295) =
      ∑ i ∈ Finset.range h, ((26 * (m + 1) + 295 : ℤ) + 26 * (i : ℤ)) :=
    Finset.sum_congr rfl fun i _ => by push_cast; ring
  have c1 : ∑ i ∈ Finset.range h, (26 * ((m + 1 + i : ℕ) : ℤ) + 275) =
      ∑ i ∈ Finset.range h, ((26 * (m + 1) + 275 : ℤ) + 26 * (i : ℤ)) :=
    Finset.sum_congr rfl fun i _ => by push_cast; ring
  rw [c0, c1]
  nlinarith

theorem Hcoeff_W {a : ℕ} (ha : Odd a) (h m i : ℕ) :
    (Hpoly a h m).coeff i ∈ Wsub (-(52 * h * m + 26 * h ^ 2 + 596 * h : ℤ) +
      i * (26 * ((m : ℤ) + 1) + 275)) := by
  rw [Hpoly_eq]
  have := coeff_prod_Wsub (rootSet h m) (fun p => rootVal a p.2 p.1) rootW
    (26 * ((m : ℤ) + 1) + 275) (fun p _ => rootVal_mem_W ha p)
    (fun p hp => by
      unfold rootSet at hp
      simp only [Finset.mem_product, Finset.mem_Icc] at hp
      unfold rootW; split_ifs <;> omega) i
  rwa [rootW_sum] at this

theorem Hcoeff_zero {a : ℕ} (ha : Odd a) (h m : ℕ) :
    (Hpoly a h m).coeff 0 = mono (∏ p ∈ rootSet h m, rootCoef a p)
      (-(∑ p ∈ rootSet h m, (26 * (p.2 : ℤ) + 295))) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp at ha
  rw [Hpoly_eq, coeff_zero_eq_eval_zero, eval_prod]
  simp only [eval_sub, eval_X, eval_C, zero_sub]
  rw [Finset.prod_neg, card_rootSet, Even.neg_one_pow ⟨h, by ring⟩, one_mul]
  have : ∀ p ∈ rootSet h m, rootVal a p.2 p.1 =
      mono (rootCoef a p) (-(26 * (p.2 : ℤ) + 295)) := fun p _ => by
    simpa using rootVal_eq ha0 p
  rw [Finset.prod_congr rfl this, prod_mono, Finset.sum_neg_distrib]

theorem prod_rootCoef_norm {a : ℕ} (ha : Odd a) (h m : ℕ) :
    padicNorm 2 (∏ p ∈ rootSet h m, rootCoef a p) = (2 : ℚ) ^ (-(h : ℤ)) := by
  have hprod : ∀ {ι : Type} (T : Finset ι) (f : ι → ℚ),
      padicNorm 2 (∏ x ∈ T, f x) = ∏ x ∈ T, padicNorm 2 (f x) := by
    intro ι T f
    classical
    induction T using Finset.induction_on with
    | empty => simp
    | insert x T hx ih => rw [Finset.prod_insert hx, Finset.prod_insert hx, padicNorm.mul, ih]
  rw [hprod]
  unfold rootSet
  rw [Finset.prod_product, Fin.prod_univ_two]
  have h0 : ∀ k : ℕ, padicNorm 2 (rootCoef a (0, k)) = 1 := fun k => by
    simpa [rootCoef] using padicNorm_odd_pow ha (k + 11)
  have h1 : ∀ k : ℕ, padicNorm 2 (rootCoef a (1, k)) = 2⁻¹ := fun k => by
    have : rootCoef a (1, k) = 2 * (a : ℚ) ^ (k + 10) := by simp [rootCoef]
    rw [this, padicNorm.mul, padicNorm_odd_pow ha, padicNorm_two, mul_one]
  simp only [h0, h1, Finset.prod_const, Nat.card_Icc, one_pow, one_mul]
  rw [zpow_neg, zpow_natCast, inv_pow]
  congr 2; omega


/-- the `a`-adic exponent of the root `(s, k)` -/
def rootExp (p : Fin 2 × ℕ) : ℕ := p.2 + (if p.1 = 0 then 11 else 10)

theorem rootVal_InA (ha : a ≠ 0) (p : Fin 2 × ℕ) :
    InA a (rootExp p) (rootVal a p.2 p.1) := by
  rw [rootVal_eq ha]
  unfold rootCoef rootExp
  split_ifs with h0
  · have := InA_mono (a := a) ha (e := ((p.2 + 11 : ℕ) : ℤ)) (c := 1) (DyQ_int 1 |>.imp
      fun _ h => by simpa using h) (-(26 * (p.2 : ℤ) + 295))
    rw [zpow_natCast, mul_one] at this
    exact this
  · have := InA_mono (a := a) ha (e := ((p.2 + 10 : ℕ) : ℤ)) (c := 2) (DyQ_int 2 |>.imp
      fun _ h => by simpa using h) (-(26 * (p.2 : ℤ) + 295))
    rw [zpow_natCast, mul_comm] at this
    exact this

/-- the cheapest root `r^(-(m+1))/z_1` -/
def starP (m : ℕ) : Fin 2 × ℕ := (1, m + 1)

theorem starP_mem {h : ℕ} (hh : 1 ≤ h) (m : ℕ) : starP m ∈ rootSet h m := by
  unfold starP rootSet
  simp only [Finset.mem_product, Finset.mem_univ, Finset.mem_Icc, true_and]
  omega

noncomputable def Hrest (a h m : ℕ) : Fld[X] :=
  ∏ p ∈ (rootSet h m).erase (starP m), (X - C (rootVal a p.2 p.1))

theorem Hpoly_split {h : ℕ} (hh : 1 ≤ h) (m : ℕ) :
    Hpoly a h m = (X - C (rootVal a (m + 1) 1)) * Hrest a h m := by
  rw [Hpoly_eq, Hrest, ← Finset.mul_prod_erase _ _ (starP_mem hh m)]
  rfl

theorem card_rest {h : ℕ} (hh : 1 ≤ h) (m : ℕ) : ((rootSet h m).erase (starP m)).card = 2 * h - 1 := by
  rw [Finset.card_erase_of_mem (starP_mem hh m), card_rootSet]

theorem rest_exp {h : ℕ} (m : ℕ) {p : Fin 2 × ℕ} (hp : p ∈ (rootSet h m).erase (starP m)) :
    m + 12 ≤ rootExp p := by
  rw [Finset.mem_erase] at hp
  obtain ⟨hne, hmem⟩ := hp
  unfold rootSet at hmem
  simp only [Finset.mem_product, Finset.mem_univ, Finset.mem_Icc, true_and] at hmem
  unfold rootExp
  rcases p with ⟨s, k⟩
  fin_cases s
  · simp; omega
  · simp
    have : k ≠ m + 1 := fun hk => hne (by simp [starP, hk])
    omega

theorem Hrest_coeff (ha : a ≠ 0) {h : ℕ} (hh : 1 ≤ h) (m i : ℕ) :
    InA a (((2 * h - 1 - i : ℕ) : ℤ) * ((m : ℤ) + 12)) ((Hrest a h m).coeff i) := by
  have := coeff_prod_InA ha ((rootSet h m).erase (starP m)) (fun p => rootVal a p.2 p.1) (m + 12)
    (fun p hp => InA_mono_exp ha (by exact_mod_cast rest_exp m hp) (rootVal_InA ha p)) i
  rw [card_rest hh] at this
  simpa [Hrest] using this

theorem Hrest_card_coeff {h : ℕ} (hh : 1 ≤ h) (m : ℕ) (ρ : Fin 2 × ℕ → Fld) :
    (∏ p ∈ (rootSet h m).erase (starP m), (X - C (ρ p))).coeff (2 * h - 1) = 1 := by
  have h1 := (monic_prod_of_monic _ _ (fun p _ => monic_X_sub_C (ρ p)) :
    (∏ p ∈ (rootSet h m).erase (starP m), (X - C (ρ p))).Monic)
  have h2 := natDegree_finsetProd_X_sub_C_eq_card ((rootSet h m).erase (starP m)) ρ
  rw [card_rest hh] at h2
  have := h1.coeff_natDegree
  rwa [h2] at this

theorem Hrest_above {h : ℕ} (hh : 1 ≤ h) (m : ℕ) (ρ : Fin 2 × ℕ → Fld) :
    (∏ p ∈ (rootSet h m).erase (starP m), (X - C (ρ p))).coeff (2 * h) = 0 := by
  apply coeff_eq_zero_of_natDegree_lt
  rw [natDegree_finsetProd_X_sub_C_eq_card, card_rest hh]
  omega


theorem star_InA (ha : a ≠ 0) (m : ℕ) : InA a ((m : ℤ) + 11) (rootVal a (m + 1) 1) := by
  have := rootVal_InA ha (1, m + 1)
  refine InA_idx ?_ this
  simp [rootExp]; ring

theorem Hcoeff_succ {h : ℕ} (hh : 1 ≤ h) (m i : ℕ) :
    (Hpoly a h m).coeff (i + 1) =
      (Hrest a h m).coeff i - rootVal a (m + 1) 1 * (Hrest a h m).coeff (i + 1) := by
  rw [Hpoly_split hh, sub_mul, coeff_sub, coeff_X_mul, coeff_C_mul]

theorem Hcoeff_top {h : ℕ} (hh : 1 ≤ h) (m : ℕ) : (Hpoly a h m).coeff (2 * h) = 1 := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * h = n + 1 := ⟨2 * h - 1, by omega⟩
  have h1 := Hrest_card_coeff hh m (fun p => rootVal a p.2 p.1)
  have h2 := Hrest_above hh m (fun p => rootVal a p.2 p.1)
  rw [hn, Hcoeff_succ hh]
  have e : n = 2 * h - 1 := by omega
  rw [e]
  have e2 : 2 * h - 1 + 1 = 2 * h := by omega
  rw [e2]
  simp only [Hrest]
  rw [h1, h2]; ring

theorem Hcoeff_pred (ha : a ≠ 0) {h : ℕ} (hh : 1 ≤ h) (m : ℕ) :
    ∃ y, InA a ((m : ℤ) + 12) y ∧
      (Hpoly a h m).coeff (2 * h - 1) = -rootVal a (m + 1) 1 + y := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * h - 1 = n + 1 := ⟨2 * h - 2, by omega⟩
  refine ⟨(Hrest a h m).coeff n, ?_, ?_⟩
  · have := Hrest_coeff ha hh m n
    refine InA_idx ?_ this
    have : 2 * h - 1 - n = 1 := by omega
    rw [this]; simp
  · rw [hn, Hcoeff_succ hh]
    have h1 := Hrest_card_coeff hh m (fun p => rootVal a p.2 p.1)
    have : (Hrest a h m).coeff (n + 1) = 1 := by rw [← hn]; exact h1
    rw [this]; ring

theorem Hcoeff_low (ha : a ≠ 0) {h : ℕ} (hh : 1 ≤ h) (m i : ℕ) (hi : i + 2 ≤ 2 * h) :
    InA a (((2 * h - i : ℕ) : ℤ) * ((m : ℤ) + 11) + 1) ((Hpoly a h m).coeff i) := by
  have hstar := star_InA ha m
  cases i with
  | zero =>
    rw [Hpoly_split hh, sub_mul, coeff_sub, coeff_X_mul_zero, coeff_C_mul]
    refine InA_sub (InA_zero ha _) (InA_mono_exp ha ?_ (InA_mul ha hstar (Hrest_coeff ha hh m 0)))
    obtain ⟨k, hk⟩ : ∃ k, 2 * h - 1 = k + 1 := ⟨2 * h - 2, by omega⟩
    have e1 : 2 * h - 1 - 0 = k + 1 := by omega
    have e2 : 2 * h - 0 = k + 2 := by omega
    rw [e1, e2]; push_cast
    nlinarith
  | succ i =>
    rw [Hcoeff_succ hh]
    refine InA_sub (InA_mono_exp ha ?_ (Hrest_coeff ha hh m i))
      (InA_mono_exp ha ?_ (InA_mul ha hstar (Hrest_coeff ha hh m (i + 1))))
    · obtain ⟨k, hk⟩ : ∃ k, 2 * h - (i + 1) = k + 1 := ⟨2 * h - (i + 1) - 1, by omega⟩
      have e1 : 2 * h - 1 - i = k + 1 := by omega
      rw [e1, hk]; push_cast
      nlinarith
    · obtain ⟨k, hk⟩ : ∃ k, 2 * h - (i + 1) = k + 1 := ⟨2 * h - (i + 1) - 1, by omega⟩
      have e1 : 2 * h - 1 - (i + 1) = k := by omega
      have hk1 : 1 ≤ k := by omega
      rw [e1, hk]; push_cast
      nlinarith

end Collatz.L3663
