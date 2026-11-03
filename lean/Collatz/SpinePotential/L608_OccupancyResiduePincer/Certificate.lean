/-
Collatz/SpinePotential/L608_OccupancyResiduePincer/Certificate.lean --
claim L608, N22.C: the exact constant certificate (C1)-(C6).

The class bounds come from Basic's class-start bounds; the capacity cut
`L_k` is pinned between `n_k^(49/50)` and `2 n_k^(49/50)` through its
defining `sInf`. Each of (C1)-(C5) is an integer inequality in `m`
(`m = k - 1` for (C1), (C5); `s = m + 1` for (C2)-(C4), using
`2m + 1 ≤ k ≤ 2m + 2`), checked once by kernel evaluation and carried
upward by a monotone ratio step; (C6) follows from (C1) by
`(1 + u)^s ≤ exp(su) ≤ exp(1/2) ≤ 2`.
-/
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Statement
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L608

open Filter

/-! ### The class bounds and the capacity cut -/

/-- `s_k ≥ r^(k-1)/2` for `k ≥ 1`. -/
theorem afsClassSize_ge {k : ℕ} (hk : 1 ≤ k) :
    ((3 : ℝ) / 2) ^ (k - 1) / 2 ≤ afsClassSize k := by
  have hlo := (L607.afsClassStart_bounds hk).1
  have h : afsClassStart k ≤ 2 * afsClassSize k := by
    rw [L607.afsClassSize_eq hk]; omega
  have h' : (afsClassStart k : ℝ) ≤ 2 * afsClassSize k := by exact_mod_cast h
  linarith

/-- `n_k^49 ≤ L_k^50`. -/
theorem capacityCut_spec {k : ℕ} (hk : 1 ≤ k) :
    afsClassStart k ^ 49 ≤ capacityCut k ^ 50 := by
  have hX := L607.one_le_afsClassStart hk
  exact Nat.sInf_mem (s := {L : ℕ | afsClassStart k ^ 49 ≤ L ^ 50})
    ⟨afsClassStart k, Nat.pow_le_pow_right hX (by norm_num)⟩

/-- `L_k ≤ n_k`. -/
theorem capacityCut_le {k : ℕ} (hk : 1 ≤ k) : capacityCut k ≤ afsClassStart k := by
  have hX := L607.one_le_afsClassStart hk
  exact Nat.sInf_le (Nat.pow_le_pow_right hX (by norm_num))

/-- `(L_k - 1)^50 < n_k^49`. -/
theorem capacityCut_pred {k : ℕ} (hk : 1 ≤ k) :
    1 ≤ capacityCut k ∧ (capacityCut k - 1) ^ 50 < afsClassStart k ^ 49 := by
  have hX := L607.one_le_afsClassStart hk
  have hspec := capacityCut_spec hk
  have hL : 1 ≤ capacityCut k := by
    by_contra h0
    have : capacityCut k = 0 := by omega
    rw [this] at hspec
    have := Nat.one_le_pow 49 _ hX
    simp at hspec
    omega
  refine ⟨hL, ?_⟩
  by_contra h
  have hmem : capacityCut k - 1 ∈ {L : ℕ | afsClassStart k ^ 49 ≤ L ^ 50} := by
    simp only [Set.mem_ofPred_eq]; omega
  have : capacityCut k ≤ capacityCut k - 1 := Nat.sInf_le hmem
  omega

/-- The real power `y = x^(49/50)` satisfies `y^50 = x^49`. -/
theorem cert_rpow_pow_fifty (x : ℝ) (hx : 0 ≤ x) :
    (x ^ ((49 : ℝ) / 50)) ^ (50 : ℕ) = x ^ (49 : ℕ) := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hx]
  norm_num

/-- `n_k^(49/50) ≤ L_k ≤ 2 n_k^(49/50)`. -/
theorem capacityCut_rpow_bounds {k : ℕ} (hk : 1 ≤ k) :
    (afsClassStart k : ℝ) ^ ((49 : ℝ) / 50) ≤ capacityCut k ∧
      (capacityCut k : ℝ) ≤ 2 * (afsClassStart k : ℝ) ^ ((49 : ℝ) / 50) := by
  have hX := L607.one_le_afsClassStart hk
  have hX' : (1 : ℝ) ≤ afsClassStart k := by exact_mod_cast hX
  set y := (afsClassStart k : ℝ) ^ ((49 : ℝ) / 50) with hy
  have hy0 : 0 ≤ y := Real.rpow_nonneg (by linarith) _
  have hy1 : 1 ≤ y := Real.one_le_rpow hX' (by norm_num)
  have hy50 : y ^ (50 : ℕ) = (afsClassStart k : ℝ) ^ (49 : ℕ) :=
    cert_rpow_pow_fifty _ (by linarith)
  have hspec : (afsClassStart k : ℝ) ^ (49 : ℕ) ≤ (capacityCut k : ℝ) ^ (50 : ℕ) := by
    exact_mod_cast capacityCut_spec hk
  obtain ⟨hL, hpred⟩ := capacityCut_pred hk
  have hpred' : ((capacityCut k : ℝ) - 1) ^ 50 < (afsClassStart k : ℝ) ^ 49 := by
    have : (((capacityCut k - 1 : ℕ) : ℝ)) ^ 50 < (afsClassStart k : ℝ) ^ 49 := by
      exact_mod_cast hpred
    rwa [Nat.cast_sub hL, Nat.cast_one] at this
  have hL' : (1 : ℝ) ≤ capacityCut k := by exact_mod_cast hL
  constructor
  · rw [← pow_le_pow_iff_left₀ hy0 (by linarith) (by norm_num : (50 : ℕ) ≠ 0), hy50]
    exact hspec
  · have hlt : (capacityCut k : ℝ) - 1 < y := by
      by_contra h
      have h' : y ≤ (capacityCut k : ℝ) - 1 := not_lt.mp h
      have := pow_le_pow_left₀ hy0 h' 50
      rw [hy50] at this
      linarith
    linarith

/-! ### Ratio steps -/

/-- If `(M+1)^d a ≤ M^d b` then `(m+2)^d a ≤ (m+1)^d b` for every `m ≥ M ≥ 1`. -/
theorem cert_ratio_step {d a b M m : ℕ} (hM : 0 < M) (hm : M ≤ m)
    (hab : (M + 1) ^ d * a ≤ M ^ d * b) : (m + 2) ^ d * a ≤ (m + 1) ^ d * b := by
  have h1 : M * (m + 2) ≤ (M + 1) * (m + 1) := by nlinarith
  have h2 := Nat.pow_le_pow_left h1 d
  rw [mul_pow, mul_pow] at h2
  have h3 : M ^ d * ((m + 2) ^ d * a) ≤ M ^ d * ((m + 1) ^ d * b) := by
    calc M ^ d * ((m + 2) ^ d * a) = M ^ d * (m + 2) ^ d * a := by ring
      _ ≤ (M + 1) ^ d * (m + 1) ^ d * a := Nat.mul_le_mul_right _ h2
      _ = (m + 1) ^ d * ((M + 1) ^ d * a) := by ring
      _ ≤ (m + 1) ^ d * (M ^ d * b) := Nat.mul_le_mul_left _ hab
      _ = M ^ d * ((m + 1) ^ d * b) := by ring
  exact Nat.le_of_mul_le_mul_left h3 (by positivity)

/-! ### The integer forms of (C1)-(C5) -/

private theorem cert_c1_base : 4 ^ 50 * 2 ^ (50 + 49 * 3) ≤ 3 ^ (50 + 49 * 3) := by decide +kernel

private theorem cert_c1_ratio : (3 + 1) ^ 50 * 2 ^ 49 ≤ 3 ^ 50 * 3 ^ 49 := by decide +kernel

/-- (C1), integer form with `m = k - 1`: `(m+1)^50 2^(50+49m) ≤ 3^(50+49m)`. -/
theorem cert_c1_nat {m : ℕ} (hm : 3 ≤ m) :
    (m + 1) ^ 50 * 2 ^ (50 + 49 * m) ≤ 3 ^ (50 + 49 * m) := by
  induction m, hm using Nat.le_induction with
  | base => exact cert_c1_base
  | succ m hm ih =>
    have hr := cert_ratio_step (by norm_num) hm cert_c1_ratio
    calc (m + 1 + 1) ^ 50 * 2 ^ (50 + 49 * (m + 1))
        = ((m + 2) ^ 50 * 2 ^ 49) * 2 ^ (50 + 49 * m) := by ring
      _ ≤ ((m + 1) ^ 50 * 3 ^ 49) * 2 ^ (50 + 49 * m) := Nat.mul_le_mul_right _ hr
      _ = 3 ^ 49 * ((m + 1) ^ 50 * 2 ^ (50 + 49 * m)) := by ring
      _ ≤ 3 ^ 49 * 3 ^ (50 + 49 * m) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ (50 + 49 * (m + 1)) := by ring

private theorem cert_c5_base : 16 ^ 50 * (3999 + 1) ^ 150 * 2 ^ 3999 < 3 ^ 3999 := by decide +kernel

private theorem cert_c5_ratio : (3999 + 1) ^ 150 * 2 ≤ 3999 ^ 150 * 3 := by decide +kernel

/-- (C5), integer form with `m = k - 1`: `16^50 (m+1)^150 2^m < 3^m`. -/
theorem cert_c5_nat {m : ℕ} (hm : 3999 ≤ m) : 16 ^ 50 * (m + 1) ^ 150 * 2 ^ m < 3 ^ m := by
  induction m, hm using Nat.le_induction with
  | base => exact cert_c5_base
  | succ m hm ih =>
    have hr := cert_ratio_step (by norm_num) hm cert_c5_ratio
    show 16 ^ 50 * (m + 2) ^ 150 * 2 ^ (m + 1) < 3 ^ (m + 1)
    generalize (m + 2) ^ 150 = P at hr ⊢
    generalize (m + 1) ^ 150 = Q at hr ih ⊢
    calc 16 ^ 50 * P * 2 ^ (m + 1) = 16 ^ 50 * 2 ^ m * (P * 2) := by ring
      _ ≤ 16 ^ 50 * 2 ^ m * (Q * 3) := Nat.mul_le_mul_left _ hr
      _ = 3 * (16 ^ 50 * Q * 2 ^ m) := by ring
      _ < 3 * 3 ^ m := (Nat.mul_lt_mul_left (by norm_num)).mpr ih
      _ = 3 ^ (m + 1) := by ring

private theorem cert_c3_base : 16 * (1999 + 1) ^ 2 * 197 ^ (1999 + 1) < 200 ^ (1999 + 1) := by
  decide +kernel

private theorem cert_c3_ratio : (1999 + 1) ^ 2 * 197 ≤ 1999 ^ 2 * 200 := by decide +kernel

/-- (C3), integer form with `s = m + 1`: `16 (m+1)^2 197^(m+1) < 200^(m+1)`. -/
theorem cert_c3_nat {m : ℕ} (hm : 1999 ≤ m) :
    16 * (m + 1) ^ 2 * 197 ^ (m + 1) < 200 ^ (m + 1) := by
  induction m, hm using Nat.le_induction with
  | base => exact cert_c3_base
  | succ m hm ih =>
    have hr := cert_ratio_step (by norm_num) hm cert_c3_ratio
    show 16 * (m + 2) ^ 2 * 197 ^ (m + 2) < 200 ^ (m + 2)
    generalize (m + 2) ^ 2 = P at hr ⊢
    generalize (m + 1) ^ 2 = Q at hr ih ⊢
    calc 16 * P * 197 ^ (m + 2) = 16 * 197 ^ (m + 1) * (P * 197) := by ring
      _ ≤ 16 * 197 ^ (m + 1) * (Q * 200) := Nat.mul_le_mul_left _ hr
      _ = 200 * (16 * Q * 197 ^ (m + 1)) := by ring
      _ < 200 * 200 ^ (m + 1) := (Nat.mul_lt_mul_left (by norm_num)).mpr ih
      _ = 200 ^ (m + 2) := by ring

private theorem cert_c4_base :
    32 * (1999 + 1) ^ 2 * 197 ^ (1999 + 1) * 4 ^ 1999 < 9 ^ 1999 * 100 ^ (1999 + 1) := by
  decide +kernel

private theorem cert_c4_ratio : (1999 + 1) ^ 2 * 788 ≤ 1999 ^ 2 * 900 := by decide +kernel

/-- (C4), integer form with `s = m + 1`: `32 (m+1)^2 197^(m+1) 4^m < 9^m 100^(m+1)`. -/
theorem cert_c4_nat {m : ℕ} (hm : 1999 ≤ m) :
    32 * (m + 1) ^ 2 * 197 ^ (m + 1) * 4 ^ m < 9 ^ m * 100 ^ (m + 1) := by
  induction m, hm using Nat.le_induction with
  | base => exact cert_c4_base
  | succ m hm ih =>
    have hr := cert_ratio_step (by norm_num) hm cert_c4_ratio
    show 32 * (m + 2) ^ 2 * 197 ^ (m + 2) * 4 ^ (m + 1) < 9 ^ (m + 1) * 100 ^ (m + 2)
    generalize (m + 2) ^ 2 = P at hr ⊢
    generalize (m + 1) ^ 2 = Q at hr ih ⊢
    calc 32 * P * 197 ^ (m + 2) * 4 ^ (m + 1) = 32 * 197 ^ (m + 1) * 4 ^ m * (P * 788) := by
          ring
      _ ≤ 32 * 197 ^ (m + 1) * 4 ^ m * (Q * 900) := Nat.mul_le_mul_left _ hr
      _ = 900 * (32 * Q * 197 ^ (m + 1) * 4 ^ m) := by ring
      _ < 900 * (9 ^ m * 100 ^ (m + 1)) := (Nat.mul_lt_mul_left (by norm_num)).mpr ih
      _ = 9 ^ (m + 1) * 100 ^ (m + 2) := by ring

private theorem cert_c2_base :
    4 ^ 50 * 2 * 3 ^ (2 * 1999 + 1) * 3 ^ (30 * (1999 + 1)) <
      2 ^ (50 * (1999 + 1)) * 2 ^ (2 * 1999 + 1) := by
  decide +kernel

/-- (C2), integer form with `s = m + 1` and `k - 1 ≤ 2m + 1`. -/
theorem cert_c2_nat {m : ℕ} (hm : 1999 ≤ m) :
    4 ^ 50 * 2 * 3 ^ (2 * m + 1) * 3 ^ (30 * (m + 1)) <
      2 ^ (50 * (m + 1)) * 2 ^ (2 * m + 1) := by
  induction m, hm using Nat.le_induction with
  | base => exact cert_c2_base
  | succ m hm ih =>
    calc 4 ^ 50 * 2 * 3 ^ (2 * (m + 1) + 1) * 3 ^ (30 * (m + 1 + 1))
        = 3 ^ 32 * (4 ^ 50 * 2 * 3 ^ (2 * m + 1) * 3 ^ (30 * (m + 1))) := by ring
      _ < 3 ^ 32 * (2 ^ (50 * (m + 1)) * 2 ^ (2 * m + 1)) :=
          (Nat.mul_lt_mul_left (by norm_num)).mpr ih
      _ ≤ 2 ^ 52 * (2 ^ (50 * (m + 1)) * 2 ^ (2 * m + 1)) :=
          Nat.mul_le_mul_right _ (by norm_num)
      _ = 2 ^ (50 * (m + 1 + 1)) * 2 ^ (2 * (m + 1) + 1) := by ring

/-! ### (C1)-(C6) -/

/-- `((3/2)^(m e/50))^50 = (3/2)^(m e)` for real powers with numerator `e m`. -/
theorem cert_three_halves_rpow_pow (e m : ℕ) :
    ((3 / 2 : ℝ) ^ ((e : ℝ) * m / 50)) ^ (50 : ℕ) = (3 / 2 : ℝ) ^ (e * m) := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_natCast]
  congr 1
  push_cast
  ring

/-- **(C1)** `2k ≤ 3 r^(49(k-1)/50)` for `k ≥ 4`. -/
theorem cert_c1_real {k : ℕ} (hk : 4 ≤ k) :
    2 * (k : ℝ) ≤ 3 * Real.rpow (3 / 2) (49 * ((k : ℝ) - 1) / 50) := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
  have hN : ((m : ℝ) + 1) ^ 50 * 2 ^ (50 + 49 * m) ≤ 3 ^ (50 + 49 * m) := by
    exact_mod_cast cert_c1_nat (m := m) (by omega)
  have hy50 := cert_three_halves_rpow_pow 49 m
  rw [Real.rpow_eq_pow, show (((m + 1 : ℕ) : ℝ) - 1) = ((m : ℕ) : ℝ) by push_cast; ring,
    show 49 * ((m : ℕ) : ℝ) / 50 = ((49 : ℕ) : ℝ) * m / 50 by push_cast; ring]
  set y := (3 / 2 : ℝ) ^ (((49 : ℕ) : ℝ) * m / 50)
  have hy0 : 0 ≤ y := by positivity
  suffices h : 2 * ((m : ℝ) + 1) / 3 ≤ y by push_cast; linarith
  rw [← pow_le_pow_iff_left₀ (by positivity) hy0 (by norm_num : (50 : ℕ) ≠ 0), hy50,
    div_pow, div_pow, div_le_div_iff₀ (by positivity) (by positivity), mul_pow]
  rw [pow_add, pow_add] at hN
  generalize ((m : ℝ) + 1) ^ 50 = t at hN ⊢
  linarith

/-- **(C5)** `16k^3 < r^((k-1)/50)` for `k ≥ 4000`. -/
theorem cert_c5_real {k : ℕ} (hk : 4000 ≤ k) :
    16 * (k : ℝ) ^ 3 < Real.rpow (3 / 2) (((k : ℝ) - 1) / 50) := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
  have hN : (16 : ℝ) ^ 50 * ((m : ℝ) + 1) ^ 150 * 2 ^ m < 3 ^ m := by
    exact_mod_cast cert_c5_nat (m := m) (by omega)
  have hy50 := cert_three_halves_rpow_pow 1 m
  rw [Real.rpow_eq_pow, show (((m + 1 : ℕ) : ℝ) - 1) / 50 = ((1 : ℕ) : ℝ) * m / 50 by
    push_cast; ring]
  set y := (3 / 2 : ℝ) ^ (((1 : ℕ) : ℝ) * m / 50)
  have hy0 : 0 ≤ y := by positivity
  push_cast
  rw [← pow_lt_pow_iff_left₀ (by positivity) hy0 (by norm_num : (50 : ℕ) ≠ 0), hy50,
    one_mul, div_pow, lt_div_iff₀ (by positivity), mul_pow, ← pow_mul,
    show 3 * 50 = 150 from rfl]
  linarith

/-- `s = ⌈k/2⌉ = m + 1` with `2m + 1 ≤ k ≤ 2m + 2`, for `k ≥ 4000`. -/
theorem cert_half_ceil {k : ℕ} (hk : 4000 ≤ k) :
    ∃ m, 1999 ≤ m ∧ (k + 1) / 2 = m + 1 ∧ 2 * m + 1 ≤ k ∧ k ≤ 2 * m + 2 :=
  ⟨(k + 1) / 2 - 1, by omega, by omega, by omega, by omega⟩

/-- **(C2)** `4^50 · 2 r^(k-1) · 3^(30s) < 2^(50s)` for `k ≥ 4000`. -/
theorem cert_c2_real {k : ℕ} (hk : 4000 ≤ k) :
    (4 : ℝ) ^ 50 * 2 * ((3 : ℝ) / 2) ^ (k - 1) * (3 : ℝ) ^ (30 * ((k + 1) / 2)) <
      (2 : ℝ) ^ (50 * ((k + 1) / 2)) := by
  obtain ⟨m, hm, hs, hk1, hk2⟩ := cert_half_ceil hk
  rw [hs]
  have hN : (4 : ℝ) ^ 50 * 2 * 3 ^ (2 * m + 1) * 3 ^ (30 * (m + 1)) <
      2 ^ (50 * (m + 1)) * 2 ^ (2 * m + 1) := by
    exact_mod_cast cert_c2_nat hm
  have hr : ((3 : ℝ) / 2) ^ (k - 1) ≤ ((3 : ℝ) / 2) ^ (2 * m + 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  calc (4 : ℝ) ^ 50 * 2 * ((3 : ℝ) / 2) ^ (k - 1) * (3 : ℝ) ^ (30 * (m + 1))
      ≤ (4 : ℝ) ^ 50 * 2 * ((3 : ℝ) / 2) ^ (2 * m + 1) * (3 : ℝ) ^ (30 * (m + 1)) := by
        gcongr
    _ = (4 ^ 50 * 2 * 3 ^ (2 * m + 1) * 3 ^ (30 * (m + 1))) / 2 ^ (2 * m + 1) := by
        rw [div_pow]; ring
    _ < 2 ^ (50 * (m + 1)) := by
        rw [div_lt_iff₀ (by positivity)]; exact hN

/-- **(C3)** `4k^2 (197/200)^s < 1` for `k ≥ 4000`. -/
theorem cert_c3_real {k : ℕ} (hk : 4000 ≤ k) :
    4 * (k : ℝ) ^ 2 * (197 / 200 : ℝ) ^ ((k + 1) / 2) < 1 := by
  obtain ⟨m, hm, hs, hk1, hk2⟩ := cert_half_ceil hk
  rw [hs]
  have hN : (16 : ℝ) * ((m : ℝ) + 1) ^ 2 * 197 ^ (m + 1) < 200 ^ (m + 1) := by
    exact_mod_cast cert_c3_nat hm
  have hk' : (k : ℝ) ≤ 2 * (m : ℝ) + 2 := by exact_mod_cast hk2
  have hsq : 4 * (k : ℝ) ^ 2 ≤ 16 * ((m : ℝ) + 1) ^ 2 := by
    have : (0 : ℝ) ≤ k := by positivity
    nlinarith
  rw [div_pow, ← mul_div_assoc, div_lt_one (by positivity)]
  calc 4 * (k : ℝ) ^ 2 * 197 ^ (m + 1) ≤ 16 * ((m : ℝ) + 1) ^ 2 * 197 ^ (m + 1) := by gcongr
    _ < 200 ^ (m + 1) := hN

/-- **(C4)** `8k^2 (197/100)^s < r^(k-1)` for `k ≥ 4000`. -/
theorem cert_c4_real {k : ℕ} (hk : 4000 ≤ k) :
    8 * (k : ℝ) ^ 2 * (197 / 100 : ℝ) ^ ((k + 1) / 2) < ((3 : ℝ) / 2) ^ (k - 1) := by
  obtain ⟨m, hm, hs, hk1, hk2⟩ := cert_half_ceil hk
  rw [hs]
  have hN : (32 : ℝ) * ((m : ℝ) + 1) ^ 2 * 197 ^ (m + 1) * 4 ^ m < 9 ^ m * 100 ^ (m + 1) := by
    exact_mod_cast cert_c4_nat hm
  have hk' : (k : ℝ) ≤ 2 * (m : ℝ) + 2 := by exact_mod_cast hk2
  have hsq : 8 * (k : ℝ) ^ 2 ≤ 32 * ((m : ℝ) + 1) ^ 2 := by
    have : (0 : ℝ) ≤ k := by positivity
    nlinarith
  have hr : ((3 : ℝ) / 2) ^ (2 * m) ≤ ((3 : ℝ) / 2) ^ (k - 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hr' : ((3 : ℝ) / 2) ^ (2 * m) = 9 ^ m / 4 ^ m := by
    rw [pow_mul, ← div_pow]; norm_num
  refine lt_of_lt_of_le ?_ (hr' ▸ hr)
  calc 8 * (k : ℝ) ^ 2 * (197 / 100 : ℝ) ^ (m + 1)
      ≤ 32 * ((m : ℝ) + 1) ^ 2 * (197 / 100 : ℝ) ^ (m + 1) := by gcongr
    _ = (32 * ((m : ℝ) + 1) ^ 2 * 197 ^ (m + 1)) / 100 ^ (m + 1) := by rw [div_pow]; ring
    _ < 9 ^ m / 4 ^ m := by
        rw [div_lt_div_iff₀ (by positivity) (by positivity)]; exact hN

/-- `2k ≤ 3 L_k` for `k ≥ 4`, from (C1) and `r^(49(k-1)/50) ≤ n_k^(49/50) ≤ L_k`. -/
theorem two_mul_le_three_capacityCut {k : ℕ} (hk : 4 ≤ k) :
    2 * (k : ℝ) ≤ 3 * capacityCut k := by
  have h1 := cert_c1_real hk
  have hlo := (L607.afsClassStart_bounds (k := k) (by omega)).1
  have hcap := (capacityCut_rpow_bounds (k := k) (by omega)).1
  have hr : Real.rpow (3 / 2) (49 * ((k : ℝ) - 1) / 50) =
      (((3 : ℝ) / 2) ^ (k - 1)) ^ ((49 : ℝ) / 50) := by
    rw [Real.rpow_eq_pow, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    congr 1
    rw [Nat.cast_sub (by omega)]
    push_cast
    ring
  have hmono : (((3 : ℝ) / 2) ^ (k - 1)) ^ ((49 : ℝ) / 50) ≤
      (afsClassStart k : ℝ) ^ ((49 : ℝ) / 50) :=
    Real.rpow_le_rpow (by positivity) hlo (by norm_num)
  rw [hr] at h1
  linarith

/-- **(C6)** `(1 + 1/(3 L_k))^s ≤ 2` for `k ≥ 4`. -/
theorem cert_c6_real {k : ℕ} (hk : 4 ≤ k) :
    (1 + 1 / (3 * (capacityCut k : ℝ))) ^ ((k + 1) / 2) ≤ 2 := by
  have h2k := two_mul_le_three_capacityCut hk
  have hk4 : (4 : ℝ) ≤ k := by exact_mod_cast hk
  have hL : (0 : ℝ) < 3 * capacityCut k := by linarith
  set u := 1 / (3 * (capacityCut k : ℝ)) with hu
  have hu0 : 0 ≤ u := by positivity
  have hsk : (((k + 1) / 2 : ℕ) : ℝ) ≤ k := by exact_mod_cast (by omega : (k + 1) / 2 ≤ k)
  have hsu : (((k + 1) / 2 : ℕ) : ℝ) * u ≤ 1 / 2 := by
    rw [hu, mul_one_div, div_le_iff₀ hL]
    linarith
  have hexp : Real.exp (1 / 2) ≤ 2 := by
    have h1 := Real.add_one_le_exp (-(1 / 2))
    have h2 : Real.exp (1 / 2) * Real.exp (-(1 / 2)) = 1 := by
      rw [← Real.exp_add]; norm_num
    nlinarith [Real.exp_pos (1 / 2)]
  calc (1 + u) ^ ((k + 1) / 2) ≤ Real.exp u ^ ((k + 1) / 2) := by
        gcongr
        linarith [Real.add_one_le_exp u]
    _ = Real.exp ((((k + 1) / 2 : ℕ) : ℝ) * u) := (Real.exp_nat_mul u _).symm
    _ ≤ Real.exp (1 / 2) := Real.exp_le_exp.mpr hsu
    _ ≤ 2 := hexp

/-! ### N22.C -/

/-- **N22.C.** The class bounds, the capacity-cut bounds, and the certificate (C1)-(C6) for
every `k ≥ 4000`. -/
theorem certificate_holds : certificate := by
  refine ⟨fun k hk => ?_, fun k hk => ?_⟩
  · obtain ⟨hlo, hhi⟩ := L607.afsClassStart_bounds hk
    obtain ⟨hcap1, hcap2⟩ := capacityCut_rpow_bounds hk
    exact ⟨hlo, hhi, afsClassSize_ge hk, hcap1, hcap2, capacityCut_le hk⟩
  · exact ⟨cert_c1_real (by omega), cert_c2_real hk, cert_c3_real hk, cert_c4_real hk,
      cert_c5_real hk, cert_c6_real (by omega)⟩

end Collatz.L608
