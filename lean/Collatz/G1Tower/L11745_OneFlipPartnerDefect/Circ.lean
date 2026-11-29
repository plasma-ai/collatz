/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Circ.lean -- the operator bound of
the circulant of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* The clean sign circulant has squared norm at most `T+1` (`sum_sq_clean`, from `corr_s_real`).
* The flipped circulant differs from it by twice a permutation, so its norm is at most
  `2^k + 2` (`circ_quad`).
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Corr

namespace Collatz.L11745

open Polynomial

theorem corr_s_real (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) [NeZero (T k)]
    (i i' : Fin (T k)) :
    ∑ j : Fin (T k), (sF k α (i - j) : ℝ) * (sF k α (i' - j) : ℝ) =
      (T k + 1 : ℝ) * (if i = i' then 1 else 0) - 1 := by
  have h := corr_s_fin k hk α hα (i' - i)
  have e := (Equiv.subLeft i).sum_comp (fun u => (sF k α (i' - i + u) : ℝ) * (sF k α u : ℝ))
  have e2 : ∑ j : Fin (T k), (sF k α (i - j) : ℝ) * (sF k α (i' - j) : ℝ) =
      ∑ u : Fin (T k), (sF k α (i' - i + u) : ℝ) * (sF k α u : ℝ) := by
    rw [← e]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Equiv.subLeft_apply]
    rw [mul_comm]
    congr 3
    abel
  rw [e2]
  have h' : (∑ j : Fin (T k), (sF k α (i' - i + j) : ℝ) * (sF k α j : ℝ)) =
      ((∑ j : Fin (T k), sF k α (i' - i + j) * sF k α j : ℤ) : ℝ) := by push_cast; rfl
  rw [h', h]
  have : (i' - i = 0) ↔ (i = i') := by rw [sub_eq_zero]; exact eq_comm
  simp only [this]
  push_cast
  rfl

theorem sum_sq_clean (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) [NeZero (T k)]
    (x : Fin (T k) → ℝ) :
    ∑ j : Fin (T k), (∑ i : Fin (T k), x i * (sF k α (i - j) : ℝ)) ^ 2 =
      (T k + 1 : ℝ) * ∑ i, x i ^ 2 - (∑ i, x i) ^ 2 := by
  have e : ∀ j : Fin (T k), (∑ i : Fin (T k), x i * (sF k α (i - j) : ℝ)) ^ 2 =
      ∑ i : Fin (T k), ∑ i' : Fin (T k),
        x i * x i' * ((sF k α (i - j) : ℝ) * (sF k α (i' - j) : ℝ)) := by
    intro j
    rw [sq, Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun i' _ => by ring
  simp_rw [e]
  rw [Finset.sum_comm]
  have e2 : ∀ i : Fin (T k), ∑ j : Fin (T k), ∑ i' : Fin (T k),
        x i * x i' * ((sF k α (i - j) : ℝ) * (sF k α (i' - j) : ℝ)) =
      ∑ i' : Fin (T k), x i * x i' * ((T k + 1 : ℝ) * (if i = i' then 1 else 0) - 1) := by
    intro i
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i' _ => ?_
    rw [← Finset.mul_sum, corr_s_real k hk α hα i i']
  simp_rw [e2]
  have e3 : ∀ i : Fin (T k), ∑ i' : Fin (T k), x i * x i' * ((T k + 1 : ℝ) * (if i = i' then 1 else 0) - 1) =
      (T k + 1 : ℝ) * x i ^ 2 - x i * ∑ i', x i' := by
    intro i
    simp only [mul_sub, mul_one, Finset.sum_sub_distrib, ← Finset.mul_sum]
    congr 1
    have : ∀ i' : Fin (T k), x i * x i' * ((T k + 1 : ℝ) * (if i = i' then 1 else 0)) =
        (T k + 1 : ℝ) * x i * (if i = i' then x i' else 0) := by
      intro i'; split_ifs <;> ring
    simp_rw [this]
    rw [← Finset.mul_sum, Finset.sum_ite_eq]
    simp; ring
  simp_rw [e3]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, sq (∑ i, x i)]

theorem circ_quad (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) [NeZero (T k)]
    (x : Fin (T k) → ℝ) :
    ∑ j : Fin (T k), (∑ i : Fin (T k), x i * (eF k α (i - j) : ℝ)) ^ 2 ≤
      ((2 : ℝ) ^ k + 2) ^ 2 * ∑ i, x i ^ 2 := by
  set cc := cF k hk with hcc
  set sc : ℝ := (sF k α cc : ℝ) with hsc
  have hsc2 : sc * sc = 1 := by
    have := sF_sq k α cc
    rw [hsc]; exact_mod_cast this
  set a : Fin (T k) → ℝ := fun j => ∑ i : Fin (T k), x i * (sF k α (i - j) : ℝ) with ha
  set b : Fin (T k) → ℝ := fun j => x (j + cc) with hb
  have hv : ∀ j : Fin (T k), (∑ i : Fin (T k), x i * (eF k α (i - j) : ℝ)) = a j - 2 * sc * b j := by
    intro j
    have : ∀ i : Fin (T k), x i * (eF k α (i - j) : ℝ) =
        x i * (sF k α (i - j) : ℝ) - 2 * sc * (if i = j + cc then x i else 0) := by
      intro i
      rw [eF_eq k hk α (i - j), ← hcc]
      have h1 : (i - j = cc) ↔ (i = j + cc) := by
        rw [sub_eq_iff_eq_add, add_comm]
      simp only [h1]
      push_cast
      rw [← hsc]
      split_ifs <;> ring
    simp_rw [this]
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_ite_eq']
    simp only [Finset.mem_univ, ↓reduceIte]
    rfl
  simp_rw [hv]
  set X : ℝ := ∑ i, x i ^ 2 with hX
  have hX0 : 0 ≤ X := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hSb : ∑ j, b j ^ 2 = X := by
    exact Fintype.sum_equiv (Equiv.addRight cc) (fun j => b j ^ 2) (fun i => x i ^ 2)
      (fun _ => rfl)
  have hSa : ∑ j, a j ^ 2 ≤ ((2 : ℝ) ^ k) ^ 2 * X := by
    have e := sum_sq_clean k hk α hα x
    have hq : (T k + 1 : ℝ) = ((2 : ℝ) ^ k) ^ 2 := by
      have : T k + 1 = 2 ^ (2 * k) := by
        have := Nat.one_le_two_pow (n := 2 * k)
        rw [T_def]; omega
      rw [← pow_mul, mul_comm k 2]
      exact_mod_cast this
    simp only [ha]
    rw [e, hq]
    nlinarith [sq_nonneg (∑ i, x i)]
  have hCS : (∑ j, a j * b j) ^ 2 ≤ (∑ j, a j ^ 2) * ∑ j, b j ^ 2 :=
    Finset.sum_mul_sq_le_sq_mul_sq _ _ _
  have hM : (0 : ℝ) ≤ (2 : ℝ) ^ k := by positivity
  have hab : |∑ j, a j * b j| ≤ (2 : ℝ) ^ k * X := by
    apply abs_le_of_sq_le_sq' _ (by positivity) |>.elim (fun h1 h2 => abs_le.mpr ⟨h1, h2⟩)
    calc (∑ j, a j * b j) ^ 2 ≤ (∑ j, a j ^ 2) * ∑ j, b j ^ 2 := hCS
      _ ≤ ((2 : ℝ) ^ k) ^ 2 * X * X := by
        rw [hSb]; exact mul_le_mul_of_nonneg_right hSa hX0
      _ = ((2 : ℝ) ^ k * X) ^ 2 := by ring
  have e : ∑ j, (a j - 2 * sc * b j) ^ 2 =
      ∑ j, a j ^ 2 - 4 * sc * ∑ j, a j * b j + 4 * ∑ j, b j ^ 2 := by
    have : ∀ j, (a j - 2 * sc * b j) ^ 2 =
        a j ^ 2 - 4 * sc * (a j * b j) + 4 * (sc * sc) * b j ^ 2 := by intro j; ring
    simp_rw [this, hsc2]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
    ring
  rw [e, hSb]
  have hscabs : |sc| = 1 := by
    have : |sc| * |sc| = 1 := by rw [← abs_mul, hsc2]; simp
    nlinarith [abs_nonneg sc]
  have h4 : -(4 * sc * ∑ j, a j * b j) ≤ 4 * ((2 : ℝ) ^ k * X) := by
    have := abs_le.mp hab
    have h5 : |4 * sc * ∑ j, a j * b j| ≤ 4 * ((2 : ℝ) ^ k * X) := by
      rw [abs_mul, abs_mul, hscabs]
      norm_num
      linarith
    have := abs_le.mp h5
    linarith [this.1]
  nlinarith [h4, hSa]
end Collatz.L11745
