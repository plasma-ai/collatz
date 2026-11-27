/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Budget.lean -- the integral
constraint rows and the raw output functional of claim L3667 as integer linear forms
on the sixty input coordinates, with their sizes.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Siegel

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

variable {a : ℕ}

/-! The linear forms. -/

/-- `π(t^(i+f) A_j)` for the input `t^i v^j`, `p = (j, i)`. -/
noncomputable def rowP (a h : ℕ) (p : Fin 3 × Fin 20) (f : ℕ) : ℚ :=
  proj (tt ^ ((p.2 : ℕ) + f) * Aj a h (mm h) p.1)

theorem AU_uPoly (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) :
    AU a h (mm h) (uPoly x) =
      ∑ p, algebraMap ℚ Fld (x p : ℚ) * (tt ^ (p.2 : ℕ) * Aj a h (mm h) p.1) := by
  rw [AU_eq_Am a h (mm h) _ (natDegree_HuPoly a h x), uPoly_eq, Am_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Am_Cmul, AmRow, ← map_intCast (algebraMap ℚ Fld)]

theorem proj_AU_mul (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) (f : ℕ) :
    proj (AU a h (mm h) (uPoly x) * tt ^ f) = ∑ p, (x p : ℚ) * rowP a h p f := by
  rw [AU_uPoly, Finset.sum_mul, proj_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [mul_assoc, proj_smul]
  unfold rowP
  rw [pow_add]
  ring_nf

theorem proj_AU (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) :
    proj (AU a h (mm h) (uPoly x)) = ∑ p, (x p : ℚ) * rowP a h p 0 := by
  simpa using proj_AU_mul a h x 0

/-- The five exponents `e = 3, 8, 11, 15, 16`. -/
def Eι : Fin 5 → ℕ := ![3, 8, 11, 15, 16]

theorem Eι_le (ι : Fin 5) : Eι ι ≤ 16 := by fin_cases ι <;> simp [Eι]

/-- The descent defect `π(t^(i+e) A_j) - π(t^e) π(t^i A_j)`. -/
noncomputable def defectRow (a h : ℕ) (e : ℕ) (p : Fin 3 × Fin 20) : ℚ :=
  rowP a h p e - proj (tt ^ e) * rowP a h p 0

theorem descentEq_iff (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) (e : ℕ) :
    descentEq a h x e ↔ ∑ p, (x p : ℚ) * defectRow a h e p = 0 := by
  unfold descentEq defectRow
  rw [proj_AU_mul, proj_AU]
  simp only [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
  constructor <;> intro H
  · rw [H]; ring_nf
  · have : ∑ p, (x p : ℚ) * rowP a h p e = ∑ p, (x p : ℚ) * (proj (tt ^ e) * rowP a h p 0) := by
      linarith
    rw [this]; exact Finset.sum_congr rfl fun p _ => by ring

theorem mem_Sh_iff' (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) :
    x ∈ Sh a h ↔ ∀ ι, ∑ p, (x p : ℚ) * defectRow a h (Eι ι) p = 0 := by
  unfold Sh
  simp only [Set.mem_ofPred_eq, Finset.mem_insert, Finset.mem_singleton]
  constructor
  · intro H ι
    rw [← descentEq_iff]
    exact H _ (by fin_cases ι <;> simp [Eι])
  · intro H e he
    rw [descentEq_iff]
    rcases he with rfl | rfl | rfl | rfl | rfl
    exacts [H 0, H 1, H 2, H 3, H 4]

/-- The scale `2^d / a^(h(2h+1))` that makes the constraint rows integral. -/
noncomputable def sig (a h : ℕ) : ℚ := (2 : ℚ) ^ dd h / (a : ℚ) ^ T1 (2 * h)

theorem proj_tt_pow {e : ℕ} (he : e < 20) : proj (tt ^ e) = projWeight e := by
  unfold proj
  simp only [coord_tt_pow he]
  rw [Finset.sum_eq_single e (fun i _ hi => by simp [hi]) (fun h => absurd (Finset.mem_range.2 he) h)]
  simp

theorem projWeight_int (e : ℕ) : ∃ z : ℤ, projWeight e = z := by
  rcases coord_proj_weight e with h | h | h
  exacts [⟨0, by simp [h]⟩, ⟨1, by simp [h]⟩, ⟨2, by simp [h]⟩]

theorem bq_int (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (ι : Fin 5) (p : Fin 3 × Fin 20) :
    ∃ z : ℤ, sig a h * defectRow a h (Eι ι) p = z := by
  have hj : (p.1 : ℕ) ≤ 2 := by have := p.1.isLt; omega
  obtain ⟨z1, hz1⟩ := projA_int_div ha hh ((p.2 : ℕ) + Eι ι) p.1 hj
  obtain ⟨z2, hz2⟩ := projA_int_div ha hh ((p.2 : ℕ) + 0) p.1 hj
  obtain ⟨w, hw⟩ := projWeight_int (Eι ι)
  refine ⟨z1 - w * z2, ?_⟩
  unfold defectRow rowP sig
  rw [proj_tt_pow (by have := Eι_le ι; omega), hw]
  push_cast
  rw [← hz1, ← hz2]
  ring

theorem gq_int (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (p : Fin 3 × Fin 20) :
    ∃ z : ℤ, (DD a h : ℚ) * rowP a h p 0 = z := by
  have hj : (p.1 : ℕ) ≤ 2 := by have := p.1.isLt; omega
  have := projA_int_row ha (η := 1) (Or.inl rfl) hh ((p.2 : ℕ) + 0) p.1 hj
  obtain ⟨z, hz⟩ := mem_ZQ.1 this
  exact ⟨z, by unfold rowP; rw [DD_eq, hz]⟩

/-- The integral constraint rows. -/
noncomputable def bz (a h : ℕ) (ι : Fin 5) (p : Fin 3 × Fin 20) : ℤ :=
  if H : Odd a ∧ 1 ≤ h then Classical.choose (bq_int H.1 H.2 ι p) else 0

/-- The raw output functional `c_1`. -/
noncomputable def gz (a h : ℕ) (p : Fin 3 × Fin 20) : ℤ :=
  if H : Odd a ∧ 1 ≤ h then Classical.choose (gq_int H.1 H.2 p) else 0

theorem bz_spec (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (ι : Fin 5) (p : Fin 3 × Fin 20) :
    (bz a h ι p : ℚ) = sig a h * defectRow a h (Eι ι) p := by
  unfold bz
  split_ifs with H
  · exact (Classical.choose_spec (bq_int H.1 H.2 ι p)).symm
  · exact absurd ⟨ha, hh⟩ H

theorem gz_spec (ha : Odd a) {h : ℕ} (hh : 1 ≤ h) (p : Fin 3 × Fin 20) :
    (gz a h p : ℚ) = (DD a h : ℚ) * rowP a h p 0 := by
  unfold gz
  split_ifs with H
  · exact (Classical.choose_spec (gq_int H.1 H.2 p)).symm
  · exact absurd ⟨ha, hh⟩ H

theorem sig_pos (ha3 : 3 ≤ a) (h : ℕ) : 0 < sig a h := by
  unfold sig
  have : (0 : ℚ) < a := by exact_mod_cast (show 0 < a by omega)
  positivity

theorem mem_Sh_of_bz (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) (y : Fin 3 × Fin 20 → ℤ)
    (hy : ∀ ι, ∑ p, y p * bz a h ι p = 0) : y ∈ Sh a h := by
  rw [mem_Sh_iff']
  intro ι
  have := congrArg (fun z : ℤ => (z : ℚ)) (hy ι)
  simp only [Int.cast_sum, Int.cast_mul, Int.cast_zero, bz_spec ha hh] at this
  have e : ∑ p, (y p : ℚ) * (sig a h * defectRow a h (Eι ι) p) =
      sig a h * ∑ p, (y p : ℚ) * defectRow a h (Eι ι) p := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun p _ => by ring
  rw [e] at this
  exact (mul_eq_zero.1 this).resolve_left (sig_pos ha3 h).ne'

theorem c1_eq_gz (ha : Odd a) {η : ℤ} {h : ℕ} (hh : 1 ≤ h) {y : Fin 3 × Fin 20 → ℤ} {c : ℤ × ℤ}
    (hc : IsForm a η h y c) : c.1 = ∑ p, y p * gz a h p := by
  have h1 := hc.1
  rw [proj_AU, Finset.mul_sum] at h1
  have : (c.1 : ℚ) = ((∑ p, y p * gz a h p : ℤ) : ℚ) := by
    rw [h1]; push_cast
    exact Finset.sum_congr rfl fun p _ => by rw [gz_spec ha hh]; ring
  exact_mod_cast this

/-! Sizes of the forms. -/

/-- The bound `(m + 1) |H_0| 2^(2h) a^3` on `‖A_j‖_t`. -/
noncomputable def Astar (a h : ℕ) : ℝ := (mm h + 1) * (P0 a h (mm h) * 2 ^ (2 * h) * a ^ 3)

theorem Astar_nonneg (a h : ℕ) : 0 ≤ Astar a h := by
  unfold Astar; have := P0_nonneg a h (mm h); positivity

theorem tv_pow_le_four {n : ℕ} (hn : n ≤ 40) : tv ^ n ≤ 4 := by
  have : tv ^ 40 = 4 := by rw [show 40 = 20 * 2 by rfl, pow_mul, tv_pow_twenty]; norm_num
  rw [← this]; exact pow_le_pow_right₀ one_le_tv hn

theorem abs_rowP_le (ha3 : 3 ≤ a) {h : ℕ} (p : Fin 3 × Fin 20) {f : ℕ} (hf : f ≤ 16) :
    |((rowP a h p f : ℚ) : ℝ)| ≤ 8 * Astar a h := by
  have hj : (p.1 : ℕ) ≤ 2 := by have := p.1.isLt; omega
  refine (abs_proj_le _).trans ?_
  have h1 := tnorm_mul_le (tt ^ ((p.2 : ℕ) + f)) (Aj a h (mm h) p.1)
  rw [tnorm_tt_pow] at h1
  have h2 := tv_pow_le_four (n := (p.2 : ℕ) + f) (by have := p.2.isLt; omega)
  have h3 := tnorm_Aj_le ha3 (h := h) hj
  have h4 := tnorm_nonneg (Aj a h (mm h) p.1)
  unfold Astar
  nlinarith

theorem abs_proj_tt_pow_le (ι : Fin 5) : |((proj (tt ^ Eι ι) : ℚ) : ℝ)| ≤ 2 := by
  rw [proj_tt_pow (by have := Eι_le ι; omega)]
  exact projWeight_abs_le _

theorem abs_bz_le (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) (ι : Fin 5)
    (p : Fin 3 × Fin 20) : |(bz a h ι p : ℝ)| ≤ 24 * (sig a h : ℝ) * Astar a h := by
  have e := congrArg (fun q : ℚ => (q : ℝ)) (bz_spec ha hh ι p)
  simp only [Rat.cast_intCast] at e
  rw [e]
  unfold defectRow
  push_cast
  rw [abs_mul, abs_of_pos (by exact_mod_cast sig_pos ha3 h)]
  have h1 := abs_rowP_le ha3 (h := h) p (Eι_le ι)
  have h2 := abs_rowP_le ha3 (h := h) p (f := 0) (by omega)
  have h3 := abs_proj_tt_pow_le ι
  have h4 : |((rowP a h p (Eι ι) : ℚ) : ℝ) - ((proj (tt ^ Eι ι) : ℚ) : ℝ) * ((rowP a h p 0 : ℚ) : ℝ)|
      ≤ 24 * Astar a h := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul]
    have := Astar_nonneg a h
    nlinarith [abs_nonneg ((proj (tt ^ Eι ι) : ℚ) : ℝ), abs_nonneg ((rowP a h p 0 : ℚ) : ℝ)]
  have hs : (0 : ℝ) ≤ (sig a h : ℝ) := by exact_mod_cast (sig_pos ha3 h).le
  calc (sig a h : ℝ) * |((rowP a h p (Eι ι) : ℚ) : ℝ) - ((proj (tt ^ Eι ι) : ℚ) : ℝ) *
        ((rowP a h p 0 : ℚ) : ℝ)| ≤ (sig a h : ℝ) * (24 * Astar a h) :=
        mul_le_mul_of_nonneg_left h4 hs
    _ = _ := by ring

theorem abs_gz_le (ha : Odd a) (ha3 : 3 ≤ a) {h : ℕ} (hh : 1 ≤ h) (p : Fin 3 × Fin 20) :
    |(gz a h p : ℝ)| ≤ 8 * (DD a h : ℝ) * Astar a h := by
  have e := congrArg (fun q : ℚ => (q : ℝ)) (gz_spec ha hh p)
  simp only [Rat.cast_intCast] at e
  rw [e]
  push_cast
  rw [abs_mul, Nat.abs_cast]
  have := abs_rowP_le ha3 (h := h) p (f := 0) (by omega)
  have hD : (0 : ℝ) ≤ (DD a h : ℝ) := by positivity
  nlinarith

/-! The sizes at `a = 3`. -/

theorem lin_le_pow {h : ℕ} (hh : 1 ≤ h) : (4 * h + 5 : ℝ) ≤ 2 ^ (4 * h) := by
  have : 4 * h + 5 ≤ 16 ^ h := by
    induction h, hh using Nat.le_induction with
    | base => norm_num
    | succ n hn ih => rw [pow_succ]; omega
  rw [pow_mul]; norm_num; exact_mod_cast this

theorem three_pow_le (n : ℕ) : (3 : ℝ) ^ n ≤ 2 ^ (2 * n) := by
  rw [pow_mul]; norm_num
  exact pow_le_pow_left₀ (by norm_num) (by norm_num) n

theorem num1 {h : ℕ} (hh : 1 ≤ h) :
    (20736 : ℝ) * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (29 * h) ≤ 2 ^ (79 * h) := by
  have h1 : (20736 : ℝ) ≤ 2 ^ (15 * h) :=
    le_trans (by norm_num) (pow_le_pow_right₀ (by norm_num) (by omega : 15 ≤ 15 * h))
  have h2 := lin_le_pow hh
  have h3 : (3 : ℝ) ^ (29 * h) ≤ 2 ^ (58 * h) := by
    have := three_pow_le (29 * h); rwa [show 2 * (29 * h) = 58 * h by ring] at this
  calc (20736 : ℝ) * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (29 * h)
      ≤ 2 ^ (15 * h) * 2 ^ (4 * h) * 2 ^ (2 * h) * 2 ^ (58 * h) := by gcongr
    _ = 2 ^ (79 * h) := by rw [← pow_add, ← pow_add, ← pow_add]; ring_nf

theorem num2 {h : ℕ} (hh : 1 ≤ h) :
    (6912 : ℝ) * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (58 * h + 60) ≤ 2 ^ (255 * h) := by
  have h1 : (6912 : ℝ) ≤ 2 ^ (13 * h) :=
    le_trans (by norm_num) (pow_le_pow_right₀ (by norm_num) (by omega : 13 ≤ 13 * h))
  have h2 := lin_le_pow hh
  have h3 : (3 : ℝ) ^ (58 * h + 60) ≤ 2 ^ (236 * h) := by
    refine (three_pow_le _).trans (pow_le_pow_right₀ (by norm_num) (by omega))
  calc (6912 : ℝ) * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (58 * h + 60)
      ≤ 2 ^ (13 * h) * 2 ^ (4 * h) * 2 ^ (2 * h) * 2 ^ (236 * h) := by gcongr
    _ = 2 ^ (255 * h) := by rw [← pow_add, ← pow_add, ← pow_add]; ring_nf

theorem two_dd_P0 {h : ℕ} (hh : 1 ≤ h) :
    (2 : ℝ) ^ dd h * P0 3 h (mm h) ≤ 32 * 3 ^ (9 * h ^ 2 + 30 * h) := by
  have hP := P0_eq (a := 3) le_rfl h (mm h)
  have hE : 2 * h * mm h + h ^ 2 + 22 * h = 9 * h ^ 2 + 30 * h := by unfold mm; ring
  rw [hE] at hP
  have hd := two_pow_dd_le hh
  have h0 := P0_nonneg 3 h (mm h)
  push_cast at hP
  calc (2 : ℝ) ^ dd h * P0 3 h (mm h)
      ≤ 32 * tv ^ (52 * h * mm h + 26 * h ^ 2 + 596 * h) * P0 3 h (mm h) :=
        mul_le_mul_of_nonneg_right hd h0
    _ = 32 * (P0 3 h (mm h) * tv ^ (52 * h * mm h + 26 * h ^ 2 + 596 * h)) := by ring
    _ = _ := by rw [hP]

theorem T1_two_mul (h : ℕ) : T1 (2 * h) = 2 * h ^ 2 + h := by
  have := two_T1 (2 * h)
  nlinarith

/-- The constraint rows have size at most `N = 3^(7h^2) 2^(79h)`. -/
theorem rows_le {h : ℕ} (hh : 1 ≤ h) :
    24 * (sig 3 h : ℝ) * Astar 3 h ≤ (3 : ℝ) ^ (7 * h ^ 2) * 2 ^ (79 * h) := by
  have hT := T1_two_mul h
  have h3 : (0 : ℝ) < 3 ^ (2 * h ^ 2 + h) := by positivity
  have hsig : (sig 3 h : ℝ) * 3 ^ (2 * h ^ 2 + h) = 2 ^ dd h := by
    unfold sig; rw [hT]; push_cast; field_simp
  have hA : Astar 3 h = (4 * h + 5) * (P0 3 h (mm h) * 2 ^ (2 * h) * 27) := by
    unfold Astar mm; push_cast; ring
  have hdP := two_dd_P0 hh
  have hn := num1 hh
  refine le_of_mul_le_mul_right ?_ h3
  have hlin : (0 : ℝ) ≤ 4 * h + 5 := by positivity
  calc 24 * (sig 3 h : ℝ) * Astar 3 h * 3 ^ (2 * h ^ 2 + h)
      = 648 * (4 * h + 5) * 2 ^ (2 * h) * (2 ^ dd h * P0 3 h (mm h)) := by
        rw [hA, ← hsig]; ring
    _ ≤ 648 * (4 * h + 5) * 2 ^ (2 * h) * (32 * 3 ^ (9 * h ^ 2 + 30 * h)) := by gcongr
    _ = (20736 * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (29 * h)) * 3 ^ (9 * h ^ 2 + h) := by
        rw [show 9 * h ^ 2 + 30 * h = 29 * h + (9 * h ^ 2 + h) by ring, pow_add]; ring
    _ ≤ 2 ^ (79 * h) * 3 ^ (9 * h ^ 2 + h) := by gcongr
    _ = (3 : ℝ) ^ (7 * h ^ 2) * 2 ^ (79 * h) * 3 ^ (2 * h ^ 2 + h) := by
        rw [show 9 * h ^ 2 + h = 7 * h ^ 2 + (2 * h ^ 2 + h) by ring, pow_add]; ring

/-- The raw output functional has coefficients at most `N_c = 3^(9h^2) 2^(255h)`. -/
theorem out_le {h : ℕ} (hh : 1 ≤ h) :
    8 * (DD 3 h : ℝ) * Astar 3 h ≤ (3 : ℝ) ^ (9 * h ^ 2) * 2 ^ (255 * h) := by
  have hA : Astar 3 h = (4 * h + 5) * (P0 3 h (mm h) * 2 ^ (2 * h) * 27) := by
    unfold Astar mm; push_cast; ring
  have hDD : (DD 3 h : ℝ) = 2 ^ dd h * 3 ^ (28 * h + 60) := by unfold DD; push_cast; ring
  have hdP := two_dd_P0 hh
  have hn := num2 hh
  calc 8 * (DD 3 h : ℝ) * Astar 3 h
      = 216 * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (28 * h + 60) * (2 ^ dd h * P0 3 h (mm h)) := by
        rw [hA, hDD]; ring
    _ ≤ 216 * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (28 * h + 60) * (32 * 3 ^ (9 * h ^ 2 + 30 * h)) := by
        gcongr
    _ = (6912 * (4 * h + 5) * 2 ^ (2 * h) * 3 ^ (58 * h + 60)) * 3 ^ (9 * h ^ 2) := by
        rw [show 9 * h ^ 2 + 30 * h = 30 * h + 9 * h ^ 2 by ring, pow_add,
          show 58 * h + 60 = (28 * h + 60) + 30 * h by ring, pow_add]; ring
    _ ≤ 2 ^ (255 * h) * 3 ^ (9 * h ^ 2) := by gcongr
    _ = _ := by ring

end Collatz.L3667
