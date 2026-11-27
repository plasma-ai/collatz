/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Slope.lean -- the rounded slope bound at
`a = 3` (first part), integer-root exclusion (third part) and the unrounded exponent
(fourth part) of claim L3682.
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Tail

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

theorem tv_pow_26_le : tv ^ 26 ≤ 2463 / 1000 := by
  have h : (tv ^ 26) ^ 10 ≤ (2463 / 1000 : ℝ) ^ 10 := by
    have : (tv ^ 26) ^ 10 = (tv ^ 20) ^ 13 := by ring
    rw [this, tv_pow_twenty]; norm_num
  exact (pow_le_pow_iff_left₀ (pow_nonneg tv_pos.le _) (by norm_num) (by norm_num)).1 h

theorem tv_pow_295_le : tv ^ 295 ≤ 118098 * 234 / 1000 := by
  have h : (tv ^ 295) ^ 4 ≤ (118098 * 234 / 1000 : ℝ) ^ 4 := by
    have : (tv ^ 295) ^ 4 = (tv ^ 20) ^ 59 := by ring
    rw [this, tv_pow_twenty]; norm_num
  exact (pow_le_pow_iff_left₀ (pow_nonneg tv_pos.le _) (by norm_num) (by norm_num)).1 h

theorem tnorm_zSrc_three (s : Fin 2) : tnorm (zSrc 3 s) ≤ 234 / 1000 := by
  have ht : (0 : ℝ) ≤ tv ^ 295 := pow_nonneg tv_pos.le _
  have h295 := tv_pow_295_le
  fin_cases s
  · simp only [Fin.zero_eta, zSrc_zero, z0_eq, tnorm_mono]
    push_cast
    rw [abs_of_pos (by positivity)]
    calc _ = tv ^ 295 / 3 ^ 11 := by norm_num [div_eq_inv_mul]
      _ ≤ _ := by
        rw [div_le_iff₀ (by positivity)]
        nlinarith
  · simp only [Fin.mk_one, zSrc_one, z1_eq, tnorm_mono]
    push_cast
    rw [abs_of_pos (by positivity)]
    calc _ = tv ^ 295 / (2 * 3 ^ 10) := by norm_num [div_eq_inv_mul]
      _ ≤ _ := by
        rw [div_le_iff₀ (by positivity)]
        nlinarith

theorem tnorm_rr_three : tnorm (rr 3) ≤ 821 / 1000 := by
  rw [tnorm_rr (by norm_num)]
  have := tv_pow_26_le
  push_cast
  rw [div_le_iff₀ (by norm_num)]
  linarith

theorem part_A {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} {x : Fin 3 × Fin 20 → ℤ} (hx : x ∈ Sh 3 h)
    {c : ℤ × ℤ} (hc : IsForm 3 η h x c) :
    |(-(c.2 : ℝ)) - (c.1 : ℝ) * rhoInf 3 η| ≤ (DD 3 h : ℝ) * nuH h * oneNorm x := by
  have hodd : Odd 3 := ⟨1, rfl⟩
  have hv := value_real hodd (le_refl 3) hη hx hc (rP := 821 / 1000) (zP := 234 / 1000)
    (by simpa using tnorm_rr_three) (by norm_num) (fun s => by simpa using tnorm_zSrc_three s)
    (by norm_num)
  rw [rhoR_eq_rhoInf (le_refl 3)] at hv
  have e : |(-(c.2 : ℝ)) - (c.1 : ℝ) * rhoInf 3 η| = |(c.1 : ℝ) * rhoInf 3 η + c.2| := by
    rw [← abs_neg]; congr 1; ring
  rw [e]
  refine hv.trans (le_of_eq ?_)
  have hb : ((bb 3 : ℚ) : ℝ) = (3 / 2 : ℝ) ^ 10 := by unfold bb; push_cast; ring
  rw [hb]
  unfold nuH
  push_cast
  ring

theorem part_C {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} {x : Fin 3 × Fin 20 → ℤ} (hx : x ∈ Sh 3 h)
    {c : ℤ × ℤ} (hc : IsForm 3 η h x c) :
    (η = 1 → (DD 3 h : ℝ) * nuH h * oneNorm x < |(c.1 : ℝ)| →
        ∀ M : ℤ, 0 < M → c.1 * M + c.2 ≠ 0) ∧
      (η = -1 → 2 * ((DD 3 h : ℝ) * nuH h * oneNorm x) < |(c.1 : ℝ)| →
        ∀ M : ℤ, 0 < M → c.1 * M + c.2 ≠ 0) := by
  have hA := part_A hη hx hc
  obtain ⟨-, hsign, -, hhi, hlt⟩ := rhoInf_part (a := 3) (le_refl 3) hη
  set ρ := rhoInf 3 η with hρ
  set Δ := (DD 3 h : ℝ) * nuH h * oneNorm x with hΔ
  have hΔ0 : 0 ≤ Δ := (abs_nonneg _).trans hA
  have hu : |(c.1 : ℝ) * ρ + c.2| ≤ Δ := by
    have e : |(-(c.2 : ℝ)) - (c.1 : ℝ) * ρ| = |(c.1 : ℝ) * ρ + c.2| := by
      rw [← abs_neg]; congr 1; ring
    rw [← e]; exact hA
  have hkey : ∀ M : ℤ, 0 < M → ∀ t : ℝ, 0 < t → t ≤ (M : ℝ) - ρ → Δ < |(c.1 : ℝ)| * t →
      c.1 * M + c.2 ≠ 0 := by
    intro M hM t ht htM hlt h0
    have h0' : (c.1 : ℝ) * M + c.2 = 0 := by exact_mod_cast h0
    have e : (c.1 : ℝ) * ((M : ℝ) - ρ) = -((c.1 : ℝ) * ρ + c.2) := by linarith
    have h1 : |(c.1 : ℝ)| * ((M : ℝ) - ρ) = |(c.1 : ℝ) * ρ + c.2| := by
      rw [← abs_of_nonneg (show 0 ≤ (M : ℝ) - ρ by linarith), ← abs_mul, e, abs_neg]
    have h2 : |(c.1 : ℝ)| * t ≤ |(c.1 : ℝ)| * ((M : ℝ) - ρ) :=
      mul_le_mul_of_nonneg_left htM (abs_nonneg _)
    linarith
  constructor
  · intro h1 hlt1 M hM
    have hρ0 : ρ < 0 := by
      have : (η : ℝ) = 1 := by rw [h1]; simp
      rw [this] at hsign; linarith
    have hM1 : (1 : ℝ) ≤ M := by exact_mod_cast hM
    exact hkey M hM 1 one_pos (by linarith) (by linarith)
  · intro h1 hlt1 M hM
    have hρ0 : 0 < ρ := by
      have : (η : ℝ) = -1 := by rw [h1]; simp
      rw [this] at hsign; linarith
    have hM1 : (1 : ℝ) ≤ M := by exact_mod_cast hM
    have hρ1 : ρ < 1 / 2 := by
      have := abs_of_pos hρ0 ▸ hhi
      linarith
    refine hkey M hM (1 / 2) (by norm_num) (by linarith) ?_
    linarith

end Collatz.L3682
