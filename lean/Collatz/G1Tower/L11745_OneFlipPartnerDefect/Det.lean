/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Det.lean -- the determinant lemmas
of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* A positive semidefinite real matrix with quadratic form at most `L` times the standard one has
  determinant at most `L^n` (`det_le_of_quad_le`, by the eigenvalues).
* The Gram determinant of a basis sandwiched by a map of bounded norm grows by at most the
  `m`-th power of the squared norm (`det_gram_le`, by the square root of the Gram matrix).
* For an integer matrix `A` whose product with a family `B` vanishes and a unimodular
  completion `(B; F)`, `det(A A^t) = det(B B^t) det(A F^t)^2` (`det_identity`).
* Integer square matrices whose rows agree modulo two have determinant divisible by `2^(n-1)`
  (`two_pow_dvd_det`).
-/
import Mathlib

namespace Collatz.L11745

open Matrix

/-- A positive semidefinite real matrix whose quadratic form is at most `L` times the standard
one has determinant at most `L ^ card`. -/
theorem det_le_of_quad_le {n : Type} [Fintype n] [DecidableEq n] {H : Matrix n n ℝ}
    (hH : H.PosSemidef) (L : ℝ) (h : ∀ x : n → ℝ, x ⬝ᵥ H *ᵥ x ≤ L * (x ⬝ᵥ x)) :
    H.det ≤ L ^ Fintype.card n := by
  have hA := hH.isHermitian
  rw [hA.det_eq_prod_eigenvalues]
  have hnn : ∀ i, 0 ≤ hA.eigenvalues i := hH.eigenvalues_nonneg
  have hle : ∀ i, hA.eigenvalues i ≤ L := by
    intro i
    have e := hA.eigenvalues_eq i
    have h1 := h (hA.eigenvectorBasis i)
    have h2 : (hA.eigenvectorBasis i : n → ℝ) ⬝ᵥ (hA.eigenvectorBasis i : n → ℝ) = 1 := by
      have := (hA.eigenvectorBasis.orthonormal.1 i)
      rw [EuclideanSpace.norm_eq, Real.sqrt_eq_one] at this
      simpa [dotProduct, sq] using this
    rw [e]
    simpa [h2] using h1
  calc ∏ i, (hA.eigenvalues i : ℝ) ≤ ∏ _i : n, L :=
        Finset.prod_le_prod₀ (fun i _ => hnn i) (fun i _ => hle i)
    _ = L ^ Fintype.card n := by simp

theorem quad_conj {n : Type} [Fintype n] (W Hm : Matrix n n ℝ) (hW : Wᵀ = W) (x : n → ℝ) :
    x ⬝ᵥ (W * Hm * W) *ᵥ x = (W *ᵥ x) ⬝ᵥ (Hm *ᵥ (W *ᵥ x)) := by
  rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
  congr 1
  rw [← hW, Matrix.vecMul_transpose, hW]

theorem quad_gram {a b : Type} [Fintype a] [Fintype b] (M : Matrix a b ℝ) (x : a → ℝ) :
    x ⬝ᵥ (M * Mᵀ) *ᵥ x = (Mᵀ *ᵥ x) ⬝ᵥ (Mᵀ *ᵥ x) := by
  rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]

open scoped MatrixOrder in
theorem det_gram_le {m ι κ : Type} [Fintype m] [DecidableEq m] [Fintype ι] [Fintype κ]
    (B : Matrix m ι ℝ) (Φ : Matrix κ ι ℝ) (c : ℝ) (hP : (B * Bᵀ).PosDef)
    (hΦ : ∀ y : ι → ℝ, (Φ *ᵥ y) ⬝ᵥ (Φ *ᵥ y) ≤ c * (y ⬝ᵥ y)) :
    (B * Bᵀ + (B * Φᵀ) * (B * Φᵀ)ᵀ).det ≤ (1 + c) ^ Fintype.card m * (B * Bᵀ).det := by
  set P := B * Bᵀ with hPdef
  have hP0 : 0 ≤ P := Matrix.nonneg_iff_posSemidef.mpr hP.posSemidef
  set s := CFC.sqrt P with hsdef
  have hs0 : 0 ≤ s := CFC.sqrt_nonneg P
  have hss : s * s = P := CFC.sqrt_mul_sqrt_self P hP0
  have hsP := Matrix.nonneg_iff_posSemidef.mp hs0
  have hsT : sᵀ = s := by
    have := hsP.isHermitian
    rwa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] at this
  have hdetP : 0 < P.det := hP.det_pos
  have hdets : s.det * s.det = P.det := by rw [← det_mul, hss]
  have hsne : s.det ≠ 0 := by
    intro h0; rw [h0] at hdets; linarith
  have hsu : IsUnit s.det := isUnit_iff_ne_zero.mpr hsne
  set W := s⁻¹ with hW
  have hWT : Wᵀ = W := by rw [hW, Matrix.transpose_nonsing_inv, hsT]
  have hsW : s * W = 1 := Matrix.mul_nonsing_inv _ hsu
  have hWs : W * s = 1 := Matrix.nonsing_inv_mul _ hsu
  set H2 := P + (B * Φᵀ) * (B * Φᵀ)ᵀ with hH2
  have hH2P : H2.PosSemidef :=
    hP.posSemidef.add (Matrix.posSemidef_self_mul_conjTranspose _)
  set H3 := W * H2 * W with hH3
  have hH3P : H3.PosSemidef := by
    have := hH2P.conjTranspose_mul_mul_same W
    rwa [Matrix.conjTranspose_eq_transpose_of_trivial, hWT] at this
  have hdetH : H2.det = s.det * H3.det * s.det := by
    have : H2 = s * H3 * s := by
      calc H2 = (s * W) * H2 * (W * s) := by rw [hsW, hWs]; simp
        _ = s * H3 * s := by rw [hH3]; simp only [mul_assoc]
    rw [this, det_mul, det_mul]
  have hq : ∀ x : m → ℝ, x ⬝ᵥ H3 *ᵥ x ≤ (1 + c) * (x ⬝ᵥ x) := by
    intro x
    rw [hH3, quad_conj W H2 hWT x]
    set y := W *ᵥ x with hy
    have hsy : s *ᵥ y = x := by rw [hy, Matrix.mulVec_mulVec, hsW, Matrix.one_mulVec]
    have hyP : y ⬝ᵥ P *ᵥ y = x ⬝ᵥ x := by
      have := quad_gram s y
      rwa [hsT, hsy, hss] at this
    have e1 : y ⬝ᵥ H2 *ᵥ y = y ⬝ᵥ P *ᵥ y +
        (Φ *ᵥ (Bᵀ *ᵥ y)) ⬝ᵥ (Φ *ᵥ (Bᵀ *ᵥ y)) := by
      have e1' := quad_gram (B * Φᵀ) y
      have e3 : (Φ * Bᵀ) *ᵥ y = Φ *ᵥ (Bᵀ *ᵥ y) := (Matrix.mulVec_mulVec _ _ _).symm
      rw [hH2, Matrix.add_mulVec, dotProduct_add, e1', Matrix.transpose_mul,
        Matrix.transpose_transpose, e3]
    have e2 : y ⬝ᵥ P *ᵥ y = (Bᵀ *ᵥ y) ⬝ᵥ (Bᵀ *ᵥ y) := quad_gram B y
    have h3 := hΦ (Bᵀ *ᵥ y)
    have e4 : (Bᵀ *ᵥ y) ⬝ᵥ (Bᵀ *ᵥ y) = x ⬝ᵥ x := by rw [← e2, hyP]
    rw [e4] at h3
    rw [e1, hyP]
    linarith
  have := det_le_of_quad_le hH3P (1 + c) hq
  rw [hdetH]
  calc s.det * H3.det * s.det = (s.det * s.det) * H3.det := by ring
    _ ≤ (s.det * s.det) * (1 + c) ^ Fintype.card m :=
        mul_le_mul_of_nonneg_left this (mul_self_nonneg _)
    _ = _ := by rw [hdets]; ring

theorem det_identity {m r : ℕ} (B : Matrix (Fin m) (Fin m ⊕ Fin r) ℤ)
    (F A : Matrix (Fin r) (Fin m ⊕ Fin r) ℤ) (hAB : A * Bᵀ = 0)
    (hV : IsUnit (Matrix.fromRows B F).det) (hB : (B * Bᵀ).det ≠ 0) :
    (A * Aᵀ).det = (B * Bᵀ).det * (A * Fᵀ).det ^ 2 := by
  have hBA : B * Aᵀ = 0 := by
    have := congrArg Matrix.transpose hAB
    rwa [Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.transpose_zero] at this
  have h1 : (Matrix.fromRows B A) * (Matrix.fromRows B A)ᵀ =
      Matrix.fromBlocks (B * Bᵀ) 0 0 (A * Aᵀ) := by
    rw [Matrix.transpose_fromRows, Matrix.fromRows_mul_fromCols, hBA, hAB]
  have h2 : (Matrix.fromRows B A) * (Matrix.fromRows B F)ᵀ =
      Matrix.fromBlocks (B * Bᵀ) (B * Fᵀ) 0 (A * Fᵀ) := by
    rw [Matrix.transpose_fromRows, Matrix.fromRows_mul_fromCols, hAB]
  have d1 : (Matrix.fromRows B A).det ^ 2 = (B * Bᵀ).det * (A * Aᵀ).det := by
    have := congrArg Matrix.det h1
    rw [det_mul, det_transpose, Matrix.det_fromBlocks_zero₁₂, ← sq] at this
    exact this
  have d2 : (Matrix.fromRows B A).det * (Matrix.fromRows B F).det =
      (B * Bᵀ).det * (A * Fᵀ).det := by
    have := congrArg Matrix.det h2
    rw [det_mul, det_transpose, Matrix.det_fromBlocks_zero₂₁] at this
    exact this
  have hu : (Matrix.fromRows B F).det ^ 2 = 1 := by
    rcases Int.isUnit_iff.mp hV with h | h <;> rw [h] <;> norm_num
  have e : (B * Bᵀ).det * (A * Aᵀ).det = ((B * Bᵀ).det * (A * Fᵀ).det) ^ 2 := by
    rw [← d2, ← d1, mul_pow, hu, mul_one]
  have : (B * Bᵀ).det * (A * Aᵀ).det = (B * Bᵀ).det * ((B * Bᵀ).det * (A * Fᵀ).det ^ 2) := by
    rw [e]; ring
  exact mul_left_cancel₀ hB this

/-- If all rows of an integer square matrix agree modulo two, its determinant is divisible by
`2 ^ (n - 1)`. -/
theorem two_pow_dvd_det {r : ℕ} (N : Matrix (Fin (r + 1)) (Fin (r + 1)) ℤ)
    (h : ∀ i j, 2 ∣ N i j - N 0 j) : 2 ^ r ∣ N.det := by
  set E : Matrix (Fin (r + 1)) (Fin (r + 1)) ℤ :=
    Matrix.of fun i j => if i = j then 1 else if j = 0 then -1 else 0 with hE
  have hEdet : E.det = 1 := by
    rw [Matrix.det_of_isLowerTriangular E]
    · simp [hE]
    · intro i j hij
      have h1 : i < j := hij
      have h2 : i ≠ j := ne_of_lt h1
      have h3 : j ≠ 0 := by
        intro e; subst e; exact absurd h1 (Fin.not_lt_zero _)
      simp [hE, h2, h3]
  have hEN : ∀ i j, (E * N) i j = if i = 0 then N 0 j else N i j - N 0 j := by
    intro i j
    rw [Matrix.mul_apply]
    by_cases hi : i = 0
    · subst hi
      rw [Finset.sum_eq_single 0]
      · simp [hE]
      · intro l _ hl
        simp [hE, Ne.symm hl, hl]
      · simp
    · rw [if_neg hi, Finset.sum_eq_add_of_mem i 0 (Finset.mem_univ _) (Finset.mem_univ _) hi]
      · simp [hE, hi]
        ring
      · intro l _ hl
        simp [hE, Ne.symm hl.1, hl.2]
  set N2 : Matrix (Fin (r + 1)) (Fin (r + 1)) ℤ :=
    Matrix.of fun i j => if i = 0 then N 0 j else (N i j - N 0 j) / 2 with hN2
  set D : Matrix (Fin (r + 1)) (Fin (r + 1)) ℤ :=
    Matrix.diagonal fun i => if i = 0 then 1 else 2 with hD
  have hED : E * N = D * N2 := by
    ext i j
    rw [hEN, hD, hN2, Matrix.diagonal_mul]
    by_cases hi : i = 0
    · simp [hi]
    · simp only [hi, if_false, Matrix.of_apply]
      exact (Int.mul_ediv_cancel' (h i j)).symm
  have hDdet : D.det = 2 ^ r := by
    rw [hD, Matrix.det_diagonal, Fin.prod_univ_succ]
    simp [Fin.succ_ne_zero]
  have : N.det = D.det * N2.det := by
    rw [← det_mul, ← hED, det_mul, hEdet, one_mul]
  rw [this, hDdet]
  exact dvd_mul_right _ _
end Collatz.L11745
