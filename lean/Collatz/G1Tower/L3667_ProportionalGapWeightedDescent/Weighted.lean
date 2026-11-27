/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Weighted.lean -- the weighted
construction at `a = 3` of claim L3667: the box size, the weighted input and the
height budget.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Budget

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

/-! `α = log_2 3`. -/

/-- `α = log_2 3`. -/
noncomputable def al : ℝ := Real.logb 2 3

theorem two_rpow_al : (2 : ℝ) ^ al = 3 := Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)

theorem one_le_al : 1 ≤ al := by
  unfold al
  rw [Real.le_logb_iff_rpow_le (by norm_num) (by norm_num)]
  norm_num

/-- `α < 8/5`, from `3^5 < 2^8`. -/
theorem al_le : al ≤ 8 / 5 := by
  unfold al
  rw [Real.logb_le_iff_le_rpow (by norm_num) (by norm_num)]
  refine le_of_pow_le_pow_left₀ (n := 5) (by norm_num) (by positivity) ?_
  rw [← Real.rpow_natCast ((2 : ℝ) ^ (8 / 5 : ℝ)) 5, ← Real.rpow_mul (by norm_num)]
  norm_num

theorem three_pow_eq (n : ℕ) : (3 : ℝ) ^ n = (2 : ℝ) ^ (al * n) := by
  rw [Real.rpow_mul (by norm_num), two_rpow_al, Real.rpow_natCast]

theorem two_pow_eq (n : ℕ) : (2 : ℝ) ^ n = (2 : ℝ) ^ (n : ℝ) := (Real.rpow_natCast 2 n).symm

theorem tv_pow_eq (n : ℕ) : tv ^ n = (2 : ℝ) ^ ((n : ℝ) / 20) := by
  unfold tv
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  ring_nf

/-! The box size `X ≈ 2^θ`. -/

/-- `θ = ((44α - 13) h^2 + 613 h)/55`. -/
noncomputable def theta (h : ℕ) : ℝ := (al * (44 * h ^ 2 : ℕ) + (613 * h : ℕ) - (13 * h ^ 2 : ℕ)) / 55

theorem theta_nonneg (h : ℕ) : 0 ≤ theta h := by
  unfold theta
  have := one_le_al
  push_cast
  have : (0 : ℝ) ≤ (h : ℝ) ^ 2 := by positivity
  have : (0 : ℝ) ≤ h := by positivity
  apply div_nonneg _ (by norm_num)
  nlinarith

/-- The box size. -/
noncomputable def boxX (h : ℕ) : ℕ := ⌈(2 : ℝ) ^ theta h⌉₊

theorem boxX_ge (h : ℕ) : (2 : ℝ) ^ theta h ≤ boxX h := Nat.le_ceil _

theorem one_le_two_rpow_theta (h : ℕ) : 1 ≤ (2 : ℝ) ^ theta h :=
  Real.one_le_rpow (by norm_num) (theta_nonneg h)

theorem boxX_le (h : ℕ) : (boxX h : ℝ) ≤ (2 : ℝ) ^ (theta h + 1) := by
  have h1 := Nat.ceil_lt_add_one (R := ℝ) (Real.rpow_nonneg (by norm_num : (0 : ℝ) ≤ 2) (theta h))
  have h2 := one_le_two_rpow_theta h
  rw [Real.rpow_add_one (by norm_num)]
  unfold boxX
  linarith

theorem one_le_boxX (h : ℕ) : 1 ≤ boxX h := by
  have := (one_le_two_rpow_theta h).trans (boxX_ge h)
  exact_mod_cast this

theorem boxX_pow (h : ℕ) :
    (3 : ℝ) ^ (44 * h ^ 2) * 2 ^ (613 * h) ≤ 2 ^ (13 * h ^ 2) * (boxX h : ℝ) ^ 55 := by
  have h1 : ((2 : ℝ) ^ theta h) ^ 55 ≤ (boxX h : ℝ) ^ 55 :=
    pow_le_pow_left₀ (by positivity) (boxX_ge h) 55
  have h2 : ((2 : ℝ) ^ theta h) ^ 55 =
      (3 : ℝ) ^ (44 * h ^ 2) * 2 ^ (613 * h) / 2 ^ (13 * h ^ 2) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), three_pow_eq, two_pow_eq, two_pow_eq,
      ← Real.rpow_add (by norm_num), ← Real.rpow_sub (by norm_num)]
    congr 1
    unfold theta
    push_cast
    ring
  rw [h2] at h1
  rw [div_le_iff₀ (by positivity)] at h1
  linarith

/-! The box principle at `a = 3`. -/

/-- The row bound `N = 3^(7h^2) 2^(79h)`. -/
def rowN (h : ℕ) : ℕ := 3 ^ (7 * h ^ 2) * 2 ^ (79 * h)

/-- The output bound `N_c = 3^(9h^2) 2^(255h)`. -/
def outN (h : ℕ) : ℕ := 3 ^ (9 * h ^ 2) * 2 ^ (255 * h)

/-- The output bucket `Y = 2^p_h X`. -/
noncomputable def bucketY (h : ℕ) : ℕ := 2 ^ pp h * boxX h

theorem outN_ge (h : ℕ) : (2 : ℝ) ^ pp h ≤ outN h := by
  unfold outN pp
  push_cast
  rw [pow_add]
  have h1 : (2 : ℝ) ^ (13 * h ^ 2) ≤ 3 ^ (9 * h ^ 2) := by
    rw [pow_mul, pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have h2 : (2 : ℝ) ^ (80 * h) ≤ 2 ^ (255 * h) := pow_le_pow_right₀ (by norm_num) (by omega)
  exact mul_le_mul h1 h2 (by positivity) (by positivity)

theorem card_ok {h : ℕ} (hh : 1 ≤ h) :
    (2 * (60 * boxX h * rowN h) + 1) ^ 5 * (2 * (60 * boxX h * outN h / bucketY h) + 2) <
      (boxX h + 1) ^ 60 := by
  set X := boxX h with hXdef
  have hX1 : (1 : ℝ) ≤ X := by exact_mod_cast one_le_boxX h
  have hN1 : (1 : ℝ) ≤ rowN h := by
    unfold rowN; push_cast
    exact one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 3))
      (one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 2))
  have hNc := outN_ge h
  have hp : (0 : ℝ) < 2 ^ pp h := by positivity
  have hA : ((2 * (60 * X * rowN h) + 1 : ℕ) : ℝ) ≤ 121 * X * rowN h := by
    push_cast; nlinarith
  have hq : (((60 * X * outN h / bucketY h) : ℕ) : ℝ) ≤ 60 * outN h / 2 ^ pp h := by
    refine Nat.cast_div_le.trans (le_of_eq ?_)
    unfold bucketY; rw [← hXdef]; push_cast
    field_simp
  have hB : ((2 * (60 * X * outN h / bucketY h) + 2 : ℕ) : ℝ) ≤ 122 * outN h / 2 ^ pp h := by
    push_cast
    have : (1 : ℝ) ≤ outN h / 2 ^ pp h := by rw [le_div_iff₀ hp]; linarith
    have e : 122 * (outN h : ℝ) / 2 ^ pp h = 120 * (outN h / 2 ^ pp h) + 2 * (outN h / 2 ^ pp h) := by
      ring
    rw [e]
    have e2 : 60 * (outN h : ℝ) / 2 ^ pp h = 60 * (outN h / 2 ^ pp h) := by ring
    rw [e2] at hq
    linarith
  have hK : (121 : ℝ) ^ 5 * 122 ≤ 2 ^ (42 * h) :=
    le_trans (by norm_num) (pow_le_pow_right₀ (by norm_num) (by omega : 42 ≤ 42 * h))
  have hbox := boxX_pow h
  rw [← hXdef] at hbox
  have hkey : (121 : ℝ) ^ 5 * 122 * (rowN h : ℝ) ^ 5 * outN h ≤ 2 ^ pp h * (X : ℝ) ^ 55 := by
    have e1 : (rowN h : ℝ) ^ 5 * outN h = 3 ^ (44 * h ^ 2) * 2 ^ (650 * h) := by
      unfold rowN outN; push_cast; ring
    have e2 : (2 : ℝ) ^ pp h * (X : ℝ) ^ 55 = 2 ^ (80 * h) * (2 ^ (13 * h ^ 2) * (X : ℝ) ^ 55) := by
      unfold pp; ring
    rw [mul_assoc ((121 : ℝ) ^ 5 * 122), e1, e2]
    calc (121 : ℝ) ^ 5 * 122 * (3 ^ (44 * h ^ 2) * 2 ^ (650 * h))
        ≤ 2 ^ (42 * h) * (3 ^ (44 * h ^ 2) * 2 ^ (650 * h)) := by gcongr
      _ ≤ 2 ^ (80 * h) * (3 ^ (44 * h ^ 2) * 2 ^ (613 * h)) := by
          rw [show 80 * h = 42 * h + 38 * h by ring, show 650 * h = 37 * h + 613 * h by ring,
            pow_add, pow_add]
          have : (2 : ℝ) ^ (37 * h) ≤ 2 ^ (38 * h) := pow_le_pow_right₀ (by norm_num) (by omega)
          have h3 : (0 : ℝ) ≤ 3 ^ (44 * h ^ 2) * 2 ^ (613 * h) := by positivity
          have h4 : (0 : ℝ) ≤ 2 ^ (42 * h) := by positivity
          nlinarith [mul_le_mul_of_nonneg_left this (mul_nonneg h4 h3)]
      _ ≤ _ := by gcongr
  have hX0 : (0 : ℝ) ≤ X := by linarith
  have hmain : (121 * X * rowN h : ℝ) ^ 5 * (122 * outN h / 2 ^ pp h) ≤ (X : ℝ) ^ 60 := by
    rw [mul_div_assoc', div_le_iff₀ hp]
    calc (121 * X * rowN h : ℝ) ^ 5 * (122 * outN h)
        = (X : ℝ) ^ 5 * ((121 : ℝ) ^ 5 * 122 * (rowN h : ℝ) ^ 5 * outN h) := by ring
      _ ≤ (X : ℝ) ^ 5 * (2 ^ pp h * (X : ℝ) ^ 55) := by gcongr
      _ = (X : ℝ) ^ 60 * 2 ^ pp h := by ring
  have hlt : (X : ℝ) ^ 60 < ((X : ℝ) + 1) ^ 60 := by
    exact pow_lt_pow_left₀ (by linarith) hX0 (by norm_num)
  have hfin : ((2 * (60 * X * rowN h) + 1 : ℕ) : ℝ) ^ 5 *
      ((2 * (60 * X * outN h / bucketY h) + 2 : ℕ) : ℝ) < ((X : ℝ) + 1) ^ 60 := by
    calc _ ≤ (121 * X * rowN h : ℝ) ^ 5 * (122 * outN h / 2 ^ pp h) := by
          gcongr
      _ ≤ _ := hmain
      _ < _ := hlt
  exact_mod_cast hfin

/-! The height budget. -/

theorem DD_le {h : ℕ} (hh : 1 ≤ h) :
    (DD 3 h : ℝ) ≤ 32 * (2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
      (2 : ℝ) ^ (al * (28 * h + 60 : ℕ)) := by
  have hd := two_pow_dd_le hh
  have hW : 52 * h * mm h + 26 * h ^ 2 + 596 * h = 234 * h ^ 2 + 804 * h := by unfold mm; ring
  rw [hW, tv_pow_eq] at hd
  have e : (DD 3 h : ℝ) = 2 ^ dd h * 3 ^ (28 * h + 60) := by unfold DD; push_cast; ring
  rw [e, three_pow_eq (28 * h + 60)]
  exact mul_le_mul_of_nonneg_right hd (by positivity)

theorem Rmaj_le {h : ℕ} (hh : 1 ≤ h) {B : ℝ} (hB : B ≤ boxX h) :
    Rmaj 3 h B ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + 212 * h) := by
  have hz : (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10 ≤ 1 / 2 := by norm_num
  have hz0 : (0 : ℝ) ≤ (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10 := by positivity
  have h1 : (1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10)⁻¹ ≤ 2 := by
    rw [inv_le_comm₀ (by linarith) (by norm_num)]; linarith
  have h2 : ((5 / (2 * 3) : ℝ)) ^ (5 * (h * (h + 1) / 2)) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have h3 : ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3) ≤ 1 := pow_le_one₀ hz0 (by linarith)
  have h4 : (9 / 4 : ℝ) ^ (2 * h) ≤ 2 ^ (3 * h) := by
    rw [pow_mul, pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) h
  have hD := DD_le hh
  have hD0 : (0 : ℝ) ≤ DD 3 h := Nat.cast_nonneg _
  have hX := boxX_le h
  -- `R_h(B) ≤ 480 D X 2^(3h)`
  set F : ℝ := 240 / (3 : ℝ) ^ 10 * (1 + ((3 : ℝ) / 2) ^ 10) * (9 / 4) ^ (2 * h) *
    ((5 / (2 * 3)) ^ (5 * (h * (h + 1) / 2)) * ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3)) /
      (1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) with hFdef
  have hz1 : (0 : ℝ) < 1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10 := by norm_num
  have hF0 : 0 ≤ F := by rw [hFdef]; positivity
  have hF : F ≤ 480 * 2 ^ (3 * h) := by
    rw [hFdef, div_eq_mul_inv]
    have hc : 240 / (3 : ℝ) ^ 10 * (1 + ((3 : ℝ) / 2) ^ 10) ≤ 240 := by norm_num
    have hq0 : (0 : ℝ) ≤ (5 / (2 * 3)) ^ (5 * (h * (h + 1) / 2)) *
        ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3) := by positivity
    have hq : (5 / (2 * 3) : ℝ) ^ (5 * (h * (h + 1) / 2)) *
        ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3) ≤ 1 := by
      have := mul_le_mul h2 h3 (by positivity) (by norm_num); linarith
    calc 240 / (3 : ℝ) ^ 10 * (1 + ((3 : ℝ) / 2) ^ 10) * (9 / 4) ^ (2 * h) *
          ((5 / (2 * 3)) ^ (5 * (h * (h + 1) / 2)) * ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3)) *
            (1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10)⁻¹
        ≤ 240 * 2 ^ (3 * h) * 1 * 2 := by
          refine mul_le_mul (mul_le_mul (mul_le_mul hc h4 (by positivity) (by norm_num)) hq hq0
            (by positivity)) h1 (by positivity) (by positivity)
      _ = 480 * 2 ^ (3 * h) := by ring
  have hR : Rmaj 3 h B ≤ (DD 3 h : ℝ) * ((2 : ℝ) ^ (theta h + 1) * (480 * 2 ^ (3 * h))) := by
    have e : Rmaj 3 h B = (DD 3 h : ℝ) * (B * F) := by
      unfold Rmaj; rw [hFdef]; simp only [Nat.cast_ofNat]; ring
    rw [e]
    exact mul_le_mul_of_nonneg_left (mul_le_mul (hB.trans hX) hF hF0 (by positivity)) hD0
  refine hR.trans ?_
  have hX2 : (2 : ℝ) ^ (3 * h) = (2 : ℝ) ^ ((3 * h : ℕ) : ℝ) := two_pow_eq _
  have h480 : (480 : ℝ) * 32 ≤ (2 : ℝ) ^ (14 : ℝ) := by norm_num
  calc (DD 3 h : ℝ) * ((2 : ℝ) ^ (theta h + 1) * (480 * 2 ^ (3 * h)))
      ≤ (32 * (2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
          (2 : ℝ) ^ (al * (28 * h + 60 : ℕ))) * ((2 : ℝ) ^ (theta h + 1) * (480 * 2 ^ (3 * h))) :=
        mul_le_mul_of_nonneg_right hD (by positivity)
    _ = (480 * 32) * ((2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
          (2 : ℝ) ^ (al * (28 * h + 60 : ℕ)) * (2 : ℝ) ^ (theta h + 1) *
            (2 : ℝ) ^ ((3 * h : ℕ) : ℝ)) := by rw [hX2]; ring
    _ ≤ (2 : ℝ) ^ (14 : ℝ) * ((2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
          (2 : ℝ) ^ (al * (28 * h + 60 : ℕ)) * (2 : ℝ) ^ (theta h + 1) *
            (2 : ℝ) ^ ((3 * h : ℕ) : ℝ)) := by gcongr
    _ = (2 : ℝ) ^ (14 + ((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20 + al * (28 * h + 60 : ℕ) +
          (theta h + 1) + ((3 * h : ℕ) : ℝ)) := by
        simp only [Real.rpow_add (show (0 : ℝ) < 2 by norm_num)]
        ring
    _ ≤ _ := by
        apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
        unfold theta
        push_cast
        have hal := al_le
        have hh' : (1 : ℝ) ≤ h := by exact_mod_cast hh
        have hh2 : (0 : ℝ) ≤ (h : ℝ) ^ 2 := by positivity
        nlinarith [mul_le_mul_of_nonneg_right hal hh2, mul_le_mul_of_nonneg_right hal
          (show (0 : ℝ) ≤ h by positivity)]

theorem KK_ge (h : ℕ) : (299 / 20 : ℝ) * h ^ 2 ≤ (KK h : ℝ) := by
  have h1 : ((234 * h ^ 2 + 804 * h + 78 : ℕ) : ℚ) / 20 ≤ (dd h : ℚ) := Nat.le_ceil _
  have h2 : ((65 * h ^ 2 + 890 * h + 622 : ℕ) : ℚ) / 20 ≤
      (⌈((65 * h ^ 2 + 890 * h + 622 : ℕ) : ℚ) / 20⌉ : ℚ) := Int.le_ceil _
  have hq : (299 / 20 : ℚ) * h ^ 2 ≤ (KK h : ℚ) := by
    unfold KK
    push_cast at h1 h2 ⊢
    have : (0 : ℚ) ≤ h := by positivity
    linarith
  have := (Rat.cast_le (K := ℝ)).2 hq
  push_cast at this
  exact this

theorem exp_budget {h : ℕ} (hh : 1 ≤ h) :
    (pp h : ℝ) + (theta h + 1) ≤ (3862 / 275 : ℝ) * h ^ 2 + 93 * h := by
  unfold theta pp
  push_cast
  have hal := al_le
  have hh' : (1 : ℝ) ≤ h := by exact_mod_cast hh
  have hh2 : (0 : ℝ) ≤ (h : ℝ) ^ 2 := by positivity
  nlinarith [mul_le_mul_of_nonneg_right hal hh2]

/-- The weighted construction at `a = 3`. -/
theorem weighted_part : ∃ C : ℝ, ∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h →
    ∃ x ∈ Sh 3 h, x ≠ 0 ∧
      (2 : ℝ) ^ pp h * coordMax x ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C * h) ∧
      ∀ c : ℤ × ℤ, IsForm 3 η h x c →
        |(c.1 : ℝ)| ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C * h) ∧
        |(c.1 : ℝ)| + |(c.2 : ℝ)| ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C * h) ∧
        (c ≠ 0 →
          (997 / 1100 : ℝ) * h ^ 2 - C * h ≤
            (KK h : ℝ) - Real.logb 2 (|(c.1 : ℝ)| + |(c.2 : ℝ)|)) := by
  refine ⟨220, fun η hη h hh => ?_⟩
  have ha : Odd 3 := by decide
  have hh' : (1 : ℝ) ≤ h := by exact_mod_cast hh
  have hYpos : 0 < bucketY h := Nat.mul_pos (by positivity) (one_le_boxX h)
  have hb : ∀ ι p, |bz 3 h ι p| ≤ (rowN h : ℤ) := by
    intro ι p
    have h1 := (abs_bz_le ha le_rfl hh ι p).trans (rows_le hh)
    have h2 : ((|bz 3 h ι p| : ℤ) : ℝ) ≤ ((rowN h : ℤ) : ℝ) := by
      rw [Int.cast_abs]; unfold rowN; push_cast; exact h1
    exact_mod_cast h2
  have hg : ∀ p, |gz 3 h p| ≤ (outN h : ℤ) := by
    intro p
    have h1 := (abs_gz_le ha le_rfl hh p).trans (out_le hh)
    have h2 : ((|gz 3 h p| : ℤ) : ℝ) ≤ ((outN h : ℤ) : ℝ) := by
      rw [Int.cast_abs]; unfold outN; push_cast; exact h1
    exact_mod_cast h2
  obtain ⟨y, hy0, hyX, hyb, hyg⟩ :=
    box_principle (bz 3 h) (gz 3 h) (rowN h) (outN h) (boxX h) (bucketY h) hYpos hb hg (card_ok hh)
  have hyS : y ∈ Sh 3 h := mem_Sh_of_bz ha le_rfl hh y hyb
  have hcm : coordMax y ≤ boxX h := by
    refine Finset.sup'_le _ _ fun p _ => ?_
    have := hyX p
    have h2 : ((|y p| : ℤ) : ℝ) ≤ ((boxX h : ℤ) : ℝ) := by exact_mod_cast this
    rw [Int.cast_abs] at h2
    exact_mod_cast h2
  set E : ℝ := (3862 / 275 : ℝ) * h ^ 2 with hE
  have hY : (bucketY h : ℝ) ≤ (2 : ℝ) ^ (E + 93 * h) := by
    unfold bucketY
    push_cast
    calc (2 : ℝ) ^ pp h * (boxX h : ℝ) ≤ (2 : ℝ) ^ (pp h : ℝ) * (2 : ℝ) ^ (theta h + 1) := by
          rw [Real.rpow_natCast]; exact mul_le_mul_of_nonneg_left (boxX_le h) (by positivity)
      _ = (2 : ℝ) ^ ((pp h : ℝ) + (theta h + 1)) := (Real.rpow_add (by norm_num) _ _).symm
      _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (exp_budget hh)
  have hmono : ∀ {u v : ℝ}, u ≤ v → (2 : ℝ) ^ u ≤ (2 : ℝ) ^ v :=
    fun huv => Real.rpow_le_rpow_of_exponent_le (by norm_num) huv
  have h93 : (2 : ℝ) ^ (E + 93 * h) ≤ (2 : ℝ) ^ (E + 220 * h) := hmono (by linarith)
  refine ⟨y, hyS, hy0, ?_, fun c hc => ?_⟩
  · have : (2 : ℝ) ^ pp h * coordMax y ≤ (bucketY h : ℝ) := by
      unfold bucketY; push_cast
      exact mul_le_mul_of_nonneg_left hcm (by positivity)
    linarith
  have hc1 : |(c.1 : ℝ)| ≤ (bucketY h : ℝ) := by
    rw [c1_eq_gz ha hh hc]
    have h2 : ((|∑ p, y p * gz 3 h p| : ℤ) : ℝ) ≤ ((bucketY h : ℤ) : ℝ) := by exact_mod_cast hyg.le
    rw [Int.cast_abs] at h2
    exact_mod_cast h2
  obtain ⟨-, hnorm⟩ := real_part ha le_rfl hη hyS hc
  have hRm := Rmaj_le hh hcm
  have hN : |(c.1 : ℝ)| + |(c.2 : ℝ)| ≤ (2 : ℝ) ^ (E + 220 * h) := by
    have h212 : (2 : ℝ) ^ (E + 93 * h) ≤ (2 : ℝ) ^ (E + 212 * h) := hmono (by linarith)
    have h220 : (2 : ℝ) ^ (E + 212 * h) * 2 ^ (2 : ℝ) ≤ (2 : ℝ) ^ (E + 220 * h) := by
      rw [← Real.rpow_add (by norm_num)]; exact hmono (by linarith)
    have h4 : (2 : ℝ) ^ (2 : ℝ) = 4 := by norm_num
    rw [h4] at h220
    have : (0 : ℝ) ≤ (2 : ℝ) ^ (E + 212 * h) := by positivity
    linarith
  refine ⟨by linarith, hN, fun hc0 => ?_⟩
  have hpos : 0 < |(c.1 : ℝ)| + |(c.2 : ℝ)| := by
    have : c.1 ≠ 0 ∨ c.2 ≠ 0 := by
      by_cases h1 : c.1 = 0
      · exact Or.inr fun h2 => hc0 (Prod.ext h1 h2)
      · exact Or.inl h1
    rcases this with h1 | h1
    · have : (0 : ℝ) < |(c.1 : ℝ)| := abs_pos.2 (by exact_mod_cast h1)
      have := abs_nonneg (c.2 : ℝ); linarith
    · have : (0 : ℝ) < |(c.2 : ℝ)| := abs_pos.2 (by exact_mod_cast h1)
      have := abs_nonneg (c.1 : ℝ); linarith
  have hlog : Real.logb 2 (|(c.1 : ℝ)| + |(c.2 : ℝ)|) ≤ E + 220 * h :=
    (Real.logb_le_iff_le_rpow (by norm_num) hpos).2 hN
  have hK := KK_ge h
  rw [hE] at hlog
  linarith

end Collatz.L3667
