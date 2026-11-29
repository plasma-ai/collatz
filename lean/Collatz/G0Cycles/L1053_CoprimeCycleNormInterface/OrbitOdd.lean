/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/OrbitOdd.lean -- helper module of the
proof of claim L1053: oddness of the values of a rational periodic orbit.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormInterface

open Polynomial

namespace Collatz.L1053

theorem den_odd_of_norm_le (q : ℚ) (h : padicNorm 2 q ≤ 1) : Odd q.den := by
  by_contra hden
  have h2 : 2 ∣ q.den := by
    rw [← even_iff_two_dvd, ← Nat.not_odd_iff_even]; exact hden
  have hq0 : q ≠ 0 := by rintro rfl; simp at hden
  have hnum : ¬ (2 : ℤ) ∣ q.num := by
    intro h3
    have h4 : 2 ∣ q.num.natAbs := by
      have := Int.natAbs_dvd_natAbs.mpr h3
      simpa using this
    have := Nat.dvd_gcd h4 h2
    rw [q.reduced] at this
    omega
  have hn1 : padicNorm 2 (q.num : ℚ) = 1 := by
    exact (padicNorm.int_eq_one_iff (p := 2) q.num).mpr (by exact_mod_cast hnum)
  have hd1 : padicNorm 2 (q.den : ℚ) < 1 := (padicNorm.nat_lt_one_iff (p := 2) q.den).mpr h2
  have hdpos : 0 < padicNorm 2 (q.den : ℚ) :=
    lt_of_le_of_ne (padicNorm.nonneg _) (Ne.symm (padicNorm.nonzero (by simp)))
  have hq : padicNorm 2 q = padicNorm 2 (q.num : ℚ) / padicNorm 2 (q.den : ℚ) := by
    rw [← padicNorm.div]; congr 1; exact (Rat.num_div_den q).symm
  rw [hq, hn1] at h
  rw [div_le_one hdpos] at h
  linarith

theorem num_odd_of_norm_eq_one (q : ℚ) (h : padicNorm 2 q = 1) (hden : Odd q.den) : Odd q.num := by
  by_contra hnum
  have h2 : (2 : ℤ) ∣ q.num := by
    rw [← even_iff_two_dvd, ← Int.not_odd_iff_even]; exact hnum
  have hn1 : padicNorm 2 (q.num : ℚ) < 1 :=
    (padicNorm.int_lt_one_iff (p := 2) q.num).mpr (by exact_mod_cast h2)
  have hd1 : padicNorm 2 (q.den : ℚ) = 1 := by
    refine (padicNorm.nat_eq_one_iff (p := 2) q.den).mpr ?_
    rw [← even_iff_two_dvd, ← Nat.not_odd_iff_even, not_not]; exact hden
  have hq : padicNorm 2 q = padicNorm 2 (q.num : ℚ) / padicNorm 2 (q.den : ℚ) := by
    rw [← padicNorm.div]; congr 1; exact (Rat.num_div_den q).symm
  rw [hq, hd1, div_one] at h
  linarith

theorem padicNorm_two_pow (n : ℕ) : padicNorm 2 ((2 : ℚ) ^ n) = ((2 : ℚ)⁻¹) ^ n := by
  induction n with
  | zero => simp [padicNorm.one]
  | succ n ih =>
    rw [pow_succ, padicNorm.mul, ih, pow_succ]
    have : padicNorm 2 (2 : ℚ) = (2 : ℚ)⁻¹ := by
      have := padicNorm.padicNorm_p_of_prime (p := 2)
      simpa using this
    rw [this]

theorem padicNorm_two_pow_mul_le {n : ℕ} (hn : 1 ≤ n) (q : ℚ) (R : ℚ) (hR : padicNorm 2 q ≤ R)
    (hR0 : 0 ≤ R) : padicNorm 2 ((2 : ℚ) ^ n * q) ≤ R / 2 := by
  rw [padicNorm.mul, padicNorm_two_pow]
  have h1 : ((2 : ℚ)⁻¹) ^ n ≤ (2 : ℚ)⁻¹ := pow_le_of_le_one (by norm_num) (by norm_num) (by omega)
  calc ((2 : ℚ)⁻¹) ^ n * padicNorm 2 q ≤ (2 : ℚ)⁻¹ * R :=
        mul_le_mul h1 hR (padicNorm.nonneg _) (by norm_num)
    _ = R / 2 := by ring

theorem padicNorm_three : padicNorm 2 (3 : ℚ) = 1 := by
  have := padicNorm.padicNorm_of_prime_of_ne (p := 2) (q := 3) (by norm_num)
  simpa using this

theorem orbit_odd {K : ℕ} (hK : 0 < K) (e : ℕ → ℕ) (he : ∀ i < K, 1 ≤ e i) {x : ℕ → ℚ}
    (hx : IsOrbit K e x) : ∀ i < K, Odd (x i).num ∧ Odd (x i).den := by
  obtain ⟨hrec, hper⟩ := hx
  have hnext : ∀ i < K, ∀ R : ℚ, (∀ j < K, padicNorm 2 (x j) ≤ R) → padicNorm 2 (x (i + 1)) ≤ R := by
    intro i hi R hR
    by_cases h : i + 1 < K
    · exact hR _ h
    · have : i + 1 = K := by omega
      rw [this, hper]; exact hR 0 hK
  have hle : ∀ i < K, padicNorm 2 (x i) ≤ 1 := by
    by_contra hcon
    push Not at hcon
    obtain ⟨i1, hi1, hgt⟩ := hcon
    obtain ⟨i0, hi0, hmax⟩ := Finset.exists_max_image (Finset.range K) (fun i => padicNorm 2 (x i))
      ⟨0, Finset.mem_range.mpr hK⟩
    have hi0K := Finset.mem_range.mp hi0
    have hmax' : ∀ j < K, padicNorm 2 (x j) ≤ padicNorm 2 (x i0) :=
      fun j hj => hmax j (Finset.mem_range.mpr hj)
    have hR : 1 < padicNorm 2 (x i0) := lt_of_lt_of_le hgt (hmax' i1 hi1)
    have h3 : padicNorm 2 (3 * x i0) = padicNorm 2 (x i0) := by
      rw [padicNorm.mul, padicNorm_three, one_mul]
    have h4 : padicNorm 2 (3 * x i0 + 1) = padicNorm 2 (x i0) := by
      rw [padicNorm.add_eq_max_of_ne (by rw [h3, padicNorm.one]; exact hR.ne'), h3, padicNorm.one]
      exact max_eq_left hR.le
    have h5 : 3 * x i0 + 1 = 2 ^ e i0 * x (i0 + 1) := (hrec i0 hi0K).symm
    have h6 := padicNorm_two_pow_mul_le (he i0 hi0K) (x (i0 + 1)) (padicNorm 2 (x i0))
      (hnext i0 hi0K _ hmax') (by linarith)
    rw [← h5, h4] at h6
    linarith
  have hden : ∀ i < K, Odd (x i).den := fun i hi => den_odd_of_norm_le _ (hle i hi)
  have heq : ∀ i < K, padicNorm 2 (x i) = 1 := by
    intro i hi
    by_contra hne
    have hlt : padicNorm 2 (x i) < 1 := lt_of_le_of_ne (hle i hi) hne
    have h3 : padicNorm 2 (3 * x i) = padicNorm 2 (x i) := by
      rw [padicNorm.mul, padicNorm_three, one_mul]
    have h4 : padicNorm 2 (3 * x i + 1) = 1 := by
      rw [padicNorm.add_eq_max_of_ne (by rw [h3, padicNorm.one]; exact hlt.ne), h3, padicNorm.one]
      exact max_eq_right hlt.le
    have h5 : 3 * x i + 1 = 2 ^ e i * x (i + 1) := (hrec i hi).symm
    have h6 := padicNorm_two_pow_mul_le (he i hi) (x (i + 1)) 1 (hnext i hi 1 hle) (by norm_num)
    rw [← h5, h4] at h6
    linarith
  intro i hi
  exact ⟨num_odd_of_norm_eq_one _ (heq i hi) (hden i hi), hden i hi⟩

end Collatz.L1053
