/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Lat.lean -- the completion of a
saturated sublattice basis for claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* The kernel of an integer matrix is saturated, so the quotient is free; a section of the
  quotient map splits the lattice and extends a basis of the kernel to a basis of the lattice
  (`exists_complete_aux`, `exists_complete`).
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Det

namespace Collatz.L11745

open Matrix Module

/-- A basis of a saturated sublattice extends to a basis of the whole lattice. -/
theorem exists_complete_aux {ι : Type} [Fintype ι] [DecidableEq ι] {m : ℕ}
    (K : Submodule ℤ (ι → ℤ)) [Module.Free ℤ ((ι → ℤ) ⧸ K)] (b : Basis (Fin m) ℤ K) :
    ∃ (r : ℕ) (e : Fin m ⊕ Fin r ≃ ι) (f : Fin r → ι → ℤ),
      IsUnit (Matrix.of fun a c : Fin m ⊕ Fin r =>
        (Sum.elim (fun i => ((b i : K) : ι → ℤ)) f a) (e c)).det := by
  obtain ⟨σ, hσ⟩ := Module.projective_lifting_property K.mkQ (LinearMap.id)
    (Submodule.mkQ_surjective K)
  set Qt := (ι → ℤ) ⧸ K with hQt
  set bQ := Module.finBasis ℤ Qt with hbQ
  set r := finrank ℤ Qt with hr
  set Φ : (K × Qt) →ₗ[ℤ] (ι → ℤ) := K.subtype.coprod σ with hΦdef
  have hσ' : ∀ q, K.mkQ (σ q) = q := fun q => by
    have := congrArg (fun g => g q) hσ
    simpa using this
  have hΦ : Function.Bijective Φ := by
    constructor
    · rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      rintro ⟨k, q⟩ hkq
      simp only [hΦdef, LinearMap.coprod_apply, Submodule.subtype_apply] at hkq
      have h1 : q = 0 := by
        have := congrArg K.mkQ hkq
        have hk0 : K.mkQ (k : ι → ℤ) = 0 := by
          rw [← LinearMap.mem_ker, Submodule.ker_mkQ]; exact k.2
        rw [map_add, map_zero, hσ', hk0, zero_add] at this
        exact this
      subst h1
      simp only [map_zero, add_zero] at hkq
      have : k = 0 := Subtype.ext hkq
      rw [this]; rfl
    · intro x
      refine ⟨(⟨x - σ (K.mkQ x), ?_⟩, K.mkQ x), ?_⟩
      · have h0 : K.mkQ (x - σ (K.mkQ x)) = 0 := by rw [map_sub, hσ', sub_self]
        have h1 : x - σ (K.mkQ x) ∈ LinearMap.ker K.mkQ := h0
        rwa [Submodule.ker_mkQ] at h1
      · simp [hΦdef]
  set eqv := LinearEquiv.ofBijective Φ hΦ with heqv
  set v : Basis (Fin m ⊕ Fin r) ℤ (ι → ℤ) := (b.prod bQ).map eqv with hv
  set ε := v.indexEquiv (Pi.basisFun ℤ ι) with hε
  refine ⟨r, ε, fun s => σ (bQ s), ?_⟩
  have hv' : ∀ a, v a = Sum.elim (fun i => ((b i : K) : ι → ℤ)) (fun s => σ (bQ s)) a := by
    intro a
    rcases a with i | s
    · simp [hv, heqv, hΦdef]
    · simp [hv, heqv, hΦdef]
  have hunit := Basis.isUnit_det (Pi.basisFun ℤ ι) (v.reindex ε)
  rw [Basis.det_apply] at hunit
  have hM : (Matrix.of fun a c : Fin m ⊕ Fin r =>
      (Sum.elim (fun i => ((b i : K) : ι → ℤ)) (fun s => σ (bQ s)) a) (ε c)) =
      (((Pi.basisFun ℤ ι).toMatrix (v.reindex ε)).submatrix ε ε)ᵀ := by
    ext a c
    simp [Basis.toMatrix_apply, hv']
  have hfin : IsUnit (Matrix.of fun a c : Fin m ⊕ Fin r =>
      (Sum.elim (fun i => ((b i : K) : ι → ℤ)) (fun s => σ (bQ s)) a) (ε c)).det := by
    rw [hM, det_transpose, det_submatrix_equiv_self]
    exact hunit
  exact hfin

/-- A basis of the integer kernel of `A` extends to a basis of the whole lattice
(the kernel is saturated). -/
theorem exists_complete {ι : Type} [Fintype ι] [DecidableEq ι] {ρ m : ℕ}
    (A : Matrix (Fin ρ) ι ℤ) (b : Basis (Fin m) ℤ (LinearMap.ker A.mulVecLin)) :
    ∃ (r : ℕ) (e : Fin m ⊕ Fin r ≃ ι) (f : Fin r → ι → ℤ),
      IsUnit (Matrix.of fun a c : Fin m ⊕ Fin r =>
        (Sum.elim (fun i => ((b i : LinearMap.ker A.mulVecLin) : ι → ℤ)) f a) (e c)).det := by
  have : Module.Free ℤ ((ι → ℤ) ⧸ LinearMap.ker A.mulVecLin) := by
    have : Module.Free ℤ (LinearMap.range A.mulVecLin) := inferInstance
    exact Module.Free.of_equiv (A.mulVecLin.quotKerEquivRange).symm
  exact exists_complete_aux _ b

end Collatz.L11745
