/-
Collatz/ModelsComputation/L5363_PositiveBinaryProductObstruction/Proof.lean -- proof of
claim L5363.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction
(see Statement.lean for the statement transcription). The card's _proof.md
page argues analytically (contraction in mean, periodic rigidity through
Fourier telescoping, prescribed parity segments); this module proves the
same statement by a finite-dimensional route that needs none of that
analysis.

Proof route:

* Perron vectors: `P = F + T` has the positive power `P^h ≥ Z`
  (`prod_le_pow`), so `exists_perron` (Collatz-Wielandt maximization
  over the compact simplex image) gives positive right and left
  eigenvectors `x`, `ℓ` with a common eigenvalue `ρ > 0`;
  `left_perron_unique` makes nonnegative left eigenvectors multiples
  of `ℓ`.
* Exact carries: the six carry defects are nonnegative and sum to the
  commutator `XP - PX` (`X = A + B + C`), which `ℓ (·) x` annihilates,
  so every carry inequality is an equality (`carries_exact`); in
  transducer form `X_c M_b = M_{b'} X_{c'}` with `3b + c = b' + 2c'`
  (`tMat_mul_binMat`).
* Common ternary eigenvalue: the vectors `X_c x` solve the carry
  recursion that `x` solves in every slot; the largest common multiple
  of `x` leaves a nonnegative solution with a zero coordinate, and
  transducer runs whose output product ends in the positive word spread
  the zero to every carry, so `X_c x = τ x` (`tMat_eigen`), `τ > 0`,
  and `ℓ X = 3τ ℓ`.
* Rigidity: with binary states `st v n` (leading unit absorbed by the
  base `v`), pushing a ternary digit through a numeral is exact
  (`tMat_st`), so the weights `ℓ · st x (2^L + k)` are averages of
  their images under `k ↦ 3k + c` on `Z/2^L`; the maximum principle
  makes them constant (`const_of_three_avg`), and their sum
  `ℓ P^L x` gives `ℓ · st x n = λ^L (ℓ · x)` with `λ = ρ/2` (`rigid`).
* Growth: the leading inequalities and the exact carries give
  `st a (3m + c) ≤ X_c st a m` (`st_le_tMat`), hence
  `st a (2·3^K - 1) ≤ C^K a` (`st_le_pow_C`), so
  `λ^{log₂(2·3^K - 1)} ≲ τ^K`; the row inequality `rT ≥ rC` with
  `CT = TC` gives `r T^K ≥ r C^K`, so `τ ≤ λ`; and `r P x` splits as
  `ρ α = α + τ α + (e + o) x` with `α = r x`, so `1 + τ < ρ = 2λ`.
* The claim composes these: `λ > 1` forces `λ³ ≤ τ² ≤ λ²`, and
  `λ ≤ 1` forces `λ² ≤ τ < 2λ - 1`, both impossible
  (`le_of_pow_bound`, `log_bounds`).
-/
import Collatz.ModelsComputation.L5363_PositiveBinaryProductObstruction.Statement
import Mathlib

namespace Collatz.L5363

open Matrix Finset

variable {d : ℕ}

/-! Entrywise order helpers -/

theorem IsNonneg.mul {M N : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) (hN : IsNonneg N) :
    IsNonneg (M * N) := fun i j => by
  rw [Matrix.mul_apply]
  exact Finset.sum_nonneg fun k _ => mul_nonneg (hM i k) (hN k j)

theorem IsNonneg.add {M N : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) (hN : IsNonneg N) :
    IsNonneg (M + N) := fun i j => by
  rw [Matrix.add_apply]
  exact add_nonneg (hM i j) (hN i j)

theorem isNonneg_one : IsNonneg (1 : Matrix (Fin d) (Fin d) ℝ) := fun i j => by
  rw [Matrix.one_apply]
  split_ifs <;> norm_num

theorem IsNonneg.pow {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) :
    ∀ n : ℕ, IsNonneg (M ^ n)
  | 0 => by rw [pow_zero]; exact isNonneg_one
  | n + 1 => by rw [pow_succ]; exact (hM.pow n).mul hM

theorem IsNonneg.transpose {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M) :
    IsNonneg Mᵀ := fun i j => hM j i

theorem IsNonneg.mulVec_nonneg {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) : ∀ i, 0 ≤ (M *ᵥ v) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_nonneg fun j _ => mul_nonneg (hM i j) (hv j)

theorem IsNonneg.vecMul_nonneg {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) : ∀ j, 0 ≤ (v ᵥ* M) j := fun j => by
  simp only [Matrix.vecMul, dotProduct]
  exact Finset.sum_nonneg fun i _ => mul_nonneg (hv i) (hM i j)

theorem IsNonneg.mulVec_mono {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {v w : Fin d → ℝ} (h : ∀ i, v i ≤ w i) : ∀ i, (M *ᵥ v) i ≤ (M *ᵥ w) i := fun i => by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (h j) (hM i j)

theorem IsNonneg.vecMul_mono {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    {v w : Fin d → ℝ} (h : ∀ i, v i ≤ w i) : ∀ j, (v ᵥ* M) j ≤ (w ᵥ* M) j := fun j => by
  simp only [Matrix.vecMul, dotProduct]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (h i) (hM i j)

theorem exists_pos_of_nonneg_ne_zero {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hne : v ≠ 0) :
    ∃ j, 0 < v j := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hne
  exact ⟨j, lt_of_le_of_ne (hv j) (Ne.symm hj)⟩

theorem pos_mulVec {M : Matrix (Fin d) (Fin d) ℝ} (hM : ∀ i j, 0 < M i j)
    {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hne : v ≠ 0) : ∀ i, 0 < (M *ᵥ v) i := fun i => by
  obtain ⟨j, hj⟩ := exists_pos_of_nonneg_ne_zero hv hne
  simp only [Matrix.mulVec, dotProduct]
  calc (0 : ℝ) < M i j * v j := mul_pos (hM i j) hj
    _ ≤ ∑ k, M i k * v k :=
      Finset.single_le_sum (f := fun k => M i k * v k)
        (fun k _ => mul_nonneg (hM i k).le (hv k)) (Finset.mem_univ j)

theorem pos_vecMul {M : Matrix (Fin d) (Fin d) ℝ} (hM : ∀ i j, 0 < M i j)
    {v : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hne : v ≠ 0) : ∀ j, 0 < (v ᵥ* M) j := fun j => by
  obtain ⟨i, hi⟩ := exists_pos_of_nonneg_ne_zero hv hne
  simp only [Matrix.vecMul, dotProduct]
  calc (0 : ℝ) < v i * M i j := mul_pos hi (hM i j)
    _ ≤ ∑ k, v k * M k j :=
      Finset.single_le_sum (f := fun k => v k * M k j)
        (fun k _ => mul_nonneg (hv k) (hM k j).le) (Finset.mem_univ i)

theorem dotProduct_pos {v x : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hne : v ≠ 0)
    (hx : ∀ i, 0 < x i) : 0 < v ⬝ᵥ x := by
  obtain ⟨j, hj⟩ := exists_pos_of_nonneg_ne_zero hv hne
  simp only [dotProduct]
  calc (0 : ℝ) < v j * x j := mul_pos hj (hx j)
    _ ≤ ∑ k, v k * x k :=
      Finset.single_le_sum (f := fun k => v k * x k)
        (fun k _ => mul_nonneg (hv k) (hx k).le) (Finset.mem_univ j)

theorem dotProduct_nonneg' {v x : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hx : ∀ i, 0 ≤ x i) :
    0 ≤ v ⬝ᵥ x :=
  Finset.sum_nonneg fun k _ => mul_nonneg (hv k) (hx k)

theorem dotProduct_mono_right {v x y : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (h : ∀ i, x i ≤ y i) :
    v ⬝ᵥ x ≤ v ⬝ᵥ y :=
  Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (h k) (hv k)

/-- A positive-row-sum nonnegative matrix sends positive vectors to
positive vectors. -/
theorem posRow_mulVec_pos {M : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    (hR : HasPosRowSums M) {w : Fin d → ℝ} (hw : ∀ j, 0 < w j) :
    ∀ i, 0 < (M *ᵥ w) i := fun i => by
  by_contra hcon
  have hle : (M *ᵥ w) i ≤ 0 := not_lt.mp hcon
  have hz : ∑ j, M i j * w j = 0 := by
    have h0 : 0 ≤ ∑ j, M i j * w j :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hM i j) (hw j).le
    simp only [Matrix.mulVec, dotProduct] at hle
    linarith
  rw [Finset.sum_eq_zero_iff_of_nonneg fun j _ => mul_nonneg (hM i j) (hw j).le] at hz
  have : ∑ j, M i j = 0 := Finset.sum_eq_zero fun j hj => by
    rcases mul_eq_zero.mp (hz j hj) with h | h
    · exact h
    · exact absurd h (hw j).ne'
  exact (hR i).ne' this

theorem HasPosRowSums.mul {M N : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    (hMR : HasPosRowSums M) (hNR : HasPosRowSums N) : HasPosRowSums (M * N) := fun i => by
  have h := posRow_mulVec_pos hM hMR (w := fun k => ∑ j, N k j) hNR i
  simp only [Matrix.mulVec, dotProduct] at h
  simp only [Matrix.mul_apply]
  rw [Finset.sum_comm]
  simpa [Finset.mul_sum] using h

theorem hasPosRowSums_one : HasPosRowSums (1 : Matrix (Fin d) (Fin d) ℝ) :=
  fun i => by simp [Matrix.one_apply]

/-- A positive-row-sum nonnegative matrix times an entrywise positive
matrix is entrywise positive. -/
theorem posRow_mul_pos {M Z : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    (hR : HasPosRowSums M) (hZ : ∀ i j, 0 < Z i j) : ∀ i j, 0 < (M * Z) i j := fun i j => by
  have h := posRow_mulVec_pos hM hR (w := fun k => Z k j) (fun k => hZ k j) i
  simpa [Matrix.mulVec, dotProduct, Matrix.mul_apply] using h

/-- Eigenvectors of `P` are eigenvectors of its powers. -/
theorem pow_mulVec_eigen {P : Matrix (Fin d) (Fin d) ℝ} {v : Fin d → ℝ} {t : ℝ}
    (hPv : P *ᵥ v = t • v) : ∀ n : ℕ, P ^ n *ᵥ v = t ^ n • v
  | 0 => by simp
  | n + 1 => by
    rw [pow_succ', ← Matrix.mulVec_mulVec, pow_mulVec_eigen hPv n, Matrix.mulVec_smul, hPv,
      smul_smul, pow_succ]

/-! Perron vectors of a nonnegative matrix with an entrywise positive power -/

/-- A nonnegative matrix with an entrywise positive power `P ^ h`
(`h ≥ 1`) has a positive eigenvector with a positive eigenvalue. The
eigenvector maximizes the Collatz-Wielandt ratio `min_i (Pv)_i / v_i`
over the compact image of the standard simplex under `P ^ h`. -/
theorem exists_perron (hd : 1 ≤ d) {P : Matrix (Fin d) (Fin d) ℝ} (hP : IsNonneg P) {h : ℕ}
    (hh : 1 ≤ h) (hQ : ∀ i j, 0 < (P ^ h) i j) :
    ∃ ρ : ℝ, 0 < ρ ∧ ∃ x : Fin d → ℝ, (∀ i, 0 < x i) ∧ P *ᵥ x = ρ • x := by
  have : Nonempty (Fin d) := ⟨⟨0, hd⟩⟩
  set Q := P ^ h with hQdef
  set K : Set (Fin d → ℝ) := {u | (∀ i, 0 ≤ u i) ∧ ∑ i, u i = 1} with hKdef
  have hKc : IsCompact K := by
    apply IsCompact.of_isClosed_subset (isCompact_Icc (a := (0 : Fin d → ℝ)) (b := 1))
    · have hK : K = (⋂ i, {u : Fin d → ℝ | 0 ≤ u i}) ∩ {u | ∑ i, u i = 1} := by
        ext u; simp [K]
      rw [hK]
      exact (isClosed_iInter fun i => isClosed_le continuous_const (continuous_apply i)).inter
        (isClosed_eq (continuous_finsetSum _ fun i _ => continuous_apply i) continuous_const)
    · intro u hu
      refine ⟨fun i => hu.1 i, fun i => ?_⟩
      have := Finset.single_le_sum (f := u) (fun j _ => hu.1 j) (Finset.mem_univ i)
      simp only [Pi.one_apply]
      linarith [hu.2]
  have hKne : K.Nonempty := by
    refine ⟨Pi.single ⟨0, hd⟩ 1, fun i => ?_, by simp⟩
    rw [Pi.single_apply]
    split_ifs <;> norm_num
  have hKne0 : ∀ u ∈ K, u ≠ 0 := fun u hu h0 => by
    have := hu.2
    simp [h0] at this
  have hpos : ∀ u ∈ K, ∀ i, 0 < (Q *ᵥ u) i := fun u hu => pos_mulVec hQ hu.1 (hKne0 u hu)
  set φ : (Fin d → ℝ) → ℝ := fun u =>
    Finset.univ.inf' Finset.univ_nonempty (fun i => (P *ᵥ (Q *ᵥ u)) i / (Q *ᵥ u) i) with hφdef
  have hφ : ContinuousOn φ K := by
    apply ContinuousOn.finset_inf'_apply
    intro i _
    apply ContinuousOn.div
    · exact ((continuous_apply i).comp
        (continuous_const.matrix_mulVec (continuous_const.matrix_mulVec continuous_id))).continuousOn
    · exact ((continuous_apply i).comp
        (continuous_const.matrix_mulVec continuous_id)).continuousOn
    · exact fun u hu => (hpos u hu i).ne'
  obtain ⟨u0, hu0, hmax⟩ := hKc.exists_isMaxOn hKne hφ
  set v := Q *ᵥ u0 with hvdef
  set t := φ u0 with htdef
  have hv : ∀ i, 0 < v i := hpos u0 hu0
  have hle : ∀ i, t * v i ≤ (P *ᵥ v) i := fun i => by
    have : t ≤ (P *ᵥ v) i / v i := Finset.inf'_le _ (Finset.mem_univ i)
    rwa [le_div_iff₀ (hv i)] at this
  have hPQ : P * Q = Q * P := (Commute.self_pow P h).eq
  by_cases hw0 : P *ᵥ v - t • v = 0
  · have hPv : P *ᵥ v = t • v := sub_eq_zero.mp hw0
    obtain ⟨i0⟩ := (inferInstance : Nonempty (Fin d))
    have ht0 : 0 ≤ t := by
      have h1 := (hP.mulVec_nonneg fun i => (hv i).le) i0
      rw [hPv, Pi.smul_apply, smul_eq_mul] at h1
      exact nonneg_of_mul_nonneg_left h1 (hv i0)
    have htne : t ≠ 0 := by
      intro ht
      have h1 := pow_mulVec_eigen hPv h
      have h2 := pos_mulVec hQ (fun i => (hv i).le) (fun h0 => (hv i0).ne' (by
        rw [h0]; rfl)) i0
      rw [hQdef, h1, ht, zero_pow (by omega), zero_smul] at h2
      exact lt_irrefl _ h2
    exact ⟨t, lt_of_le_of_ne ht0 (Ne.symm htne), v, hv, hPv⟩
  · exfalso
    have hw : ∀ i, 0 ≤ (P *ᵥ v - t • v) i := fun i => by
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linarith [hle i]
    have hQw := pos_mulVec hQ hw hw0
    have hQw' : Q *ᵥ (P *ᵥ v - t • v) = P *ᵥ (Q *ᵥ v) - t • (Q *ᵥ v) := by
      simp only [Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_mulVec, hPQ]
    rw [hQw'] at hQw
    set s := ∑ i, v i with hsdef
    have hs : 0 < s := Finset.sum_pos (fun i _ => hv i) Finset.univ_nonempty
    have hu1 : s⁻¹ • v ∈ K := by
      refine ⟨fun i => ?_, ?_⟩
      · simp only [Pi.smul_apply, smul_eq_mul]
        exact mul_nonneg (inv_nonneg.mpr hs.le) (hv i).le
      · simp only [Pi.smul_apply, smul_eq_mul, ← Finset.mul_sum]
        exact inv_mul_cancel₀ hs.ne'
    have hlt : t < φ (s⁻¹ • v) := by
      rw [hφdef]
      simp only
      rw [Finset.lt_inf'_iff]
      intro i _
      have hQv := hpos _ hu1 i
      have hqi := hQw i
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at hqi
      rw [Matrix.mulVec_smul, Matrix.mulVec_smul]
      simp only [Pi.smul_apply, smul_eq_mul]
      rw [mul_div_mul_left _ _ (inv_ne_zero hs.ne')]
      have hQvi : 0 < (Q *ᵥ v) i := by
        have := hpos _ hu1 i
        rw [Matrix.mulVec_smul, Pi.smul_apply, smul_eq_mul] at this
        exact pos_of_mul_pos_right this (inv_nonneg.mpr hs.le)
      rw [lt_div_iff₀ hQvi]
      linarith
    exact absurd (hmax hu1) (not_le.mpr hlt)

/-- Left eigenvectors of `P` are left eigenvectors of its powers. -/
theorem vecMul_pow_eigen {P : Matrix (Fin d) (Fin d) ℝ} {v : Fin d → ℝ} {t : ℝ}
    (hvP : v ᵥ* P = t • v) : ∀ n : ℕ, v ᵥ* P ^ n = t ^ n • v
  | 0 => by simp
  | n + 1 => by
    rw [pow_succ, ← Matrix.vecMul_vecMul, vecMul_pow_eigen hvP n, Matrix.smul_vecMul, hvP,
      smul_smul, pow_succ]

/-- Uniqueness of the left Perron vector: a nonnegative left
eigenvector of `P` for the Perron eigenvalue is a multiple of the
positive one. -/
theorem left_perron_unique (hd : 1 ≤ d) {P : Matrix (Fin d) (Fin d) ℝ} {h : ℕ}
    (hQ : ∀ i j, 0 < (P ^ h) i j) {ρ : ℝ} {ℓ : Fin d → ℝ} (hℓ : ∀ i, 0 < ℓ i)
    (hℓP : ℓ ᵥ* P = ρ • ℓ) {y : Fin d → ℝ} (hyP : y ᵥ* P = ρ • y) :
    ∃ s : ℝ, y = s • ℓ := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨⟨0, hd⟩, Finset.mem_univ _⟩
  set s := Finset.univ.inf' hne (fun i => y i / ℓ i) with hsdef
  obtain ⟨i0, -, hi0⟩ := Finset.exists_mem_eq_inf' hne (fun i => y i / ℓ i)
  refine ⟨s, ?_⟩
  set w := y - s • ℓ with hwdef
  have hw : ∀ i, 0 ≤ w i := fun i => by
    have : s ≤ y i / ℓ i := Finset.inf'_le _ (Finset.mem_univ i)
    rw [le_div_iff₀ (hℓ i)] at this
    simp only [w, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    linarith
  have hw0 : w i0 = 0 := by
    simp only [w, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    rw [← hsdef] at hi0
    rw [hi0, div_mul_cancel₀ _ (hℓ i0).ne', sub_self]
  have hwP : w ᵥ* P = ρ • w := by
    simp only [w, Matrix.sub_vecMul, Matrix.smul_vecMul, hyP, hℓP, smul_sub, smul_smul,
      mul_comm s ρ]
  by_contra hcon
  have hwne : w ≠ 0 := fun h0 => hcon (by
    have := sub_eq_zero.mp h0
    exact this)
  have h1 := pos_vecMul hQ hw hwne i0
  rw [vecMul_pow_eigen hwP h, Pi.smul_apply, hw0, smul_zero] at h1
  exact lt_irrefl _ h1

/-- `ℓ D x = 0` with `ℓ, x` positive forces a nonnegative `D` to vanish. -/
theorem eq_zero_of_bil_nonpos {D : Matrix (Fin d) (Fin d) ℝ} (hD : IsNonneg D)
    {ℓ x : Fin d → ℝ} (hℓ : ∀ i, 0 < ℓ i) (hx : ∀ i, 0 < x i)
    (h : ℓ ⬝ᵥ (D *ᵥ x) ≤ 0) : D = 0 := by
  have hterm : ∀ i, 0 ≤ ℓ i * (D *ᵥ x) i := fun i =>
    mul_nonneg (hℓ i).le ((hD.mulVec_nonneg fun j => (hx j).le) i)
  have hz : ℓ ⬝ᵥ (D *ᵥ x) = 0 := le_antisymm h (Finset.sum_nonneg fun i _ => hterm i)
  simp only [dotProduct] at hz
  rw [Finset.sum_eq_zero_iff_of_nonneg fun i _ => hterm i] at hz
  ext i j
  have hi := hz i (Finset.mem_univ i)
  have hDx : (D *ᵥ x) i = 0 := by
    rcases mul_eq_zero.mp hi with h0 | h0
    · exact absurd h0 (hℓ i).ne'
    · exact h0
  simp only [Matrix.mulVec, dotProduct] at hDx
  rw [Finset.sum_eq_zero_iff_of_nonneg fun j _ => mul_nonneg (hD i j) (hx j).le] at hDx
  rcases mul_eq_zero.mp (hDx j (Finset.mem_univ j)) with h0 | h0
  · simpa using h0
  · exact absurd h0 (hx j).ne'

theorem isNonneg_sub {M N : Matrix (Fin d) (Fin d) ℝ} (h : ∀ i j, N i j ≤ M i j) :
    IsNonneg (M - N) := fun i j => by
  rw [Matrix.sub_apply]
  linarith [h i j]

/-- The carry inequalities hold with equality: with positive left and
right Perron vectors of `P = F + T`, the six nonnegative defects sum to
the commutator `XP - PX` (`X = A + B + C`), which `ℓ (·) x`
annihilates. -/
theorem carries_exact {F T A B C : Matrix (Fin d) (Fin d) ℝ} {ρ : ℝ} {ℓ x : Fin d → ℝ}
    (hℓ : ∀ i, 0 < ℓ i) (hx : ∀ i, 0 < x i) (hPx : (F + T) *ᵥ x = ρ • x)
    (hℓP : ℓ ᵥ* (F + T) = ρ • ℓ)
    (h1 : ∀ i j, (F * A) i j ≤ (A * F) i j) (h2 : ∀ i j, (T * A) i j ≤ (B * F) i j)
    (h3 : ∀ i j, (F * B) i j ≤ (C * F) i j) (h4 : ∀ i j, (T * B) i j ≤ (A * T) i j)
    (h5 : ∀ i j, (F * C) i j ≤ (B * T) i j) (h6 : ∀ i j, (T * C) i j ≤ (C * T) i j) :
    A * F = F * A ∧ B * F = T * A ∧ C * F = F * B ∧ A * T = T * B ∧ B * T = F * C ∧
      C * T = T * C := by
  set X := A + B + C
  have hsum : (A * F - F * A) + (B * F - T * A) + (C * F - F * B) + (A * T - T * B) +
      (B * T - F * C) + (C * T - T * C) = X * (F + T) - (F + T) * X := by
    simp only [X, Matrix.mul_add, Matrix.add_mul]
    abel
  have hzero : ℓ ⬝ᵥ ((X * (F + T) - (F + T) * X) *ᵥ x) = 0 := by
    rw [Matrix.sub_mulVec, dotProduct_sub, ← Matrix.mulVec_mulVec, hPx, ← Matrix.mulVec_mulVec,
      Matrix.dotProduct_mulVec ℓ (F + T), hℓP, Matrix.mulVec_smul, dotProduct_smul,
      smul_dotProduct, sub_self]
  rw [← hsum] at hzero
  simp only [Matrix.add_mulVec, dotProduct_add] at hzero
  have n1 := isNonneg_sub h1
  have n2 := isNonneg_sub h2
  have n3 := isNonneg_sub h3
  have n4 := isNonneg_sub h4
  have n5 := isNonneg_sub h5
  have n6 := isNonneg_sub h6
  have q : ∀ {D : Matrix (Fin d) (Fin d) ℝ}, IsNonneg D → 0 ≤ ℓ ⬝ᵥ (D *ᵥ x) := fun hD =>
    dotProduct_nonneg' (fun i => (hℓ i).le) (hD.mulVec_nonneg fun i => (hx i).le)
  have q1 := q n1
  have q2 := q n2
  have q3 := q n3
  have q4 := q n4
  have q5 := q n5
  have q6 := q n6
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact sub_eq_zero.mp (eq_zero_of_bil_nonpos n1 hℓ hx (by linarith))
  · exact sub_eq_zero.mp (eq_zero_of_bil_nonpos n2 hℓ hx (by linarith))
  · exact sub_eq_zero.mp (eq_zero_of_bil_nonpos n3 hℓ hx (by linarith))
  · exact sub_eq_zero.mp (eq_zero_of_bil_nonpos n4 hℓ hx (by linarith))
  · exact sub_eq_zero.mp (eq_zero_of_bil_nonpos n5 hℓ hx (by linarith))
  · exact sub_eq_zero.mp (eq_zero_of_bil_nonpos n6 hℓ hx (by linarith))

/-! The carry transducer of multiplication by 3 -/

/-- The ternary digit matrices `X_0 = A`, `X_1 = B`, `X_2 = C`. -/
def tMat (A B C : Matrix (Fin d) (Fin d) ℝ) (c : ℕ) : Matrix (Fin d) (Fin d) ℝ :=
  if c = 0 then A else if c = 1 then B else C

/-- The output bit of the carry transducer: carry `c` meeting input bit
`b` emits `(3b + c) mod 2`. -/
def cOut (c : ℕ) (b : Bool) : Bool :=
  decide ((3 * b.toNat + c) % 2 = 1)

/-- The next carry of the transducer: `(3b + c) div 2`. -/
def cNext (c : ℕ) (b : Bool) : ℕ :=
  (3 * b.toNat + c) / 2

theorem cNext_lt {c : ℕ} (hc : c < 3) (b : Bool) : cNext c b < 3 := by
  cases b <;> simp [cNext] <;> omega

theorem cOut_toNat (c : ℕ) (b : Bool) : (cOut c b).toNat = (3 * b.toNat + c) % 2 := by
  unfold cOut
  rcases Nat.mod_two_eq_zero_or_one (3 * b.toNat + c) with h | h <;> simp [h]

theorem isNonneg_binMat {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (b : Bool) : IsNonneg (binMat F T b) := by
  cases b <;> simpa [binMat]

theorem hasPosRowSums_binMat {F T : Matrix (Fin d) (Fin d) ℝ} (hF : HasPosRowSums F)
    (hT : HasPosRowSums T) (b : Bool) : HasPosRowSums (binMat F T b) := by
  cases b <;> simpa [binMat]

theorem isNonneg_tMat {A B C : Matrix (Fin d) (Fin d) ℝ} (hA : IsNonneg A) (hB : IsNonneg B)
    (hC : IsNonneg C) (c : ℕ) : IsNonneg (tMat A B C c) := by
  unfold tMat
  split_ifs <;> assumption

/-- The exact carry relations `X_c M_b = M_{b'} X_{c'}` with
`3b + c = b' + 2c'`. -/
theorem tMat_mul_binMat {F T A B C : Matrix (Fin d) (Fin d) ℝ}
    (hAF : A * F = F * A) (hBF : B * F = T * A) (hCF : C * F = F * B) (hAT : A * T = T * B)
    (hBT : B * T = F * C) (hCT : C * T = T * C) {c : ℕ} (hc : c < 3) (b : Bool) :
    tMat A B C c * binMat F T b = binMat F T (cOut c b) * tMat A B C (cNext c b) := by
  interval_cases c <;> cases b <;> simp [tMat, binMat, cOut, cNext] <;> assumption

/-- The transducer's binary rows: for each carry the two outputs are
`F` and `T` once each, so `ρ x = Σ_b M_{out(c,b)} x`. -/
theorem binMat_cOut_sum {F T : Matrix (Fin d) (Fin d) ℝ} {c : ℕ} (hc : c < 3)
    (v : Fin d → ℝ) :
    binMat F T (cOut c false) *ᵥ v + binMat F T (cOut c true) *ᵥ v = (F + T) *ᵥ v := by
  rw [Matrix.add_mulVec]
  interval_cases c <;> simp [binMat, cOut, add_comm]

/-- The end carry of a run of the transducer on input bits `bs`. -/
def endC : ℕ → List Bool → ℕ
  | c, [] => c
  | c, b :: bs => endC (cNext c b) bs

/-- The product of the output-bit matrices along a run, in run order. -/
def pathProd (F T : Matrix (Fin d) (Fin d) ℝ) : ℕ → List Bool → Matrix (Fin d) (Fin d) ℝ
  | _, [] => 1
  | c, b :: bs => binMat F T (cOut c b) * pathProd F T (cNext c b) bs

theorem endC_lt : ∀ (bs : List Bool) {c : ℕ}, c < 3 → endC c bs < 3
  | [], _, hc => hc
  | b :: bs, _, hc => endC_lt bs (cNext_lt hc b)

theorem endC_append : ∀ (bs₁ bs₂ : List Bool) (c : ℕ),
    endC c (bs₁ ++ bs₂) = endC (endC c bs₁) bs₂
  | [], _, _ => rfl
  | b :: bs₁, bs₂, c => endC_append bs₁ bs₂ (cNext c b)

theorem pathProd_append (F T : Matrix (Fin d) (Fin d) ℝ) : ∀ (bs₁ bs₂ : List Bool) (c : ℕ),
    pathProd F T c (bs₁ ++ bs₂) = pathProd F T c bs₁ * pathProd F T (endC c bs₁) bs₂
  | [], _, _ => by simp [pathProd, endC]
  | b :: bs₁, bs₂, c => by
    simp only [List.cons_append, pathProd, endC]
    rw [pathProd_append F T bs₁ bs₂ (cNext c b), Matrix.mul_assoc]

theorem pathProd_isNonneg {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T) :
    ∀ (bs : List Bool) (c : ℕ), IsNonneg (pathProd F T c bs)
  | [], _ => isNonneg_one
  | _ :: bs, _ => (isNonneg_binMat hF hT _).mul (pathProd_isNonneg hF hT bs _)

theorem pathProd_hasPosRowSums {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hFR : HasPosRowSums F) (hTR : HasPosRowSums T) :
    ∀ (bs : List Bool) (c : ℕ), HasPosRowSums (pathProd F T c bs)
  | [], _ => hasPosRowSums_one
  | _ :: bs, _ => (hasPosRowSums_binMat hFR hTR _).mul (isNonneg_binMat hF hT _)
      (pathProd_hasPosRowSums hF hT hFR hTR bs _)

/-- Every carry is reachable from every carry. -/
theorem exists_endC {c₀ c : ℕ} (h₀ : c₀ < 3) (hc : c < 3) : ∃ bs, endC c₀ bs = c := by
  interval_cases c₀ <;> interval_cases c
  exacts [⟨[], rfl⟩, ⟨[true], rfl⟩, ⟨[true, true], rfl⟩, ⟨[false], rfl⟩, ⟨[], rfl⟩,
    ⟨[true], rfl⟩, ⟨[false, false], rfl⟩, ⟨[false], rfl⟩, ⟨[], rfl⟩]

/-- The transducer is backward deterministic: every output bit and
next carry come from some carry and input bit. -/
theorem exists_pred (o : Bool) {c' : ℕ} (hc' : c' < 3) :
    ∃ c, c < 3 ∧ ∃ b, cOut c b = o ∧ cNext c b = c' := by
  cases o <;> interval_cases c'
  exacts [⟨0, by omega, false, rfl, rfl⟩, ⟨2, by omega, false, rfl, rfl⟩,
    ⟨1, by omega, true, rfl, rfl⟩, ⟨1, by omega, false, rfl, rfl⟩,
    ⟨0, by omega, true, rfl, rfl⟩, ⟨2, by omega, true, rfl, rfl⟩]

/-- Any word of output bits ending at any carry is realized by a run. -/
theorem exists_run (F T : Matrix (Fin d) (Fin d) ℝ) : ∀ (zs : List Bool) {c₁ : ℕ}, c₁ < 3 →
    ∃ c, c < 3 ∧ ∃ bs, endC c bs = c₁ ∧ pathProd F T c bs = (zs.map (binMat F T)).prod
  | [], c₁, h₁ => ⟨c₁, h₁, [], rfl, by simp [pathProd]⟩
  | o :: zs, c₁, h₁ => by
    obtain ⟨c', hc', bs, hend, hprod⟩ := exists_run F T zs h₁
    obtain ⟨c, hc, b, hout, hnext⟩ := exists_pred o hc'
    refine ⟨c, hc, b :: bs, ?_, ?_⟩
    · simp [endC, hnext, hend]
    · simp [pathProd, hnext, hprod, hout]

/-- The ternary digit matrices share the Perron vector of `F + T` with a
common eigenvalue. The vectors `y_c = X_c x` satisfy
`ρ y_c = Σ_b M_{out(c,b)} y_{next(c,b)}`, as does `x` in every slot;
subtracting the largest common multiple of `x` leaves a nonnegative
solution with a zero coordinate, and runs whose output product ends in
the positive word spread that zero to every carry. -/
theorem tMat_eigen (hd : 1 ≤ d) {F T A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F)
    (hT : IsNonneg T) (hFR : HasPosRowSums F) (hTR : HasPosRowSums T)
    {z : List Bool} (hz : ∀ i j, 0 < (z.map (binMat F T)).prod i j)
    (hAF : A * F = F * A) (hBF : B * F = T * A) (hCF : C * F = F * B) (hAT : A * T = T * B)
    (hBT : B * T = F * C) (hCT : C * T = T * C)
    {ρ : ℝ} (hρ : 0 < ρ) {x : Fin d → ℝ} (hx : ∀ i, 0 < x i) (hPx : (F + T) *ᵥ x = ρ • x) :
    ∃ τ : ℝ, ∀ c, c < 3 → tMat A B C c *ᵥ x = τ • x := by
  obtain ⟨y, hydef⟩ : ∃ y : ℕ → Fin d → ℝ, ∀ c, y c = tMat A B C c *ᵥ x := ⟨_, fun _ => rfl⟩
  have hne : (Finset.range 3 ×ˢ (Finset.univ : Finset (Fin d))).Nonempty :=
    ⟨(0, ⟨0, hd⟩), by simp⟩
  obtain ⟨q, hq_le, c₀, i₀, hc₀, hq₀⟩ : ∃ q : ℝ, (∀ c, c < 3 → ∀ i, q ≤ y c i / x i) ∧
      ∃ c₀ i₀, c₀ < 3 ∧ q = y c₀ i₀ / x i₀ := by
    obtain ⟨⟨c₀, i₀⟩, hp₀, hq₀⟩ := Finset.exists_mem_eq_inf' hne (fun p => y p.1 p.2 / x p.2)
    refine ⟨_, fun c hc i => ?_, c₀, i₀,
      Finset.mem_range.mp (Finset.mem_product.mp hp₀).1, hq₀⟩
    have hmem : ((c, i) : ℕ × Fin d) ∈ Finset.range 3 ×ˢ Finset.univ :=
      Finset.mem_product.mpr ⟨Finset.mem_range.mpr hc, Finset.mem_univ i⟩
    exact Finset.inf'_le (fun p : ℕ × Fin d => y p.1 p.2 / x p.2) hmem
  obtain ⟨u, hudef⟩ : ∃ u : ℕ → Fin d → ℝ, ∀ c, u c = y c - q • x := ⟨_, fun _ => rfl⟩
  have hu : ∀ c, c < 3 → ∀ i, 0 ≤ u c i := fun c hc i => by
    have := hq_le c hc i
    rw [le_div_iff₀ (hx i)] at this
    rw [hudef]
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    linarith
  have hu₀ : u c₀ i₀ = 0 := by
    rw [hudef]
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    rw [hq₀, div_mul_cancel₀ _ (hx i₀).ne', sub_self]
  -- the linear recursion of `u`
  have hrec : ∀ c, c < 3 → ρ • u c =
      binMat F T (cOut c false) *ᵥ u (cNext c false) +
        binMat F T (cOut c true) *ᵥ u (cNext c true) := fun c hc => by
    have hy : ρ • y c = binMat F T (cOut c false) *ᵥ y (cNext c false) +
        binMat F T (cOut c true) *ᵥ y (cNext c true) := by
      rw [hydef, hydef, hydef]
      rw [← Matrix.mulVec_smul, ← hPx, Matrix.mulVec_mulVec, Matrix.mul_add,
        Matrix.add_mulVec, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
      have h0 : tMat A B C c * F = binMat F T (cOut c false) * tMat A B C (cNext c false) :=
        tMat_mul_binMat hAF hBF hCF hAT hBT hCT hc false
      have h1 : tMat A B C c * T = binMat F T (cOut c true) * tMat A B C (cNext c true) :=
        tMat_mul_binMat hAF hBF hCF hAT hBT hCT hc true
      rw [h0, h1]
    have hxs := binMat_cOut_sum (F := F) (T := T) hc x
    rw [hudef, hudef, hudef]
    simp only [smul_sub, Matrix.mulVec_sub, Matrix.mulVec_smul]
    rw [hy, smul_comm ρ q x, ← hPx, ← hxs, smul_add]
    abel
  have hstep : ∀ c, c < 3 → ∀ b i,
      (binMat F T (cOut c b) *ᵥ u (cNext c b)) i ≤ ρ * u c i := fun c hc b i => by
    have h := congrFun (hrec c hc) i
    simp only [Pi.smul_apply, smul_eq_mul, Pi.add_apply] at h
    have n0 := (isNonneg_binMat hF hT (cOut c false)).mulVec_nonneg
      (hu _ (cNext_lt hc false)) i
    have n1 := (isNonneg_binMat hF hT (cOut c true)).mulVec_nonneg
      (hu _ (cNext_lt hc true)) i
    cases b <;> linarith
  -- runs
  have hrun : ∀ (bs : List Bool) c, c < 3 → ∀ i,
      (pathProd F T c bs *ᵥ u (endC c bs)) i ≤ ρ ^ bs.length * u c i := by
    intro bs
    induction bs with
    | nil => intro c _ i; simp [pathProd, endC]
    | cons b bs ih =>
      intro c hc i
      have hn := cNext_lt hc b
      simp only [pathProd, endC, List.length_cons]
      rw [← Matrix.mulVec_mulVec]
      calc (binMat F T (cOut c b) *ᵥ (pathProd F T (cNext c b) bs *ᵥ u (endC (cNext c b) bs))) i
          ≤ (binMat F T (cOut c b) *ᵥ (ρ ^ bs.length • u (cNext c b))) i :=
            (isNonneg_binMat hF hT _).mulVec_mono (fun j => by
              simpa [Pi.smul_apply, smul_eq_mul] using ih (cNext c b) hn j) i
        _ = ρ ^ bs.length * (binMat F T (cOut c b) *ᵥ u (cNext c b)) i := by
            rw [Matrix.mulVec_smul, Pi.smul_apply, smul_eq_mul]
        _ ≤ ρ ^ bs.length * (ρ * u c i) :=
            mul_le_mul_of_nonneg_left (hstep c hc b i) (pow_nonneg hρ.le _)
        _ = ρ ^ (bs.length + 1) * u c i := by ring
  have hzero : ∀ c, c < 3 → u c = 0 := fun c hc => by
    obtain ⟨cm, hcm, bs₂, hend₂, hprod₂⟩ := exists_run F T z hc
    obtain ⟨bs₁, hend₁⟩ := exists_endC hc₀ hcm
    have hR := hrun (bs₁ ++ bs₂) c₀ hc₀ i₀
    rw [hu₀, mul_zero, endC_append, hend₁, hend₂, pathProd_append, hend₁, hprod₂] at hR
    have hpos := posRow_mul_pos (pathProd_isNonneg hF hT bs₁ c₀)
      (pathProd_hasPosRowSums hF hT hFR hTR bs₁ c₀) hz
    funext j
    by_contra hj
    have hj' : 0 < u c j := lt_of_le_of_ne (hu c hc j) (Ne.symm hj)
    have := pos_mulVec hpos (hu c hc) (fun h0 => hj (congrFun h0 j)) i₀
    linarith
  refine ⟨q, fun c hc => ?_⟩
  have := hzero c hc
  rw [hudef, hydef] at this
  exact sub_eq_zero.mp this

/-! Binary states and the rigidity of their Perron weights -/

/-- The state of a positive integer read in binary from its leading
digit: `st v 1 = v` and `st v (2m + b) = M_b (st v m)`; the leading
unit is absorbed by the base vector `v`. -/
def st (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) : ℕ → Fin d → ℝ
  | 0 => v
  | 1 => v
  | n + 2 => binMat F T (decide ((n + 2) % 2 = 1)) *ᵥ st F T v ((n + 2) / 2)
decreasing_by omega

theorem st_one (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) : st F T v 1 = v := by
  rw [st]

theorem st_bit (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) {m : ℕ} (hm : 1 ≤ m)
    (b : Bool) : st F T v (2 * m + b.toNat) = binMat F T b *ᵥ st F T v m := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * m + b.toNat = n + 2 := ⟨2 * m + b.toNat - 2, by omega⟩
  rw [hn, st]
  have h1 : (n + 2) / 2 = m := by cases b <;> simp at hn <;> omega
  have h2 : decide ((n + 2) % 2 = 1) = b := by cases b <;> simp at hn ⊢ <;> omega
  rw [h1, h2]

theorem st_smul (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) (s : ℝ) :
    ∀ n, st F T (s • v) n = s • st F T v n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n with
    | 0 => rw [st, st]
    | 1 => rw [st, st]
    | n + 2 => rw [st, st, ih _ (by omega), Matrix.mulVec_smul]

theorem st_mono {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    {v w : Fin d → ℝ} (h : ∀ i, v i ≤ w i) : ∀ n i, st F T v n i ≤ st F T w n i := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n with
    | 0 => intro i; rw [st, st]; exact h i
    | 1 => intro i; rw [st, st]; exact h i
    | n + 2 =>
      intro i
      rw [st, st]
      exact (isNonneg_binMat hF hT _).mulVec_mono (ih _ (by omega)) i

theorem st_nonneg {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    {v : Fin d → ℝ} (h : ∀ i, 0 ≤ v i) : ∀ n i, 0 ≤ st F T v n i := by
  intro n i
  have := st_mono hF hT (v := 0) (w := v) h n i
  have h0 : st F T (0 : Fin d → ℝ) n = 0 := by
    have := st_smul F T (0 : Fin d → ℝ) 0 n
    simpa using this
  rw [h0] at this
  simpa using this

theorem two_mul_add_div_mod {a o N : ℕ} (ho : o < 2) :
    (2 * a + o) / (2 * N) = a / N ∧ (2 * a + o) % (2 * N) = 2 * (a % N) + o := by
  constructor
  · rw [← Nat.div_div_eq_div_mul]
    congr 1
    omega
  · rw [Nat.mod_mul]
    have h1 : (2 * a + o) % 2 = o := by omega
    have h2 : (2 * a + o) / 2 = a := by omega
    rw [h1, h2]
    ring

/-- Pushing a ternary digit through a binary numeral with the exact
carries: `X_c (state of 2^L + k)` is the state of `2^L + (3k + c) mod 2^L`
over the base `X_{c'} v`, where `c'` is the carry out. -/
theorem tMat_st {F T A B C : Matrix (Fin d) (Fin d) ℝ}
    (hAF : A * F = F * A) (hBF : B * F = T * A) (hCF : C * F = F * B) (hAT : A * T = T * B)
    (hBT : B * T = F * C) (hCT : C * T = T * C) (v : Fin d → ℝ) :
    ∀ (L k c : ℕ), k < 2 ^ L → c < 3 →
      tMat A B C c *ᵥ st F T v (2 ^ L + k) =
        st F T (tMat A B C ((3 * k + c) / 2 ^ L) *ᵥ v) (2 ^ L + (3 * k + c) % 2 ^ L) := by
  intro L
  induction L with
  | zero =>
    intro k c hk _
    have hk0 : k = 0 := by simpa using hk
    subst hk0
    simp only [pow_zero, Nat.div_one, Nat.mod_one, mul_zero, zero_add, add_zero]
    rw [st_one, st_one]
  | succ L ih =>
    intro k c hk hc
    obtain ⟨k', b, hkb⟩ : ∃ k' : ℕ, ∃ b : Bool, k = 2 * k' + b.toNat :=
      ⟨k / 2, decide (k % 2 = 1), by
        rcases Nat.mod_two_eq_zero_or_one k with h | h <;> simp [h] <;> omega⟩
    have hk' : k' < 2 ^ L := by
      rw [pow_succ] at hk
      cases b <;> simp at hkb <;> omega
    have hpos : 1 ≤ 2 ^ L + k' := by have := Nat.one_le_two_pow (n := L); omega
    have hsplit : 2 ^ (L + 1) + k = 2 * (2 ^ L + k') + b.toNat := by rw [pow_succ]; omega
    rw [hsplit, st_bit F T v hpos, Matrix.mulVec_mulVec, tMat_mul_binMat hAF hBF hCF hAT hBT hCT hc,
      ← Matrix.mulVec_mulVec, ih k' (cNext c b) hk' (cNext_lt hc b)]
    have hpos' : 1 ≤ 2 ^ L + (3 * k' + cNext c b) % 2 ^ L := by
      have := Nat.one_le_two_pow (n := L); omega
    rw [← st_bit F T _ hpos']
    have harith : 3 * k + c = 2 * (3 * k' + cNext c b) + (cOut c b).toNat := by
      rw [cOut_toNat, hkb]
      unfold cNext
      cases b <;> simp <;> omega
    have hob : (cOut c b).toNat < 2 := by cases cOut c b <;> simp
    obtain ⟨hdiv, hmod⟩ := two_mul_add_div_mod (a := 3 * k' + cNext c b) (N := 2 ^ L) hob
    rw [harith, pow_succ, mul_comm (2 ^ L) 2, hdiv, hmod]
    congr 1
    ring

theorem sum_range_two_mul {M : Type*} [AddCommMonoid M] (f : ℕ → M) :
    ∀ N : ℕ, ∑ k ∈ Finset.range (2 * N), f k = ∑ k ∈ Finset.range N, (f (2 * k) + f (2 * k + 1))
  | 0 => by simp
  | N + 1 => by
    rw [show 2 * (N + 1) = 2 * N + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      sum_range_two_mul f N, Finset.sum_range_succ, add_assoc]

/-- The states of all `(L+1)`-bit numerals sum to `(F + T)^L v`. -/
theorem sum_st (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) :
    ∀ L : ℕ, ∑ k ∈ Finset.range (2 ^ L), st F T v (2 ^ L + k) = (F + T) ^ L *ᵥ v
  | 0 => by simp [st_one]
  | L + 1 => by
    have hpos : ∀ k, 1 ≤ 2 ^ L + k := fun k => by have := Nat.one_le_two_pow (n := L); omega
    rw [pow_succ, mul_comm (2 ^ L) 2, sum_range_two_mul]
    have h : ∀ k, st F T v (2 * 2 ^ L + 2 * k) + st F T v (2 * 2 ^ L + (2 * k + 1)) =
        (F + T) *ᵥ st F T v (2 ^ L + k) := fun k => by
      have h0 := st_bit F T v (hpos k) false
      have h1 := st_bit F T v (hpos k) true
      simp only [Bool.toNat_false, Bool.toNat_true, add_zero] at h0 h1
      rw [show 2 * 2 ^ L + 2 * k = 2 * (2 ^ L + k) by ring,
        show 2 * 2 ^ L + (2 * k + 1) = 2 * (2 ^ L + k) + 1 by ring, h0, h1, Matrix.add_mulVec]
      rfl
    simp only [h]
    rw [← Matrix.mulVec_sum, sum_st F T v L, Matrix.mulVec_mulVec, pow_succ']

/-- The index arithmetic of the maximum principle: residues reached
after `s` multiplications by 3 with digits. -/
theorem three_mul_mod_add (a c N : ℕ) : (3 * (a % N) + c) % N = (3 * a + c) % N := by
  rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]

theorem exists_shift_mod {N : ℕ} (hN : 0 < N) (a : ℕ) {k : ℕ} (hk : k < N) :
    ∃ j, j < N ∧ (a + j) % N = k := by
  refine ⟨(k + N - a % N) % N, Nat.mod_lt _ hN, ?_⟩
  have h1 := Nat.div_add_mod a N
  have h2 := Nat.mod_lt a hN
  rw [Nat.add_mod_mod]
  have : a + (k + N - a % N) = k + N * (a / N + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
    generalize N * (a / N) = Q at h1 ⊢
    omega
  rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hk]

/-- Maximum principle on `Z/N`: a function on residues equal to the
average of its three values at `3k, 3k+1, 3k+2` is constant. -/
theorem const_of_three_avg {N : ℕ} (hN : 0 < N) (g : ℕ → ℝ)
    (h3 : ∀ k, k < N → 3 * g k = g ((3 * k) % N) + g ((3 * k + 1) % N) + g ((3 * k + 2) % N)) :
    ∀ k k', k < N → k' < N → g k = g k' := by
  have hne : (Finset.range N).Nonempty := ⟨0, Finset.mem_range.mpr hN⟩
  obtain ⟨k₀, hk₀, hmax⟩ := Finset.exists_max_image (Finset.range N) g hne
  have hk₀' : k₀ < N := Finset.mem_range.mp hk₀
  have hle : ∀ k, k < N → g k ≤ g k₀ := fun k hk => hmax k (Finset.mem_range.mpr hk)
  have hreach : ∀ s j, j < 3 ^ s → g ((3 ^ s * k₀ + j) % N) = g k₀ := by
    intro s
    induction s with
    | zero =>
      intro j hj
      have : j = 0 := by simpa using hj
      subst this
      simp [Nat.mod_eq_of_lt hk₀']
    | succ s ih =>
      intro j hj
      have hj' : j / 3 < 3 ^ s := by rw [pow_succ] at hj; omega
      set k₁ := (3 ^ s * k₀ + j / 3) % N with hk₁
      have hk₁N : k₁ < N := Nat.mod_lt _ hN
      have hg₁ : g k₁ = g k₀ := ih _ hj'
      have e0 := hle _ (Nat.mod_lt (3 * k₁) hN)
      have e1 := hle _ (Nat.mod_lt (3 * k₁ + 1) hN)
      have e2 := hle _ (Nat.mod_lt (3 * k₁ + 2) hN)
      have hsum := h3 k₁ hk₁N
      have hidx : (3 ^ (s + 1) * k₀ + j) % N = (3 * k₁ + j % 3) % N := by
        rw [hk₁, three_mul_mod_add, pow_succ]
        congr 1
        have := Nat.div_add_mod j 3
        nlinarith
      rw [hidx]
      have hc : j % 3 < 3 := Nat.mod_lt _ (by norm_num)
      interval_cases h : j % 3
      · simpa using (by linarith : g ((3 * k₁) % N) = g k₀)
      · linarith
      · linarith
  have hall : ∀ k, k < N → g k = g k₀ := fun k hk => by
    obtain ⟨j, hj, hjk⟩ := exists_shift_mod hN (3 ^ N * k₀) hk
    have hjN : j < 3 ^ N := lt_of_lt_of_le hj
      (le_trans (Nat.lt_two_pow_self).le (Nat.pow_le_pow_left (by norm_num) N))
    rw [← hjk]
    exact hreach N j hjN
  intro k k' hk hk'
  rw [hall k hk, hall k' hk']

/-- Rigidity of the Perron weights: with the exact carries, the left
Perron vector `ℓ` of `F + T`, and the common ternary eigenvector `x`,
every binary state over `x` of an `(L+1)`-bit numeral has the same
weight `ℓ · st x n = (ρ/2)^L (ℓ · x)`. The weights `g` on `Z/2^L` are
averages of their three images under `k ↦ 3k + c`, hence constant by the
maximum principle, and they sum to `ℓ (F + T)^L x = ρ^L (ℓ · x)`. -/
theorem rigid {F T A B C : Matrix (Fin d) (Fin d) ℝ}
    (hAF : A * F = F * A) (hBF : B * F = T * A) (hCF : C * F = F * B) (hAT : A * T = T * B)
    (hBT : B * T = F * C) (hCT : C * T = T * C) {ρ τ : ℝ} (hτ : 0 < τ) {ℓ x : Fin d → ℝ}
    (hℓP : ℓ ᵥ* (F + T) = ρ • ℓ) (hX : ∀ c, c < 3 → tMat A B C c *ᵥ x = τ • x)
    (hℓX : ℓ ᵥ* (A + B + C) = (3 * τ) • ℓ) :
    ∀ L k, k < 2 ^ L → ℓ ⬝ᵥ st F T x (2 ^ L + k) = (ρ / 2) ^ L * (ℓ ⬝ᵥ x) := by
  intro L
  have hN : 0 < 2 ^ L := by positivity
  obtain ⟨g, hg⟩ : ∃ g : ℕ → ℝ, ∀ k, g k = ℓ ⬝ᵥ st F T x (2 ^ L + k) := ⟨_, fun _ => rfl⟩
  have hpush : ∀ k c, k < 2 ^ L → c < 3 →
      ℓ ⬝ᵥ (tMat A B C c *ᵥ st F T x (2 ^ L + k)) = τ * g ((3 * k + c) % 2 ^ L) := by
    intro k c hk hc
    rw [tMat_st hAF hBF hCF hAT hBT hCT x L k c hk hc]
    have hlt : (3 * k + c) / 2 ^ L < 3 := by
      rw [Nat.div_lt_iff_lt_mul hN]
      omega
    rw [hX _ hlt, st_smul, dotProduct_smul, smul_eq_mul, hg]
  have h3 : ∀ k, k < 2 ^ L → 3 * g k =
      g ((3 * k) % 2 ^ L) + g ((3 * k + 1) % 2 ^ L) + g ((3 * k + 2) % 2 ^ L) := by
    intro k hk
    have hXsum : A + B + C = tMat A B C 0 + tMat A B C 1 + tMat A B C 2 := by simp [tMat]
    have key : (3 * τ) * g k = ℓ ⬝ᵥ ((A + B + C) *ᵥ st F T x (2 ^ L + k)) := by
      rw [Matrix.dotProduct_mulVec, hℓX, smul_dotProduct, smul_eq_mul, hg]
    rw [hXsum, Matrix.add_mulVec, Matrix.add_mulVec, dotProduct_add, dotProduct_add,
      hpush k 0 hk (by norm_num), hpush k 1 hk (by norm_num), hpush k 2 hk (by norm_num)] at key
    simp only [add_zero] at key
    have : τ * (3 * g k) =
        τ * (g ((3 * k) % 2 ^ L) + g ((3 * k + 1) % 2 ^ L) + g ((3 * k + 2) % 2 ^ L)) := by
      linarith
    exact mul_left_cancel₀ hτ.ne' this
  have hconst := const_of_three_avg hN g h3
  have hsum : ∑ k ∈ Finset.range (2 ^ L), g k = ρ ^ L * (ℓ ⬝ᵥ x) := by
    simp only [hg]
    rw [← dotProduct_sum, sum_st, Matrix.dotProduct_mulVec, vecMul_pow_eigen hℓP,
      smul_dotProduct, smul_eq_mul]
  have hsum' : ∑ k ∈ Finset.range (2 ^ L), g k = (2 ^ L : ℕ) * g 0 := by
    rw [Finset.sum_congr rfl fun k hk => hconst k 0 (Finset.mem_range.mp hk) hN,
      Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  intro k hk
  rw [← hg, hconst k 0 hk hN, div_pow]
  have h2 : (0 : ℝ) < 2 ^ L := by positivity
  rw [hsum'] at hsum
  push_cast at hsum
  field_simp
  linarith

/-- The canonical comparison: the mixed numeral `m` followed by the
ternary digit `c` dominates the binary state of `3m + c`. The leading
inequalities start it at `m = 1`; the exact carries carry it to every
`m`. -/
theorem st_le_tMat {F T A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hAF : A * F = F * A) (hBF : B * F = T * A) (hCF : C * F = F * B) (hAT : A * T = T * B)
    (hBT : B * T = F * C) (hCT : C * T = T * C) {a : Fin d → ℝ}
    (hl1 : ∀ i, (T *ᵥ a) i ≤ (A *ᵥ a) i) (hl2 : ∀ i, ((F ^ 2) *ᵥ a) i ≤ (B *ᵥ a) i)
    (hl3 : ∀ i, ((T * F) *ᵥ a) i ≤ (C *ᵥ a) i) :
    ∀ m c, 1 ≤ m → c < 3 → ∀ i, st F T a (3 * m + c) i ≤ (tMat A B C c *ᵥ st F T a m) i := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro c hm hc i
    rcases Nat.lt_or_ge m 2 with hm2 | hm2
    · have hm1 : m = 1 := by omega
      subst hm1
      have e2 : st F T a 2 = F *ᵥ a := by
        have := st_bit F T a (le_refl 1) false
        simpa [binMat, st_one] using this
      have e3 : st F T a 3 = T *ᵥ a := by
        have := st_bit F T a (le_refl 1) true
        simpa [binMat, st_one] using this
      have e4 : st F T a 4 = F *ᵥ (F *ᵥ a) := by
        have := st_bit F T a (m := 2) (by norm_num) false
        simpa [binMat, e2] using this
      have e5 : st F T a 5 = T *ᵥ (F *ᵥ a) := by
        have := st_bit F T a (m := 2) (by norm_num) true
        simpa [binMat, e2] using this
      rw [st_one]
      interval_cases c
      · simpa [tMat, e3] using hl1 i
      · simpa [tMat, e4, pow_two, Matrix.mulVec_mulVec] using hl2 i
      · simpa [tMat, e5, Matrix.mulVec_mulVec] using hl3 i
    · obtain ⟨m', b, hmb⟩ : ∃ m' : ℕ, ∃ b : Bool, m = 2 * m' + b.toNat :=
        ⟨m / 2, decide (m % 2 = 1), by
          rcases Nat.mod_two_eq_zero_or_one m with h | h <;> simp [h] <;> omega⟩
      have hm' : 1 ≤ m' := by cases b <;> simp at hmb <;> omega
      have hlt : m' < m := by cases b <;> simp at hmb <;> omega
      have hn := cNext_lt hc b
      have harith : 3 * m + c = 2 * (3 * m' + cNext c b) + (cOut c b).toNat := by
        rw [cOut_toNat, hmb]
        unfold cNext
        cases b <;> simp <;> omega
      rw [harith, st_bit F T a (by omega), hmb, st_bit F T a hm', Matrix.mulVec_mulVec,
        tMat_mul_binMat hAF hBF hCF hAT hBT hCT hc, ← Matrix.mulVec_mulVec]
      exact (isNonneg_binMat hF hT _).mulVec_mono (ih m' hlt (cNext c b) hm' hn) i

/-- Iterating the comparison with the ternary digit 2:
`st a (2·3^K - 1) ≤ C^K a`. -/
theorem st_le_pow_C {F T A B C : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T)
    (hC : IsNonneg C)
    (hAF : A * F = F * A) (hBF : B * F = T * A) (hCF : C * F = F * B) (hAT : A * T = T * B)
    (hBT : B * T = F * C) (hCT : C * T = T * C) {a : Fin d → ℝ}
    (hl1 : ∀ i, (T *ᵥ a) i ≤ (A *ᵥ a) i) (hl2 : ∀ i, ((F ^ 2) *ᵥ a) i ≤ (B *ᵥ a) i)
    (hl3 : ∀ i, ((T * F) *ᵥ a) i ≤ (C *ᵥ a) i) :
    ∀ K i, st F T a (2 * 3 ^ K - 1) i ≤ (C ^ K *ᵥ a) i := by
  intro K
  induction K with
  | zero => intro i; simp [st_one]
  | succ K ih =>
    intro i
    have h1 : 1 ≤ 2 * 3 ^ K - 1 := by have := Nat.one_le_pow K 3 (by norm_num); omega
    have heq : 2 * 3 ^ (K + 1) - 1 = 3 * (2 * 3 ^ K - 1) + 2 := by
      rw [pow_succ]; have := Nat.one_le_pow K 3 (by norm_num); omega
    rw [heq, pow_succ', ← Matrix.mulVec_mulVec]
    calc st F T a (3 * (2 * 3 ^ K - 1) + 2) i
        ≤ (tMat A B C 2 *ᵥ st F T a (2 * 3 ^ K - 1)) i :=
          st_le_tMat hF hT hAF hBF hCF hAT hBT hCT hl1 hl2 hl3 _ 2 h1 (by norm_num) i
      _ ≤ (C *ᵥ (C ^ K *ᵥ a)) i := by
          simpa [tMat] using hC.mulVec_mono ih i

/-- The all-ones numeral: `st v (2^K + (2^K - 1)) = T^K v`. -/
theorem st_all_ones (F T : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℝ) :
    ∀ K, st F T v (2 ^ K + (2 ^ K - 1)) = T ^ K *ᵥ v
  | 0 => by simp [st_one]
  | K + 1 => by
    have h1 : 1 ≤ 2 ^ K + (2 ^ K - 1) := by have := Nat.one_le_two_pow (n := K); omega
    have heq : 2 ^ (K + 1) + (2 ^ (K + 1) - 1) = 2 * (2 ^ K + (2 ^ K - 1)) + (true).toNat := by
      rw [pow_succ]; have := Nat.one_le_two_pow (n := K); simp; omega
    rw [heq, st_bit F T v h1, st_all_ones F T v K, Matrix.mulVec_mulVec, pow_succ']
    rfl

/-! Growth comparisons and the claim -/

theorem mul_le_mul_entry {M M' N N' : Matrix (Fin d) (Fin d) ℝ} (hM : IsNonneg M)
    (hN : IsNonneg N) (hMM : ∀ i j, M i j ≤ M' i j) (hNN : ∀ i j, N i j ≤ N' i j) :
    ∀ i j, (M * N) i j ≤ (M' * N') i j := fun i j => by
  simp only [Matrix.mul_apply]
  exact Finset.sum_le_sum fun k _ =>
    mul_le_mul (hMM i k) (hNN k j) (hN k j) ((hM i k).trans (hMM i k))

theorem prod_isNonneg {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T) :
    ∀ w : List Bool, IsNonneg (w.map (binMat F T)).prod
  | [] => by simpa using isNonneg_one
  | b :: w => by
    rw [List.map_cons, List.prod_cons]
    exact (isNonneg_binMat hF hT b).mul (prod_isNonneg hF hT w)

/-- Every word product of `F, T` is dominated by the matching power of
`F + T`. -/
theorem prod_le_pow {F T : Matrix (Fin d) (Fin d) ℝ} (hF : IsNonneg F) (hT : IsNonneg T) :
    ∀ (w : List Bool) i j, (w.map (binMat F T)).prod i j ≤ ((F + T) ^ w.length) i j
  | [], i, j => by simp
  | b :: w, i, j => by
    rw [List.map_cons, List.prod_cons, List.length_cons, pow_succ']
    refine mul_le_mul_entry (isNonneg_binMat hF hT b) (prod_isNonneg hF hT w) (fun i j => ?_)
      (prod_le_pow hF hT w) i j
    cases b
    · simp [binMat]; linarith [hT i j]
    · simp [binMat]; linarith [hF i j]

theorem dotProduct_mono_left {v w x : Fin d → ℝ} (h : ∀ i, v i ≤ w i) (hx : ∀ i, 0 ≤ x i) :
    v ⬝ᵥ x ≤ w ⬝ᵥ x :=
  Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_right (h k) (hx k)

theorem exists_le_smul {v w : Fin d → ℝ} (hv : ∀ i, 0 ≤ v i) (hw : ∀ i, 0 < w i) :
    ∃ R : ℝ, 0 ≤ R ∧ ∀ i, v i ≤ R * w i := by
  refine ⟨∑ j, v j / w j, Finset.sum_nonneg fun j _ => div_nonneg (hv j) (hw j).le,
    fun i => ?_⟩
  have h1 : v i / w i ≤ ∑ j, v j / w j :=
    Finset.single_le_sum (f := fun j => v j / w j)
      (fun j _ => div_nonneg (hv j) (hw j).le) (Finset.mem_univ i)
  rw [div_le_iff₀ (hw i)] at h1
  exact h1

theorem exists_smul_le (hd : 1 ≤ d) {v w : Fin d → ℝ} (hv : ∀ i, 0 < v i)
    (hw : ∀ i, 0 < w i) : ∃ θ : ℝ, 0 < θ ∧ ∀ i, θ * w i ≤ v i := by
  have hne : (Finset.univ : Finset (Fin d)).Nonempty := ⟨⟨0, hd⟩, Finset.mem_univ _⟩
  refine ⟨Finset.univ.inf' hne (fun i => v i / w i), ?_, fun i => ?_⟩
  · rw [Finset.lt_inf'_iff]
    exact fun i _ => div_pos (hv i) (hw i)
  · have : Finset.univ.inf' hne (fun i => v i / w i) ≤ v i / w i :=
      Finset.inf'_le _ (Finset.mem_univ i)
    rwa [le_div_iff₀ (hw i)] at this

/-- A uniform bound `θ u^K ≤ Θ v^K` over all `K` forces `u ≤ v`. -/
theorem le_of_pow_bound {u v θ Θ : ℝ} (hv : 0 < v) (hθ : 0 < θ)
    (h : ∀ K : ℕ, θ * u ^ K ≤ Θ * v ^ K) : u ≤ v := by
  by_contra hlt'
  have hlt := not_le.mp hlt'
  have h1 : 1 < u / v := by rw [one_lt_div hv]; exact hlt
  obtain ⟨K, hK⟩ := pow_unbounded_of_one_lt (Θ / θ) h1
  have h2 := h K
  rw [div_pow, div_lt_div_iff₀ hθ (pow_pos hv K)] at hK
  have h3 : 0 < v ^ K := pow_pos hv K
  nlinarith

/-- Binary length bounds for `2·3^K - 1`. -/
theorem log_bounds (K : ℕ) :
    Nat.log 2 (2 * 3 ^ K - 1) ≤ 2 * K ∧
      (Even K → 3 * (K / 2) ≤ Nat.log 2 (2 * 3 ^ K - 1)) := by
  have h3 : 1 ≤ 3 ^ K := Nat.one_le_pow K 3 (by norm_num)
  have hne : 2 * 3 ^ K - 1 ≠ 0 := by omega
  have hlo := Nat.pow_log_le_self 2 hne
  have hhi := Nat.lt_pow_succ_log_self (b := 2) (by norm_num) (2 * 3 ^ K - 1)
  constructor
  · have h4 : 2 * 3 ^ K - 1 < 2 ^ (2 * K + 1) := by
      have : 3 ^ K ≤ 4 ^ K := Nat.pow_le_pow_left (by norm_num) K
      have h44 : (4 : ℕ) ^ K = 2 ^ (2 * K) := by rw [pow_mul]; norm_num
      rw [pow_succ]
      omega
    have := lt_of_le_of_lt hlo h4
    have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp this
    omega
  · rintro ⟨j, rfl⟩
    have hj : (j + j) / 2 = j := by omega
    rw [hj]
    have h8 : 2 ^ (3 * j) ≤ 3 ^ (j + j) := by
      rw [pow_mul, ← two_mul, pow_mul]
      exact Nat.pow_le_pow_left (by norm_num) j
    have h5 : 2 ^ (3 * j) < 2 ^ (Nat.log 2 (2 * 3 ^ (j + j) - 1)).succ := by omega
    have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h5
    omega

theorem claim : statement := by
  intro d hd F T A B C hF hT hA hB hC hFR hTR hpos
  rintro ⟨a, r, ha, hr, hrne, h1, h2, h3, h4, h5, h6, hl1, hl2, hl3, he, ho, heo⟩
  obtain ⟨z, hzne, hz⟩ := hpos
  have hP := hF.add hT
  have hh : 1 ≤ z.length := List.length_pos_iff.mpr hzne
  have hPh : ∀ i j, 0 < ((F + T) ^ z.length) i j := fun i j =>
    lt_of_lt_of_le (hz i j) (prod_le_pow hF hT z i j)
  -- Perron vectors of `P = F + T`
  obtain ⟨ρ, hρ, x, hx, hPx⟩ := exists_perron hd hP hh hPh
  obtain ⟨ρ', hρ', ℓ, hℓ, hPℓ⟩ := exists_perron hd hP.transpose hh (fun i j => by
    rw [← Matrix.transpose_pow]
    exact hPh j i)
  rw [Matrix.mulVec_transpose] at hPℓ
  have hγ : 0 < ℓ ⬝ᵥ x := dotProduct_pos (fun i => (hℓ i).le)
    (fun h0 => (hℓ ⟨0, hd⟩).ne' (congrFun h0 _)) hx
  have hρρ : ρ' = ρ := by
    have e := Matrix.dotProduct_mulVec ℓ (F + T) x
    rw [hPx, hPℓ, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul] at e
    exact (mul_right_cancel₀ hγ.ne' e).symm
  rw [hρρ] at hPℓ
  -- exact carries and the common ternary eigenvalue
  obtain ⟨hAF, hBF, hCF, hAT, hBT, hCT⟩ := carries_exact hℓ hx hPx hPℓ h1 h2 h3 h4 h5 h6
  obtain ⟨τ, hX⟩ := tMat_eigen hd hF hT hFR hTR hz hAF hBF hCF hAT hBT hCT hρ hx hPx
  have hXA : A *ᵥ x = τ • x := by simpa [tMat] using hX 0 (by norm_num)
  have hXB : B *ᵥ x = τ • x := by simpa [tMat] using hX 1 (by norm_num)
  have hXC : C *ᵥ x = τ • x := by simpa [tMat] using hX 2 (by norm_num)
  have hTa := posRow_mulVec_pos hT hTR ha
  have hτ : 0 < τ := by
    have hAx := (hA.mulVec_nonneg fun i => (hx i).le) ⟨0, hd⟩
    rw [hXA, Pi.smul_apply, smul_eq_mul] at hAx
    have hτ0 : 0 ≤ τ := nonneg_of_mul_nonneg_left hAx (hx ⟨0, hd⟩)
    refine lt_of_le_of_ne hτ0 fun hτe => ?_
    have hA0 : A = 0 := eq_zero_of_bil_nonpos hA hℓ hx (by
      rw [hXA, ← hτe, zero_smul, dotProduct_zero])
    have h0 := hl1 ⟨0, hd⟩
    rw [hA0, Matrix.zero_mulVec, Pi.zero_apply] at h0
    linarith [hTa ⟨0, hd⟩]
  -- the left Perron vector is a left eigenvector of `X = A + B + C`
  have hXP : (A + B + C) * (F + T) = (F + T) * (A + B + C) := by
    simp only [Matrix.mul_add, Matrix.add_mul]
    rw [hAF, hBF, hCF, hAT, hBT, hCT]
    abel
  obtain ⟨s, hs⟩ := left_perron_unique hd hPh hℓ hPℓ (y := ℓ ᵥ* (A + B + C)) (by
    rw [Matrix.vecMul_vecMul, hXP, ← Matrix.vecMul_vecMul, hPℓ, Matrix.smul_vecMul])
  have hs3 : s = 3 * τ := by
    have e := Matrix.dotProduct_mulVec ℓ (A + B + C) x
    rw [hs, Matrix.add_mulVec, Matrix.add_mulVec, hXA, hXB, hXC, smul_dotProduct,
      smul_eq_mul] at e
    simp only [dotProduct_add, dotProduct_smul, smul_eq_mul] at e
    exact mul_right_cancel₀ hγ.ne' (by linarith)
  rw [hs3] at hs
  have hrig := rigid hAF hBF hCF hAT hBT hCT hτ hPℓ hX hs
  set lam := ρ / 2 with hlam
  have hlam0 : 0 < lam := by positivity
  have hrig' : ∀ n, 1 ≤ n → ℓ ⬝ᵥ st F T x n = lam ^ Nat.log 2 n * (ℓ ⬝ᵥ x) := by
    intro n hn
    have hlo := Nat.pow_log_le_self 2 (show n ≠ 0 by omega)
    have hhi := Nat.lt_pow_succ_log_self (b := 2) (by norm_num) n
    rw [pow_succ] at hhi
    have := hrig (Nat.log 2 n) (n - 2 ^ Nat.log 2 n) (by omega)
    rwa [Nat.add_sub_cancel' hlo] at this
  -- the averaged descent identity `ρ α = α + τ α + β`
  have hα : 0 < r ⬝ᵥ x := dotProduct_pos hr hrne hx
  have heo' : ∀ i, 0 ≤ ((r ᵥ* F - r) + (r ᵥ* T - r ᵥ* C)) i := fun i => by
    rw [Pi.add_apply]; exact add_nonneg (he i) (ho i)
  have hβ := dotProduct_pos heo' heo hx
  have hid : ρ * (r ⬝ᵥ x) = r ⬝ᵥ x + τ * (r ⬝ᵥ x) +
      ((r ᵥ* F - r) + (r ᵥ* T - r ᵥ* C)) ⬝ᵥ x := by
    have e := Matrix.dotProduct_mulVec r (F + T) x
    rw [hPx, dotProduct_smul, smul_eq_mul] at e
    have hsplit : r ᵥ* (F + T) = r + r ᵥ* C + ((r ᵥ* F - r) + (r ᵥ* T - r ᵥ* C)) := by
      rw [Matrix.vecMul_add]
      abel
    rw [e, hsplit, add_dotProduct, add_dotProduct, ← Matrix.dotProduct_mulVec, hXC,
      dotProduct_smul, smul_eq_mul]
  have hgap : 1 + τ < ρ := by
    have : 0 < (ρ - 1 - τ) * (r ⬝ᵥ x) := by nlinarith
    have := (mul_pos_iff_of_pos_right hα).mp this
    linarith
  -- `τ ≤ λ`: the all-odd comparison `r T^K ≥ r C^K`
  have hrow : ∀ K j, (r ᵥ* C ^ K) j ≤ (r ᵥ* T ^ K) j := by
    have hCTc : Commute C T := hCT
    intro K
    induction K with
    | zero => intro j; simp
    | succ K ih =>
      intro j
      have hrTC : ∀ j, (r ᵥ* C) j ≤ (r ᵥ* T) j := fun j => by
        have := ho j
        simp only [Pi.sub_apply] at this
        linarith
      calc (r ᵥ* C ^ (K + 1)) j = ((r ᵥ* C ^ K) ᵥ* C) j := by
            rw [pow_succ, Matrix.vecMul_vecMul]
        _ ≤ ((r ᵥ* T ^ K) ᵥ* C) j := hC.vecMul_mono ih j
        _ = ((r ᵥ* C) ᵥ* T ^ K) j := by
            rw [Matrix.vecMul_vecMul, Matrix.vecMul_vecMul, (hCTc.pow_right K).eq]
        _ ≤ ((r ᵥ* T) ᵥ* T ^ K) j := (hT.pow K).vecMul_mono hrTC j
        _ = (r ᵥ* T ^ (K + 1)) j := by rw [Matrix.vecMul_vecMul, ← pow_succ']
  obtain ⟨R, hR0, hR⟩ := exists_le_smul hr hℓ
  have hτlam : τ ≤ lam := by
    refine le_of_pow_bound hlam0 hα (Θ := R * (ℓ ⬝ᵥ x)) fun K => ?_
    have e1 : (r ᵥ* C ^ K) ⬝ᵥ x = τ ^ K * (r ⬝ᵥ x) := by
      rw [← Matrix.dotProduct_mulVec, pow_mulVec_eigen hXC, dotProduct_smul, smul_eq_mul]
    have e2 : (r ᵥ* T ^ K) ⬝ᵥ x ≤ R * (lam ^ K * (ℓ ⬝ᵥ x)) := by
      rw [← Matrix.dotProduct_mulVec, ← st_all_ones F T x K]
      have hn : 1 ≤ 2 ^ K + (2 ^ K - 1) := by have := Nat.one_le_two_pow (n := K); omega
      have hlog := hrig K (2 ^ K - 1) (by have := Nat.one_le_two_pow (n := K); omega)
      rw [← hlog]
      have hst := st_nonneg hF hT (fun i => (hx i).le) (2 ^ K + (2 ^ K - 1))
      calc r ⬝ᵥ st F T x (2 ^ K + (2 ^ K - 1))
          ≤ (R • ℓ) ⬝ᵥ st F T x (2 ^ K + (2 ^ K - 1)) :=
            dotProduct_mono_left (fun i => by simpa using hR i) hst
        _ = R * (ℓ ⬝ᵥ st F T x (2 ^ K + (2 ^ K - 1))) := by
            rw [smul_dotProduct, smul_eq_mul]
    have e3 := dotProduct_mono_left (hrow K) (fun i => (hx i).le)
    rw [e1] at e3
    nlinarith
  -- `C^K a` against the binary state of `2·3^K - 1`
  obtain ⟨θ, hθ, hθa⟩ := exists_smul_le hd ha hx
  obtain ⟨Θ, hΘ0, hΘa⟩ := exists_le_smul (fun i => (ha i).le) hx
  have hgrowth : ∀ K, θ * lam ^ Nat.log 2 (2 * 3 ^ K - 1) ≤ Θ * τ ^ K := by
    intro K
    have hn : 1 ≤ 2 * 3 ^ K - 1 := by have := Nat.one_le_pow K 3 (by norm_num); omega
    have lo : θ * (lam ^ Nat.log 2 (2 * 3 ^ K - 1) * (ℓ ⬝ᵥ x)) ≤
        ℓ ⬝ᵥ st F T a (2 * 3 ^ K - 1) := by
      rw [← hrig' _ hn, ← smul_eq_mul, ← dotProduct_smul, ← st_smul]
      exact dotProduct_mono_right (fun i => (hℓ i).le)
        (st_mono hF hT (fun i => by simpa using hθa i) _)
    have mid : ℓ ⬝ᵥ st F T a (2 * 3 ^ K - 1) ≤ ℓ ⬝ᵥ (C ^ K *ᵥ a) :=
      dotProduct_mono_right (fun i => (hℓ i).le)
        (st_le_pow_C hF hT hC hAF hBF hCF hAT hBT hCT hl1 hl2 hl3 K)
    have hi : ℓ ⬝ᵥ (C ^ K *ᵥ a) ≤ Θ * (τ ^ K * (ℓ ⬝ᵥ x)) := by
      calc ℓ ⬝ᵥ (C ^ K *ᵥ a) ≤ ℓ ⬝ᵥ (C ^ K *ᵥ (Θ • x)) :=
            dotProduct_mono_right (fun i => (hℓ i).le)
              ((hC.pow K).mulVec_mono fun i => by simpa using hΘa i)
        _ = Θ * (τ ^ K * (ℓ ⬝ᵥ x)) := by
            rw [Matrix.mulVec_smul, pow_mulVec_eigen hXC, dotProduct_smul, dotProduct_smul,
              smul_eq_mul, smul_eq_mul]
    have := lo.trans (mid.trans hi)
    have : (θ * lam ^ Nat.log 2 (2 * 3 ^ K - 1)) * (ℓ ⬝ᵥ x) ≤ (Θ * τ ^ K) * (ℓ ⬝ᵥ x) := by
      linarith
    exact le_of_mul_le_mul_right this hγ
  rcases le_or_gt lam 1 with hl | hl
  · -- `λ ≤ 1`: then `λ² ≤ τ`, against `1 + τ < 2λ`
    have hsq : lam ^ 2 ≤ τ := by
      refine le_of_pow_bound hτ hθ (Θ := Θ) fun K => ?_
      have hL := (log_bounds K).1
      calc θ * (lam ^ 2) ^ K = θ * lam ^ (2 * K) := by rw [← pow_mul]
        _ ≤ θ * lam ^ Nat.log 2 (2 * 3 ^ K - 1) :=
            mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hlam0.le hl hL) hθ.le
        _ ≤ Θ * τ ^ K := hgrowth K
    have : ρ = 2 * lam := by rw [hlam]; ring
    nlinarith
  · -- `λ > 1`: then `λ³ ≤ τ² ≤ λ²`
    have hcube : lam ^ 3 ≤ τ ^ 2 := by
      refine le_of_pow_bound (by positivity) hθ (Θ := Θ) fun j => ?_
      have hL := (log_bounds (2 * j)).2 (even_two_mul j)
      rw [show 2 * j / 2 = j by omega] at hL
      calc θ * (lam ^ 3) ^ j = θ * lam ^ (3 * j) := by rw [← pow_mul]
        _ ≤ θ * lam ^ Nat.log 2 (2 * 3 ^ (2 * j) - 1) :=
            mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hl.le hL) hθ.le
        _ ≤ Θ * τ ^ (2 * j) := hgrowth (2 * j)
        _ = Θ * (τ ^ 2) ^ j := by rw [← pow_mul]
    have hτ2 : τ ^ 2 ≤ lam ^ 2 := pow_le_pow_left₀ hτ.le hτlam 2
    have : lam ^ 3 ≤ lam ^ 2 := hcube.trans hτ2
    have : lam ^ 2 * lam ≤ lam ^ 2 * 1 := by nlinarith
    have := le_of_mul_le_mul_left this (by positivity)
    linarith

end Collatz.L5363
