/-
Collatz/SpinePotential/L11425_NormalWidthOriginalKernel/Hankel.lean --
Hankel determinants of a nonrational sequence (proof support for claim
L11425).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel.

Content: the antitriangular determinant lemma (`det_block_anti`), the
fact that a constant-coefficient recurrence makes the generating series
rational (`rational_of_recurrence`), and the elementary argument of the
card's section 1: for a nonrational rational sequence every nonvanishing
Hankel determinant is followed by a larger one (`exists_normal_succ`,
`exists_normal_ge`).
-/
import Mathlib
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Statement

namespace Collatz.L11425

open Collatz.L11424

theorem det_block_anti (r : ℕ) (d : ℚ) : ∀ (k : ℕ) (f : ℕ → ℕ → ℚ),
    (∀ i j, i < r → r ≤ j → j < r + k → f i j = 0) →
    (∀ i j, r ≤ i → i < r + k → r ≤ j → j < r + k → i + j + 1 < 2 * r + k → f i j = 0) →
    (∀ i j, r ≤ i → i < r + k → r ≤ j → j < r + k → i + j + 1 = 2 * r + k → f i j = d) →
    ∃ ε : ℚ, (ε = 1 ∨ ε = -1) ∧
      (Matrix.of fun (i j : Fin (r + k)) => f i j).det =
        ε * (Matrix.of fun (i j : Fin r) => f i j).det * d ^ k := by
  intro k
  induction k with
  | zero =>
    intro f _ _ _
    exact ⟨1, Or.inl rfl, by simp⟩
  | succ k ih =>
    intro f h1 h2 h3
    let M : Matrix (Fin (r + k + 1)) (Fin (r + k + 1)) ℚ := Matrix.of fun i j => f i j
    let p : Fin (r + k + 1) := ⟨r, by omega⟩
    have hcol : ∀ i : Fin (r + k + 1), i ≠ Fin.last (r + k) → M i p = 0 := by
      intro i hi
      have hi' : (i : ℕ) < r + k := by
        have := Fin.val_ne_of_ne hi
        simp at this; omega
      by_cases hir : (i : ℕ) < r
      · exact h1 i r hir le_rfl (by omega)
      · exact h2 i r (by omega) (by omega) le_rfl (by omega) (by omega)
    have hlast : M (Fin.last (r + k)) p = d :=
      h3 _ r (by simp) (by simp) le_rfl (by omega) (by simp; omega)
    have hsum : M.det = (-1) ^ ((Fin.last (r + k) : ℕ) + (p : ℕ)) * d *
        (M.submatrix (Fin.last (r + k)).succAbove p.succAbove).det := by
      rw [Matrix.det_succ_column M p, Finset.sum_eq_single (Fin.last (r + k))]
      · rw [hlast]
      · intro i _ hi
        rw [hcol i hi]; simp
      · intro h; exact absurd (Finset.mem_univ _) h
    let f' : ℕ → ℕ → ℚ := fun a b => f a (if b < r then b else b + 1)
    have hsub : M.submatrix (Fin.last (r + k)).succAbove p.succAbove =
        Matrix.of fun (a b : Fin (r + k)) => f' a b := by
      ext a b
      simp only [Matrix.submatrix_apply, Fin.succAbove_last, Matrix.of_apply, M, f', p,
        Fin.succAbove]
      by_cases hb : (b : ℕ) < r
      · have : b.castSucc < (⟨r, by omega⟩ : Fin (r + k + 1)) := by
          rw [Fin.lt_def]; simpa using hb
        simp [this, hb]
      · have : ¬ b.castSucc < (⟨r, by omega⟩ : Fin (r + k + 1)) := by
          rw [Fin.lt_def]; simpa using hb
        simp [this, hb]
    obtain ⟨ε', hε', hdet⟩ := ih f'
      (by
        intro i j hi hj hj2
        simp only [f']
        have e : (if j < r then j else j + 1) = j + 1 := by split_ifs <;> omega
        rw [e]
        exact h1 i (j + 1) hi (by omega) (by omega))
      (by
        intro i j hi hi2 hj hj2 hij
        simp only [f']
        have e : (if j < r then j else j + 1) = j + 1 := by split_ifs <;> omega
        rw [e]
        exact h2 i (j + 1) hi (by omega) (by omega) (by omega) (by omega))
      (by
        intro i j hi hi2 hj hj2 hij
        simp only [f']
        have e : (if j < r then j else j + 1) = j + 1 := by split_ifs <;> omega
        rw [e]
        exact h3 i (j + 1) hi (by omega) (by omega) (by omega) (by omega))
    have hTL : (Matrix.of fun (i j : Fin r) => f' i j) = Matrix.of fun (i j : Fin r) => f i j := by
      ext a b
      simp only [Matrix.of_apply, f']
      have e : (if (b : ℕ) < r then (b : ℕ) else b + 1) = b := by split_ifs <;> omega
      rw [e]
    rw [hTL] at hdet
    refine ⟨(-1) ^ ((Fin.last (r + k) : ℕ) + (p : ℕ)) * ε', ?_, ?_⟩
    · rcases hε' with h | h <;> rw [h] <;> rcases neg_one_pow_eq_or ℚ ((Fin.last (r + k) : ℕ) + (p : ℕ)) with h' | h' <;> rw [h'] <;> simp
    · show M.det = _
      rw [hsum, hsub, hdet]; ring


theorem rational_of_recurrence (Y : ℕ → ℚ) (r : ℕ) (a : ℕ → ℚ)
    (hrec : ∀ n, Y (n + r) = ∑ t ∈ Finset.range r, a t * Y (n + t)) :
    IsRationalSeries (PowerSeries.mk Y) := by
  let Q : Polynomial ℚ := 1 - ∑ t ∈ Finset.range r, Polynomial.C (a t) * Polynomial.X ^ (r - t)
  have hQ : (Q : PowerSeries ℚ) =
      1 - ∑ t ∈ Finset.range r, PowerSeries.C (a t) * PowerSeries.X ^ (r - t) := by
    rw [Polynomial.coe_sub, Polynomial.coe_one]
    congr 1
    rw [← Polynomial.coeToPowerSeries.ringHom_apply, map_sum]
    apply Finset.sum_congr rfl
    intro t _
    simp
  have key : ∀ N, r ≤ N → PowerSeries.coeff N ((Q : PowerSeries ℚ) * PowerSeries.mk Y) = 0 := by
    intro N hN
    obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le' hN
    rw [hQ, sub_mul, one_mul, Finset.sum_mul, map_sub, map_sum]
    simp only [PowerSeries.coeff_mk]
    rw [hrec n, sub_eq_zero]
    apply Finset.sum_congr rfl
    intro t ht
    have ht' := Finset.mem_range.mp ht
    rw [mul_assoc, PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul']
    simp only [show r - t ≤ n + r from by omega, ↓reduceIte, PowerSeries.coeff_mk]
    congr 2
    omega
  refine ⟨PowerSeries.trunc r ((Q : PowerSeries ℚ) * PowerSeries.mk Y), Q, ?_, ?_⟩
  · intro h0
    have h1 : Polynomial.coeff Q 0 = 1 := by
      simp only [Q, Polynomial.coeff_sub, Polynomial.coeff_one_zero, Polynomial.finsetSum_coeff,
        Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
      rw [Finset.sum_eq_zero, sub_zero]
      intro t ht
      have := Finset.mem_range.mp ht
      simp only [show ¬ (0 = r - t) from by omega, ↓reduceIte, mul_zero]
    rw [h0] at h1
    simp at h1
  · ext N
    rw [Polynomial.coeff_coe, PowerSeries.coeff_trunc]
    split_ifs with h
    · rfl
    · rw [key N (by omega)]


theorem sum_shift (Y ae : ℕ → ℚ) (r j i N : ℕ) (hjr : r ≤ j) (hjN : j < N) :
    ∑ l ∈ Finset.range N, Y (i + l) * (if j ≤ l + r ∧ l < j then ae (l + r - j) else 0) =
      ∑ t ∈ Finset.range r, ae t * Y (i + (j - r) + t) := by
  have h1 : ∑ l ∈ Finset.Ico (j - r) j, Y (i + l) * ae (l + r - j) =
      ∑ l ∈ Finset.range N, Y (i + l) * (if j ≤ l + r ∧ l < j then ae (l + r - j) else 0) := by
    rw [← Finset.sum_subset (s₁ := Finset.Ico (j - r) j) (s₂ := Finset.range N)
      (f := fun l => Y (i + l) * (if j ≤ l + r ∧ l < j then ae (l + r - j) else 0))]
    · apply Finset.sum_congr rfl
      intro l hl
      simp only [Finset.mem_Ico] at hl
      have : j ≤ l + r ∧ l < j := by omega
      simp [this]
    · intro l hl
      simp only [Finset.mem_Ico] at hl
      simp only [Finset.mem_range]; omega
    · intro l hl hl'
      simp only [Finset.mem_Ico, Finset.mem_range] at hl hl'
      have : ¬ (j ≤ l + r ∧ l < j) := by omega
      simp [this]
  rw [← h1, Finset.sum_Ico_eq_sum_range]
  have hjr' : j - (j - r) = r := by omega
  rw [hjr']
  apply Finset.sum_congr rfl
  intro t ht
  have : j - r + t + r - j = t := by
    have := Finset.mem_range.mp ht; omega
  rw [this, mul_comm]
  congr 2
  omega

theorem exists_normal_succ (Y : ℕ → ℚ) (hY : ¬ IsRationalSeries (PowerSeries.mk Y)) (r : ℕ)
    (hr : (Matrix.of fun (i j : Fin r) => Y (i + j)).det ≠ 0) :
    ∃ s : ℕ, r ≤ s ∧ (Matrix.of fun (i j : Fin (s + 1)) => Y (i + j)).det ≠ 0 := by
  set H : Matrix (Fin r) (Fin r) ℚ := Matrix.of fun (i j : Fin r) => Y (i + j) with hH
  have hunit : IsUnit H.det := isUnit_iff_ne_zero.mpr hr
  let v : Fin r → ℚ := fun i => Y (i + r)
  let a : Fin r → ℚ := H⁻¹.mulVec v
  have hHa : H.mulVec a = v := by
    simp only [a, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hunit, Matrix.one_mulVec]
  let ae : ℕ → ℚ := fun t => if h : t < r then a ⟨t, h⟩ else 0
  have hae : ∀ i : ℕ, i < r → ∑ t ∈ Finset.range r, ae t * Y (i + t) = Y (i + r) := by
    intro i hi
    have := congrFun hHa ⟨i, hi⟩
    simp only [Matrix.mulVec, dotProduct, H, Matrix.of_apply, v] at this
    rw [← this, ← Fin.sum_univ_eq_sum_range (fun t => ae t * Y (i + t))]
    apply Finset.sum_congr rfl
    intro t _
    simp [ae, mul_comm]
  let d : ℕ → ℚ := fun n => Y (n + r) - ∑ t ∈ Finset.range r, ae t * Y (n + t)
  have hd0 : ∀ n, n < r → d n = 0 := by
    intro n hn
    simp only [d, hae n hn, sub_self]
  have hex : ∃ n, d n ≠ 0 := by
    by_contra hcon
    push Not at hcon
    exact hY (rational_of_recurrence Y r ae (fun n => sub_eq_zero.mp (hcon n)))
  classical
  obtain ⟨s, hs, hsmin⟩ : ∃ s, d s ≠ 0 ∧ ∀ n, n < s → d n = 0 :=
    ⟨Nat.find hex, Nat.find_spec hex, fun n hn => by
      have := Nat.find_min hex hn
      push Not at this; exact this⟩
  have hrs : r ≤ s := by
    by_contra h
    exact hs (hd0 s (by omega))
  obtain ⟨k, rfl⟩ : ∃ k, s = r + k := ⟨s - r, by omega⟩
  let U : Matrix (Fin (r + k + 1)) (Fin (r + k + 1)) ℚ := Matrix.of fun l j =>
    (if (l : ℕ) = j then 1 else 0) -
      (if r ≤ (j : ℕ) ∧ (j : ℕ) ≤ l + r ∧ (l : ℕ) < j then ae (l + r - j) else 0)
  have hUdet : U.det = 1 := by
    rw [Matrix.det_of_isUpperTriangular (M := U)]
    · apply Finset.prod_eq_one
      intro l _
      simp [U]
    · intro l j hlj
      simp only [id] at hlj
      simp only [U, Matrix.of_apply]
      have h1 : ¬ ((l : ℕ) = j) := by omega
      have h3 : ¬ (l < j) := not_lt.mpr hlj.le
      simp [h1, h3]
  let f : ℕ → ℕ → ℚ := fun i j => if j < r then Y (i + j) else d (i + j - r)
  have hHU : (Matrix.of fun (i j : Fin (r + k + 1)) => Y (i + j)) * U =
      Matrix.of fun (i j : Fin (r + k + 1)) => f i j := by
    ext i j
    simp only [Matrix.mul_apply, U, Matrix.of_apply, mul_sub, Finset.sum_sub_distrib, f]
    have e1 : ∑ l : Fin (r + k + 1), Y (i + l) * (if (l : ℕ) = j then 1 else 0) = Y (i + j) := by
      simp [Fin.val_inj]
    rw [e1, Fin.sum_univ_eq_sum_range
      (fun l => Y (i + l) * (if r ≤ (j : ℕ) ∧ (j : ℕ) ≤ l + r ∧ l < (j : ℕ) then
        ae (l + r - j) else 0)) (r + k + 1)]
    by_cases hj : (j : ℕ) < r
    · have : ∀ l : ℕ, ¬ (r ≤ (j : ℕ) ∧ (j : ℕ) ≤ l + r ∧ l < (j : ℕ)) := fun l => by omega
      simp [this, hj]
    · have hjr : r ≤ (j : ℕ) := by omega
      have := sum_shift Y ae r j i (r + k + 1) hjr j.2
      simp only [hjr, true_and, hj, ↓reduceIte]
      rw [this]
      simp only [d]
      have e2 : i + (j : ℕ) - r + r = i + j := by omega
      rw [e2]
      congr 1
      apply Finset.sum_congr rfl
      intro t _
      congr 2
      omega
  have hdetF : (Matrix.of fun (i j : Fin (r + k + 1)) => Y (i + j)).det =
      (Matrix.of fun (i j : Fin (r + k + 1)) => f i j).det := by
    rw [← hHU, Matrix.det_mul, hUdet, mul_one]
  obtain ⟨ε, hε, hdet⟩ := det_block_anti r (d (r + k)) (k + 1) f
    (by
      intro i j hi hj hj2
      simp only [f, show ¬ (j < r) from by omega, ↓reduceIte]
      exact hsmin _ (by omega))
    (by
      intro i j hi hi2 hj hj2 hij
      simp only [f, show ¬ (j < r) from by omega, ↓reduceIte]
      exact hsmin _ (by omega))
    (by
      intro i j hi hi2 hj hj2 hij
      simp only [f, show ¬ (j < r) from by omega, ↓reduceIte]
      congr 1
      omega)
  refine ⟨r + k, hrs, ?_⟩
  rw [hdetF]
  change (Matrix.of fun (i j : Fin (r + (k + 1))) => f i j).det ≠ 0
  rw [hdet]
  have hTL : (Matrix.of fun (i j : Fin r) => f i j) = H := by
    ext a b
    simp [f, hH]
  rw [hTL]
  have hε0 : ε ≠ 0 := by rcases hε with h | h <;> rw [h] <;> norm_num
  exact mul_ne_zero (mul_ne_zero hε0 hr) (pow_ne_zero _ hs)

theorem exists_normal_ge (Y : ℕ → ℚ) (hY : ¬ IsRationalSeries (PowerSeries.mk Y)) (h0 : Y 0 ≠ 0) :
    ∀ N : ℕ, ∃ h : ℕ, N ≤ h ∧ (Matrix.of fun (i j : Fin (h + 1)) => Y (i + j)).det ≠ 0 := by
  intro N
  induction N with
  | zero => exact ⟨0, le_rfl, by simpa using h0⟩
  | succ N ih =>
    obtain ⟨h, hN, hdet⟩ := ih
    obtain ⟨s, hs, hsdet⟩ := exists_normal_succ Y hY (h + 1) hdet
    exact ⟨s, by omega, hsdet⟩

end Collatz.L11425
