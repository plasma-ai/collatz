/-
Collatz/G2Divergence/L784_CyclicCongruenceKernelSpan/Proof.lean -- proof of
claim L784.

Wiki claim: wiki/theory/g2_divergence/L784_cyclic_congruence_kernel_span (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Setup: nonsingularity makes `I` injective, `h delta = Delta`, and the
  covector identity `vB = delta e_l^t` makes row `l` of the adjugate of
  `B` equal to `h v` (`Hyp.adj_row`); `gcd(delta, v b_0) = 1` makes
  `v b_0` a unit modulo `d` (`Hyp.unit`).
* Equation (1) (`Hyp.key`): the residue map `phi z = v z` modulo `d`
  vanishes on `B Z^r` and is surjective (`Hyp.phi_surjective`); the index
  of `B Z^r` is `|Delta| = h d` (`Submodule.natAbs_det_equiv`) and that
  of `ker phi` is `d`, so the relative index is `h` and `h` kills
  `ker phi / B Z^r`: `v z = 0` modulo `d` implies `h z ∈ B Z^r`.
* Cramer's rule over ℚ (`Hyp.pivotSolve_cast`, `cramer_col`): each
  coordinate of `B^(-1) A_j` is an r-column minor over `Delta`, hence at
  most `D / |Delta|` (`Hyp.abs_pivotSolve_col_le`).
* The general lift (`liftQ`, `liftLin`): a ℚ-linear map from `Q^J` into
  `ker_Q A` (`Hyp.liftQ_mem`, via `sum_split` over pivot and free
  columns) whose range is all of `ker_Q A`, the free projection being
  injective on the kernel (`Hyp.ker_le_range`); a family spanning `Q^J`
  therefore lifts to a spanning family (`Hyp.span_lift`). Equation (1)
  gives integrality (`Hyp.familyLift_integral`) and the Cramer bound the
  heights (`Hyp.familyLift_height`); this is `familyLifting_holds`.
* The two-variable congruences: each placed vector is the general lift
  of the free vector `pairX` (`pairLift_eq`), `x + t_j y = 0` modulo `d`
  is the congruence of that free vector (`Hyp.pair_congr`), and the two
  independent pairs at each `j` span the plane of `e_(j_0), e_j`, so the
  family spans `Q^J` (`Hyp.pair_span`, with `Hyp.exists_other` from
  `n ≥ r + 2`); `pairLifting_holds` specializes the general lift.
* Minor content: the minor with pivot column `l` replaced by `b_0` is
  `h (v b_0)` (`Hyp.minor_swap`); with `Delta = h delta` and
  `gcd(delta, v b_0) = 1` the gcd of the maximal minors divides `h`, and
  `D ≥ |Delta| = h d` gives `D / g ≥ d` (`minorContent_holds`).
* Sign specialization: the normalized matrix is `U M` for the lower
  triangular rational row operation `normU` with `det U = 2^(-(r-1))`
  (`normU_mul`, `det_normU`), so the kernels agree and every maximal
  minor is divided by `2^(r-1)` (`det_signNormalize_minor`); Hadamard's
  bound `|det N| ≤ m^(m/2)` for sign matrices (`abs_det_sign_le`, AM-GM
  on the eigenvalues of `N Nᵀ`) bounds `D`, and `signSpecialization_holds`
  substitutes it into the height bound.
* `claim` assembles the four parts.
-/
import Collatz.G2Divergence.L784_CyclicCongruenceKernelSpan.Statement

namespace Collatz.L784

open Matrix

/-! Setup: the hypotheses unpacked -/

section Setup

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n} {h : ℤ}
  {v : Fin r → ℤ} {j₀ : Fin n} {l : Fin r}

theorem mem_freeCols {k : Fin n} : k ∈ freeCols I ↔ ∀ i, I i ≠ k := by
  simp [freeCols]

theorem Hyp.injective (H : Hyp A I h v j₀ l) : Function.Injective I := by
  intro a b hab
  by_contra hne
  exact H.1 (det_zero_of_column_eq hne fun k => by simp [pivot, hab])

theorem Hyp.h_pos (H : Hyp A I h v j₀ l) : 0 < h := H.2.1

theorem Hyp.h_mul_delta (H : Hyp A I h v j₀ l) : h * delta A I h = Delta A I :=
  Int.mul_ediv_cancel' ((dvd_abs _ _).mp H.2.2.1)

theorem Hyp.delta_ne (H : Hyp A I h v j₀ l) : delta A I h ≠ 0 := fun h0 =>
  H.1 (by rw [← H.h_mul_delta, h0, mul_zero])

theorem Hyp.dd_pos (H : Hyp A I h v j₀ l) : 0 < dd A I h :=
  Int.natAbs_pos.mpr H.delta_ne

theorem Hyp.abs_Delta (H : Hyp A I h v j₀ l) : |Delta A I| = h * (dd A I h : ℤ) := by
  rw [← H.h_mul_delta, abs_mul, abs_of_pos H.h_pos, dd, Int.natCast_natAbs]

theorem Hyp.vecMul_eq (H : Hyp A I h v j₀ l) :
    vecMul v (pivot A I) = Pi.single l (delta A I h) := H.2.2.2.2.1

theorem Hyp.free_j₀ (H : Hyp A I h v j₀ l) : j₀ ∈ freeCols I := H.2.2.2.1

theorem Hyp.coprime (H : Hyp A I h v j₀ l) : IsCoprime (delta A I h) (v ⬝ᵥ col A j₀) :=
  Int.isCoprime_iff_gcd_eq_one.mpr H.2.2.2.2.2

/-- Row `l` of the adjugate of `B` is `h v`. -/
theorem Hyp.adj_row (H : Hyp A I h v j₀ l) (i : Fin r) :
    adjugate (pivot A I) l i = h * v i := by
  have h1 : vecMul (vecMul v (pivot A I)) (adjugate (pivot A I)) = Delta A I • v := by
    rw [vecMul_vecMul, mul_adjugate, vecMul_smul, vecMul_one]
    rfl
  rw [H.vecMul_eq] at h1
  have h2 := congrFun h1 i
  simp only [vecMul, dotProduct, Pi.single_apply, ite_mul, zero_mul, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true, Pi.smul_apply, smul_eq_mul] at h2
  rw [← H.h_mul_delta] at h2
  apply mul_left_cancel₀ H.delta_ne
  linear_combination h2

/-- The residue map `z ↦ v z` modulo `d`. -/
def phi (v : Fin r → ℤ) (d : ℕ) : (Fin r → ℤ) →+ ZMod d where
  toFun z := ((v ⬝ᵥ z : ℤ) : ZMod d)
  map_zero' := by simp
  map_add' a b := by simp [dotProduct_add]

theorem Hyp.unit (H : Hyp A I h v j₀ l) :
    IsUnit ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h)) := by
  obtain ⟨a, b, hab⟩ := H.coprime
  have hδ : ((delta A I h : ℤ) : ZMod (dd A I h)) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr (by simp [dd])
  have : ((b : ℤ) : ZMod (dd A I h)) * ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h)) = 1 := by
    have := congrArg (fun z : ℤ => (z : ZMod (dd A I h))) hab
    simp only [Int.cast_add, Int.cast_mul, hδ, mul_zero, zero_add, Int.cast_one] at this
    exact this
  exact IsUnit.of_mul_eq_one _ (by rw [mul_comm]; exact this)

theorem Hyp.phi_surjective (H : Hyp A I h v j₀ l) :
    Function.Surjective (phi v (dd A I h)) := by
  intro y
  obtain ⟨m, hm⟩ := ZMod.intCast_surjective (y * ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h))⁻¹)
  refine ⟨m • col A j₀, ?_⟩
  simp only [phi, AddMonoidHom.coe_mk, ZeroHom.coe_mk, dotProduct_smul, smul_eq_mul,
    Int.cast_mul, hm]
  rw [mul_assoc, mul_comm _ ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h)),
    ZMod.mul_inv_of_unit _ H.unit, mul_one]

/-- The integer pivot map `B` is injective. -/
theorem Hyp.mulVec_injective (H : Hyp A I h v j₀ l) :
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
  exact this.resolve_left H.1

/-- Equation (1): `v z = 0` modulo `d` implies `h z ∈ B Z^r`. -/
theorem Hyp.key (H : Hyp A I h v j₀ l) (z : Fin r → ℤ) (hz : (dd A I h : ℤ) ∣ v ⬝ᵥ z) :
    ∃ w : Fin r → ℤ, pivot A I *ᵥ w = h • z := by
  set N : Submodule ℤ (Fin r → ℤ) := LinearMap.range (pivot A I).mulVecLin with hN
  set K : AddSubgroup (Fin r → ℤ) := (phi v (dd A I h)).ker with hK
  -- the index of the pivot image is `|Delta|`
  have hcard : N.toAddSubgroup.index = (Delta A I).natAbs := by
    let e : (Fin r → ℤ) ≃ₗ[ℤ] N := LinearEquiv.ofInjective _ H.mulVec_injective
    have := Submodule.natAbs_det_equiv N e
    have hidx : N.toAddSubgroup.index = Nat.card ((Fin r → ℤ) ⧸ N) := rfl
    rw [hidx, ← this]
    have hmap : N.subtype ∘ₗ AddMonoidHom.toIntLinearMap (e : (Fin r → ℤ) →+ N) =
        Matrix.toLin' (pivot A I) := by
      ext w : 1
      rfl
    rw [hmap, LinearMap.det_toLin']
    rfl
  -- the index of the kernel of the residue map is `d`
  have hKi : K.index = dd A I h := by
    rw [hK, AddSubgroup.index_ker, AddMonoidHom.range_eq_top.mpr H.phi_surjective,
      AddSubgroup.card_top, Nat.card_zmod]
  have hle : N.toAddSubgroup ≤ K := by
    rintro _ ⟨w, rfl⟩
    simp only [hK, AddMonoidHom.mem_ker, phi, AddMonoidHom.coe_mk, ZeroHom.coe_mk,
      mulVecLin_apply, dotProduct_mulVec, H.vecMul_eq]
    rw [ZMod.intCast_zmod_eq_zero_iff_dvd]
    simp only [dotProduct, Pi.single_apply, ite_mul, zero_mul, Finset.sum_ite_eq',
      Finset.mem_univ, ite_true]
    exact Dvd.dvd.mul_right (by simp [dd]) _
  have hrel : N.toAddSubgroup.relIndex K = h.natAbs := by
    have h1 := AddSubgroup.relIndex_mul_index hle
    rw [hcard, hKi] at h1
    have h2 : (Delta A I).natAbs = h.natAbs * dd A I h := by
      rw [← H.h_mul_delta, Int.natAbs_mul, dd]
    rw [h2] at h1
    exact Nat.eq_of_mul_eq_mul_right H.dd_pos h1
  have hzK : z ∈ K := by
    simp only [hK, AddMonoidHom.mem_ker, phi, AddMonoidHom.coe_mk, ZeroHom.coe_mk]
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hz
  have hmem := AddSubgroup.nsmul_relIndex_mem N.toAddSubgroup hzK
  rw [hrel] at hmem
  obtain ⟨w, hw⟩ := hmem
  refine ⟨w, ?_⟩
  rw [mulVecLin_apply] at hw
  rw [hw, ← natCast_zsmul, Int.natCast_natAbs, abs_of_pos H.h_pos]

end Setup

/-! The rational pivot inverse and Cramer's rule -/

section Pivot

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n} {h : ℤ}
  {v : Fin r → ℤ} {j₀ : Fin n} {l : Fin r}

/-- The rational pivot matrix. -/
abbrev pivotQ (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) : Matrix (Fin r) (Fin r) ℚ :=
  (pivot A I).map (Int.cast : ℤ → ℚ)

theorem Hyp.detQ_ne (H : Hyp A I h v j₀ l) : (pivotQ A I).det ≠ 0 := by
  have : (pivotQ A I).det = ((Delta A I : ℤ) : ℚ) := by
    exact ((Int.castRingHom ℚ).map_det (pivot A I)).symm
  rw [this]
  exact_mod_cast H.1

theorem Hyp.mulVec_pivotSolve (H : Hyp A I h v j₀ l) (c : Fin r → ℚ) :
    pivotQ A I *ᵥ pivotSolve A I c = c := by
  rw [pivotSolve, mulVec_mulVec, mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr H.detQ_ne),
    one_mulVec]

theorem Hyp.pivotSolve_mulVec (H : Hyp A I h v j₀ l) (y : Fin r → ℚ) :
    pivotSolve A I (pivotQ A I *ᵥ y) = y := by
  rw [pivotSolve, mulVec_mulVec, nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr H.detQ_ne),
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
theorem Hyp.pivotSolve_cast (H : Hyp A I h v j₀ l) (c : Fin r → ℤ) (i : Fin r) :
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
  rw [H.pivotSolve_mulVec] at this
  have hD : (Delta A I : ℚ) ≠ 0 := by exact_mod_cast H.1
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
theorem Hyp.abs_pivotSolve_col_le (H : Hyp A I h v j₀ l) (j : Fin n) (i : Fin r) :
    |pivotSolve A I (fun i' => (A i' j : ℚ)) i| ≤ (maxMinor A : ℚ) / |(Delta A I : ℚ)| := by
  have := H.pivotSolve_cast (col A j) i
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
  {v : Fin r → ℤ} {j₀ : Fin n} {l : Fin r}

/-- Every column is a pivot column `I i` or a free column. -/
theorem cover (k : Fin n) : (∃ i, I i = k) ∨ k ∈ freeCols I := by
  by_cases hk : ∃ i, I i = k
  · exact Or.inl hk
  · simp only [not_exists] at hk
    exact Or.inr (mem_freeCols.mpr hk)

/-- A sum over all columns splits into the pivot and the free columns. -/
theorem sum_split (hI : Function.Injective I) (f : Fin n → ℚ) :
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
theorem Hyp.liftQ_mem (H : Hyp A I h v j₀ l) (y : freeCols I → ℚ) :
    liftQ A I h y ∈ kerQ A := by
  rw [kerQ, LinearMap.mem_ker, mulVecLin_apply]
  funext a
  simp only [mulVec, dotProduct, map_apply, Pi.zero_apply]
  rw [sum_split H.injective (fun k => (A a k : ℚ) * liftQ A I h y k)]
  simp only [liftQ_free', liftQ_pivot' H.injective]
  have hc := congrFun (H.mulVec_pivotSolve (fun i' => ∑ j : freeCols I, y j * (A i' j : ℚ))) a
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
theorem Hyp.ker_le_range (H : Hyp A I h v j₀ l) :
    kerQ A ≤ LinearMap.range (liftLin A h H.injective) := by
  intro w hw
  have hh : (h : ℚ) ≠ 0 := by exact_mod_cast H.h_pos.ne'
  refine ⟨fun j => w j / h, ?_⟩
  show liftQ A I h (fun j => w j / h) = w
  set u := liftQ A I h (fun j => w j / h) - w with hu_def
  have hu : u ∈ kerQ A := Submodule.sub_mem _ (H.liftQ_mem _) hw
  have hfree : ∀ j : freeCols I, u j = 0 := by
    intro j
    simp only [hu_def, Pi.sub_apply, liftQ_free']
    field_simp
    ring
  have hB : pivotQ A I *ᵥ (fun i => u (I i)) = 0 := by
    funext a
    have := congrFun (LinearMap.mem_ker.mp hu) a
    simp only [mulVecLin_apply, mulVec, dotProduct, map_apply, Pi.zero_apply] at this
    rw [sum_split H.injective] at this
    simp only [hfree, mul_zero, Finset.sum_const_zero, add_zero] at this
    simpa [mulVec, dotProduct, pivot] using this
  have hz : (fun i => u (I i)) = 0 := by
    have := H.pivotSolve_mulVec (fun i => u (I i))
    rw [hB] at this
    rw [← this]
    simp [pivotSolve]
  have : u = 0 := by
    funext k
    rcases cover (I := I) k with ⟨i, rfl⟩ | hk
    · exact congrFun hz i
    · exact hfree ⟨k, hk⟩
  exact sub_eq_zero.mp this

theorem Hyp.range_liftLin (H : Hyp A I h v j₀ l) :
    LinearMap.range (liftLin A h H.injective) = kerQ A := by
  refine le_antisymm ?_ H.ker_le_range
  rintro _ ⟨y, rfl⟩
  exact H.liftQ_mem y

/-- A family spanning `Q^J` lifts to a spanning family of `ker_Q A`. -/
theorem Hyp.span_lift (H : Hyp A I h v j₀ l) {ι : Type} (X : ι → freeCols I → ℤ)
    (hX : Submodule.span ℚ (Set.range fun a => fun j => (X a j : ℚ)) = ⊤) :
    Submodule.span ℚ (Set.range fun a => familyLift A I h (X a)) = kerQ A := by
  have : (Set.range fun a => familyLift A I h (X a)) =
      (liftLin A h H.injective) '' (Set.range fun a => fun j => (X a j : ℚ)) := by
    rw [← Set.range_comp]
    rfl
  rw [this, Submodule.span_image, hX, Submodule.map_top, H.range_liftLin]

/-- Equation (1) makes the lift of a congruent integer vector integral. -/
theorem Hyp.familyLift_integral (H : Hyp A I h v j₀ l) (x : freeCols I → ℤ)
    (hx : (dd A I h : ℤ) ∣ ∑ j : freeCols I, (v ⬝ᵥ col A j) * x j) :
    IsIntegralVec (familyLift A I h x) := by
  set c : Fin r → ℤ := fun i' => ∑ j : freeCols I, x j * A i' j with hc_def
  have hvc : v ⬝ᵥ c = ∑ j : freeCols I, (v ⬝ᵥ col A j) * x j := by
    simp only [hc_def, dotProduct, col, Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
  obtain ⟨w, hw⟩ := H.key c (hvc ▸ hx)
  have hs : ∀ i, (h : ℚ) * pivotSolve A I (fun i' => (c i' : ℚ)) i = w i := by
    have hBw : pivotQ A I *ᵥ (fun i => (w i : ℚ)) = (h : ℚ) • fun i' => (c i' : ℚ) := by
      funext a
      have := congrArg (Int.cast : ℤ → ℚ) (congrFun hw a)
      simp only [mulVec, dotProduct, Int.cast_sum, Int.cast_mul, Pi.smul_apply,
        smul_eq_mul] at this
      simp only [mulVec, dotProduct, map_apply, Pi.smul_apply, smul_eq_mul]
      exact this
    have h2 := congrArg (pivotSolve A I) hBw
    rw [H.pivotSolve_mulVec] at h2
    intro i
    have h3 := congrFun h2 i
    rw [h3]
    unfold pivotSolve
    rw [mulVec_smul]
    rfl
  refine ⟨Function.extend I (fun i => -w i)
    (fun k => if hk : k ∈ freeCols I then h * x ⟨k, hk⟩ else 0), fun k => ?_⟩
  rcases cover (I := I) k with ⟨i, rfl⟩ | hk
  · rw [H.injective.extend_apply, familyLift_eq_liftQ, liftQ_pivot' H.injective]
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

/-- The Cramer height bound for the lift. -/
theorem Hyp.familyLift_height (H : Hyp A I h v j₀ l) (x : freeCols I → ℤ) (T S : ℚ)
    (hT : ∀ j, |(x j : ℚ)| ≤ T) (hS : ∑ j, |(x j : ℚ)| ≤ S) (k : Fin n) :
    |familyLift A I h x k| ≤ max ((h : ℚ) * T) (S * maxMinor A / dd A I h) := by
  have hh : (0 : ℚ) < h := by exact_mod_cast H.h_pos
  have hd : (0 : ℚ) < dd A I h := by exact_mod_cast H.dd_pos
  have hΔ : |(Delta A I : ℚ)| = (h : ℚ) * dd A I h := by
    rw [← Int.cast_abs, H.abs_Delta]
    push_cast
    rfl
  rw [familyLift_eq_liftQ]
  rcases cover (I := I) k with ⟨i, rfl⟩ | hk
  · apply le_max_of_le_right
    simp only [liftQ_pivot H.injective]
    rw [abs_mul, abs_neg, abs_of_pos hh]
    have h1 : |∑ j, (x j : ℚ) * pivotSolve A I (fun i' => (A i' j : ℚ)) i| ≤
        (∑ j, |(x j : ℚ)|) * ((maxMinor A : ℚ) / |(Delta A I : ℚ)|) := by
      rw [Finset.sum_mul]
      refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (H.abs_pivotSolve_col_le j i) (abs_nonneg _)
    rw [hΔ] at h1
    calc (h : ℚ) * |∑ j, (x j : ℚ) * pivotSolve A I (fun i' => (A i' j : ℚ)) i|
        ≤ (h : ℚ) * ((∑ j, |(x j : ℚ)|) * ((maxMinor A : ℚ) / ((h : ℚ) * dd A I h))) := by
          gcongr
      _ = (∑ j, |(x j : ℚ)|) * maxMinor A / dd A I h := by
          field_simp
      _ ≤ S * maxMinor A / dd A I h := by
          gcongr
  · apply le_max_of_le_left
    rw [liftQ_free _ hk, abs_mul, abs_of_pos hh]
    exact mul_le_mul_of_nonneg_left (hT _) hh.le

theorem familyLifting_holds : familyLifting := by
  intro r n A _ I h v j₀ l H ι X hX hspan
  exact ⟨fun a => ⟨H.familyLift_integral (X a) (hX a), H.liftQ_mem _⟩, H.span_lift X hspan,
    fun T S hT hS a k => H.familyLift_height (X a) T S (hT a) (hS a) k⟩

end Lift

/-! The two-variable congruences as a spanning family -/

section Pairs

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n} {h : ℤ}
  {v : Fin r → ℤ} {j₀ : Fin n} {l : Fin r}

/-- The free vector of the pair `(x, y)` at the free column `j`: `x` at `j₀`,
`y` at `j`, zero elsewhere. -/
def pairX (I : Fin r → Fin n) (j₀ j : Fin n) (x y : ℤ) : freeCols I → ℤ :=
  fun j' => if (j' : Fin n) = j₀ then x else if (j' : Fin n) = j then y else 0

theorem sum_free_two (hj₀ : j₀ ∈ freeCols I) {j : Fin n} (hj : j ∈ freeCols I)
    (hne : j ≠ j₀) {M : Type*} [AddCommMonoid M] (F G : Fin n → M) :
    ∑ j' : freeCols I,
        (if (j' : Fin n) = j₀ then F j' else if (j' : Fin n) = j then G j' else 0) =
      F j₀ + G j := by
  refine (Finset.sum_coe_sort (freeCols I)
    (fun k => if k = j₀ then F k else if k = j then G k else 0)).trans ?_
  have hsplit : ∀ k, (if k = j₀ then F k else if k = j then G k else 0) =
      (if k = j₀ then F k else 0) + (if k = j then G k else 0) := by
    intro k
    by_cases h0 : k = j₀
    · subst h0
      simp [hne.symm]
    · simp [h0]
  rw [Finset.sum_congr rfl fun k _ => hsplit k, Finset.sum_add_distrib, Finset.sum_ite_eq',
    Finset.sum_ite_eq']
  simp [hj₀, hj]

/-- The placed vector of a pair is the general lift of its free vector. -/
theorem pairLift_eq (hj₀ : j₀ ∈ freeCols I) {j : Fin n} (hj : j ∈ freeCols I)
    (hne : j ≠ j₀) (x y : ℤ) :
    pairLift A I h j₀ j x y = familyLift A I h (pairX I j₀ j x y) := by
  unfold pairLift familyLift
  have hv : (fun i' => (x : ℚ) * A i' j₀ + (y : ℚ) * A i' j) =
      fun i' => ∑ j' : freeCols I, ((pairX I j₀ j x y j' : ℤ) : ℚ) * A i' j' := by
    funext i'
    rw [← sum_free_two hj₀ hj hne (fun k => (x : ℚ) * A i' k) (fun k => (y : ℚ) * A i' k)]
    refine Finset.sum_congr rfl fun j' _ => ?_
    simp only [pairX]
    split_ifs <;> simp
  have he : (fun k => if k = j₀ then (h : ℚ) * x else if k = j then (h : ℚ) * y else 0) =
      fun k => if hk : k ∈ freeCols I then (h : ℚ) * (pairX I j₀ j x y ⟨k, hk⟩ : ℤ) else 0 := by
    funext k
    by_cases hk : k ∈ freeCols I
    · simp only [hk, ↓reduceDIte, pairX]
      split_ifs <;> simp
    · have h0 : k ≠ j₀ := fun e => hk (e ▸ hj₀)
      have h1 : k ≠ j := fun e => hk (e ▸ hj)
      simp [hk, h0, h1]
  rw [hv, he]

/-- A pair solving `x + t_j y = 0` modulo `d` has a congruent free vector. -/
theorem Hyp.pair_congr (H : Hyp A I h v j₀ l) {j : Fin n} (hj : j ∈ freeCols I)
    (hne : j ≠ j₀) (x y : ℤ)
    (hxy : (x : ZMod (dd A I h)) + tRes A I h v j₀ j * (y : ZMod (dd A I h)) = 0) :
    (dd A I h : ℤ) ∣ ∑ j' : freeCols I, (v ⬝ᵥ col A j') * pairX I j₀ j x y j' := by
  have hsum : ∑ j' : freeCols I, (v ⬝ᵥ col A j') * pairX I j₀ j x y j' =
      (v ⬝ᵥ col A j₀) * x + (v ⬝ᵥ col A j) * y := by
    rw [← sum_free_two H.free_j₀ hj hne (fun k => (v ⬝ᵥ col A k) * x)
      (fun k => (v ⬝ᵥ col A k) * y)]
    refine Finset.sum_congr rfl fun j' _ => ?_
    simp only [pairX]
    split_ifs <;> simp
  rw [hsum, ← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  have hu := ZMod.mul_inv_of_unit _ H.unit
  calc ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h)) * x + ((v ⬝ᵥ col A j : ℤ) : ZMod (dd A I h)) * y
      = ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h)) *
          ((x : ZMod (dd A I h)) + tRes A I h v j₀ j * (y : ZMod (dd A I h))) := by
        unfold tRes
        linear_combination (-(((v ⬝ᵥ col A j : ℤ) : ZMod (dd A I h)) * y)) * hu
    _ = 0 := by rw [hxy, mul_zero]

/-- Some free column other than `j₀` exists. -/
theorem Hyp.exists_other (H : Hyp A I h v j₀ l) (hn : r + 2 ≤ n) :
    ∃ j ∈ freeCols I, j ≠ j₀ := by
  have hs := sum_split H.injective (fun _ => (1 : ℚ))
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one,
    Fintype.card_coe] at hs
  have hc : n = r + (freeCols I).card := by exact_mod_cast hs
  exact Finset.exists_mem_ne (by omega) j₀

/-- The index type of the pair family. -/
abbrev PairIdx (I : Fin r → Fin n) (j₀ : Fin n) : Type :=
  {j : Fin n // j ∈ freeCols I ∧ j ≠ j₀} × Fin 2

/-- The pair family's free vectors span `Q^J`. -/
theorem Hyp.pair_span (H : Hyp A I h v j₀ l) (hn : r + 2 ≤ n) (p : Fin n → Fin 2 → ℤ × ℤ)
    (hp : PairsOK A I h v j₀ p) :
    Submodule.span ℚ (Set.range fun a : PairIdx I j₀ =>
      fun j' => (pairX I j₀ a.1.1 (p a.1.1 a.2).1 (p a.1.1 a.2).2 j' : ℚ)) = ⊤ := by
  set V := Submodule.span ℚ (Set.range fun a : PairIdx I j₀ =>
    fun j' => (pairX I j₀ a.1.1 (p a.1.1 a.2).1 (p a.1.1 a.2).2 j' : ℚ)) with hV
  have key : ∀ j (hj : j ∈ freeCols I) (hne : j ≠ j₀),
      (Pi.single ⟨j₀, H.free_j₀⟩ (1 : ℚ) : freeCols I → ℚ) ∈ V ∧
        (Pi.single ⟨j, hj⟩ (1 : ℚ) : freeCols I → ℚ) ∈ V := by
    intro j hj hne
    have hdet := (hp j hj hne).1
    have m0 : (fun j' => (pairX I j₀ j (p j 0).1 (p j 0).2 j' : ℚ)) ∈ V :=
      Submodule.subset_span ⟨(⟨j, hj, hne⟩, 0), rfl⟩
    have m1 : (fun j' => (pairX I j₀ j (p j 1).1 (p j 1).2 j' : ℚ)) ∈ V :=
      Submodule.subset_span ⟨(⟨j, hj, hne⟩, 1), rfl⟩
    have hD : ((p j 0).1 : ℚ) * (p j 1).2 - (p j 1).1 * (p j 0).2 ≠ 0 := by
      exact_mod_cast hdet
    constructor
    · have : (Pi.single ⟨j₀, H.free_j₀⟩ (1 : ℚ) : freeCols I → ℚ) =
          (((p j 0).1 : ℚ) * (p j 1).2 - (p j 1).1 * (p j 0).2)⁻¹ •
            (((p j 1).2 : ℚ) • (fun j' => (pairX I j₀ j (p j 0).1 (p j 0).2 j' : ℚ)) -
              ((p j 0).2 : ℚ) • (fun j' => (pairX I j₀ j (p j 1).1 (p j 1).2 j' : ℚ))) := by
        funext j'
        simp only [Pi.single_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul, pairX,
          Subtype.ext_iff]
        by_cases h0 : (j' : Fin n) = j₀
        · simp only [h0, ↓reduceIte]
          field_simp
        · by_cases h1 : (j' : Fin n) = j
          · simp only [h1, hne, ↓reduceIte]
            ring
          · simp [h0, h1]
      rw [this]
      exact V.smul_mem _ (V.sub_mem (V.smul_mem _ m0) (V.smul_mem _ m1))
    · have : (Pi.single ⟨j, hj⟩ (1 : ℚ) : freeCols I → ℚ) =
          (((p j 0).1 : ℚ) * (p j 1).2 - (p j 1).1 * (p j 0).2)⁻¹ •
            (((p j 0).1 : ℚ) • (fun j' => (pairX I j₀ j (p j 1).1 (p j 1).2 j' : ℚ)) -
              ((p j 1).1 : ℚ) • (fun j' => (pairX I j₀ j (p j 0).1 (p j 0).2 j' : ℚ))) := by
        funext j'
        simp only [Pi.single_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul, pairX,
          Subtype.ext_iff]
        by_cases h0 : (j' : Fin n) = j₀
        · simp only [h0, hne.symm, ↓reduceIte]
          ring
        · by_cases h1 : (j' : Fin n) = j
          · simp only [h1, hne, ↓reduceIte]
            field_simp
          · simp [h0, h1]
      rw [this]
      exact V.smul_mem _ (V.sub_mem (V.smul_mem _ m1) (V.smul_mem _ m0))
  have hsingle : ∀ j' : freeCols I, (Pi.single j' (1 : ℚ) : freeCols I → ℚ) ∈ V := by
    intro j'
    by_cases h0 : (j' : Fin n) = j₀
    · obtain ⟨j₁, hj₁, hne₁⟩ := H.exists_other hn
      have : j' = ⟨j₀, H.free_j₀⟩ := Subtype.ext h0
      rw [this]
      exact (key j₁ hj₁ hne₁).1
    · exact (key j' j'.2 h0).2
  refine Submodule.eq_top_iff'.mpr fun y => ?_
  rw [← Finset.univ_sum_single y]
  refine V.sum_mem fun j' _ => ?_
  have : (Pi.single j' (y j') : freeCols I → ℚ) = y j' • Pi.single j' (1 : ℚ) := by
    ext j''
    simp [Pi.single_apply]
  rw [this]
  exact V.smul_mem _ (hsingle j')

theorem pairLifting_holds : pairLifting := by
  intro r n A hn I h v j₀ l H p hp
  obtain ⟨h1, h2, h3⟩ := familyLifting_holds r n A hn I h v j₀ l H (PairIdx I j₀)
    (fun a => pairX I j₀ a.1.1 (p a.1.1 a.2).1 (p a.1.1 a.2).2)
    (fun a => H.pair_congr a.1.2.1 a.1.2.2 _ _ ((hp a.1.1 a.1.2.1 a.1.2.2).2 a.2))
    (H.pair_span hn p hp)
  have heq : ∀ j (hj : j ∈ freeCols I) (hne : j ≠ j₀) k,
      pairLift A I h j₀ j (p j k).1 (p j k).2 =
        familyLift A I h (pairX I j₀ j (p j k).1 (p j k).2) :=
    fun j hj hne k => pairLift_eq H.free_j₀ hj hne _ _
  refine ⟨?_, ?_, ?_⟩
  · intro j hj hne k
    rw [heq j hj hne k]
    exact h1 (⟨j, hj, hne⟩, k)
  · rw [← h2]
    congr 1
    ext w
    constructor
    · rintro ⟨j, hj, hne, k, rfl⟩
      exact ⟨(⟨j, hj, hne⟩, k), (heq j hj hne k).symm⟩
    · rintro ⟨⟨⟨j, hj, hne⟩, k⟩, rfl⟩
      exact ⟨j, hj, hne, k, (heq j hj hne k).symm⟩
  · intro T S hb j hj hne k i
    rw [heq j hj hne k]
    refine h3 T S ?_ ?_ (⟨j, hj, hne⟩, k) i
    · rintro ⟨⟨j', hj', hne'⟩, k'⟩ j''
      obtain ⟨hx, hy, -⟩ := hb j' hj' hne' k'
      have hT0 : 0 ≤ T := (abs_nonneg _).trans hx
      simp only [pairX]
      split_ifs
      · exact hx
      · exact hy
      · simpa using hT0
    · rintro ⟨⟨j', hj', hne'⟩, k'⟩
      obtain ⟨-, -, hs⟩ := hb j' hj' hne' k'
      have : ∑ j'' : freeCols I, |((pairX I j₀ j' (p j' k').1 (p j' k').2 j'' : ℤ) : ℚ)| =
          |((p j' k').1 : ℚ)| + |((p j' k').2 : ℚ)| := by
        rw [← sum_free_two H.free_j₀ hj' hne' (fun _ => |((p j' k').1 : ℚ)|)
          (fun _ => |((p j' k').2 : ℚ)|)]
        refine Finset.sum_congr rfl fun j'' _ => ?_
        simp only [pairX]
        split_ifs <;> simp
      simp only
      rw [this]
      exact hs

end Pairs

/-! The determinantal content certificate -/

section Minors

variable {r n : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n} {h : ℤ}
  {v : Fin r → ℤ} {j₀ : Fin n} {l : Fin r}

/-- Replacing pivot column `l` by `b_0` gives the minor `h (v b_0)`. -/
theorem Hyp.minor_swap (H : Hyp A I h v j₀ l) :
    (A.submatrix id (Function.update I l j₀)).det = h * (v ⬝ᵥ col A j₀) := by
  rw [← cramer_col, cramer_eq_adjugate_mulVec]
  simp only [mulVec, dotProduct, H.adj_row, col]
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem minorGcd_dvd (f : Fin r → Fin n) : minorGcd A ∣ (A.submatrix id f).det :=
  Finset.gcd_dvd (Finset.mem_univ f)

theorem minorContent_holds : minorContent := by
  intro r n A _ I h v j₀ l H
  have hg1 : minorGcd A ∣ h * delta A I h := H.h_mul_delta ▸ minorGcd_dvd I
  have hg2 : minorGcd A ∣ h * (v ⬝ᵥ col A j₀) := H.minor_swap ▸ minorGcd_dvd _
  obtain ⟨a, b, hab⟩ := H.coprime
  have hgh : minorGcd A ∣ h := by
    have : h = a * (h * delta A I h) + b * (h * (v ⬝ᵥ col A j₀)) := by
      linear_combination (-h) * hab
    rw [this]
    exact dvd_add (dvd_mul_of_dvd_right hg1 _) (dvd_mul_of_dvd_right hg2 _)
  refine ⟨hgh, ?_⟩
  have hg0 : 0 ≤ minorGcd A := Int.nonneg_of_normalize_eq_self Finset.normalize_gcd
  have hgne : minorGcd A ≠ 0 := by
    intro h0
    rw [h0, zero_dvd_iff] at hgh
    exact H.h_pos.ne' hgh
  have hgpos : (0 : ℚ) < minorGcd A := by exact_mod_cast lt_of_le_of_ne hg0 (Ne.symm hgne)
  have hgle : (minorGcd A : ℚ) ≤ h := by exact_mod_cast Int.le_of_dvd H.h_pos hgh
  have hΔD : |(Delta A I : ℚ)| ≤ maxMinor A := by
    have h1 := minor_le_maxMinor (A := A) I
    rw [← Int.cast_abs, ← Int.natCast_natAbs]
    exact_mod_cast h1
  have hΔ : |(Delta A I : ℚ)| = (h : ℚ) * dd A I h := by
    rw [← Int.cast_abs, H.abs_Delta]
    push_cast
    rfl
  rw [le_div_iff₀ hgpos]
  calc (dd A I h : ℚ) * minorGcd A ≤ (dd A I h : ℚ) * h :=
        mul_le_mul_of_nonneg_left hgle (Nat.cast_nonneg _)
    _ = |(Delta A I : ℚ)| := by rw [hΔ]; ring
    _ ≤ maxMinor A := hΔD

end Minors

/-! Hadamard's bound for sign matrices -/

section Hadamard

/-- Hadamard's inequality for a square sign matrix: `|det N| ≤ m^(m/2)`, by
AM-GM on the eigenvalues of `N Nᵀ`, whose trace is `m^2`. -/
theorem abs_det_sign_le {m : ℕ} (N : Matrix (Fin m) (Fin m) ℝ)
    (hN : ∀ i k, N i k = 1 ∨ N i k = -1) : |N.det| ≤ (m : ℝ) ^ ((m : ℝ) / 2) := by
  rcases Nat.eq_zero_or_pos m with hm | hm
  · subst hm
    simp
  have hP := posSemidef_self_mul_conjTranspose N
  have hdet : (N * Nᴴ).det = N.det ^ 2 := by
    rw [det_mul, det_conjTranspose, star_trivial, sq]
  have hsq : ∀ i k, N i k * N i k = 1 := by
    intro i k
    rcases hN i k with h1 | h1 <;> rw [h1] <;> norm_num
  have htr : (N * Nᴴ).trace = (m : ℝ) * m := by
    simp only [trace, diag, mul_apply, conjTranspose_apply, star_trivial, hsq,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
  have hev := hP.1.det_eq_prod_eigenvalues
  have htr' := hP.1.trace_eq_sum_eigenvalues
  simp only [RCLike.ofReal_real_eq_id, id] at hev htr'
  have hnn : ∀ i, 0 ≤ hP.1.eigenvalues i := hP.eigenvalues_nonneg
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have amgm := Real.geom_mean_le_arith_mean_weighted Finset.univ (fun _ => (m : ℝ)⁻¹)
    hP.1.eigenvalues (fun _ _ => by positivity)
    (by simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        field_simp)
    (fun i _ => hnn i)
  rw [Real.finsetProd_rpow _ _ (fun i _ => hnn i), ← Finset.mul_sum, ← htr', htr, ← hev,
    hdet] at amgm
  have h1 : (N.det ^ 2) ^ ((m : ℝ)⁻¹) ≤ m := by
    calc (N.det ^ 2) ^ ((m : ℝ)⁻¹) ≤ (m : ℝ)⁻¹ * (m * m) := amgm
      _ = m := by field_simp
  have h2 : N.det ^ 2 ≤ (m : ℝ) ^ m := by
    have := pow_le_pow_left₀ (by positivity) h1 m
    rwa [Real.rpow_inv_natCast_pow (by positivity) hm.ne'] at this
  have h3 : ((m : ℝ) ^ ((m : ℝ) / 2)) ^ 2 = (m : ℝ) ^ m := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hm'.le]
    norm_num
  rw [← h3, ← sq_abs] at h2
  exact (pow_le_pow_iff_left₀ (abs_nonneg _) (by positivity) two_ne_zero).mp h2

end Hadamard

/-! The sign specialization -/

section Sign

variable {r n : ℕ}

/-- The rational row operation `U`: retain row 0, replace row `i ≥ 1` by
half its difference from row 0. -/
def normU (r : ℕ) : Matrix (Fin (r + 1)) (Fin (r + 1)) ℚ :=
  fun i b => if i = 0 then (if b = 0 then 1 else 0)
    else (if b = i then 1 / 2 else if b = 0 then -1 / 2 else 0)

theorem signNormalize_cast {M : Matrix (Fin (r + 1)) (Fin n) ℤ} (hM : IsSignMatrix M)
    (i : Fin (r + 1)) (k : Fin n) :
    ((signNormalize M i k : ℤ) : ℚ) =
      if i = 0 then (M i k : ℚ) else ((M i k : ℚ) - M 0 k) / 2 := by
  unfold signNormalize
  by_cases hi : i = 0
  · subst hi
    simp
  · have hi' : (i : ℕ) ≠ 0 := fun e => hi (Fin.ext e)
    have h0 : (⟨0, i.pos⟩ : Fin (r + 1)) = 0 := rfl
    simp only [hi', hi, h0, ↓reduceIte]
    have h2 : (2 : ℤ) ∣ M i k - M 0 k := by
      rcases hM i k with h1 | h1 <;> rcases hM 0 k with h2 | h2 <;> rw [h1, h2] <;> decide
    rw [Int.cast_div h2 (by norm_num)]
    push_cast
    ring

theorem normU_mul {M : Matrix (Fin (r + 1)) (Fin n) ℤ} (hM : IsSignMatrix M) :
    (signNormalize M).map (Int.cast : ℤ → ℚ) = normU r * M.map (Int.cast : ℤ → ℚ) := by
  ext i k
  rw [map_apply, signNormalize_cast hM, mul_apply]
  by_cases hi : i = 0
  · subst hi
    simp [normU]
  · have hsplit : ∀ b : Fin (r + 1),
        normU r i b * (M.map (Int.cast : ℤ → ℚ)) b k =
          (if b = i then 1 / 2 * (M i k : ℚ) else 0) +
            (if b = 0 then -1 / 2 * (M 0 k : ℚ) else 0) := by
      intro b
      by_cases hb : b = i
      · subst hb
        simp [normU, hi]
      · by_cases hb0 : b = 0
        · subst hb0
          simp [normU, hi, hb]
        · simp [normU, hi, hb, hb0]
    rw [Finset.sum_congr rfl fun b _ => hsplit b, Finset.sum_add_distrib, Finset.sum_ite_eq',
      Finset.sum_ite_eq']
    simp only [Finset.mem_univ, ↓reduceIte, hi]
    ring

theorem det_normU (r : ℕ) : (normU r).det = (1 / 2) ^ r := by
  rw [det_of_isLowerTriangular]
  · rw [Fin.prod_univ_succ]
    simp [normU, Fin.succ_ne_zero]
  · intro i b hib
    have hlt : i < b := OrderDual.toDual_lt_toDual.mp hib
    have hb0 : b ≠ 0 := by
      rintro rfl
      exact absurd hlt (Fin.not_lt_zero i)
    have hbi : b ≠ i := ne_of_gt hlt
    simp [normU, hb0, hbi]

/-- Every r-column minor of the normalized matrix is the minor of `M`
divided by `2^(r-1)`. -/
theorem det_signNormalize_minor {M : Matrix (Fin (r + 1)) (Fin n) ℤ} (hM : IsSignMatrix M)
    (f : Fin (r + 1) → Fin n) :
    (((signNormalize M).submatrix id f).det : ℚ) = (1 / 2) ^ r * ((M.submatrix id f).det : ℚ) := by
  have e1 : ∀ N : Matrix (Fin (r + 1)) (Fin (r + 1)) ℤ,
      ((N.det : ℤ) : ℚ) = (N.map (Int.cast : ℤ → ℚ)).det :=
    fun N => (Int.castRingHom ℚ).map_det N
  rw [e1, e1]
  have : ((signNormalize M).submatrix id f).map (Int.cast : ℤ → ℚ) =
      normU r * (M.submatrix id f).map (Int.cast : ℤ → ℚ) := by
    ext i k
    have := congrFun (congrFun (normU_mul hM) i) (f k)
    simpa [mul_apply] using this
  rw [this, det_mul, det_normU]

theorem intKer_iff {m : ℕ} (N : Matrix (Fin m) (Fin n) ℤ) (w : Fin n → ℤ) :
    N *ᵥ w = 0 ↔ N.map (Int.cast : ℤ → ℚ) *ᵥ (fun k => (w k : ℚ)) = 0 := by
  constructor
  · intro h0
    funext i
    have := congrArg (Int.cast : ℤ → ℚ) (congrFun h0 i)
    simpa [mulVec, dotProduct] using this
  · intro h0
    funext i
    have := congrFun h0 i
    simp only [mulVec, dotProduct, map_apply, Pi.zero_apply] at this ⊢
    exact_mod_cast this

theorem signSpecialization_holds : signSpecialization := by
  intro r n M hM hn
  cases r with
  | zero =>
    refine ⟨?_, ?_, fun I h v j₀ l => l.elim0⟩
    · ext w
      simp only [kerQ, LinearMap.mem_ker]
      exact ⟨fun _ => Subsingleton.elim _ _, fun _ => Subsingleton.elim _ _⟩
    · intro w
      exact ⟨fun _ => Subsingleton.elim _ _, fun _ => Subsingleton.elim _ _⟩
  | succ r =>
    have hU : IsUnit (normU r).det := by
      rw [det_normU]
      exact isUnit_iff_ne_zero.mpr (by positivity)
    have hiff : ∀ w : Fin n → ℚ, (signNormalize M).map (Int.cast : ℤ → ℚ) *ᵥ w = 0 ↔
        M.map (Int.cast : ℤ → ℚ) *ᵥ w = 0 := by
      intro w
      rw [normU_mul hM, ← mulVec_mulVec]
      constructor
      · intro h0
        have := congrArg (fun y => (normU r)⁻¹ *ᵥ y) h0
        simp only [mulVec_mulVec, mulVec_zero] at this
        rwa [← Matrix.mul_assoc, nonsing_inv_mul _ hU, Matrix.one_mul] at this
      · intro h0
        rw [h0, mulVec_zero]
    refine ⟨?_, ?_, ?_⟩
    · ext w
      simp only [kerQ, LinearMap.mem_ker, mulVecLin_apply]
      exact hiff w
    · intro w
      rw [intKer_iff, intKer_iff]
      exact hiff _
    intro I h v j₀ l H
    set A := signNormalize M with hA
    have hh : (0 : ℚ) < h := by exact_mod_cast H.h_pos
    have hdpos : (0 : ℚ) < dd A I h := by exact_mod_cast H.dd_pos
    have hdh : (dd A I h : ℚ) * h = |(Delta A I : ℚ)| := by
      rw [← Int.cast_abs, H.abs_Delta]
      push_cast
      ring
    have hΔ : (Delta A I : ℚ) = (1 / 2) ^ r * ((pivot M I).det : ℚ) :=
      det_signNormalize_minor hM I
    refine ⟨?_, ?_⟩
    · simp only [Nat.add_sub_cancel]
      rw [eq_div_iff (by positivity)]
      have : |(Delta A I : ℚ)| = (1 / 2) ^ r * |((pivot M I).det : ℚ)| := by
        rw [hΔ, abs_mul, abs_of_pos (by positivity)]
      calc (dd A I h : ℚ) * (2 ^ r * h) = 2 ^ r * ((dd A I h : ℚ) * h) := by ring
        _ = 2 ^ r * ((1 / 2) ^ r * |((pivot M I).det : ℚ)|) := by rw [hdh, this]
        _ = |((pivot M I).det : ℚ)| := by
          rw [← mul_assoc, ← mul_pow]
          norm_num
    intro p hp T S hb
    simp only [Nat.add_sub_cancel]
    -- `D_A ≤ (r+1)^((r+1)/2) / 2^r` by Hadamard
    have hD : (maxMinor A : ℝ) ≤ ((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) / 2 ^ r := by
      have hne : (Finset.univ : Finset (Fin (r + 1) → Fin n)).Nonempty :=
        Finset.univ_nonempty_iff.mpr ⟨fun _ => j₀⟩
      obtain ⟨f, -, hf⟩ := Finset.exists_mem_eq_sup _ hne
        (fun f : Fin (r + 1) → Fin n => (A.submatrix id f).det.natAbs)
      rw [maxMinor, hf]
      have h1 := det_signNormalize_minor hM f
      have h2 : (((A.submatrix id f).det : ℤ) : ℝ) =
          (1 / 2) ^ r * (((M.submatrix id f).det : ℤ) : ℝ) := by
        have := congrArg (Rat.cast : ℚ → ℝ) h1
        simp only [Rat.cast_mul, Rat.cast_pow, Rat.cast_intCast, Rat.cast_div, Rat.cast_one,
          Rat.cast_ofNat] at this
        exact this
      have h3 : |(((M.submatrix id f).det : ℤ) : ℝ)| ≤
          ((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) := by
        have e : (((M.submatrix id f).det : ℤ) : ℝ) =
            ((M.submatrix id f).map (Int.cast : ℤ → ℝ)).det :=
          (Int.castRingHom ℝ).map_det _
        rw [e]
        refine abs_det_sign_le _ fun i k => ?_
        rcases hM i (f k) with h4 | h4
        · left
          simp [h4]
        · right
          simp [h4]
      rw [Nat.cast_natAbs, Int.cast_abs, h2, abs_mul, abs_of_pos (by positivity)]
      calc ((1 : ℝ) / 2) ^ r * |(((M.submatrix id f).det : ℤ) : ℝ)|
          ≤ ((1 : ℝ) / 2) ^ r * ((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) := by
            gcongr
        _ = ((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) / 2 ^ r := by
            rw [div_pow, one_pow]
            ring
    obtain ⟨j₁, hj₁, hne₁⟩ := H.exists_other hn
    have hS0 : (0 : ℝ) ≤ S := by
      obtain ⟨-, -, hs⟩ := hb j₁ hj₁ hne₁ 0
      have : (0 : ℚ) ≤ S := le_trans (by positivity) hs
      exact_mod_cast this
    have hdR : (0 : ℝ) < dd A I h := by exact_mod_cast hdpos
    have hbound : max ((h : ℝ) * T) ((S : ℝ) * maxMinor A / dd A I h) ≤
        max ((h : ℝ) * T) ((S : ℝ) * ((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) /
          (2 ^ r * dd A I h)) := by
      refine max_le_max le_rfl ?_
      calc (S : ℝ) * maxMinor A / dd A I h
          ≤ (S : ℝ) * (((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) / 2 ^ r) / dd A I h := by
            gcongr
        _ = (S : ℝ) * ((r + 1 : ℕ) : ℝ) ^ (((r + 1 : ℕ) : ℝ) / 2) / (2 ^ r * dd A I h) := by
            field_simp
    refine ⟨hbound, fun j hj hne k i => le_trans ?_ hbound⟩
    have := ((pairLifting_holds (r + 1) n A hn I h v j₀ l H p hp).2.2 T S hb j hj hne k i)
    exact_mod_cast this

end Sign

theorem claim : statement :=
  ⟨pairLifting_holds, minorContent_holds, signSpecialization_holds, familyLifting_holds⟩

end Collatz.L784
