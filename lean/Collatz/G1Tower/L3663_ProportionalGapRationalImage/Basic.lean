/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Basic.lean -- the field
`ℚ(t)`, coordinates in the power basis, monomials `c t^n`, the 2-adic
filtration `Wsub`, and the ring `Ssub = ℤ[1/2][t, t⁻¹]` with its `a`-adic
filtration `InA`/`LeadA`, used throughout the proof of claim L3663.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Statement
import Collatz.G1Tower.L3650_ProportionalGapNormalization.Proof

namespace Collatz.L3663

open Polynomial

theorem tPoly_irreducible : Irreducible tPoly := by
  have hm : (X ^ 20 - C 2 : ℤ[X]).Monic := monic_X_pow_sub_C (2 : ℤ) (by norm_num)
  have hdeg : (X ^ 20 - C 2 : ℤ[X]).natDegree = 20 := natDegree_X_pow_sub_C
  have hE : (X ^ 20 - C 2 : ℤ[X]).IsEisensteinAt (Ideal.span {(2 : ℤ)}) := by
    refine ⟨?_, ?_, ?_⟩
    · rw [Polynomial.leadingCoeff, hdeg]
      simp
      rw [Ideal.mem_span_singleton]; norm_num
    · intro n hn
      rw [hdeg] at hn
      rw [coeff_sub, coeff_X_pow, coeff_C]
      rcases Nat.eq_zero_or_pos n with rfl | hpos
      · simp [Ideal.mem_span_singleton]
      · have : n ≠ 20 := by omega
        simp [this, hpos.ne']
    · rw [Ideal.span_singleton_pow, Ideal.mem_span_singleton]
      simp [coeff_sub]
  have h1 := hE.irreducible (by rw [Ideal.span_singleton_prime (by norm_num)]; exact Int.prime_two)
    hm.isPrimitive (by omega)
  have h2 := (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast hm.isPrimitive).1 h1
  convert h2 using 1
  simp [tPoly]
  exact map_ofNat C 2

instance instFactTPoly : Fact (Irreducible tPoly) := ⟨tPoly_irreducible⟩


theorem tt_pow_twenty : (tt : Fld) ^ 20 = 2 := by
  have h := AdjoinRoot.eval₂_root tPoly
  simp [tPoly] at h
  have h2 : (AdjoinRoot.root tPoly : Fld) ^ 20 - 2 = 0 := by
    convert h using 2
  exact (sub_eq_zero.1 h2)

theorem tt_ne_zero : (tt : Fld) ≠ 0 := by
  intro h
  have := tt_pow_twenty
  rw [h] at this
  norm_num at this

theorem coord_mk (p : ℚ[X]) (i : ℕ) : coord (AdjoinRoot.mk tPoly p) i = (p %ₘ tPoly).coeff i := by
  unfold coord
  rw [AdjoinRoot.modByMonicHom_mk]

theorem coord_add (x y : Fld) (i : ℕ) : coord (x + y) i = coord x i + coord y i := by
  unfold coord; rw [map_add]; simp

theorem coord_zero (i : ℕ) : coord 0 i = 0 := by
  unfold coord; rw [map_zero]; simp

theorem coord_neg (x : Fld) (i : ℕ) : coord (-x) i = -coord x i := by
  unfold coord; rw [map_neg]; simp

theorem coord_sub (x y : Fld) (i : ℕ) : coord (x - y) i = coord x i - coord y i := by
  rw [sub_eq_add_neg, coord_add, coord_neg]; ring

theorem coord_smul (c : ℚ) (x : Fld) (i : ℕ) :
    coord (algebraMap ℚ Fld c * x) i = c * coord x i := by
  unfold coord
  rw [← Algebra.smul_def, map_smul]; simp

theorem coord_sum {ι : Type*} (s : Finset ι) (f : ι → Fld) (i : ℕ) :
    coord (∑ x ∈ s, f x) i = ∑ x ∈ s, coord (f x) i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [coord_zero]
  | insert x s hx ih => rw [Finset.sum_insert hx, Finset.sum_insert hx, coord_add, ih]

theorem coord_tt_pow {i j : ℕ} (hi : i < 20) : coord (tt ^ i) j = if j = i then 1 else 0 := by
  have : tt ^ i = AdjoinRoot.mk tPoly (X ^ i) := by simp [tt, AdjoinRoot.mk_X]
  rw [this, coord_mk]
  rw [(modByMonic_eq_self_iff (monic_X_pow_sub_C (2:ℚ) (by norm_num : (20:ℕ) ≠ 0))).2 (by
    rw [degree_X_pow]; rw [degree_X_pow_sub_C (by norm_num)]; exact_mod_cast hi)]
  rw [coeff_X_pow]

/-! Monomials `c t^n`, `n ∈ ℤ`. -/

noncomputable def mono (c : ℚ) (n : ℤ) : Fld := algebraMap ℚ Fld c * tt ^ n

theorem mono_mul (c c' : ℚ) (n n' : ℤ) : mono c n * mono c' n' = mono (c * c') (n + n') := by
  unfold mono; rw [zpow_add₀ tt_ne_zero, map_mul]; ring

theorem mono_zero_coeff (n : ℤ) : mono 0 n = 0 := by simp [mono]

theorem mono_add (c c' : ℚ) (n : ℤ) : mono c n + mono c' n = mono (c + c') n := by
  unfold mono; rw [map_add]; ring

theorem mono_neg (c : ℚ) (n : ℤ) : -mono c n = mono (-c) n := by
  unfold mono; rw [map_neg]; ring

theorem mono_zero_exp (c : ℚ) : mono c 0 = algebraMap ℚ Fld c := by simp [mono]

theorem mono_one : mono 1 0 = 1 := by simp [mono]

theorem tt_zpow_eq_mono (n : ℤ) : tt ^ n = mono 1 n := by simp [mono]

theorem mono_pow (c : ℚ) (n : ℤ) (k : ℕ) : mono c n ^ k = mono (c ^ k) (n * k) := by
  induction k with
  | zero => rw [pow_zero, pow_zero, Nat.cast_zero, mul_zero]; exact mono_one.symm
  | succ k ih => rw [pow_succ, ih, mono_mul]; congr 1 <;> push_cast <;> ring

theorem mono_inv (c : ℚ) (n : ℤ) : (mono c n)⁻¹ = mono c⁻¹ (-n) := by
  unfold mono
  rw [mul_inv, zpow_neg, map_inv₀]

theorem mono_ne_zero {c : ℚ} (hc : c ≠ 0) (n : ℤ) : mono c n ≠ 0 := by
  unfold mono
  exact mul_ne_zero (by simpa using hc) (zpow_ne_zero _ tt_ne_zero)

theorem mono_shift (c : ℚ) (n : ℤ) (q : ℤ) : mono c (n + 20 * q) = mono (c * 2 ^ q) n := by
  unfold mono
  rw [zpow_add₀ tt_ne_zero, zpow_mul]
  have h20 : (tt : Fld) ^ (20 : ℤ) = 2 := by
    have := tt_pow_twenty
    exact_mod_cast this
  rw [h20, map_mul, map_zpow₀]
  simp only [map_ofNat]
  ring

theorem coord_mono (c : ℚ) (n : ℤ) (i : ℕ) :
    coord (mono c n) i = if i = (n % 20).toNat then c * 2 ^ (n / 20) else 0 := by
  obtain ⟨ρ, hρ, hρ20⟩ : ∃ ρ : ℕ, n % 20 = (ρ : ℤ) ∧ ρ < 20 := ⟨(n % 20).toNat, by omega, by omega⟩
  have h1 : mono c n = mono (c * 2 ^ (n / 20)) ρ := by
    rw [← hρ, ← mono_shift]; congr 1; omega
  have h4 : (n % 20).toNat = ρ := by rw [hρ]; simp
  rw [h1, h4]
  unfold mono
  rw [zpow_natCast, coord_smul, coord_tt_pow hρ20]
  by_cases h : i = ρ
  · simp [h]
  · simp [h]


/-! The 2-adic filtration. -/

theorem padicNorm_two : padicNorm 2 (2 : ℚ) = 2⁻¹ := by
  have := padicNorm.padicNorm_p_of_prime (p := 2)
  simpa using this

theorem padicNorm_two_zpow (q : ℤ) : padicNorm 2 ((2 : ℚ) ^ q) = (2 : ℚ) ^ (-q) := by
  have key : ∀ n : ℕ, padicNorm 2 ((2 : ℚ) ^ n) = ((2 : ℚ) ^ n)⁻¹ := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, padicNorm.mul, ih, padicNorm_two, mul_inv]
  rcases Int.eq_nat_or_neg q with ⟨n, rfl | rfl⟩
  · rw [zpow_natCast, key, zpow_neg, zpow_natCast]
  · rw [neg_neg, zpow_neg, zpow_natCast, ← one_div, padicNorm.div, padicNorm.one,
      key]
    simp

/-- `|c|₂^20 ≤ 2^e`. -/
def B20 (c : ℚ) (e : ℤ) : Prop := padicNorm 2 c ^ 20 ≤ (2 : ℚ) ^ e

theorem B20_mono {c : ℚ} {e e' : ℤ} (h : B20 c e) (hee : e ≤ e') : B20 c e' :=
  le_trans h (zpow_le_zpow_right₀ (by norm_num) hee)

theorem B20_zero (e : ℤ) : B20 0 e := by
  unfold B20; simp; positivity

theorem B20_neg {c : ℚ} {e : ℤ} (h : B20 c e) : B20 (-c) e := by
  unfold B20 at *; rwa [padicNorm.neg]

theorem B20_add {c c' : ℚ} {e : ℤ} (h : B20 c e) (h' : B20 c' e) : B20 (c + c') e := by
  unfold B20 at *
  have h1 := padicNorm.nonarchimedean (p := 2) (q := c) (r := c')
  calc padicNorm 2 (c + c') ^ 20 ≤ (max (padicNorm 2 c) (padicNorm 2 c')) ^ 20 :=
        pow_le_pow_left₀ (padicNorm.nonneg _) h1 20
    _ ≤ _ := by
      rcases le_total (padicNorm 2 c) (padicNorm 2 c') with hh | hh
      · rw [max_eq_right hh]; exact h'
      · rw [max_eq_left hh]; exact h

theorem B20_mul {c c' : ℚ} {e e' : ℤ} (h : B20 c e) (h' : B20 c' e') : B20 (c * c') (e + e') := by
  unfold B20 at *
  rw [padicNorm.mul, mul_pow, zpow_add₀ (by norm_num)]
  exact mul_le_mul h h' (by positivity) (by positivity)

theorem B20_two_zpow (q : ℤ) : B20 ((2 : ℚ) ^ q) (-20 * q) := by
  unfold B20
  rw [padicNorm_two_zpow, ← zpow_natCast, ← zpow_mul]
  apply le_of_eq; congr 1; push_cast; ring

/-- Generators of the filtration `W n`: monomials `c t^m` with `20 v₂(c) + m ≥ n`. -/
def GenW (n : ℤ) (x : Fld) : Prop := ∃ (c : ℚ) (m : ℤ), x = mono c m ∧ B20 c (m - n)

/-- `W n = {x : ord₂ x ≥ n}` (with `ord₂ t = 1`, `ord₂ 2 = 20`). -/
noncomputable def Wsub (n : ℤ) : AddSubgroup Fld := AddSubgroup.closure {x | GenW n x}

theorem mono_mem_Wsub {c : ℚ} {m n : ℤ} (h : B20 c (m - n)) : mono c m ∈ Wsub n :=
  AddSubgroup.subset_closure ⟨c, m, rfl, h⟩

theorem Wsub_anti {n n' : ℤ} (h : n ≤ n') : Wsub n' ≤ Wsub n := by
  apply AddSubgroup.closure_mono
  rintro x ⟨c, m, rfl, hc⟩
  exact ⟨c, m, rfl, B20_mono hc (by omega)⟩

theorem Wsub_mul {n n' : ℤ} {x y : Fld} (hx : x ∈ Wsub n) (hy : y ∈ Wsub n') :
    x * y ∈ Wsub (n + n') := by
  induction hx using AddSubgroup.closure_induction with
  | mem x hx =>
    obtain ⟨c, m, rfl, hc⟩ := hx
    induction hy using AddSubgroup.closure_induction with
    | mem y hy =>
      obtain ⟨c', m', rfl, hc'⟩ := hy
      rw [mono_mul]
      exact mono_mem_Wsub (by have := B20_mul hc hc'; convert this using 1; ring)
    | zero => simp
    | add y z _ _ ih1 ih2 => rw [mul_add]; exact add_mem ih1 ih2
    | neg y _ ih => rw [mul_neg]; exact neg_mem ih
  | zero => simp
  | add x z _ _ ih1 ih2 => rw [add_mul]; exact add_mem ih1 ih2
  | neg x _ ih => rw [neg_mul]; exact neg_mem ih

theorem Wsub_one : (1 : Fld) ∈ Wsub 0 := by
  rw [← mono_one]; exact mono_mem_Wsub (by unfold B20; simp)

theorem Wsub_pow {n : ℤ} {x : Fld} (hx : x ∈ Wsub n) (k : ℕ) : x ^ k ∈ Wsub (n * k) := by
  induction k with
  | zero => simpa using Wsub_one
  | succ k ih =>
    rw [pow_succ]
    have := Wsub_mul ih hx
    convert this using 2; push_cast; ring

theorem Wsub_prod {ι : Type*} (s : Finset ι) (f : ι → Fld) (n : ι → ℤ)
    (h : ∀ x ∈ s, f x ∈ Wsub (n x)) : ∏ x ∈ s, f x ∈ Wsub (∑ x ∈ s, n x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using Wsub_one
  | insert x s hx ih =>
    rw [Finset.prod_insert hx, Finset.sum_insert hx]
    exact Wsub_mul (h x (Finset.mem_insert_self _ _))
      (ih (fun y hy => h y (Finset.mem_insert_of_mem hy)))

theorem Wsub_coord {n : ℤ} {x : Fld} (hx : x ∈ Wsub n) (i : ℕ) : B20 (coord x i) (i - n) := by
  induction hx using AddSubgroup.closure_induction with
  | mem x hx =>
    obtain ⟨c, m, rfl, hc⟩ := hx
    rw [coord_mono]
    split_ifs with h
    · have h1 := B20_mul hc (B20_two_zpow (m / 20))
      refine B20_mono h1 ?_
      have : (i : ℤ) = m % 20 := by rw [h]; rw [Int.toNat_of_nonneg (by omega)]
      omega
    · exact B20_zero _
  | zero => rw [coord_zero]; exact B20_zero _
  | add x y _ _ ih1 ih2 => rw [coord_add]; exact B20_add ih1 ih2
  | neg x _ ih => rw [coord_neg]; exact B20_neg ih


/-! The ring `S = ℤ[1/2][t, t⁻¹]` and the `a`-adic filtration. -/

/-- `c ∈ ℤ[1/2]`. -/
def DyQ (c : ℚ) : Prop := ∃ (z : ℤ) (k : ℕ), c = z / 2 ^ k

theorem DyQ_zero : DyQ 0 := ⟨0, 0, by simp⟩

theorem DyQ_int (z : ℤ) : DyQ z := ⟨z, 0, by simp⟩

theorem DyQ_neg {c : ℚ} (h : DyQ c) : DyQ (-c) := by
  obtain ⟨z, k, rfl⟩ := h
  exact ⟨-z, k, by push_cast; ring⟩

theorem DyQ_add {c c' : ℚ} (h : DyQ c) (h' : DyQ c') : DyQ (c + c') := by
  obtain ⟨z, k, rfl⟩ := h
  obtain ⟨z', k', rfl⟩ := h'
  refine ⟨z * 2 ^ k' + z' * 2 ^ k, k + k', ?_⟩
  push_cast; rw [pow_add]; field_simp

theorem DyQ_mul {c c' : ℚ} (h : DyQ c) (h' : DyQ c') : DyQ (c * c') := by
  obtain ⟨z, k, rfl⟩ := h
  obtain ⟨z', k', rfl⟩ := h'
  refine ⟨z * z', k + k', ?_⟩
  push_cast; rw [pow_add]; field_simp

theorem DyQ_two_zpow (q : ℤ) : DyQ ((2 : ℚ) ^ q) := by
  rcases Int.eq_nat_or_neg q with ⟨n, rfl | rfl⟩
  · exact ⟨2 ^ n, 0, by simp⟩
  · exact ⟨1, n, by simp⟩

theorem DyQ_nat_pow (a n : ℕ) : DyQ ((a : ℚ) ^ n) := ⟨(a : ℤ) ^ n, 0, by simp⟩

theorem DyQ_sum {ι : Type*} (s : Finset ι) (f : ι → ℚ) (h : ∀ x ∈ s, DyQ (f x)) :
    DyQ (∑ x ∈ s, f x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using DyQ_zero
  | insert x s hx ih =>
    rw [Finset.sum_insert hx]
    exact DyQ_add (h x (Finset.mem_insert_self _ _)) (ih fun y hy => h y (Finset.mem_insert_of_mem hy))

def GenS (x : Fld) : Prop := ∃ (c : ℚ) (m : ℤ), x = mono c m ∧ DyQ c

noncomputable def Ssub : AddSubgroup Fld := AddSubgroup.closure {x | GenS x}

theorem mono_mem_Ssub {c : ℚ} (h : DyQ c) (m : ℤ) : mono c m ∈ Ssub :=
  AddSubgroup.subset_closure ⟨c, m, rfl, h⟩

theorem Ssub_mul {x y : Fld} (hx : x ∈ Ssub) (hy : y ∈ Ssub) : x * y ∈ Ssub := by
  induction hx using AddSubgroup.closure_induction with
  | mem x hx =>
    obtain ⟨c, m, rfl, hc⟩ := hx
    induction hy using AddSubgroup.closure_induction with
    | mem y hy =>
      obtain ⟨c', m', rfl, hc'⟩ := hy
      rw [mono_mul]
      exact mono_mem_Ssub (DyQ_mul hc hc') _
    | zero => simp
    | add y z _ _ ih1 ih2 => rw [mul_add]; exact add_mem ih1 ih2
    | neg y _ ih => rw [mul_neg]; exact neg_mem ih
  | zero => simp
  | add x z _ _ ih1 ih2 => rw [add_mul]; exact add_mem ih1 ih2
  | neg x _ ih => rw [neg_mul]; exact neg_mem ih

theorem Ssub_one : (1 : Fld) ∈ Ssub := by
  rw [← mono_one]; exact mono_mem_Ssub (DyQ_int 1 |>.imp fun _ h => by simpa using h) 0

theorem Ssub_pow {x : Fld} (hx : x ∈ Ssub) (k : ℕ) : x ^ k ∈ Ssub := by
  induction k with
  | zero => simpa using Ssub_one
  | succ k ih => rw [pow_succ]; exact Ssub_mul ih hx

theorem Ssub_prod {ι : Type*} (s : Finset ι) (f : ι → Fld) (h : ∀ x ∈ s, f x ∈ Ssub) :
    ∏ x ∈ s, f x ∈ Ssub := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using Ssub_one
  | insert x s hx ih =>
    rw [Finset.prod_insert hx]
    exact Ssub_mul (h x (Finset.mem_insert_self _ _)) (ih fun y hy => h y (Finset.mem_insert_of_mem hy))

theorem Ssub_sum {ι : Type*} (s : Finset ι) (f : ι → Fld) (h : ∀ x ∈ s, f x ∈ Ssub) :
    ∑ x ∈ s, f x ∈ Ssub := sum_mem h

theorem Ssub_coord {x : Fld} (hx : x ∈ Ssub) (i : ℕ) : DyQ (coord x i) := by
  induction hx using AddSubgroup.closure_induction with
  | mem x hx =>
    obtain ⟨c, m, rfl, hc⟩ := hx
    rw [coord_mono]
    split_ifs
    · exact DyQ_mul hc (DyQ_two_zpow _)
    · exact DyQ_zero
  | zero => rw [coord_zero]; exact DyQ_zero
  | add x y _ _ ih1 ih2 => rw [coord_add]; exact DyQ_add ih1 ih2
  | neg x _ ih => rw [coord_neg]; exact DyQ_neg ih

theorem algebraMap_mem_Ssub {c : ℚ} (h : DyQ c) : algebraMap ℚ Fld c ∈ Ssub := by
  rw [← mono_zero_exp]; exact mono_mem_Ssub h 0

theorem tt_zpow_mem_Ssub (n : ℤ) : tt ^ n ∈ Ssub := by
  rw [tt_zpow_eq_mono]; exact mono_mem_Ssub (DyQ_int 1 |>.imp fun _ h => by simpa using h) n

/-- `x ∈ a^e S`. -/
def InA (a : ℕ) (e : ℤ) (x : Fld) : Prop := ∃ s ∈ Ssub, x = mono ((a : ℚ) ^ e) 0 * s

/-- `x ≡ a^e c (mod a^(e+1) S)`. -/
def LeadA (a : ℕ) (e : ℤ) (c : Fld) (x : Fld) : Prop :=
  ∃ s ∈ Ssub, x = mono ((a : ℚ) ^ e) 0 * (c + mono (a : ℚ) 0 * s)

variable {a : ℕ}

theorem InA_zero (ha : a ≠ 0) (e : ℤ) : InA a e 0 := ⟨0, zero_mem _, by simp⟩

theorem InA_add {e : ℤ} {x y : Fld} (hx : InA a e x) (hy : InA a e y) : InA a e (x + y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  obtain ⟨s', hs', rfl⟩ := hy
  exact ⟨s + s', add_mem hs hs', by ring⟩

theorem InA_neg {e : ℤ} {x : Fld} (hx : InA a e x) : InA a e (-x) := by
  obtain ⟨s, hs, rfl⟩ := hx
  exact ⟨-s, neg_mem hs, by ring⟩

theorem InA_sub {e : ℤ} {x y : Fld} (hx : InA a e x) (hy : InA a e y) : InA a e (x - y) := by
  rw [sub_eq_add_neg]; exact InA_add hx (InA_neg hy)

theorem InA_sum {ι : Type*} (ha : a ≠ 0) (s : Finset ι) (f : ι → Fld) (e : ℤ)
    (h : ∀ x ∈ s, InA a e (f x)) : InA a e (∑ x ∈ s, f x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using InA_zero ha e
  | insert x s hx ih =>
    rw [Finset.sum_insert hx]
    exact InA_add (h x (Finset.mem_insert_self _ _)) (ih fun y hy => h y (Finset.mem_insert_of_mem hy))

theorem InA_mul (ha : a ≠ 0) {e e' : ℤ} {x y : Fld} (hx : InA a e x) (hy : InA a e' y) :
    InA a (e + e') (x * y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  obtain ⟨s', hs', rfl⟩ := hy
  refine ⟨s * s', Ssub_mul hs hs', ?_⟩
  have : mono ((a : ℚ) ^ (e + e')) 0 = mono ((a : ℚ) ^ e) 0 * mono ((a : ℚ) ^ e') 0 := by
    rw [mono_mul, zpow_add₀ (by exact_mod_cast ha)]; simp
  rw [this]; ring

theorem InA_of_Ssub {x : Fld} (hx : x ∈ Ssub) : InA a 0 x := ⟨x, hx, by rw [zpow_zero, mono_one, one_mul]⟩

theorem InA_mono_exp (ha : a ≠ 0) {e e' : ℤ} (hee : e ≤ e') {x : Fld} (hx : InA a e' x) :
    InA a e x := by
  obtain ⟨s, hs, rfl⟩ := hx
  refine ⟨mono ((a : ℚ) ^ (e' - e)) 0 * s, Ssub_mul ?_ hs, ?_⟩
  · obtain ⟨k, hk⟩ : ∃ k : ℕ, e' - e = k := ⟨(e' - e).toNat, by omega⟩
    rw [hk, zpow_natCast, mono_zero_exp]
    exact algebraMap_mem_Ssub (DyQ_nat_pow a k)
  · rw [← mul_assoc, mono_mul, ← zpow_add₀ (by exact_mod_cast ha)]
    congr 3; ring

theorem InA_mul_Ssub {e : ℤ} {x y : Fld} (hx : InA a e x) (hy : y ∈ Ssub) : InA a e (x * y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  exact ⟨s * y, Ssub_mul hs hy, by ring⟩

theorem InA_mono (ha : a ≠ 0) {e : ℤ} {c : ℚ} (hc : DyQ c) (m : ℤ) :
    InA a e (mono ((a : ℚ) ^ e * c) m) := by
  refine ⟨mono c m, mono_mem_Ssub hc m, ?_⟩
  rw [mono_mul]; simp

theorem LeadA_of (ha : a ≠ 0) {e : ℤ} {c y : Fld} (hc : c ∈ Ssub) (hy : InA a (e + 1) y) :
    LeadA a e c (mono ((a : ℚ) ^ e) 0 * c + y) := by
  obtain ⟨s, hs, rfl⟩ := hy
  refine ⟨s, hs, ?_⟩
  have : mono ((a : ℚ) ^ (e + 1)) 0 = mono ((a : ℚ) ^ e) 0 * mono (a : ℚ) 0 := by
    rw [mono_mul, zpow_add₀ (by exact_mod_cast ha)]; simp
  rw [this]; ring

theorem LeadA_add_InA {e : ℤ} {c x y : Fld} (hx : LeadA a e c x) (hy : InA a (e + 1) y)
    (ha : a ≠ 0) : LeadA a e c (x + y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  obtain ⟨s', hs', rfl⟩ := hy
  refine ⟨s + s', add_mem hs hs', ?_⟩
  have : mono ((a : ℚ) ^ (e + 1)) 0 = mono ((a : ℚ) ^ e) 0 * mono (a : ℚ) 0 := by
    rw [mono_mul, zpow_add₀ (by exact_mod_cast ha)]; simp
  rw [this]; ring

theorem LeadA_add {e : ℤ} {c c' x y : Fld} (hx : LeadA a e c x) (hy : LeadA a e c' y) :
    LeadA a e (c + c') (x + y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  obtain ⟨s', hs', rfl⟩ := hy
  exact ⟨s + s', add_mem hs hs', by ring⟩

theorem LeadA_mul (ha : a ≠ 0) {e e' : ℤ} {c c' x y : Fld} (hc : c ∈ Ssub) (hc' : c' ∈ Ssub)
    (hx : LeadA a e c x) (hy : LeadA a e' c' y) : LeadA a (e + e') (c * c') (x * y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  obtain ⟨s', hs', rfl⟩ := hy
  have h1 : mono ((a : ℚ) ^ (e + e')) 0 = mono ((a : ℚ) ^ e) 0 * mono ((a : ℚ) ^ e') 0 := by
    rw [mono_mul, zpow_add₀ (by exact_mod_cast ha)]; simp
  have hA : mono (a : ℚ) 0 ∈ Ssub := by
    rw [mono_zero_exp]; exact algebraMap_mem_Ssub (by exact_mod_cast DyQ_int a)
  refine ⟨c * s' + s * c' + mono (a : ℚ) 0 * (s * s'), ?_, ?_⟩
  · exact add_mem (add_mem (Ssub_mul hc hs') (Ssub_mul hs hc')) (Ssub_mul hA (Ssub_mul hs hs'))
  · rw [h1]; ring

end Collatz.L3663
