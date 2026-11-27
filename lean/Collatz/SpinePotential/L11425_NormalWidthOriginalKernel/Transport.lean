/-
Collatz/SpinePotential/L11425_NormalWidthOriginalKernel/Transport.lean --
the varying-multiplier transport and the first clause of claim L11425
(proof support).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel.

Content: monotonicity of `O`, the exact transport identity
`16 S_(i+1) = 3^(O_(i+1)-O_i) S_i + R_i` for `S_i = ∑_j c_j 3^(O_i+O_j-O_(i+j)) X_(i+j)`,
vanishing of `R_i` on the rows of `A`, the 2-adic divisibility `16^h ∣ S_0`,
and the growth bound `X_n + 1 ≤ (81/16)^n (m+1)` giving the height bound.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Proof
import Collatz.SpinePotential.L11425_NormalWidthOriginalKernel.Statement

namespace Collatz.L11425

open Collatz.L11424

/-! ## Basic facts on `O`, `X`, `b` -/

theorem blockO_mono (m : ℕ) : Monotone (blockO m) := by
  intro a b hab
  unfold blockO oddSteps
  exact Finset.sum_le_sum_of_subset (Finset.range_mono (by omega))

theorem blockO_zero (m : ℕ) : blockO m 0 = 0 := by
  simp [blockO, oddSteps]

theorem blockX_zero (m : ℕ) : blockX m 0 = m := by
  simp [blockX]

theorem pow_three_sub (a b : ℕ) (h : b ≤ a) : (3 : ℚ) ^ (a - b) = 3 ^ a / 3 ^ b := by
  rw [eq_div_iff (by positivity), ← pow_add, Nat.sub_add_cancel h]

theorem blockB_cast (m n : ℕ) : (blockB m n : ℚ) =
    16 * (blockX m (n + 1) : ℚ) - 3 ^ (blockO m (n + 1) - blockO m n) * (blockX m n : ℚ) := by
  unfold blockB
  push_cast
  ring

/-! ## The transport identity -/

/-- The transport state with ℚ-coefficients indexed by ℕ. -/
noncomputable def Sx (m K : ℕ) (c : ℕ → ℚ) (i : ℕ) : ℚ :=
  ∑ j ∈ Finset.range (K + 1),
    c j * (3 ^ blockO m i * 3 ^ blockO m j / 3 ^ blockO m (i + j)) * (blockX m (i + j) : ℚ)

/-- The row remainder `R_i`. -/
noncomputable def Rx (m K : ℕ) (c : ℕ → ℚ) (i : ℕ) : ℚ :=
  ∑ j ∈ Finset.range (K + 1),
    c j * (3 ^ blockO m (i + 1) * 3 ^ blockO m j / 3 ^ blockO m (i + j + 1)) *
      (blockB m (i + j) : ℚ)

theorem term_step (c x x' b : ℚ) (p δ q u ε : ℕ) (hx : 16 * x' = 3 ^ ε * x + b) :
    16 * (c * (3 ^ (p + δ) * 3 ^ q / 3 ^ (u + ε)) * x') =
      3 ^ δ * (c * (3 ^ p * 3 ^ q / 3 ^ u) * x) +
        c * (3 ^ (p + δ) * 3 ^ q / 3 ^ (u + ε)) * b := by
  calc 16 * (c * (3 ^ (p + δ) * 3 ^ q / 3 ^ (u + ε)) * x')
      = c * (3 ^ (p + δ) * 3 ^ q / 3 ^ (u + ε)) * (16 * x') := by ring
    _ = c * (3 ^ (p + δ) * 3 ^ q / 3 ^ (u + ε)) * (3 ^ ε * x + b) := by rw [hx]
    _ = _ := by
      rw [pow_add, pow_add]
      field_simp

theorem transport_step (m K : ℕ) (c : ℕ → ℚ) (i : ℕ) :
    16 * Sx m K c (i + 1) = 3 ^ (blockO m (i + 1) - blockO m i) * Sx m K c i + Rx m K c i := by
  unfold Sx Rx
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  have hx : 16 * (blockX m (i + j + 1) : ℚ) =
      3 ^ (blockO m (i + j + 1) - blockO m (i + j)) * (blockX m (i + j) : ℚ) +
        (blockB m (i + j) : ℚ) := by
    rw [blockB_cast]; ring
  have e1 : i + 1 + j = i + j + 1 := by ring
  have hO1 : blockO m (i + 1) = blockO m i + (blockO m (i + 1) - blockO m i) :=
    (Nat.add_sub_of_le (blockO_mono m (by omega))).symm
  have hO2 : blockO m (i + j + 1) =
      blockO m (i + j) + (blockO m (i + j + 1) - blockO m (i + j)) :=
    (Nat.add_sub_of_le (blockO_mono m (by omega))).symm
  rw [e1]
  generalize hδ : blockO m (i + 1) - blockO m i = δ at hO1 ⊢
  generalize hε : blockO m (i + j + 1) - blockO m (i + j) = ε at hO2 hx ⊢
  rw [hO1, hO2]
  exact term_step _ _ _ _ _ _ _ _ _ hx

/-- The rational coefficient vector of an integer vector, extended by zero. -/
def extC {K : ℕ} (c : Fin (K + 1) → ℤ) (j : ℕ) : ℚ :=
  if h : j < K + 1 then (c ⟨j, h⟩ : ℚ) else 0

theorem extC_fin {K : ℕ} (c : Fin (K + 1) → ℤ) (j : Fin (K + 1)) : extC c j = (c j : ℚ) := by
  simp [extC, j.2]

theorem transportState_eq (m : ℕ) {K : ℕ} (c : Fin (K + 1) → ℤ) (i : ℕ) :
    transportState m c i = Sx m K (extC c) i := by
  unfold transportState Sx
  rw [← Fin.sum_univ_eq_sum_range (fun j => extC c j * (3 ^ blockO m i * 3 ^ blockO m j /
    3 ^ blockO m (i + j)) * (blockX m (i + j) : ℚ)) (K + 1)]
  apply Finset.sum_congr rfl
  intro j _
  rw [extC_fin]

theorem sourceValue_eq (m : ℕ) {K : ℕ} (c : Fin (K + 1) → ℤ) :
    (sourceValue m c : ℚ) = Sx m K (extC c) 0 := by
  rw [← transportState_eq]
  unfold sourceValue transportState
  push_cast
  apply Finset.sum_congr rfl
  intro j _
  rw [blockO_zero]
  have : (3 : ℚ) ^ blockO m j ≠ 0 := by positivity
  simp only [zero_add]
  field_simp

theorem Rx_eq_zero (m h K : ℕ) (c : Fin (K + 1) → ℤ) (hA : (bigA m h K).mulVec c = 0) (i : ℕ)
    (hi : i < h) : Rx m K (extC c) i = 0 := by
  have hrow := congrFun hA ⟨i, hi⟩
  simp only [Matrix.mulVec, dotProduct, bigA, Matrix.of_apply, Pi.zero_apply] at hrow
  have hq : ∑ j : Fin (K + 1),
      ((blockB m (i + j) : ℚ) * 3 ^ (blockO m (i + K + 1) + blockO m j - blockO m (i + j + 1)) *
        (c j : ℚ)) = 0 := by
    have := congrArg (Int.cast : ℤ → ℚ) hrow
    push_cast at this
    exact this
  have hR : Rx m K (extC c) i = 3 ^ blockO m (i + 1) / 3 ^ blockO m (i + K + 1) *
      ∑ j : Fin (K + 1), ((blockB m (i + j) : ℚ) *
        3 ^ (blockO m (i + K + 1) + blockO m j - blockO m (i + j + 1)) * (c j : ℚ)) := by
    unfold Rx
    rw [← Fin.sum_univ_eq_sum_range (fun j => extC c j *
      (3 ^ blockO m (i + 1) * 3 ^ blockO m j / 3 ^ blockO m (i + j + 1)) *
        (blockB m (i + j) : ℚ)) (K + 1), Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [extC_fin, pow_three_sub _ _ (by
      have := blockO_mono m (show i + (j : ℕ) + 1 ≤ i + K + 1 by have := j.2; omega)
      omega), pow_add]
    field_simp
  rw [hR, hq, mul_zero]

theorem transport_iter (m K : ℕ) (c : ℕ → ℚ) (h : ℕ) (hR : ∀ i, i < h → Rx m K c i = 0) :
    ∀ i, i ≤ h → 16 ^ i * Sx m K c i = 3 ^ blockO m i * Sx m K c 0 := by
  intro i
  induction i with
  | zero =>
    intro _
    simp [blockO_zero]
  | succ i ih =>
    intro hi
    have h1 := transport_step m K c i
    rw [hR i (by omega), add_zero] at h1
    have h2 := ih (by omega)
    have h3 : (3 : ℚ) ^ blockO m (i + 1) =
        3 ^ (blockO m (i + 1) - blockO m i) * 3 ^ blockO m i := by
      rw [← pow_add, Nat.sub_add_cancel (blockO_mono m (by omega))]
    calc 16 ^ (i + 1) * Sx m K c (i + 1) = 16 ^ i * (16 * Sx m K c (i + 1)) := by ring
      _ = 16 ^ i * (3 ^ (blockO m (i + 1) - blockO m i) * Sx m K c i) := by rw [h1]
      _ = 3 ^ (blockO m (i + 1) - blockO m i) * (16 ^ i * Sx m K c i) := by ring
      _ = _ := by rw [h2, h3]; ring

theorem dvd_sixteen_pow (m h K : ℕ) (c : Fin (K + 1) → ℤ) (hA : (bigA m h K).mulVec c = 0) :
    (16 : ℤ) ^ h ∣ sourceValue m c ∧
      16 ^ h * transportState m c h = 3 ^ blockO m h * (sourceValue m c : ℚ) := by
  have hit := transport_iter m K (extC c) h (fun i hi => Rx_eq_zero m h K c hA i hi) h le_rfl
  have hid : 16 ^ h * transportState m c h = 3 ^ blockO m h * (sourceValue m c : ℚ) := by
    rw [transportState_eq, sourceValue_eq]; exact hit
  refine ⟨?_, hid⟩
  let E := blockO m (h + K)
  let Wz : ℤ := ∑ j : Fin (K + 1),
    c j * 3 ^ (blockO m h + blockO m j + (E - blockO m (h + j))) * (blockX m (h + j) : ℤ)
  have hW : (Wz : ℚ) = 3 ^ E * transportState m c h := by
    unfold transportState
    rw [Finset.mul_sum]
    push_cast [Wz]
    apply Finset.sum_congr rfl
    intro j _
    have hle : blockO m (h + j) ≤ E :=
      blockO_mono m (by have := j.2; omega)
    rw [pow_add, pow_three_sub _ _ hle, pow_add]
    field_simp
  have hint : (16 : ℤ) ^ h * Wz = 3 ^ (E + blockO m h) * sourceValue m c := by
    have : ((16 : ℤ) ^ h * Wz : ℚ) = ((3 ^ (E + blockO m h) * sourceValue m c : ℤ) : ℚ) := by
      push_cast
      rw [hW, pow_add]
      calc (16 : ℚ) ^ h * (3 ^ E * transportState m c h)
          = 3 ^ E * (16 ^ h * transportState m c h) := by ring
        _ = _ := by rw [hid]; ring
    exact_mod_cast this
  have hcop : IsCoprime ((16 : ℤ) ^ h) (3 ^ (E + blockO m h)) := by
    apply IsCoprime.pow
    rw [Int.isCoprime_iff_gcd_eq_one]
    norm_num
  exact hcop.dvd_of_dvd_mul_left ⟨Wz, by rw [hint]⟩

/-! ## The growth bound -/

theorem collatzT_succ_le (x : ℕ) : (collatzT x : ℚ) + 1 ≤ 3 / 2 * ((x : ℚ) + 1) := by
  have h := two_mul_collatzT x
  have h' : (2 : ℚ) * collatzT x = 3 ^ (x % 2) * x + (x % 2 : ℕ) := by exact_mod_cast h
  rcases Nat.mod_two_eq_zero_or_one x with h0 | h0
  · rw [h0] at h'
    simp at h'
    have : (0 : ℚ) ≤ x := by positivity
    linarith
  · rw [h0] at h'
    simp at h'
    linarith

theorem iterate_succ_le (x k : ℕ) : ((collatzT^[k] x : ℕ) : ℚ) + 1 ≤ (3 / 2) ^ k * ((x : ℚ) + 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    have := collatzT_succ_le (collatzT^[k] x)
    nlinarith [this, ih]

theorem blockX_add_one_le (m n : ℕ) :
    (blockX m n : ℚ) + 1 ≤ (81 / 16) ^ n * ((m : ℚ) + 1) := by
  have := iterate_succ_le m (4 * n)
  have e : ((3 : ℚ) / 2) ^ (4 * n) = (81 / 16) ^ n := by
    rw [pow_mul]; norm_num
  rw [e] at this
  exact this

theorem abs_sourceValue_lt (m K : ℕ) (c : Fin (K + 1) → ℤ) (hc : c ≠ 0) :
    ((|sourceValue m c| : ℤ) : ℚ) < (K + 1) * (supNorm c : ℚ) * (m + 1) * (81 / 16) ^ K := by
  have hM : 0 < supNorm c := by
    obtain ⟨j, hj⟩ := Function.ne_iff.mp hc
    have : 0 < (c j).natAbs := by simpa using hj
    exact lt_of_lt_of_le this (Finset.le_sup (f := fun j => (c j).natAbs) (Finset.mem_univ j))
  have hMq : (0 : ℚ) < supNorm c := by exact_mod_cast hM
  have hB : ∀ j : Fin (K + 1), (blockX m j : ℚ) < (81 / 16) ^ K * ((m : ℚ) + 1) := by
    intro j
    have h1 := blockX_add_one_le m j
    have h2 : (81 / 16 : ℚ) ^ (j : ℕ) ≤ (81 / 16) ^ K :=
      pow_le_pow_right₀ (by norm_num) (by have := j.2; omega)
    have h3 : (0 : ℚ) < (m : ℚ) + 1 := by positivity
    nlinarith [mul_le_mul_of_nonneg_right h2 h3.le]
  calc ((|sourceValue m c| : ℤ) : ℚ)
      ≤ ∑ j : Fin (K + 1), ((|c j| : ℤ) : ℚ) * (blockX m j : ℚ) := by
        unfold sourceValue
        push_cast
        refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
        apply le_of_eq
        apply Finset.sum_congr rfl
        intro j _
        rw [abs_mul, Nat.abs_cast]
    _ ≤ ∑ j : Fin (K + 1), (supNorm c : ℚ) * (blockX m j : ℚ) := by
        apply Finset.sum_le_sum
        intro j _
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        have : (c j).natAbs ≤ supNorm c :=
          Finset.le_sup (f := fun j => (c j).natAbs) (Finset.mem_univ j)
        have h' : ((c j).natAbs : ℚ) ≤ supNorm c := by exact_mod_cast this
        simpa [Int.cast_abs] using h'
    _ < ∑ j : Fin (K + 1), (supNorm c : ℚ) * ((81 / 16) ^ K * ((m : ℚ) + 1)) := by
        apply Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
        intro j _
        exact mul_lt_mul_of_pos_left (hB j) hMq
    _ = (K + 1) * (supNorm c : ℚ) * (m + 1) * (81 / 16) ^ K := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        push_cast
        ring

end Collatz.L11425
