/-
Collatz/G2Divergence/L800_ImageQuotientResidueCover/Proof.lean -- proof of
claim L800.

Wiki claim: wiki/theory/g2_divergence/L800_image_quotient_residue_cover (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Setup: invertibility makes `I` injective (`injective_of_Delta_ne`);
  the hypotheses are unpacked as `Hyp.Delta_ne`, `Hyp.surjective`,
  `Hyp.unit`, `Hyp.γ_dvd` and the `AnchorHyp` accessors.
* The content-index identity (1), in the direction the proof uses: the
  index of `B Z^r` is `|Delta|` (`index_pivotImage`,
  `Submodule.natAbs_det_equiv`); `L` has finite index, hence rank `r`, and
  a basis of `L` has determinant `± [Z^r : L]`
  (`AddSubgroup.index_eq_natAbs_det`). Its vectors are images under `A`,
  so the multilinear expansion of `det` over columns (`minorGcd_dvd_det`,
  the divisibility half of Cauchy--Binet) gives `g ∣ [Z^r : L]`
  (`minorGcd_dvd_index`).
* Equation (2) (`Hyp.key`): the kernel of `psi` has index `d` in `L`, so
  `[ker psi : B Z^r] * d * [Z^r : L] = |Delta|`; with `gamma ∣ g ∣ [Z^r : L]`
  this makes `gamma d ∣ Delta` and `kappa` a multiple of
  `[ker psi : B Z^r]`, which kills `ker psi`
  (`AddSubgroup.nsmul_relIndex_mem`). For a free vector of `K`, the
  combination `sum_j x_j A_j` lies in `L` with class in `ker psi`
  (`Hyp.key_free`).
* Cramer's rule over ℚ (`pivotSolve_cast`, `cramer_col`): each coordinate
  of `B^(-1) A_j` is an r-column minor over `Delta`, at most `D / |Delta|`
  (`abs_pivotSolve_col_le`).
* The general lift (`liftQ`, `liftLin`): a ℚ-linear map from `Q^J` into
  `ker_Q A` (`liftQ_mem`) whose range is all of `ker_Q A`, the free
  projection being injective on the kernel (`ker_le_range`); a family
  spanning `Q^J` lifts to a spanning family (`span_lift`). Equation (2)
  gives integrality (`Hyp.familyLift_integral`) and `kappa gamma d =
  |Delta|` turns the Cramer bound into (3) (`Hyp.familyLift_height`).
* Rounding (`AnchorHyp.exists_rep`): the `m` independent anchor vectors
  span `Q^J_0` (`AnchorHyp.span`); a representative supported at `j_0`
  (the unit hypothesis) is written over them and its coefficients
  rounded (`abs_sub_round`), giving a representative of every residue
  with infinity norm at most `R`.
* The free family (`freeFamily_congr`, `freeFamily_abs_le`,
  `freeFamily_sum_le`, `freeFamily_span`, `card_family`): every member
  lies in `K`, has infinity norm at most `U` and 1-norm at most `S`, the
  family spans `Q^J` (the embedded anchor basis spans the anchor
  coordinates, `e_j - y_j` supplies each other unit vector), and it has
  `|J| = n - r` members.
* `residueCover_holds` assembles these; `numeric_bound` (with
  `add_two_le_two_pow`) gives `U ≤ 2^(r/2)`, `S ≤ (r + 2) 2^(r/2)` and
  height `≤ (r + 2) 2^((7/2) r) ≤ 2^((9/2) r)` (`numericCase_holds`);
  `claim` assembles the three parts.
-/
import Collatz.G2Divergence.L800_ImageQuotientResidueCover.Statement

namespace Collatz.L800

open Matrix

/-! Setup: the hypotheses unpacked -/

section Setup

variable {r n d : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
  {psi : ImageQuot A I →+ ZMod d} {j₀ : Fin n} {γ : ℕ}

theorem mem_freeCols {k : Fin n} : k ∈ freeCols I ↔ ∀ i, I i ≠ k := by
  simp [freeCols]

theorem injective_of_Delta_ne (hΔ : Delta A I ≠ 0) : Function.Injective I := by
  intro a b hab
  by_contra hne
  exact hΔ (det_zero_of_column_eq hne fun k => by simp [pivot, hab])

theorem Hyp.Delta_ne (H : Hyp A I psi j₀ γ) : Delta A I ≠ 0 := H.2.2.1

theorem Hyp.injective (H : Hyp A I psi j₀ γ) : Function.Injective I :=
  injective_of_Delta_ne H.Delta_ne

theorem Hyp.d_pos (H : Hyp A I psi j₀ γ) : 0 < d := H.2.2.2.1

theorem Hyp.surjective (H : Hyp A I psi j₀ γ) : Function.Surjective psi := H.2.2.2.2.1

theorem Hyp.free_j₀ (H : Hyp A I psi j₀ γ) : j₀ ∈ freeCols I := H.2.2.2.2.2.1

theorem Hyp.unit (H : Hyp A I psi j₀ γ) : IsUnit (psi (colClass A I j₀)) := H.2.2.2.2.2.2.1

theorem Hyp.γ_pos (H : Hyp A I psi j₀ γ) : 0 < γ := H.2.2.2.2.2.2.2.1

theorem Hyp.γ_dvd (H : Hyp A I psi j₀ γ) : (γ : ℤ) ∣ minorGcd A := H.2.2.2.2.2.2.2.2

end Setup

/-! The integer pivot map and the index of the column image -/

section Index

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}

/-- The integer pivot map `B` is injective. -/
theorem mulVec_injective (hΔ : Delta A I ≠ 0) :
    Function.Injective (pivot A I).mulVecLin := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro w hw
  have : adjugate (pivot A I) *ᵥ ((pivot A I) *ᵥ w) = 0 := by
    simp only [mulVecLin_apply] at hw
    rw [hw, mulVec_zero]
  rw [mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec] at this
  funext i
  have := congrFun this i
  simp only [Pi.smul_apply, smul_eq_mul, Pi.zero_apply, mul_eq_zero] at this
  exact this.resolve_left hΔ

/-- The index of `B Z^r` is `|Delta|`. -/
theorem index_pivotImage (hΔ : Delta A I ≠ 0) :
    (pivotImage A I).index = (Delta A I).natAbs := by
  set N : Submodule ℤ (Fin r → ℤ) := LinearMap.range (pivot A I).mulVecLin with hN
  let e : (Fin r → ℤ) ≃ₗ[ℤ] N := LinearEquiv.ofInjective _ (mulVec_injective hΔ)
  have := Submodule.natAbs_det_equiv N e
  have hidx : (pivotImage A I).index = Nat.card ((Fin r → ℤ) ⧸ N) := rfl
  rw [hidx, ← this]
  have hmap : N.subtype ∘ₗ AddMonoidHom.toIntLinearMap (e : (Fin r → ℤ) →+ N) =
      Matrix.toLin' (pivot A I) := by
    ext w : 1
    rfl
  rw [hmap, LinearMap.det_toLin']
  rfl

theorem pivotImage_le : pivotImage A I ≤ colImage A := by
  rintro _ ⟨w, rfl⟩
  refine ⟨fun k => ∑ i, if I i = k then w i else 0, ?_⟩
  funext a
  simp only [mulVecLin_apply, mulVec, dotProduct, pivot, submatrix_apply, id, Finset.mul_sum,
    mul_ite, mul_zero]
  rw [Finset.sum_comm]
  simp

/-- The gcd of the maximal minors divides the determinant of any `r`
vectors of the column image: the multilinear expansion of `det` over
columns. -/
theorem minorGcd_dvd_det (x : Fin r → Fin n → ℤ) :
    minorGcd A ∣ (Matrix.of fun k => A *ᵥ x k).det := by
  have hrow : (fun k => A *ᵥ x k) = fun k => ∑ j, x k j • col A j := by
    funext k i
    simp [mulVec, dotProduct, col, Finset.sum_apply, mul_comm]
  have hexp : (Matrix.of fun k => A *ᵥ x k).det =
      ∑ f : Fin r → Fin n, (∏ k, x k (f k)) * (Matrix.of fun k => col A (f k)).det := by
    show Matrix.detRowAlternating (fun k => A *ᵥ x k) = _
    rw [hrow]
    have h1 := (detRowAlternating : (Fin r → ℤ) [⋀^Fin r]→ₗ[ℤ] ℤ).toMultilinearMap.map_sum
      (fun k j => x k j • col A j)
    simp only [AlternatingMap.coe_multilinearMap] at h1
    rw [h1]
    refine Finset.sum_congr rfl fun f _ => ?_
    have h2 := (detRowAlternating : (Fin r → ℤ) [⋀^Fin r]→ₗ[ℤ] ℤ).toMultilinearMap.map_smul_univ
      (fun k => x k (f k)) (fun k => col A (f k))
    simp only [AlternatingMap.coe_multilinearMap] at h2
    rw [h2, smul_eq_mul]
    rfl
  rw [hexp]
  refine Finset.dvd_sum fun f _ => Dvd.dvd.mul_left ?_ _
  have : (Matrix.of fun k => col A (f k)) = (A.submatrix id f).transpose := by
    ext k i
    rfl
  rw [this, det_transpose]
  exact Finset.gcd_dvd (Finset.mem_univ f)

theorem colImage_finiteIndex (hΔ : Delta A I ≠ 0) : (colImage A).FiniteIndex := by
  have : (pivotImage A I).FiniteIndex :=
    ⟨by rw [index_pivotImage hΔ]; exact Int.natAbs_ne_zero.mpr hΔ⟩
  exact AddSubgroup.finiteIndex_of_le (pivotImage_le (I := I))

/-- The content-index inequality of (1): `g` divides `[Z^r : L]`. A basis of
`L` has determinant `± [Z^r : L]`, and its vectors are images under `A`. -/
theorem minorGcd_dvd_index (hΔ : Delta A I ≠ 0) : minorGcd A ∣ ((colImage A).index : ℤ) := by
  have := colImage_finiteIndex hΔ
  have hrank : Module.finrank ℤ (colImage A) = r := by
    rw [AddSubgroup.finrank_eq_of_finiteIndex]
    simp
  let bL := Module.finBasisOfFinrankEq ℤ (colImage A) hrank
  rw [AddSubgroup.index_eq_natAbs_det (Pi.basisFun ℤ (Fin r)) (colImage A) bL,
    Pi.basisFun_det_apply]
  have hmem : ∀ k, ∃ x : Fin n → ℤ, A *ᵥ x = (bL k : Fin r → ℤ) := fun k => (bL k).2
  choose x hx using hmem
  have : (Matrix.of fun k => (bL k : Fin r → ℤ)) = Matrix.of fun k => A *ᵥ x k := by
    ext k i
    simp [hx]
  rw [this, Int.natCast_natAbs]
  exact (dvd_abs _ _).mpr (minorGcd_dvd_det x)

end Index

/-! Equation (2): `kappa` kills the kernel of `psi` -/

section Kernel

variable {r n d : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
  {psi : ImageQuot A I →+ ZMod d} {j₀ : Fin n} {γ : ℕ}

/-- The index count `[L : B Z^r] = |Delta| / [Z^r : L]` with `g ∣ [Z^r : L]`
makes `kappa` an integer and a multiple of `|ker psi|`, so it kills
`ker psi`. -/
theorem Hyp.key (H : Hyp A I psi j₀ γ) :
    ((γ * d : ℕ) : ℤ) ∣ Delta A I ∧
      ∀ z : colImage A, psi (QuotientAddGroup.mk z) = 0 →
        ((kappa A I γ d : ℕ) : ℤ) • (z : Fin r → ℤ) ∈ pivotImage A I := by
  set N' := (pivotImage A I).addSubgroupOf (colImage A) with hN'
  set K := (psi.comp (QuotientAddGroup.mk' N')).ker with hK
  have hle : N' ≤ K := fun z hz => by
    simp [hK, (QuotientAddGroup.eq_zero_iff z).mpr hz]
  have hsurj : Function.Surjective (psi.comp (QuotientAddGroup.mk' N')) :=
    H.surjective.comp (QuotientAddGroup.mk'_surjective N')
  have hKi : K.index = d := by
    rw [hK, AddSubgroup.index_ker, AddMonoidHom.range_eq_top.mpr hsurj, AddSubgroup.card_top,
      Nat.card_zmod]
  have h1 := AddSubgroup.relIndex_mul_index hle
  have h2 := AddSubgroup.relIndex_mul_index (pivotImage_le (A := A) (I := I))
  have h3 : N'.index = (pivotImage A I).relIndex (colImage A) := rfl
  rw [index_pivotImage H.Delta_ne] at h2
  rw [hKi, h3] at h1
  set k := N'.relIndex K with hk
  set e := (colImage A).index with he
  have hΔk : k * d * e = (Delta A I).natAbs := by rw [h1, h2]
  obtain ⟨c, hc⟩ : γ ∣ e := by
    have := H.γ_dvd.trans (minorGcd_dvd_index H.Delta_ne)
    exact_mod_cast this
  have hγd : 0 < γ * d := Nat.mul_pos H.γ_pos H.d_pos
  have hκ : kappa A I γ d = k * c := by
    unfold kappa
    rw [← hΔk, hc, show k * d * (γ * c) = (γ * d) * (k * c) by ring]
    exact Nat.mul_div_cancel_left _ hγd
  refine ⟨?_, fun z hz => ?_⟩
  · rw [Int.natCast_dvd]
    exact ⟨k * c, by rw [← hΔk, hc]; ring⟩
  · have hzK : z ∈ K := by simpa [hK] using hz
    have hm := AddSubgroup.nsmul_relIndex_mem N' hzK
    rw [← hk] at hm
    have hm2 : (k * c) • z ∈ N' := by
      rw [show (k * c) • z = c • (k • z) by rw [smul_smul, mul_comm]]
      exact N'.nsmul_mem hm c
    rw [hκ]
    rw [hN', AddSubgroup.mem_addSubgroupOf] at hm2
    simpa [natCast_zsmul] using hm2

end Kernel

/-! The rational pivot inverse and Cramer's rule -/

section Pivot

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}

/-- The rational pivot matrix. -/
abbrev pivotQ (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) : Matrix (Fin r) (Fin r) ℚ :=
  (pivot A I).map (Int.cast : ℤ → ℚ)

theorem detQ_ne (hΔ : Delta A I ≠ 0) : (pivotQ A I).det ≠ 0 := by
  have : (pivotQ A I).det = ((Delta A I : ℤ) : ℚ) := by
    exact ((Int.castRingHom ℚ).map_det (pivot A I)).symm
  rw [this]
  exact_mod_cast hΔ

theorem mulVec_pivotSolve (hΔ : Delta A I ≠ 0) (c : Fin r → ℚ) :
    pivotQ A I *ᵥ pivotSolve A I c = c := by
  rw [pivotSolve, mulVec_mulVec, mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr (detQ_ne hΔ)),
    one_mulVec]

theorem pivotSolve_mulVec (hΔ : Delta A I ≠ 0) (y : Fin r → ℚ) :
    pivotSolve A I (pivotQ A I *ᵥ y) = y := by
  rw [pivotSolve, mulVec_mulVec, nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr (detQ_ne hΔ)),
    one_mulVec]

theorem pivotSolve_apply (c : Fin r → ℚ) (i : Fin r) :
    pivotSolve A I c i = ∑ a, (pivotQ A I)⁻¹ i a * c a := rfl

/-- `B^(-1)` applied to a combination of columns, coordinatewise. -/
theorem pivotSolve_sum {ι : Type*} [Fintype ι] (y : ι → ℚ) (g : ι → Fin n) (i : Fin r) :
    pivotSolve A I (fun i' => ∑ j, y j * A i' (g j)) i =
      ∑ j, y j * pivotSolve A I (fun i' => (A i' (g j) : ℚ)) i := by
  simp only [pivotSolve_apply, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun a _ => ?_
  ring

/-- Cramer's rule over ℚ: `B^(-1) c = cramer B c / Delta`. -/
theorem pivotSolve_cast (hΔ : Delta A I ≠ 0) (c : Fin r → ℤ) (i : Fin r) :
    pivotSolve A I (fun i' => (c i' : ℚ)) i = (cramer (pivot A I) c i : ℚ) / Delta A I := by
  have hc : pivotQ A I *ᵥ (fun i' => (cramer (pivot A I) c i' : ℚ)) =
      (Delta A I : ℚ) • fun i' => (c i' : ℚ) := by
    funext a
    have := congrFun (mulVec_cramer (pivot A I) c) a
    have h2 := congrArg (Int.cast : ℤ → ℚ) this
    simp only [mulVec, dotProduct, Int.cast_sum, Int.cast_mul, Pi.smul_apply, smul_eq_mul]
      at h2
    simp only [mulVec, dotProduct, map_apply, Pi.smul_apply, smul_eq_mul, Delta]
    rw [← h2]
  have := congrArg (pivotSolve A I) hc
  rw [pivotSolve_mulVec hΔ] at this
  have hD : (Delta A I : ℚ) ≠ 0 := by exact_mod_cast hΔ
  have h3 := congrFun this i
  have hlin : pivotSolve A I ((Delta A I : ℚ) • fun i' => (c i' : ℚ)) i =
      (Delta A I : ℚ) * pivotSolve A I (fun i' => (c i' : ℚ)) i := by
    rw [pivotSolve, mulVec_smul]
    rfl
  rw [hlin] at h3
  rw [h3]
  field_simp

/-- A Cramer numerator for a column of `A` is an r-column minor of `A`. -/
theorem cramer_col (i : Fin r) (j : Fin n) :
    cramer (pivot A I) (col A j) i = (A.submatrix id (Function.update I i j)).det := by
  rw [cramer_apply]
  congr 1
  ext a b
  by_cases hb : b = i
  · subst hb
    simp [col]
  · simp [hb, pivot]

theorem minor_le_maxMinor (f : Fin r → Fin n) :
    (A.submatrix id f).det.natAbs ≤ maxMinor A :=
  Finset.le_sup (f := fun f : Fin r → Fin n => (A.submatrix id f).det.natAbs)
    (Finset.mem_univ f)

/-- Cramer bound: every coordinate of `B^(-1) A_j` is at most `D / |Delta|`. -/
theorem abs_pivotSolve_col_le (hΔ : Delta A I ≠ 0) (j : Fin n) (i : Fin r) :
    |pivotSolve A I (fun i' => (A i' j : ℚ)) i| ≤ (maxMinor A : ℚ) / |(Delta A I : ℚ)| := by
  have := pivotSolve_cast hΔ (col A j) i
  simp only [col] at this
  rw [this, cramer_col, abs_div]
  gcongr
  have h1 := minor_le_maxMinor (A := A) (Function.update I i j)
  rw [← Int.cast_abs]
  exact_mod_cast (Int.natCast_natAbs _ ▸ (by exact_mod_cast h1 :
    ((A.submatrix id (Function.update I i j)).det.natAbs : ℤ) ≤ maxMinor A))

end Pivot

/-! The general lift: a linear map onto the rational kernel -/

section Lift

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n} {h : ℤ}

/-- Every column is a pivot column `I i` or a free column. -/
theorem cover (k : Fin n) : (∃ i, I i = k) ∨ k ∈ freeCols I := by
  by_cases hk : ∃ i, I i = k
  · exact Or.inl hk
  · simp only [not_exists] at hk
    exact Or.inr (mem_freeCols.mpr hk)

/-- A sum over all columns splits into the pivot and the free columns. -/
theorem sum_split {M : Type*} [AddCommMonoid M] (hI : Function.Injective I) (f : Fin n → M) :
    ∑ k, f k = ∑ i, f (I i) + ∑ j : freeCols I, f j := by
  rw [Finset.sum_coe_sort (freeCols I) f]
  have himg := Finset.sum_image (s := Finset.univ) (g := I) (f := f)
    (fun a _ b _ hab => hI hab)
  rw [← himg, ← Finset.sum_union]
  · congr 1
    ext k
    simp only [Finset.mem_univ, Finset.mem_union, Finset.mem_image, true_and, true_iff]
    rcases cover (I := I) k with hk | hk
    · exact Or.inl hk
    · exact Or.inr hk
  · refine Finset.disjoint_left.mpr fun k hk hk' => ?_
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hk
    exact mem_freeCols.mp hk' a rfl

/-- The lift of a rational free vector `y`: free part `h y`, pivot part
`-h B^(-1) sum_j y_j A_j`. -/
noncomputable def liftQ (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (h : ℤ)
    (y : freeCols I → ℚ) : Fin n → ℚ :=
  Function.extend I (fun i => -(h : ℚ) * pivotSolve A I (fun i' => ∑ j, y j * A i' j) i)
    (fun k => if hk : k ∈ freeCols I then (h : ℚ) * y ⟨k, hk⟩ else 0)

theorem familyLift_eq_liftQ (x : freeCols I → ℤ) :
    familyLift A I h x = liftQ A I h (fun j => (x j : ℚ)) := rfl

theorem liftQ_pivot' (hI : Function.Injective I) (y : freeCols I → ℚ) (i : Fin r) :
    liftQ A I h y (I i) = -(h : ℚ) * pivotSolve A I (fun i' => ∑ j, y j * A i' j) i := by
  rw [liftQ, hI.extend_apply]

theorem liftQ_pivot (hI : Function.Injective I) (y : freeCols I → ℚ) (i : Fin r) :
    liftQ A I h y (I i) =
      -(h : ℚ) * ∑ j, y j * pivotSolve A I (fun i' => (A i' j : ℚ)) i := by
  rw [liftQ_pivot' hI, pivotSolve_sum (g := Subtype.val)]

theorem not_mem_range_of_free {k : Fin n} (hk : k ∈ freeCols I) : ¬∃ a, I a = k := by
  rintro ⟨a, rfl⟩
  exact mem_freeCols.mp hk a rfl

theorem liftQ_free (y : freeCols I → ℚ) {k : Fin n} (hk : k ∈ freeCols I) :
    liftQ A I h y k = (h : ℚ) * y ⟨k, hk⟩ := by
  rw [liftQ, Function.extend_apply' _ _ _ (not_mem_range_of_free hk)]
  simp only [hk, ↓reduceDIte]

theorem liftQ_free' (y : freeCols I → ℚ) (j : freeCols I) :
    liftQ A I h y j = (h : ℚ) * y j :=
  liftQ_free y j.2

/-- The lift as a ℚ-linear map. -/
noncomputable def liftLin (A : Matrix (Fin r) (Fin n) ℤ) (h : ℤ) (hI : Function.Injective I) :
    (freeCols I → ℚ) →ₗ[ℚ] (Fin n → ℚ) where
  toFun := liftQ A I h
  map_add' y y' := by
    funext k
    rcases cover (I := I) k with ⟨i, rfl⟩ | hk
    · simp only [Pi.add_apply, liftQ_pivot hI, add_mul, Finset.sum_add_distrib]
      ring
    · simp only [Pi.add_apply, liftQ_free _ hk]
      ring
  map_smul' c y := by
    funext k
    rcases cover (I := I) k with ⟨i, rfl⟩ | hk
    · simp only [Pi.smul_apply, smul_eq_mul, liftQ_pivot hI, RingHom.id_apply]
      rw [show ∑ j, c * y j * pivotSolve A I (fun i' => (A i' j : ℚ)) i =
          c * ∑ j, y j * pivotSolve A I (fun i' => (A i' j : ℚ)) i by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by ring]
      ring
    · simp only [Pi.smul_apply, smul_eq_mul, liftQ_free _ hk, RingHom.id_apply]
      ring

/-- Every lift lies in the rational kernel. -/
theorem liftQ_mem (hΔ : Delta A I ≠ 0) (y : freeCols I → ℚ) :
    liftQ A I h y ∈ kerQ A := by
  have hI := injective_of_Delta_ne hΔ
  rw [kerQ, LinearMap.mem_ker, mulVecLin_apply]
  funext a
  simp only [mulVec, dotProduct, map_apply, Pi.zero_apply]
  rw [sum_split hI (fun k => (A a k : ℚ) * liftQ A I h y k)]
  simp only [liftQ_free', liftQ_pivot' hI]
  have hc := congrFun (mulVec_pivotSolve hΔ (fun i' => ∑ j : freeCols I, y j * (A i' j : ℚ))) a
  simp only [mulVec, dotProduct, map_apply, pivot, submatrix_apply, id] at hc
  have e1 : ∑ i, (A a (I i) : ℚ) *
      (-(h : ℚ) * pivotSolve A I (fun i' => ∑ j : freeCols I, y j * (A i' j : ℚ)) i) =
      -(h : ℚ) * ∑ i, (A a (I i) : ℚ) *
        pivotSolve A I (fun i' => ∑ j : freeCols I, y j * (A i' j : ℚ)) i := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  have e2 : ∑ j : freeCols I, (A a j : ℚ) * ((h : ℚ) * y j) =
      (h : ℚ) * ∑ j : freeCols I, y j * (A a j : ℚ) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [e1, e2, hc]
  ring

/-- The kernel is the range of the lift: projection onto the free
coordinates is injective on `ker_Q A`. -/
theorem ker_le_range (hΔ : Delta A I ≠ 0) (hh : h ≠ 0) :
    kerQ A ≤ LinearMap.range (liftLin A h (injective_of_Delta_ne hΔ)) := by
  have hI := injective_of_Delta_ne hΔ
  intro w hw
  have hh : (h : ℚ) ≠ 0 := by exact_mod_cast hh
  refine ⟨fun j => w j / h, ?_⟩
  show liftQ A I h (fun j => w j / h) = w
  set u := liftQ A I h (fun j => w j / h) - w with hu_def
  have hu : u ∈ kerQ A := Submodule.sub_mem _ (liftQ_mem hΔ _) hw
  have hfree : ∀ j : freeCols I, u j = 0 := by
    intro j
    simp only [hu_def, Pi.sub_apply, liftQ_free']
    field_simp
    ring
  have hB : pivotQ A I *ᵥ (fun i => u (I i)) = 0 := by
    funext a
    have := congrFun (LinearMap.mem_ker.mp hu) a
    simp only [mulVecLin_apply, mulVec, dotProduct, map_apply, Pi.zero_apply] at this
    rw [sum_split hI] at this
    simp only [hfree, mul_zero, Finset.sum_const_zero, add_zero] at this
    simpa [mulVec, dotProduct, pivot] using this
  have hz : (fun i => u (I i)) = 0 := by
    have := pivotSolve_mulVec hΔ (fun i => u (I i))
    rw [hB] at this
    rw [← this]
    simp [pivotSolve]
  have : u = 0 := by
    funext k
    rcases cover (I := I) k with ⟨i, rfl⟩ | hk
    · exact congrFun hz i
    · exact hfree ⟨k, hk⟩
  exact sub_eq_zero.mp this

theorem range_liftLin (hΔ : Delta A I ≠ 0) (hh : h ≠ 0) :
    LinearMap.range (liftLin A h (injective_of_Delta_ne hΔ)) = kerQ A := by
  refine le_antisymm ?_ (ker_le_range hΔ hh)
  rintro _ ⟨y, rfl⟩
  exact liftQ_mem hΔ y

/-- A family spanning `Q^J` lifts to a spanning family of `ker_Q A`. -/
theorem span_lift (hΔ : Delta A I ≠ 0) (hh : h ≠ 0) {ι : Type} (X : ι → freeCols I → ℤ)
    (hX : Submodule.span ℚ (Set.range fun a => fun j => (X a j : ℚ)) = ⊤) :
    Submodule.span ℚ (Set.range fun a => familyLift A I h (X a)) = kerQ A := by
  have : (Set.range fun a => familyLift A I h (X a)) =
      (liftLin A h (injective_of_Delta_ne hΔ)) ''
        (Set.range fun a => fun j => (X a j : ℚ)) := by
    rw [← Set.range_comp]
    rfl
  rw [this, Submodule.span_image, hX, Submodule.map_top, range_liftLin hΔ hh]

end Lift

/-! Integrality and heights of the lift of a congruent free vector -/

section Integral

variable {r n d : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
  {psi : ImageQuot A I →+ ZMod d} {j₀ : Fin n} {γ : ℕ}

/-- The column `A_j` as an element of `L`. -/
def colElt (A : Matrix (Fin r) (Fin n) ℤ) (j : Fin n) : colImage A :=
  ⟨col A j, ⟨Pi.single j 1, by
    funext i
    simp [col, mulVec_single]⟩⟩

theorem colClass_eq (j : Fin n) :
    colClass A I j = QuotientAddGroup.mk' _ (colElt A j) := rfl

/-- Equation (2) for a free vector of `K`: `kappa sum_j x_j A_j ∈ B Z^r`. -/
theorem Hyp.key_free (H : Hyp A I psi j₀ γ) (x : freeCols I → ℤ)
    (hx : ∑ j : freeCols I, psi (colClass A I j) * (x j : ZMod d) = 0) :
    ∃ w : Fin r → ℤ, pivot A I *ᵥ w =
      ((kappa A I γ d : ℕ) : ℤ) • fun i' => ∑ j : freeCols I, x j * A i' j := by
  set z : colImage A := ∑ j : freeCols I, x j • colElt A j with hz_def
  have hzc : (z : Fin r → ℤ) = fun i' => ∑ j : freeCols I, x j * A i' j := by
    funext i'
    simp [hz_def, colElt, col]
  have hpz : psi (QuotientAddGroup.mk z) = 0 := by
    show psi (QuotientAddGroup.mk' _ z) = 0
    rw [hz_def, map_sum, map_sum]
    simp only [map_zsmul, ← colClass_eq, zsmul_eq_mul]
    rw [← hx]
    exact Finset.sum_congr rfl fun j _ => mul_comm _ _
  obtain ⟨w, hw⟩ := H.key.2 z hpz
  exact ⟨w, by rw [← hzc]; exact hw⟩

/-- Equation (2) makes the lift of a congruent integer vector integral. -/
theorem Hyp.familyLift_integral (H : Hyp A I psi j₀ γ) (x : freeCols I → ℤ)
    (hx : ∑ j : freeCols I, psi (colClass A I j) * (x j : ZMod d) = 0) :
    IsIntegralVec (familyLift A I (kappa A I γ d) x) := by
  have hI := H.injective
  set h : ℤ := ((kappa A I γ d : ℕ) : ℤ) with hh_def
  set c : Fin r → ℤ := fun i' => ∑ j : freeCols I, x j * A i' j with hc_def
  obtain ⟨w, hw⟩ := H.key_free x hx
  have hs : ∀ i, (h : ℚ) * pivotSolve A I (fun i' => (c i' : ℚ)) i = w i := by
    have hBw : pivotQ A I *ᵥ (fun i => (w i : ℚ)) = (h : ℚ) • fun i' => (c i' : ℚ) := by
      funext a
      have := congrArg (Int.cast : ℤ → ℚ) (congrFun hw a)
      simp only [mulVec, dotProduct, Int.cast_sum, Int.cast_mul, Pi.smul_apply,
        smul_eq_mul] at this
      simp only [mulVec, dotProduct, map_apply, Pi.smul_apply, smul_eq_mul]
      rw [this, hh_def, hc_def]
      push_cast
      rfl
    have h2 := congrArg (pivotSolve A I) hBw
    rw [pivotSolve_mulVec H.Delta_ne] at h2
    intro i
    have h3 := congrFun h2 i
    rw [h3]
    unfold pivotSolve
    rw [mulVec_smul]
    rfl
  refine ⟨Function.extend I (fun i => -w i)
    (fun k => if hk : k ∈ freeCols I then h * x ⟨k, hk⟩ else 0), fun k => ?_⟩
  rcases cover (I := I) k with ⟨i, rfl⟩ | hk
  · rw [hI.extend_apply, familyLift_eq_liftQ, liftQ_pivot' hI]
    have : (fun i' => ∑ j : freeCols I, ((x j : ℤ) : ℚ) * (A i' j : ℚ)) =
        fun i' => (c i' : ℚ) := by
      funext i'
      simp [hc_def]
    rw [this]
    push_cast
    rw [← hs i]
    ring
  · rw [Function.extend_apply' _ _ _ (not_mem_range_of_free hk),
      familyLift_eq_liftQ, liftQ_free _ hk]
    simp only [hk, ↓reduceDIte]
    push_cast
    ring

/-- `kappa gamma d = |Delta|`, and `kappa > 0`. -/
theorem Hyp.kappa_mul (H : Hyp A I psi j₀ γ) :
    kappa A I γ d * (γ * d) = (Delta A I).natAbs := by
  have := H.key.1
  rw [Int.natCast_dvd] at this
  exact Nat.div_mul_cancel this

theorem Hyp.kappa_pos (H : Hyp A I psi j₀ γ) : 0 < kappa A I γ d := by
  rcases Nat.eq_zero_or_pos (kappa A I γ d) with h0 | h0
  · have := H.kappa_mul
    rw [h0, zero_mul] at this
    exact absurd (Int.natAbs_eq_zero.mp this.symm) H.Delta_ne
  · exact h0

/-- The height bound (3) for the lift, read in ℝ. -/
theorem Hyp.familyLift_height (H : Hyp A I psi j₀ γ) (x : freeCols I → ℤ) (U S : ℝ)
    (hU : ∀ j, |(x j : ℝ)| ≤ U) (hS : ∑ j, |(x j : ℝ)| ≤ S) (k : Fin n) :
    |((familyLift A I (kappa A I γ d) x k : ℚ) : ℝ)| ≤
      max ((kappa A I γ d : ℝ) * U) (S * maxMinor A / ((γ : ℝ) * d)) := by
  have hI := H.injective
  have hκ : (0 : ℝ) < kappa A I γ d := by exact_mod_cast H.kappa_pos
  have hγ : (0 : ℝ) < γ := by exact_mod_cast H.γ_pos
  have hd : (0 : ℝ) < d := by exact_mod_cast H.d_pos
  have hΔ : |((Delta A I : ℚ) : ℝ)| = (kappa A I γ d : ℝ) * ((γ : ℝ) * d) := by
    rw [show ((Delta A I : ℚ) : ℝ) = ((Delta A I : ℤ) : ℝ) by push_cast; rfl, ← Int.cast_abs,
      Int.abs_eq_natAbs, ← H.kappa_mul]
    push_cast
    ring
  rw [familyLift_eq_liftQ]
  rcases cover (I := I) k with ⟨i, rfl⟩ | hk
  · apply le_max_of_le_right
    simp only [liftQ_pivot hI]
    push_cast
    rw [abs_mul, abs_neg, abs_of_pos hκ]
    have h1 : |∑ j, (x j : ℝ) * ((pivotSolve A I (fun i' => (A i' j : ℚ)) i : ℚ) : ℝ)| ≤
        (∑ j, |(x j : ℝ)|) * ((maxMinor A : ℝ) / |((Delta A I : ℚ) : ℝ)|) := by
      rw [Finset.sum_mul]
      refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
      rw [abs_mul]
      refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
      have := abs_pivotSolve_col_le H.Delta_ne j i
      have h2 : ((|pivotSolve A I (fun i' => (A i' j : ℚ)) i| : ℚ) : ℝ) ≤
          (((maxMinor A : ℚ) / |(Delta A I : ℚ)| : ℚ) : ℝ) := by exact_mod_cast this
      push_cast at h2
      exact h2
    rw [hΔ] at h1
    calc (kappa A I γ d : ℝ) *
          |∑ j, (x j : ℝ) * ((pivotSolve A I (fun i' => (A i' j : ℚ)) i : ℚ) : ℝ)|
        ≤ (kappa A I γ d : ℝ) * ((∑ j, |(x j : ℝ)|) *
            ((maxMinor A : ℝ) / ((kappa A I γ d : ℝ) * ((γ : ℝ) * d)))) := by
          gcongr
      _ = (∑ j, |(x j : ℝ)|) * maxMinor A / ((γ : ℝ) * d) := by
          field_simp
      _ ≤ S * maxMinor A / ((γ : ℝ) * d) := by
          gcongr
  · apply le_max_of_le_left
    rw [liftQ_free _ hk]
    push_cast
    rw [abs_mul, abs_of_pos hκ]
    exact mul_le_mul_of_nonneg_left (hU _) hκ.le

end Integral

/-! Norms and residues -/

section Norms

theorem natAbs_le_supNorm {ι : Type} [Fintype ι] (x : ι → ℤ) (j : ι) :
    (x j).natAbs ≤ supNorm x :=
  Finset.le_sup (f := fun j => (x j).natAbs) (Finset.mem_univ j)

theorem abs_le_supNorm {ι : Type} [Fintype ι] (x : ι → ℤ) (j : ι) :
    |(x j : ℝ)| ≤ supNorm x := by
  have := natAbs_le_supNorm x j
  rw [← Int.cast_abs, Int.abs_eq_natAbs]
  exact_mod_cast this

theorem supNorm_le {ι : Type} [Fintype ι] (x : ι → ℤ) (B : ℝ) (hB : 0 ≤ B)
    (h : ∀ j, |(x j : ℝ)| ≤ B) : (supNorm x : ℝ) ≤ B := by
  rcases isEmpty_or_nonempty ι with hι | hι
  · simp [supNorm, Finset.univ_eq_empty, hB]
  · obtain ⟨j, _, hj⟩ := Finset.exists_mem_eq_sup Finset.univ Finset.univ_nonempty
      (fun j => (x j).natAbs)
    rw [supNorm, hj]
    have := h j
    rw [← Int.cast_abs, Int.abs_eq_natAbs, Int.cast_natCast] at this
    exact this

variable {r n d : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
  {psi : ImageQuot A I →+ ZMod d} {J₀ : Finset (Fin n)}

theorem residue_sub (x y : J₀ → ℤ) :
    residue psi J₀ (x - y) = residue psi J₀ x - residue psi J₀ y := by
  simp [residue, mul_sub, Finset.sum_sub_distrib]

theorem residue_sum_smul {m : ℕ} (u : Fin m → ℤ) (b : Fin m → J₀ → ℤ) :
    residue psi J₀ (fun j => ∑ i, u i * b i j) = ∑ i, (u i : ZMod d) * residue psi J₀ (b i) := by
  simp only [residue, Int.cast_sum, Int.cast_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

theorem residue_single (j' : J₀) (c : ℤ) :
    residue psi J₀ (Pi.single j' c) = psi (colClass A I j') * c := by
  rw [residue, Finset.sum_eq_single j']
  · simp
  · intro j _ hj
    simp [hj]
  · simp

end Norms

/-! Rounding in the certified fundamental domain: anchor representatives -/

section Anchor

variable {r n d m : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
  {psi : ImageQuot A I →+ ZMod d} {j₀ : Fin n} {γ : ℕ} {J₀ : Finset (Fin n)}
  {b : Fin m → J₀ → ℤ}

theorem AnchorHyp.subset (hA : AnchorHyp psi j₀ J₀ b) : J₀ ⊆ freeCols I := hA.1

theorem AnchorHyp.j₀_mem (hA : AnchorHyp psi j₀ J₀ b) : j₀ ∈ J₀ := hA.2.1

theorem AnchorHyp.card (hA : AnchorHyp psi j₀ J₀ b) : J₀.card = m := hA.2.2.1

theorem AnchorHyp.linIndep (hA : AnchorHyp psi j₀ J₀ b) :
    LinearIndependent ℚ (fun i j => (b i j : ℚ)) := hA.2.2.2.1

theorem AnchorHyp.res (hA : AnchorHyp psi j₀ J₀ b) (i : Fin m) :
    residue psi J₀ (b i) = 0 := hA.2.2.2.2 i

/-- The `m` independent anchor vectors span `Q^J_0`. -/
theorem AnchorHyp.span (hA : AnchorHyp psi j₀ J₀ b) :
    Submodule.span ℚ (Set.range fun i j => (b i j : ℚ)) = ⊤ :=
  hA.linIndep.span_eq_top_of_card_eq_finrank' (by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_fin, Fintype.card_coe, hA.card])

theorem radiusR_nonneg : 0 ≤ radiusR b := by
  unfold radiusR
  positivity

/-- Every residue `t` has an integral anchor representative of
infinity norm at most `R`: write a representative supported at `j_0` over
the rational anchor basis and round the coefficients. -/
theorem AnchorHyp.exists_rep (H : Hyp A I psi j₀ γ) (hA : AnchorHyp psi j₀ J₀ b)
    (t : ZMod d) : ∃ y : J₀ → ℤ, residue psi J₀ y = t ∧ (supNorm y : ℝ) ≤ radiusR b := by
  set j₀' : J₀ := ⟨j₀, hA.j₀_mem⟩ with hj₀'
  obtain ⟨c, hc⟩ := ZMod.intCast_surjective (t * (psi (colClass A I j₀))⁻¹)
  set z : J₀ → ℤ := Pi.single j₀' c with hz
  have hzspan : (fun j => (z j : ℚ)) ∈ Submodule.span ℚ (Set.range fun i j => (b i j : ℚ)) := by
    rw [hA.span]
    trivial
  obtain ⟨α, hα⟩ := (Submodule.mem_span_range_iff_exists_fun ℚ).mp hzspan
  set u : Fin m → ℤ := fun i => round (α i) with hu
  refine ⟨z - fun j => ∑ i, u i * b i j, ?_, ?_⟩
  · rw [residue_sub, residue_sum_smul]
    simp only [hA.res, mul_zero, Finset.sum_const_zero, sub_zero, hz, residue_single, hc]
    show psi (colClass A I j₀) * (t * (psi (colClass A I j₀))⁻¹) = t
    rw [mul_comm t, ← mul_assoc, ZMod.mul_inv_of_unit _ H.unit, one_mul]
  · refine supNorm_le _ _ radiusR_nonneg fun j => ?_
    have hzj : (z j : ℚ) = ∑ i, α i * b i j := by
      have := congrFun hα j
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at this
      exact this.symm
    have hyj : (((z - fun j => ∑ i, u i * b i j) j : ℤ) : ℚ) =
        ∑ i, (α i - u i) * b i j := by
      simp only [Pi.sub_apply, Int.cast_sub, Int.cast_sum, Int.cast_mul, hzj, sub_mul,
        Finset.sum_sub_distrib]
    have hq : |(((z - fun j => ∑ i, u i * b i j) j : ℤ) : ℚ)| ≤
        ∑ i, (1 / 2 : ℚ) * (supNorm (b i) : ℚ) := by
      rw [hyj]
      refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => ?_)
      rw [abs_mul]
      have h1 : |α i - (u i : ℚ)| ≤ 1 / 2 := abs_sub_round (α i)
      have h2 : |((b i j : ℤ) : ℚ)| ≤ (supNorm (b i) : ℚ) := by
        have := natAbs_le_supNorm (b i) j
        rw [← Int.cast_abs, Int.abs_eq_natAbs]
        exact_mod_cast this
      exact mul_le_mul h1 h2 (abs_nonneg _) (by norm_num)
    have hr : |(((z - fun j => ∑ i, u i * b i j) j : ℤ) : ℝ)| ≤
        ∑ i, (1 / 2 : ℝ) * (supNorm (b i) : ℝ) := by
      have := (Rat.cast_le (K := ℝ)).mpr hq
      push_cast at this
      exact this
    rw [radiusR, Finset.mul_sum]
    exact hr

end Anchor

/-! The free family: congruences, norms, span and count -/

section Family

variable {r n d m : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
  {psi : ImageQuot A I →+ ZMod d} {j₀ : Fin n} {γ : ℕ} {J₀ : Finset (Fin n)}
  {b : Fin m → J₀ → ℤ} {y : ↥(freeCols I \ J₀) → J₀ → ℤ}

/-- A sum over `J` of an embedded anchor vector is the sum over `J_0`. -/
theorem sum_anchorEmbed {M : Type*} [AddCommMonoid M] (hJ : J₀ ⊆ freeCols I)
    (G : Fin n → ℤ → M) (hG : ∀ k, G k 0 = 0) (x : J₀ → ℤ) :
    ∑ j' : freeCols I, G j' (anchorEmbed I J₀ x j') = ∑ j : J₀, G j (x j) := by
  set F : Fin n → M := fun k => if hk : k ∈ J₀ then G k (x ⟨k, hk⟩) else 0 with hF
  have h1 : ∑ j : J₀, G j (x j) = ∑ k ∈ J₀, F k := by
    rw [← Finset.sum_coe_sort J₀ F]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [hF, j.2]
  have h2 : ∑ j' : freeCols I, G j' (anchorEmbed I J₀ x j') = ∑ k ∈ freeCols I, F k := by
    rw [← Finset.sum_coe_sort (freeCols I) F]
    refine Finset.sum_congr rfl fun j' _ => ?_
    by_cases hj : (j' : Fin n) ∈ J₀
    · simp [hF, anchorEmbed, hj]
    · simp [hF, anchorEmbed, hj, hG]
  rw [h1, h2]
  refine (Finset.sum_subset hJ fun k _ hk => ?_).symm
  simp [hF, hk]

theorem abs_anchorEmbed_le (x : J₀ → ℤ) (j' : freeCols I) :
    |(anchorEmbed I J₀ x j' : ℝ)| ≤ supNorm x := by
  unfold anchorEmbed
  split_ifs with hj
  · exact abs_le_supNorm x _
  · simp

theorem supNorm_le_heightT (i : Fin m) : supNorm (b i) ≤ heightT b :=
  Finset.le_sup (f := fun i => supNorm (b i)) (Finset.mem_univ i)

theorem heightT_le_boundU : (heightT b : ℝ) ≤ boundU b := le_max_left _ _

theorem one_le_boundU : (1 : ℝ) ≤ boundU b := (le_max_left _ _).trans (le_max_right _ _)

theorem radiusR_le_boundU : radiusR b ≤ boundU b := (le_max_right _ _).trans (le_max_right _ _)

theorem mem_sdiff_free (j : ↥(freeCols I \ J₀)) : (j : Fin n) ∈ freeCols I :=
  (Finset.mem_sdiff.mp j.2).1

theorem not_mem_sdiff_anchor (j : ↥(freeCols I \ J₀)) : (j : Fin n) ∉ J₀ :=
  (Finset.mem_sdiff.mp j.2).2

/-- The sum of a free coordinate indicator. -/
theorem sum_indicator {M : Type*} [AddCommMonoid M] (j : ↥(freeCols I \ J₀)) (F : Fin n → M) :
    ∑ j' : freeCols I, (if (j' : Fin n) = j then F j' else 0) = F j := by
  rw [Finset.sum_eq_single ⟨j, mem_sdiff_free j⟩]
  · simp
  · intro j' _ hj'
    have : (j' : Fin n) ≠ j := fun e => hj' (Subtype.ext e)
    simp [this]
  · simp

/-- Every vector of the free family lies in `K`. -/
theorem freeFamily_congr (hA : AnchorHyp psi j₀ J₀ b) (hy : RepsOK psi J₀ b y)
    (a : Fin m ⊕ ↥(freeCols I \ J₀)) :
    ∑ j : freeCols I, psi (colClass A I j) * (freeFamily I J₀ b y a j : ZMod d) = 0 := by
  rcases a with i | j
  · simp only [freeFamily]
    rw [sum_anchorEmbed hA.subset (fun k v => psi (colClass A I k) * (v : ZMod d))
      (fun k => by simp)]
    exact hA.res i
  · simp only [freeFamily, Int.cast_sub, mul_sub, Finset.sum_sub_distrib]
    rw [sum_anchorEmbed hA.subset (fun k v => psi (colClass A I k) * (v : ZMod d))
      (fun k => by simp)]
    have h1 : ∑ j' : freeCols I, psi (colClass A I j') *
        (((if (j' : Fin n) = j then 1 else 0 : ℤ)) : ZMod d) = psi (colClass A I j) := by
      rw [← sum_indicator j (fun k => psi (colClass A I k))]
      refine Finset.sum_congr rfl fun j' _ => ?_
      split_ifs <;> simp
    rw [h1, ← residue, (hy j).1, sub_self]

/-- The free family has infinity norms at most `U`. -/
theorem freeFamily_abs_le (hy : RepsOK psi J₀ b y) (a : Fin m ⊕ ↥(freeCols I \ J₀))
    (j' : freeCols I) : |(freeFamily I J₀ b y a j' : ℝ)| ≤ boundU b := by
  rcases a with i | j
  · simp only [freeFamily]
    refine (abs_anchorEmbed_le _ _).trans ?_
    refine le_trans ?_ heightT_le_boundU
    exact_mod_cast supNorm_le_heightT i
  · simp only [freeFamily]
    by_cases hj : (j' : Fin n) = j
    · have h0 : anchorEmbed I J₀ (y j) j' = 0 := by
        have : (j' : Fin n) ∉ J₀ := hj ▸ not_mem_sdiff_anchor j
        simp [anchorEmbed, this]
      simp only [hj, ↓reduceIte, h0, sub_zero, Int.cast_one, abs_one]
      exact one_le_boundU
    · simp only [hj, ↓reduceIte, zero_sub, Int.cast_neg, abs_neg]
      exact (abs_anchorEmbed_le _ _).trans ((hy j).2.trans radiusR_le_boundU)

/-- The free family has 1-norms at most `S`. -/
theorem freeFamily_sum_le (hA : AnchorHyp psi j₀ J₀ b) (hy : RepsOK psi J₀ b y)
    (a : Fin m ⊕ ↥(freeCols I \ J₀)) :
    ∑ j' : freeCols I, |(freeFamily I J₀ b y a j' : ℝ)| ≤ boundS m b := by
  have hsum : ∀ x : J₀ → ℤ, ∑ j' : freeCols I, |(anchorEmbed I J₀ x j' : ℝ)| ≤
      (m : ℝ) * supNorm x := by
    intro x
    rw [sum_anchorEmbed hA.subset (fun _ v => |(v : ℝ)|) (fun _ => by simp)]
    calc ∑ j : J₀, |(x j : ℝ)| ≤ ∑ _j : J₀, (supNorm x : ℝ) :=
          Finset.sum_le_sum fun j _ => abs_le_supNorm x j
      _ = (m : ℝ) * supNorm x := by
          rw [Finset.sum_const, Finset.card_univ, Fintype.card_coe, hA.card, nsmul_eq_mul]
  rcases a with i | j
  · simp only [freeFamily]
    refine (hsum (b i)).trans (le_trans ?_ (le_max_left _ _))
    gcongr
    exact_mod_cast supNorm_le_heightT i
  · simp only [freeFamily]
    calc ∑ j' : freeCols I,
          |(((if (j' : Fin n) = j then 1 else 0) - anchorEmbed I J₀ (y j) j' : ℤ) : ℝ)|
        ≤ ∑ j' : freeCols I, ((if (j' : Fin n) = j then (1 : ℝ) else 0) +
            |(anchorEmbed I J₀ (y j) j' : ℝ)|) := by
          refine Finset.sum_le_sum fun j' _ => ?_
          push_cast
          refine (abs_sub _ _).trans ?_
          split_ifs <;> simp
      _ = 1 + ∑ j' : freeCols I, |(anchorEmbed I J₀ (y j) j' : ℝ)| := by
          rw [Finset.sum_add_distrib, sum_indicator j (fun _ => (1 : ℝ))]
      _ ≤ 1 + (m : ℝ) * radiusR b := by
          gcongr
          refine (hsum (y j)).trans ?_
          gcongr
          exact (hy j).2
      _ ≤ boundS m b := le_max_right _ _

/-- The free family spans `Q^J`. -/
theorem freeFamily_span (hA : AnchorHyp psi j₀ J₀ b) :
    Submodule.span ℚ (Set.range fun a j => (freeFamily I J₀ b y a j : ℚ)) = ⊤ := by
  set V := Submodule.span ℚ (Set.range fun a j => (freeFamily I J₀ b y a j : ℚ)) with hV
  let E : (J₀ → ℚ) →ₗ[ℚ] (freeCols I → ℚ) :=
    { toFun := fun x j => if hj : (j : Fin n) ∈ J₀ then x ⟨j, hj⟩ else 0
      map_add' := fun x x' => by
        funext j
        simp only [Pi.add_apply]
        split_ifs <;> simp
      map_smul' := fun c x => by
        funext j
        simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
        split_ifs <;> simp }
  have hE : ∀ x : J₀ → ℤ, (fun j => ((anchorEmbed I J₀ x j : ℤ) : ℚ)) =
      E (fun j => (x j : ℚ)) := by
    intro x
    funext j
    show _ = if hj : (j : Fin n) ∈ J₀ then _ else _
    unfold anchorEmbed
    split_ifs <;> simp
  have hrange : ∀ w : J₀ → ℚ, E w ∈ V := by
    intro w
    have hw : w ∈ Submodule.span ℚ (Set.range fun i j => (b i j : ℚ)) := by
      rw [hA.span]
      trivial
    have := Submodule.mem_map_of_mem (f := E) hw
    rw [Submodule.map_span] at this
    refine Submodule.span_mono ?_ this
    rintro _ ⟨_, ⟨i, rfl⟩, rfl⟩
    exact ⟨Sum.inl i, hE (b i)⟩
  have hsingle : ∀ j' : freeCols I, (fun j'' => if j' = j'' then (1 : ℚ) else 0) ∈ V := by
    intro j'
    by_cases hj' : (j' : Fin n) ∈ J₀
    · have : (fun j'' => if j' = j'' then (1 : ℚ) else 0) =
          E (fun i => if (⟨j', hj'⟩ : J₀) = i then 1 else 0) := by
        funext j''
        show _ = if hj : (j'' : Fin n) ∈ J₀ then _ else _
        by_cases hj'' : (j'' : Fin n) ∈ J₀
        · simp only [hj'', ↓reduceDIte, Subtype.ext_iff]
        · have hne : j' ≠ j'' := fun e => hj'' (e ▸ hj')
          simp [hj'', hne]
      rw [this]
      exact hrange _
    · set jj : ↥(freeCols I \ J₀) := ⟨j', Finset.mem_sdiff.mpr ⟨j'.2, hj'⟩⟩ with hjj
      have hmem : (fun j => (freeFamily I J₀ b y (Sum.inr jj) j : ℚ)) ∈ V :=
        Submodule.subset_span ⟨Sum.inr jj, rfl⟩
      have : (fun j'' => if j' = j'' then (1 : ℚ) else 0) =
          (fun j => (freeFamily I J₀ b y (Sum.inr jj) j : ℚ)) + E (fun j => (y jj j : ℚ)) := by
        rw [← hE]
        funext j''
        simp only [freeFamily, Pi.add_apply, Int.cast_sub, sub_add_cancel, hjj]
        by_cases he : j' = j''
        · subst he
          simp
        · have : (j'' : Fin n) ≠ j' := fun e => he (Subtype.ext e).symm
          simp [he, this]
      rw [this]
      exact V.add_mem hmem (hrange _)
  refine Submodule.eq_top_iff'.mpr fun v => ?_
  rw [pi_eq_sum_univ v]
  exact V.sum_mem fun j' _ => V.smul_mem _ (hsingle j')

/-- The free columns number `n - r`. -/
theorem card_freeCols (hI : Function.Injective I) : (freeCols I).card = n - r := by
  have hs := sum_split hI (fun _ => (1 : ℕ))
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, mul_one,
    Fintype.card_coe] at hs
  omega

/-- The family has `n - r` members. -/
theorem card_family (hI : Function.Injective I) (hA : AnchorHyp psi j₀ J₀ b) :
    Fintype.card (Fin m ⊕ ↥(freeCols I \ J₀)) = n - r := by
  rw [Fintype.card_sum, Fintype.card_fin, Fintype.card_coe, Finset.card_sdiff_of_subset hA.subset,
    ← card_freeCols hI, ← hA.card]
  have := Finset.card_le_card hA.subset
  omega

end Family

/-! The claim -/

theorem kappaIntegral_holds : kappaIntegral := by
  intro r n d A I psi j₀ γ H
  exact H.key.1

theorem residueCover_holds : residueCover := by
  intro r n d A I psi j₀ γ H m J₀ b hA
  have hκ : ((kappa A I γ d : ℕ) : ℤ) ≠ 0 := by exact_mod_cast H.kappa_pos.ne'
  refine ⟨?_, fun y hy => ⟨card_family H.injective hA, fun a => ⟨?_, ?_, fun k => ?_⟩,
    span_lift H.Delta_ne hκ _ (freeFamily_span hA)⟩⟩
  · choose y hy using fun j : ↥(freeCols I \ J₀) => hA.exists_rep H (psi (colClass A I j))
    exact ⟨y, fun j => hy j⟩
  · exact H.familyLift_integral _ (freeFamily_congr hA hy a)
  · rw [familyLift_eq_liftQ]
    exact liftQ_mem H.Delta_ne _
  · exact H.familyLift_height _ _ _ (freeFamily_abs_le hy a) (freeFamily_sum_le hA hy a) k

/-- `r + 2 ≤ 2^r` for `r ≥ 2`, by induction from `r = 2`. -/
theorem add_two_le_two_pow (r : ℕ) (hr : 2 ≤ r) : r + 2 ≤ 2 ^ r := by
  induction r, hr using Nat.le_induction with
  | base => norm_num
  | succ k _ ih =>
    rw [pow_succ]
    omega

/-- The numerical bound: with `U, S` built from `T, R ≤ 2^(r/2)`, `m ≤ r + 1`
and `max(kappa, D') ≤ 2^(3r)`, `max(kappa U, S D') ≤ (r + 2) 2^((7/2) r)
≤ 2^((9/2) r)`. -/
theorem numeric_bound (r m : ℕ) (hr : 2 ≤ r) (hm : m ≤ r + 1) (κ D T R : ℝ) (hD : 0 ≤ D) (hT0 : 0 ≤ T) (hR0 : 0 ≤ R) (hT : T ≤ (2 : ℝ) ^ ((r : ℝ) / 2))
    (hR : R ≤ (2 : ℝ) ^ ((r : ℝ) / 2)) (hmax : max κ D ≤ (2 : ℝ) ^ (3 * r)) :
    max (κ * max T (max 1 R)) (max ((m : ℝ) * T) (1 + (m : ℝ) * R) * D) ≤
      (2 : ℝ) ^ ((9 / 2 : ℝ) * r) := by
  set B := (2 : ℝ) ^ ((r : ℝ) / 2) with hB
  set P := (2 : ℝ) ^ (3 * r) with hP
  have hB1 : 1 ≤ B := Real.one_le_rpow (by norm_num) (by positivity)
  have hP0 : 0 ≤ P := by positivity
  have hκ' : κ ≤ P := (le_max_left _ _).trans hmax
  have hD' : D ≤ P := (le_max_right _ _).trans hmax
  have hm' : (m : ℝ) ≤ r + 1 := by exact_mod_cast hm
  have hm0 : (0 : ℝ) ≤ m := by positivity
  have hU0 : 0 ≤ max T (max 1 R) := le_max_of_le_left hT0
  have hU : max T (max 1 R) ≤ B := max_le hT (max_le hB1 hR)
  have hmT : (m : ℝ) * T ≤ (r + 1) * B := mul_le_mul hm' hT hT0 (by positivity)
  have hmR : (m : ℝ) * R ≤ (r + 1) * B := mul_le_mul hm' hR hR0 (by positivity)
  have hS : max ((m : ℝ) * T) (1 + (m : ℝ) * R) ≤ (r + 2) * B := by
    refine max_le ?_ ?_ <;> nlinarith
  have hS0 : 0 ≤ max ((m : ℝ) * T) (1 + (m : ℝ) * R) :=
    le_max_of_le_left (by positivity)
  have hpow : ((r : ℝ) + 2) * B * P ≤ (2 : ℝ) ^ ((9 / 2 : ℝ) * r) := by
    have h1 : ((r : ℝ) + 2) ≤ (2 : ℝ) ^ r := by exact_mod_cast add_two_le_two_pow r hr
    have h2 : (2 : ℝ) ^ ((9 / 2 : ℝ) * r) = (2 : ℝ) ^ r * B * P := by
      rw [show (9 / 2 : ℝ) * r = ((4 * r : ℕ) : ℝ) + (r : ℝ) / 2 by push_cast; ring,
        Real.rpow_add (by norm_num : (0 : ℝ) < 2), Real.rpow_natCast, hB, hP,
        show 4 * r = r + 3 * r by ring, pow_add]
      ring
    rw [h2]
    gcongr
  refine max_le ?_ ?_
  · calc κ * max T (max 1 R) ≤ P * B := mul_le_mul hκ' hU hU0 hP0
      _ ≤ ((r : ℝ) + 2) * B * P := by
          have hBP : 0 ≤ P * B := by positivity
          have hr0 : (0 : ℝ) ≤ r := by positivity
          nlinarith
      _ ≤ _ := hpow
  · calc max ((m : ℝ) * T) (1 + (m : ℝ) * R) * D ≤ ((r : ℝ) + 2) * B * P :=
          mul_le_mul hS hD' hD (by positivity)
      _ ≤ _ := hpow

theorem numericCase_holds : numericCase := by
  intro r n d A I psi j₀ γ H m J₀ b hA hn hr hT hR hmax y hy a k
  have h := (((residueCover_holds r n d A I psi j₀ γ H m J₀ b hA).2 y hy).2.1 a).2.2 k
  refine h.trans ?_
  have hm : m ≤ r + 1 := by
    rw [← hA.card]
    have := Finset.card_le_card hA.subset
    rw [card_freeCols H.injective] at this
    omega
  rw [mul_div_assoc]
  exact numeric_bound r m hr hm _ _ _ _ (by positivity) (by positivity) radiusR_nonneg hT hR
    hmax

theorem claim : statement :=
  ⟨kappaIntegral_holds, residueCover_holds, numericCase_holds⟩

end Collatz.L800
