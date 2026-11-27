/-
Collatz/SpinePotential/L11425_NormalWidthOriginalKernel/Proof.lean -- proof of
claim L11425.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Transport (`Transport.lean`): the varying-multiplier states
  `S_i = ∑ c_j 3^(O_i+O_j-O_(i+j)) X_(i+j)` satisfy
  `16 S_(i+1) = 3^(O_(i+1)-O_i) S_i + R_i` (`transport_step`), the row
  remainder `R_i` is a power-of-3 multiple of the `i`-th row of `A`
  (`Rx_eq_zero`), so `16^h S_h = 3^(O_h) S_0` (`transport_iter`); the
  scaled state `3^(O_(h+K)) S_h` is an integer, and 16 is prime to 3, so
  `16^h ∣ S_0` (`dvd_sixteen_pow`). Growth `X_n + 1 ≤ (81/16)^n (m+1)`
  (`blockX_add_one_le`) gives the strict height bound
  (`abs_sourceValue_lt`).
* Normal indices (`Hankel.lean`): a recurrence makes the series rational
  (`rational_of_recurrence`); for a nonrational sequence the elementary
  column elimination and an antitriangular block determinant
  (`det_block_anti`) give `det H_(s+1) = ± det H_r d_s^k ≠ 0`
  (`exists_normal_succ`), so nonvanishing Hankel determinants are
  unbounded (`exists_normal_ge`); the sequence `Y` is nonrational by
  claim L11424 (`Collatz.L11424.claim`).
* Determinant identity (`det_augmented`): the augmented matrix factors as
  a diagonal row scaling, the lower bidiagonal transform `g_n = 16
  Y_(n+1) - Y_n` applied to the Hankel matrix, and a diagonal column
  scaling.
* Kernel at a normal index: for a matrix with nonzero bordered
  determinant, the signed maximal minors of the primitive rows lie in the
  kernel, have nonzero source value (Laplace expansion), and span the
  kernel over ℚ (`kernel_proportional`); dividing by their gcd gives the
  primitive generator, unique up to sign (`primitive_generator`), with
  rank `h` from the independent rows (`rank_eq_height`) and the minimum
  height `M_h` (`normal_clause`).
* Finite existence: the normal-index generator at `K = h'` with
  `h' ≥ h` kills the first `h` rows with nonzero source value
  (`finite_existence`).
* `claim` composes these.
-/
import Mathlib
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Proof
import Collatz.SpinePotential.L11425_NormalWidthOriginalKernel.Statement
import Collatz.SpinePotential.L11425_NormalWidthOriginalKernel.Hankel
import Collatz.SpinePotential.L11425_NormalWidthOriginalKernel.Transport

namespace Collatz.L11425

open Collatz.L11424

/-! ## The determinant identity for `C` -/

theorem seriesG_eq (m n : ℕ) : seriesG m n = 16 * seriesY m (n + 1) - seriesY m n := by
  have := seriesY_succ m n
  linarith

/-- The lower bidiagonal row transformation. -/
def bidiag (h : ℕ) : Matrix (Fin (h + 1)) (Fin (h + 1)) ℚ :=
  Matrix.of fun i l => (if l = i then (if i = 0 then 1 else 16) else 0) +
    (if (l : ℕ) + 1 = i then -1 else 0)

theorem det_bidiag (h : ℕ) : (bidiag h).det = 16 ^ h := by
  rw [Matrix.det_of_isLowerTriangular]
  · rw [Fin.prod_univ_succ]
    simp [bidiag]
  · intro i j hij
    simp only [bidiag, Matrix.of_apply]
    have h1 : (i : ℕ) < j := hij
    have h2 : ¬ j = i := fun h => by rw [h] at h1; exact lt_irrefl _ h1
    have h3 : ¬ ((j : ℕ) + 1 = i) := by omega
    simp [h2, h3]

theorem bidiag_mul (m h : ℕ) (i j : Fin (h + 1)) :
    (bidiag h * Matrix.of fun (a b : Fin (h + 1)) => seriesY m (a + b)) i j =
      if (i : ℕ) = 0 then seriesY m j else 16 * seriesY m (i + j) - seriesY m (i - 1 + j) := by
  simp only [Matrix.mul_apply, bidiag, Matrix.of_apply, add_mul, Finset.sum_add_distrib]
  have e1 : ∑ l : Fin (h + 1), (if l = i then (if i = 0 then (1 : ℚ) else 16) else 0) *
      seriesY m (l + j) = (if i = 0 then (1 : ℚ) else 16) * seriesY m (i + j) := by
    simp [ite_mul]
  rw [e1]
  by_cases hi : (i : ℕ) = 0
  · have hi' : i = 0 := Fin.ext hi
    have e2 : ∀ l : Fin (h + 1), (if (l : ℕ) + 1 = i then (-1 : ℚ) else 0) = 0 := by
      intro l; have : ¬ ((l : ℕ) + 1 = i) := by omega
      simp [this]
    simp [hi']
  · have e2 : ∑ l : Fin (h + 1), (if (l : ℕ) + 1 = i then (-1 : ℚ) else 0) * seriesY m (l + j) =
        - seriesY m (i - 1 + j) := by
      rw [Finset.sum_eq_single (⟨i - 1, by omega⟩ : Fin (h + 1))]
      · simp [show (i : ℕ) - 1 + 1 = i by omega]
      · intro l _ hl
        have : ¬ ((l : ℕ) + 1 = i) := by
          intro h'; apply hl; ext; simp; omega
        simp [this]
      · intro h'; exact absurd (Finset.mem_univ _) h'
    have hi' : ¬ i = 0 := fun h => hi (by rw [h]; rfl)
    rw [e2]
    simp [hi, hi']
    ring

/-- Row weights: `1` for the source row, `3^(O_(i+h+1))` for the row `i`. -/
noncomputable def rowW (m h : ℕ) : Fin (h + 1) → ℚ :=
  Fin.cons 1 (fun i : Fin h => (3 : ℚ) ^ blockO m (i + h + 1))

theorem augmented_zero (m h : ℕ) (j : Fin (h + 1)) : augmented m h 0 j = (blockX m j : ℤ) := rfl

theorem augmented_succ (m h : ℕ) (i : Fin h) (j : Fin (h + 1)) :
    augmented m h i.succ j = bigA m h h i j := rfl

theorem augmented_eq (m h : ℕ) :
    (augmented m h).map (Int.cast : ℤ → ℚ) =
      Matrix.diagonal (rowW m h) *
        (bidiag h * Matrix.of fun (a b : Fin (h + 1)) => seriesY m (a + b)) *
          Matrix.diagonal fun j : Fin (h + 1) => (3 : ℚ) ^ blockO m j := by
  ext i j
  rw [Matrix.mul_diagonal, Matrix.diagonal_mul, bidiag_mul]
  refine Fin.cases ?_ (fun i' => ?_) i
  · simp only [Matrix.map_apply, augmented_zero, rowW, Fin.cons_zero, Fin.val_zero, ite_true]
    unfold seriesY
    push_cast
    have : (3 : ℚ) ^ blockO m j ≠ 0 := by positivity
    field_simp
  · simp only [Matrix.map_apply, augmented_succ, rowW, Fin.cons_succ, bigA, Matrix.of_apply,
      Fin.val_succ, Nat.add_eq_zero_iff, one_ne_zero, and_false, ite_false, Nat.add_sub_cancel]
    have hg : 16 * seriesY m ((i' : ℕ) + 1 + j) - seriesY m ((i' : ℕ) + j) =
        seriesG m ((i' : ℕ) + j) := by
      rw [seriesG_eq, show (i' : ℕ) + 1 + j = i' + j + 1 by ring]
    rw [hg]
    have hle : blockO m (i' + (j : ℕ) + 1) ≤ blockO m (i' + h + 1) + blockO m j := by
      have := blockO_mono m (show (i' : ℕ) + j + 1 ≤ i' + h + 1 by have := j.2; omega)
      omega
    unfold seriesG
    push_cast
    rw [pow_three_sub _ _ hle, pow_add]
    field_simp

theorem det_augmented (m h : ℕ) :
    (((augmented m h).det : ℤ) : ℚ) =
      16 ^ h * 3 ^ (∑ k ∈ Finset.range (2 * h + 1), blockO m k) * (hankel m (h + 1)).det := by
  have h1 := congrArg Matrix.det (augmented_eq m h)
  have h2 : ((augmented m h).map (Int.cast : ℤ → ℚ)).det = (((augmented m h).det : ℤ) : ℚ) :=
    ((Int.castRingHom ℚ).map_det (augmented m h)).symm
  rw [h2, Matrix.det_mul, Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal,
    Matrix.det_diagonal, det_bidiag] at h1
  rw [h1]
  have hw : ∏ i : Fin (h + 1), rowW m h i =
      3 ^ (∑ i ∈ Finset.range h, blockO m (h + 1 + i)) := by
    rw [Fin.prod_univ_succ]
    simp only [rowW, Fin.cons_zero, Fin.cons_succ, one_mul]
    rw [Finset.prod_pow_eq_pow_sum, ← Fin.sum_univ_eq_sum_range (fun i => blockO m (h + 1 + i)) h]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    congr 1
    ring
  have hu : ∏ j : Fin (h + 1), (3 : ℚ) ^ blockO m j =
      3 ^ (∑ i ∈ Finset.range (h + 1), blockO m i) := by
    rw [Finset.prod_pow_eq_pow_sum, ← Fin.sum_univ_eq_sum_range (fun i => blockO m i) (h + 1)]
  have hs : ∑ k ∈ Finset.range (2 * h + 1), blockO m k =
      ∑ i ∈ Finset.range (h + 1), blockO m i + ∑ i ∈ Finset.range h, blockO m (h + 1 + i) := by
    rw [show 2 * h + 1 = (h + 1) + h by ring, Finset.sum_range_add]
  rw [hw, hu, hs, pow_add]
  unfold hankel
  ring

/-! ## The primitive kernel generator of a matrix with nonzero bordered determinant -/

/-- The matrix with first row `x` followed by the rows of `A`. -/
def bordered {h : ℕ} (x : Fin (h + 1) → ℤ) (A : Matrix (Fin h) (Fin (h + 1)) ℤ) :
    Matrix (Fin (h + 1)) (Fin (h + 1)) ℤ :=
  Matrix.vecCons x A

theorem bordered_zero {h : ℕ} (x : Fin (h + 1) → ℤ) (A : Matrix (Fin h) (Fin (h + 1)) ℤ)
    (j : Fin (h + 1)) : bordered x A 0 j = x j := rfl

theorem bordered_succ {h : ℕ} (x : Fin (h + 1) → ℤ) (A : Matrix (Fin h) (Fin (h + 1)) ℤ)
    (i : Fin h) (j : Fin (h + 1)) : bordered x A i.succ j = A i j := rfl

/-- Each row divided by the gcd of its entries. -/
def primRowsOf {h : ℕ} (A : Matrix (Fin h) (Fin (h + 1)) ℤ) : Matrix (Fin h) (Fin (h + 1)) ℤ :=
  Matrix.of fun i j => A i j / Finset.univ.gcd (A i)

/-- The signed maximal minors of the primitive-row matrix. -/
def minorOf {h : ℕ} (A : Matrix (Fin h) (Fin (h + 1)) ℤ) (j : Fin (h + 1)) : ℤ :=
  (-1) ^ (j : ℕ) * ((primRowsOf A).submatrix id j.succAbove).det

/-- The source value `∑ x_j c_j` of a vector against a source row. -/
def srcVal {h : ℕ} (x c : Fin (h + 1) → ℤ) : ℤ := ∑ j, c j * x j

section Bordered

variable {h : ℕ} (A : Matrix (Fin h) (Fin (h + 1)) ℤ) (x : Fin (h + 1) → ℤ)

theorem gcd_row_ne_zero (hC : (bordered x A).det ≠ 0) (i : Fin h) :
    Finset.univ.gcd (A i) ≠ 0 := by
  intro h0
  have hz : ∀ j, A i j = 0 := fun j => Finset.gcd_eq_zero_iff.mp h0 j (Finset.mem_univ j)
  exact hC (Matrix.det_eq_zero_of_row_eq_zero i.succ (fun j => by rw [bordered_succ]; exact hz j))

theorem row_eq_gcd_mul (i : Fin h) (j : Fin (h + 1)) :
    A i j = Finset.univ.gcd (A i) * primRowsOf A i j := by
  simp only [primRowsOf, Matrix.of_apply]
  exact (Int.mul_ediv_cancel' (Finset.gcd_dvd (Finset.mem_univ j))).symm

theorem det_bordered_prim (hC : (bordered x A).det ≠ 0) :
    (bordered x (primRowsOf A)).det ≠ 0 := by
  have hmat : bordered x A =
      Matrix.diagonal (Fin.cons 1 (fun i : Fin h => Finset.univ.gcd (A i)) : Fin (h + 1) → ℤ) *
        bordered x (primRowsOf A) := by
    ext i j
    rw [Matrix.diagonal_mul]
    refine Fin.cases ?_ (fun i' => ?_) i
    · simp [bordered_zero]
    · simp only [Fin.cons_succ, bordered_succ]
      exact row_eq_gcd_mul A i' j
  intro h0
  apply hC
  rw [hmat, Matrix.det_mul, h0, mul_zero]

theorem srcVal_minor : srcVal x (minorOf A) = (bordered x (primRowsOf A)).det := by
  rw [Matrix.det_succ_row_zero]
  unfold srcVal minorOf
  apply Finset.sum_congr rfl
  intro j _
  have : (bordered x (primRowsOf A)).submatrix Fin.succ j.succAbove =
      (primRowsOf A).submatrix id j.succAbove := by
    ext a b
    rfl
  rw [this, bordered_zero]
  ring

theorem minor_kernel_prim : (primRowsOf A).mulVec (minorOf A) = 0 := by
  ext i
  have h0 : (bordered (primRowsOf A i) (primRowsOf A)).det = 0 :=
    Matrix.det_zero_of_row_eq (Fin.succ_ne_zero i).symm (by ext j; rfl)
  rw [Matrix.det_succ_row_zero] at h0
  simp only [Matrix.mulVec, dotProduct, Pi.zero_apply]
  rw [← h0]
  apply Finset.sum_congr rfl
  intro j _
  have : (bordered (primRowsOf A i) (primRowsOf A)).submatrix Fin.succ j.succAbove =
      (primRowsOf A).submatrix id j.succAbove := by
    ext a b
    rfl
  rw [this, bordered_zero, minorOf]
  ring

theorem minor_kernel : A.mulVec (minorOf A) = 0 := by
  ext i
  have := congrFun (minor_kernel_prim A) i
  simp only [Matrix.mulVec, dotProduct, Pi.zero_apply] at this ⊢
  calc ∑ j, A i j * minorOf A j
      = ∑ j, Finset.univ.gcd (A i) * (primRowsOf A i j * minorOf A j) := by
        apply Finset.sum_congr rfl
        intro j _
        rw [row_eq_gcd_mul A i j]; ring
    _ = 0 := by rw [← Finset.mul_sum, this, mul_zero]

theorem kernel_prim (hC : (bordered x A).det ≠ 0) (c : Fin (h + 1) → ℤ)
    (hc : A.mulVec c = 0) : (primRowsOf A).mulVec c = 0 := by
  ext i
  have := congrFun hc i
  simp only [Matrix.mulVec, dotProduct, Pi.zero_apply] at this ⊢
  have hr := gcd_row_ne_zero A x hC i
  have h2 : Finset.univ.gcd (A i) * ∑ j, primRowsOf A i j * c j = 0 := by
    rw [← this, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [row_eq_gcd_mul A i j]; ring
  exact (mul_eq_zero.mp h2).resolve_left hr

theorem bordered_mulVec_zero (w : Fin (h + 1) → ℤ) :
    (bordered x (primRowsOf A)).mulVec w 0 = srcVal x w := by
  simp only [Matrix.mulVec, dotProduct, srcVal, bordered_zero]
  apply Finset.sum_congr rfl
  intro j _; ring

theorem bordered_mulVec_succ (w : Fin (h + 1) → ℤ) (i : Fin h) :
    (bordered x (primRowsOf A)).mulVec w i.succ = (primRowsOf A).mulVec w i := by
  simp only [Matrix.mulVec, dotProduct, bordered_succ]

theorem kernel_proportional (hC : (bordered x A).det ≠ 0) (c : Fin (h + 1) → ℤ)
    (hc : A.mulVec c = 0) :
    srcVal x (minorOf A) • c = srcVal x c • minorOf A := by
  have hd := det_bordered_prim A x hC
  have hcp := kernel_prim A x hC c hc
  have hvp := minor_kernel_prim A
  rw [← sub_eq_zero]
  apply Matrix.eq_zero_of_mulVec_eq_zero hd
  rw [Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul]
  funext i
  refine Fin.cases ?_ (fun i' => ?_) i
  · simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, bordered_mulVec_zero, Pi.zero_apply]
    ring
  · simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, bordered_mulVec_succ, hcp, hvp,
      Pi.zero_apply]
    ring

theorem primitive_generator (hC : (bordered x A).det ≠ 0) :
    ∃ c : Fin (h + 1) → ℤ, (∀ j, minorOf A j = Finset.univ.gcd (minorOf A) * c j) ∧
      Finset.univ.gcd (minorOf A) ≠ 0 ∧ Finset.univ.gcd c = 1 ∧ A.mulVec c = 0 ∧
      (∀ c' : Fin (h + 1) → ℤ, A.mulVec c' = 0 → ∃ k : ℤ, c' = k • c) ∧
      srcVal x c ≠ 0 ∧
      ∀ c' : Fin (h + 1) → ℤ, Finset.univ.gcd c' = 1 → A.mulVec c' = 0 → c' = c ∨ c' = -c := by
  set v := minorOf A with hv
  set D := Finset.univ.gcd v with hD
  have hsv : srcVal x v ≠ 0 := by
    rw [hv, srcVal_minor]; exact det_bordered_prim A x hC
  have hvne : ∃ j, v j ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hsv
    simp [srcVal, hcon]
  have hD0 : D ≠ 0 := by
    intro h0
    obtain ⟨j, hj⟩ := hvne
    exact hj (Finset.gcd_eq_zero_iff.mp h0 j (Finset.mem_univ j))
  have hdvd : ∀ j, D ∣ v j := fun j => Finset.gcd_dvd (Finset.mem_univ j)
  let c : Fin (h + 1) → ℤ := fun j => v j / D
  have hvc : ∀ j, v j = D * c j := fun j => (Int.mul_ediv_cancel' (hdvd j)).symm
  have hgcd : Finset.univ.gcd c = 1 := by
    have h1 : D = D * Finset.univ.gcd c := by
      have h2 : Finset.univ.gcd v = Finset.univ.gcd (fun j => D * c j) :=
        Finset.gcd_congr rfl (fun j _ => hvc j)
      rw [Finset.gcd_mul_left] at h2
      have h3 : normalize D = D := by
        rw [hD]; exact Finset.normalize_gcd
      rw [h3] at h2
      exact h2
    have := mul_left_cancel₀ hD0 (h1.symm.trans (mul_one D).symm)
    exact this
  have hvD : v = D • c := funext fun j => by simpa using hvc j
  have hAc : A.mulVec c = 0 := by
    have h1 : A.mulVec v = 0 := minor_kernel A
    rw [hvD, Matrix.mulVec_smul] at h1
    exact (smul_eq_zero.mp h1).resolve_left hD0
  have hsrc : srcVal x v = D * srcVal x c := by
    simp only [srcVal, hvD, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _; ring
  have hs : srcVal x c ≠ 0 := by
    intro h0; apply hsv; rw [hsrc, h0, mul_zero]
  have hgen : ∀ c' : Fin (h + 1) → ℤ, A.mulVec c' = 0 → ∃ k : ℤ, c' = k • c := by
    intro c' hc'
    have hp := kernel_proportional A x hC c' hc'
    rw [← hv, hsrc, hvD] at hp
    have hp' : srcVal x c • c' = srcVal x c' • c := by
      have : D • (srcVal x c • c') = D • (srcVal x c' • c) := by
        rw [smul_smul, hp, smul_comm]
      exact smul_right_injective _ hD0 this
    have hdvd' : srcVal x c ∣ srcVal x c' := by
      have h1 : srcVal x c ∣ Finset.univ.gcd (fun j => srcVal x c' * c j) := by
        rw [Finset.dvd_gcd_iff]
        intro j _
        have := congrFun hp'.symm j
        simp only [Pi.smul_apply, smul_eq_mul] at this
        exact ⟨c' j, by rw [this]⟩
      rw [Finset.gcd_mul_left, hgcd, mul_one] at h1
      exact (dvd_normalize_iff).mp h1
    obtain ⟨k, hk⟩ := hdvd'
    refine ⟨k, ?_⟩
    rw [hk] at hp'
    have : srcVal x c • c' = srcVal x c • (k • c) := by
      rw [hp', smul_smul, mul_comm]
    exact smul_right_injective _ hs this
  refine ⟨c, hvc, hD0, hgcd, hAc, hgen, hs, ?_⟩
  intro c' hc'g hc'
  obtain ⟨k, rfl⟩ := hgen c' hc'
  have h1 : Finset.univ.gcd (k • c) = 1 := hc'g
  have h2 : Finset.univ.gcd (k • c) = normalize k := by
    have : Finset.univ.gcd (fun j => k * c j) = normalize k * Finset.univ.gcd c :=
      Finset.gcd_mul_left
    rw [hgcd, mul_one] at this
    exact this
  rw [h2] at h1
  rcases Int.isUnit_iff.mp (normalize_eq_one.mp h1) with hk | hk
  · left; rw [hk, one_smul]
  · right; rw [hk, neg_smul, one_smul]

theorem rank_eq_height (hC : (bordered x A).det ≠ 0) :
    (A.map (Int.cast : ℤ → ℚ)).rank = h := by
  have hdet : ((bordered x A).map (Int.cast : ℤ → ℚ)).det ≠ 0 := by
    have h2 : ((bordered x A).map (Int.cast : ℤ → ℚ)).det = (((bordered x A).det : ℤ) : ℚ) :=
      ((Int.castRingHom ℚ).map_det (bordered x A)).symm
    rw [h2]
    exact_mod_cast hC
  have hli := Matrix.linearIndependent_rows_of_det_ne_zero hdet
  have hli' : LinearIndependent ℚ (A.map (Int.cast : ℤ → ℚ)).row := by
    have := hli.comp Fin.succ (Fin.succ_injective _)
    convert this using 1
    funext i
    ext j
    rfl
  rw [hli'.rank_matrix, Fintype.card_fin]

end Bordered

/-! ## The height clause and the normal-index clause -/

theorem sup_natAbs_mul {n : ℕ} (a : ℤ) (c : Fin (n + 1) → ℤ) :
    (Finset.univ.sup fun j => (a * c j).natAbs) = a.natAbs * Finset.univ.sup fun j => (c j).natAbs := by
  apply le_antisymm
  · apply Finset.sup_le
    intro j _
    rw [Int.natAbs_mul]
    exact Nat.mul_le_mul_left _ (Finset.le_sup (f := fun j => (c j).natAbs) (Finset.mem_univ j))
  · obtain ⟨j, _, hj⟩ := Finset.exists_mem_eq_sup (Finset.univ : Finset (Fin (n + 1)))
      Finset.univ_nonempty (fun j => (c j).natAbs)
    rw [hj, ← Int.natAbs_mul]
    exact Finset.le_sup (f := fun j => (a * c j).natAbs) (Finset.mem_univ j)

theorem supNorm_smul {n : ℕ} (k : ℤ) (c : Fin (n + 1) → ℤ) :
    supNorm (k • c) = k.natAbs * supNorm c := by
  unfold supNorm
  simpa using sup_natAbs_mul k c

theorem bordered_det_ne (m h : ℕ) (hdet : (hankel m (h + 1)).det ≠ 0) :
    (bordered (fun j => (blockX m j : ℤ)) (bigA m h h)).det ≠ 0 := by
  intro h0
  have := det_augmented m h
  change (((bordered (fun j => (blockX m j : ℤ)) (bigA m h h)).det : ℤ) : ℚ) = _ at this
  rw [h0] at this
  simp at this
  exact hdet this

theorem normal_clause (m h : ℕ) (hdet : (hankel m (h + 1)).det ≠ 0) :
    ((bigA m h h).map (Int.cast : ℤ → ℚ)).rank = h ∧
    (∃ c : Fin (h + 1) → ℤ, Finset.univ.gcd c = 1 ∧ (bigA m h h).mulVec c = 0 ∧
      (∀ c' : Fin (h + 1) → ℤ, (bigA m h h).mulVec c' = 0 → ∃ k : ℤ, c' = k • c) ∧
      sourceValue m c ≠ 0 ∧
      ∀ c' : Fin (h + 1) → ℤ, Finset.univ.gcd c' = 1 → (bigA m h h).mulVec c' = 0 →
        c' = c ∨ c' = -c) ∧
    IsLeast {n : ℕ | ∃ c : Fin (h + 1) → ℤ, c ≠ 0 ∧ (bigA m h h).mulVec c = 0 ∧
      supNorm c = n} (minHeight m h) := by
  have hC := bordered_det_ne m h hdet
  obtain ⟨c, hvc, hD, hg, hAc, hgen, hs, huniq⟩ :=
    primitive_generator (bigA m h h) (fun j => (blockX m j : ℤ)) hC
  have hc0 : c ≠ 0 := by
    intro h0
    apply hs
    simp [srcVal, h0]
  refine ⟨rank_eq_height _ _ hC, ⟨c, hg, hAc, hgen, hs, huniq⟩, ?_⟩
  have hH : minHeight m h = supNorm c := by
    unfold minHeight
    have e : (Finset.univ.sup fun j => (minor m h j).natAbs) =
        (Finset.univ.gcd (minor m h)).natAbs * supNorm c := by
      calc (Finset.univ.sup fun j => (minor m h j).natAbs)
          = Finset.univ.sup fun j => (Finset.univ.gcd (minor m h) * c j).natAbs :=
            Finset.sup_congr rfl (fun j _ => congrArg Int.natAbs (hvc j))
        _ = _ := sup_natAbs_mul _ c
    rw [e]
    exact Nat.mul_div_cancel_left _ (Int.natAbs_pos.mpr hD)
  rw [hH]
  refine ⟨⟨c, hc0, hAc, rfl⟩, ?_⟩
  rintro n ⟨c', hc', hAc', rfl⟩
  obtain ⟨k, rfl⟩ := hgen c' hAc'
  rw [supNorm_smul]
  have hk : k ≠ 0 := by
    rintro rfl
    exact hc' (zero_smul _ _)
  exact Nat.le_mul_of_pos_left _ (Int.natAbs_pos.mpr hk)

theorem finite_existence (m : ℕ) (hm : 0 < m) (hs : sigma m = ⊤) (h : ℕ) (hh : 1 ≤ h) :
    ∃ K : ℕ, 1 ≤ K ∧ ∃ c : Fin (K + 1) → ℤ,
      (bigA m h K).mulVec c = 0 ∧ sourceValue m c ≠ 0 := by
  have hY := (L11424.claim m hm hs).1
  have hY0 : seriesY m 0 ≠ 0 := by
    simp [seriesY, blockX_zero, blockO_zero, hm.ne']
  obtain ⟨h', hh', hdet⟩ := exists_normal_ge (seriesY m) hY hY0 h
  obtain ⟨c, _, _, _, hAc, _, hsv, _⟩ := primitive_generator (bigA m h' h')
    (fun j => (blockX m j : ℤ)) (bordered_det_ne m h' hdet)
  refine ⟨h', by omega, c, ?_, hsv⟩
  ext i
  have := congrFun hAc (Fin.castLE hh' i)
  simpa [Matrix.mulVec, dotProduct, bigA] using this

theorem claim : statement := by
  intro m hm
  refine ⟨?_, ?_, ?_⟩
  · intro h K _ _ c hc hAc
    obtain ⟨hdvd, hid⟩ := dvd_sixteen_pow m h K c hAc
    exact ⟨hdvd, abs_sourceValue_lt m K c hc, hid⟩
  · intro h _
    exact det_augmented m h
  · intro hs
    refine ⟨fun h hh => finite_existence m hm hs h hh, ?_, ?_⟩
    · intro N
      have hY := (L11424.claim m hm hs).1
      have hY0 : seriesY m 0 ≠ 0 := by
        simp [seriesY, blockX_zero, blockO_zero, hm.ne']
      exact exists_normal_ge (seriesY m) hY hY0 N
    · intro h _ hdet
      exact normal_clause m h hdet

end Collatz.L11425
