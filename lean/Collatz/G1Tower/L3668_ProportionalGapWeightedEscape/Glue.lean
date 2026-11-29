/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Glue.lean -- the lattices `L_h = E_h(S_h)` and `N_h = E_h(B_h)` in `ℝ^61`: ranks, the index as a covolume ratio,
and the shortest vector of `L_h`.
-/
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Index
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Lattice

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem Ehx_apply_some (h : ℕ) (x : Vec) (p : Fin 3 × Fin 20) :
    Ehx h x (some p) = (2 : ℝ) ^ pp h * (x p : ℝ) := rfl

theorem Ehx_apply_none (h : ℕ) (x : Vec) : Ehx h x none = (c1 h x : ℝ) := rfl

/-- `E_h` as an additive map. -/
noncomputable def Eadd {h : ℕ} (hh : 1 ≤ h) : Vec →+ Euc :=
  AddMonoidHom.mk' (Ehx h) fun x y => by
    ext i
    rcases i with _ | p
    · simp [Ehx_apply_none, c1_add (Or.inl rfl : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1) hh]
    · simp [Ehx_apply_some]; ring

theorem Eadd_apply {h : ℕ} (hh : 1 ≤ h) (x : Vec) : Eadd hh x = Ehx h x := rfl

theorem Eadd_injective {h : ℕ} (hh : 1 ≤ h) : Function.Injective (Eadd hh) := by
  rw [injective_iff_map_eq_zero]
  intro x hx
  ext p
  have := congrArg (fun v : Euc => v (some p)) hx
  simp only [Eadd_apply, Ehx_apply_some, PiLp.zero_apply] at this
  have h2 : (2 : ℝ) ^ pp h ≠ 0 := by positivity
  have := (mul_eq_zero.1 this).resolve_left h2
  simpa using this


theorem Bh_eq_ker (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (N : ℕ)
    (hNZ : (N : ℤ) = 3 ^ eh h) :
    (Bh η h : Set Vec) =
      ((c0mod η hη hh N).ker.map (Sspan h).subtype : AddSubgroup Vec) := by
  ext x
  constructor
  · rintro ⟨hx, hd⟩
    refine ⟨⟨x, (mem_Sspan hh).2 hx⟩, ?_, rfl⟩
    rw [SetLike.mem_coe, AddMonoidHom.mem_ker, c0mod_apply, ZMod.intCast_zmod_eq_zero_iff_dvd, hNZ]
    exact hd
  · rintro ⟨s, hs, rfl⟩
    rw [SetLike.mem_coe, AddMonoidHom.mem_ker, c0mod_apply, ZMod.intCast_zmod_eq_zero_iff_dvd, hNZ] at hs
    exact ⟨(mem_Sspan hh).1 s.2, hs⟩

/-- `B_h` as an additive subgroup. -/
def BS (η : ℤ) (h : ℕ) : AddSubgroup Vec := AddSubgroup.closure (Bh η h)

theorem coe_BS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    (BS η h : Set Vec) = Bh η h := by
  obtain ⟨N, hN⟩ : ∃ N : ℕ, N = 3 ^ eh h := ⟨_, rfl⟩
  have hNZ : (N : ℤ) = 3 ^ eh h := by rw [hN]; push_cast; rfl
  unfold BS
  rw [Bh_eq_ker η hη hh N hNZ, AddSubgroup.closure_eq]

theorem BS_le (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) : BS η h ≤ Sspan h := by
  intro x hx
  have : x ∈ Bh η h := by rw [← coe_BS η hη hh]; exact hx
  exact (mem_Sspan hh).2 this.1

/-- `L_h` as an additive subgroup of `ℝ^61`. -/
noncomputable def LS {h : ℕ} (hh : 1 ≤ h) : AddSubgroup Euc := AddSubgroup.map (Eadd hh) (Sspan h)

/-- `N_h` as an additive subgroup of `ℝ^61`. -/
noncomputable def NS (η : ℤ) {h : ℕ} (hh : 1 ≤ h) : AddSubgroup Euc :=
  AddSubgroup.map (Eadd hh) (BS η h)

theorem coe_LS {h : ℕ} (hh : 1 ≤ h) : (LS hh : Set Euc) = Lh h := by
  unfold LS Lh
  rw [AddSubgroup.coe_map]
  congr 1
  ext x
  exact mem_Sspan hh

theorem coe_NS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) : (NS η hh : Set Euc) = Nh η h := by
  unfold NS Nh
  rw [AddSubgroup.coe_map, coe_BS η hη hh]
  rfl

theorem NS_le_LS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) : NS η hh ≤ LS hh :=
  AddSubgroup.map_mono (BS_le η hη hh)

theorem relIndex_NS_LS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    (NS η hh).relIndex (LS hh) = 3 ^ eh h := by
  unfold NS LS
  rw [AddSubgroup.relIndex_map_map_of_injective _ _ (Eadd_injective hh)]
  exact relIndex_eq η hη hh

theorem span_Nh (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    Submodule.span ℤ (Nh η h) = (NS η hh).toIntSubmodule := by
  have : ((NS η hh).toIntSubmodule : Set Euc) = Nh η h := coe_NS η hη hh
  rw [← this, Submodule.span_eq]

theorem span_Lh {h : ℕ} (hh : 1 ≤ h) :
    Submodule.span ℤ (Lh h) = (LS hh).toIntSubmodule := by
  have : ((LS hh).toIntSubmodule : Set Euc) = Lh h := coe_LS hh
  rw [← this, Submodule.span_eq]

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

/-- `S_h` as a `ℤ`-submodule. -/
noncomputable abbrev SSub (h : ℕ) : Submodule ℤ Vec := Submodule.span ℤ (Sh 3 h)

theorem finrank_SSub {h : ℕ} (hh : 1 ≤ h) : Module.finrank ℤ (SSub h) = 55 :=
  (lattice_part (by decide : Odd (3 : ℕ)) le_rfl hh).2.2

/-- the multiples `3^e • S_h` lie in `B_h`. -/
theorem smul_mem_BS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) {x : Vec} (hx : x ∈ SSub h) :
    ((3 : ℤ) ^ eh h) • x ∈ BS η h := by
  have hxS : x ∈ Sspan h := hx
  have hS : ((3 : ℤ) ^ eh h) • x ∈ Sspan h := AddSubgroup.zsmul_mem _ hxS _
  rw [← SetLike.mem_coe, coe_BS η hη hh]
  refine ⟨(mem_Sspan hh).1 hS, ?_⟩
  let f : Vec →+ ℤ := AddMonoidHom.mk' (c0 η h) (c0_add hη hh)
  have : c0 η h (((3 : ℤ) ^ eh h) • x) = ((3 : ℤ) ^ eh h) * c0 η h x := by
    have := map_zsmul f ((3 : ℤ) ^ eh h) x
    simpa [f] using this
  rw [this]
  exact dvd_mul_right _ _


theorem LS_eq_map {h : ℕ} (hh : 1 ≤ h) :
    (LS hh).toIntSubmodule = Submodule.map (Eadd hh).toIntLinearMap (SSub h) := by
  ext y
  exact Iff.rfl

theorem NS_eq_map (η : ℤ) {h : ℕ} (hh : 1 ≤ h) :
    (NS η hh).toIntSubmodule = Submodule.map (Eadd hh).toIntLinearMap (BS η h).toIntSubmodule := by
  ext y
  exact Iff.rfl

theorem finrank_BS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    Module.finrank ℤ (BS η h).toIntSubmodule = 55 := by
  have hle : (BS η h).toIntSubmodule ≤ SSub h := BS_le η hη hh
  apply le_antisymm
  · have := Submodule.finrank_mono hle
    rwa [finrank_SSub hh] at this
  · let φ : Vec →ₗ[ℤ] Vec := ((3 : ℤ) ^ eh h) • LinearMap.id
    have hinj : Function.Injective φ := by
      intro x y hxy
      simp only [φ, LinearMap.smul_apply, LinearMap.id_apply] at hxy
      exact smul_right_injective Vec (pow_ne_zero _ (by norm_num : (3 : ℤ) ≠ 0)) hxy
    have h1 : Submodule.map φ (SSub h) ≤ (BS η h).toIntSubmodule := by
      rintro _ ⟨x, hx, rfl⟩
      exact smul_mem_BS η hη hh hx
    have h2 := Submodule.finrank_mono h1
    have h3 := (Submodule.equivMapOfInjective φ hinj (SSub h)).finrank_eq
    rw [← h3, finrank_SSub hh] at h2
    exact h2

theorem finrank_LS {h : ℕ} (hh : 1 ≤ h) : Module.finrank ℤ (LS hh).toIntSubmodule = 55 := by
  rw [LS_eq_map hh, ← LinearEquiv.finrank_eq
    (Submodule.equivMapOfInjective (Eadd hh).toIntLinearMap (Eadd_injective hh) (SSub h)),
    finrank_SSub hh]

theorem finrank_NS (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    Module.finrank ℤ (NS η hh).toIntSubmodule = 55 := by
  rw [NS_eq_map η hh, ← LinearEquiv.finrank_eq
    (Submodule.equivMapOfInjective (Eadd hh).toIntLinearMap (Eadd_injective hh)
      (BS η h).toIntSubmodule), finrank_BS η hη hh]

instance LS_free {h : ℕ} (hh : 1 ≤ h) : Module.Free ℤ (LS hh).toIntSubmodule := by
  rw [LS_eq_map hh]
  exact Module.Free.of_equiv
    (Submodule.equivMapOfInjective (Eadd hh).toIntLinearMap (Eadd_injective hh) (SSub h))

instance LS_finite {h : ℕ} (hh : 1 ≤ h) : Module.Finite ℤ (LS hh).toIntSubmodule := by
  rw [LS_eq_map hh]
  exact Module.Finite.equiv
    (Submodule.equivMapOfInjective (Eadd hh).toIntLinearMap (Eadd_injective hh) (SSub h))

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

/-- A chosen basis of `L_h`. -/
noncomputable def bLof {h : ℕ} (hh : 1 ≤ h) : Module.Basis (Fin 55) ℤ (LS hh).toIntSubmodule :=
  Module.finBasisOfFinrankEq ℤ _ (finrank_LS hh)

theorem wL_indep {h : ℕ} (hh : 1 ≤ h) :
    LinearIndependent ℝ (fun i => ((bLof hh i : (LS hh).toIntSubmodule) : Euc)) := by
  classical
  set bL := bLof hh with hbL
  have h1 : LinearIndependent ℤ (fun i => ((bL i : (LS hh).toIntSubmodule) : Euc)) :=
    bL.linearIndependent.map' (LS hh).toIntSubmodule.subtype (by simp)
  have hmem : ∀ i, ∃ x : Vec, Eadd hh x = ((bL i : (LS hh).toIntSubmodule) : Euc) := by
    intro i
    obtain ⟨x, _, hx⟩ := (bL i).2
    exact ⟨x, hx⟩
  choose x hx using hmem
  have h2 : LinearIndependent ℤ x := by
    rw [Fintype.linearIndependent_iff] at h1 ⊢
    intro c hc i
    refine h1 c ?_ i
    have : Eadd hh (∑ i, c i • x i) = 0 := by rw [hc, map_zero]
    rw [map_sum] at this
    simpa only [map_zsmul, hx] using this
  have h3 : LinearIndependent ℝ (fun i => algebraMap ℤ ℝ ∘ x i) :=
    linearIndependent_algebraMap_comp_iff.2 h2
  let Dm : (Fin 3 × Fin 20 → ℝ) →ₗ[ℝ] (Fin 3 × Fin 20 → ℝ) :=
    LinearMap.pi fun p => ((2 : ℝ) ^ pp h) • LinearMap.proj p
  have hDinj : Function.Injective Dm := by
    intro y y' hyy
    ext p
    have := congrFun hyy p
    simp only [Dm, LinearMap.pi_apply, LinearMap.smul_apply, LinearMap.proj_apply,
      smul_eq_mul] at this
    exact mul_left_cancel₀ (by positivity) this
  have h4 := h3.map' Dm (LinearMap.ker_eq_bot.2 hDinj)
  let πm : Euc →ₗ[ℝ] (Fin 3 × Fin 20 → ℝ) :=
    LinearMap.pi fun p => (EuclideanSpace.proj (some p) : Euc →L[ℝ] ℝ).toLinearMap
  refine LinearIndependent.of_comp πm ?_
  convert h4 using 1
  ext i p
  simp only [Function.comp_apply, πm, LinearMap.pi_apply, Dm, LinearMap.smul_apply,
    LinearMap.proj_apply, smul_eq_mul]
  rw [← hx i]
  simp [Eadd_apply, Ehx_apply_some]

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem change_basis (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (b : Module.Basis (Fin 55) ℤ ↥(Submodule.span ℤ (Nh η h))) :
    ∃ M : Matrix (Fin 55) (Fin 55) ℤ, M.det.natAbs = 3 ^ eh h ∧
      ∀ i, ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc) =
        ∑ j, (M i j : ℝ) • ((bLof hh j : (LS hh).toIntSubmodule) : Euc) := by
  classical
  have hspan := span_Nh η hη hh
  let b₁ : Module.Basis (Fin 55) ℤ (NS η hh).toIntSubmodule :=
    b.map (LinearEquiv.ofEq _ _ hspan)
  have hb₁ : ∀ i, ((b₁ i : (NS η hh).toIntSubmodule) : Euc) =
      ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc) := fun i => by
    simp [b₁]
  have hdet := AddSubgroup.relIndex_eq_natAbs_det (NS η hh) (LS hh) (NS_le_LS η hη hh) b₁
    (bLof hh)
  rw [relIndex_NS_LS η hη hh] at hdet
  set v : Fin 55 → (LS hh).toIntSubmodule := fun i => ⟨b₁ i, NS_le_LS η hη hh (SetLike.coe_mem _)⟩
    with hv
  refine ⟨Matrix.of fun i j => (bLof hh).repr (v i) j, ?_, ?_⟩
  · have : (Matrix.of fun i j => (bLof hh).repr (v i) j).det = (bLof hh).det v := by
      rw [Module.Basis.det_apply, ← Matrix.det_transpose]
      congr 1
    rw [this, hdet]
  · intro i
    rw [← hb₁ i]
    have := (bLof hh).sum_repr (v i)
    have h2 := congrArg (fun y : (LS hh).toIntSubmodule => (y : Euc)) this
    simp only [Submodule.coe_sum] at h2
    show ((v i : (LS hh).toIntSubmodule) : Euc) = _
    rw [← h2]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Submodule.coe_smul, Matrix.of_apply, Int.cast_smul_eq_zsmul ℝ]

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 InnerProductSpace

namespace Collatz.L3668

theorem Lh_iff_comb {h : ℕ} (hh : 1 ≤ h) (y : Euc) :
    y ∈ Lh h ↔ ∃ z : Fin 55 → ℤ,
      y = ∑ i, (z i : ℝ) • ((bLof hh i : (LS hh).toIntSubmodule) : Euc) := by
  constructor
  · intro hy
    have hyL : y ∈ (LS hh).toIntSubmodule := by
      have : y ∈ (LS hh : Set Euc) := by rw [coe_LS hh]; exact hy
      exact this
    refine ⟨fun j => (bLof hh).repr ⟨y, hyL⟩ j, ?_⟩
    have := (bLof hh).sum_repr ⟨y, hyL⟩
    have h2 := congrArg (fun y : (LS hh).toIntSubmodule => (y : Euc)) this
    simp only [Submodule.coe_sum, Submodule.coe_smul] at h2
    refine h2.symm.trans (Finset.sum_congr rfl fun i _ => ?_)
    exact (Int.cast_smul_eq_zsmul ℝ _ _).symm
  · rintro ⟨z, rfl⟩
    have : ∑ i, (z i : ℝ) • ((bLof hh i : (LS hh).toIntSubmodule) : Euc) =
        ((∑ i, z i • bLof hh i : (LS hh).toIntSubmodule) : Euc) := by
      simp only [Submodule.coe_sum, Submodule.coe_smul]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Int.cast_smul_eq_zsmul ℝ]
    rw [this, ← coe_LS hh]
    exact (∑ i, z i • bLof hh i).2

theorem lattice_main (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h)
    (b : Module.Basis (Fin 55) ℤ ↥(Submodule.span ℤ (Nh η h))) :
    LinearIndependent ℝ (fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc)) ∧
    0 < (gramM (fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc))).det ∧
    ∃ y ∈ Lh h, y ≠ 0 ∧ (∀ y' ∈ Lh h, y' ≠ 0 → ‖y‖ ≤ ‖y'‖) ∧
      (‖y‖ ^ 2 / 55) ^ 55 * ((3 : ℝ) ^ eh h) ^ 2 ≤
        (gramM (fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc))).det := by
  classical
  obtain ⟨M, hM, hb⟩ := change_basis η hη hh b
  have hMdet : (M.det : ℝ) ^ 2 = ((3 : ℝ) ^ eh h) ^ 2 := by
    have : (M.det).natAbs = 3 ^ eh h := hM
    have h2 : ((M.det).natAbs : ℤ) = |M.det| := Int.natCast_natAbs _
    have h3 : (M.det : ℝ) ^ 2 = ((|M.det| : ℤ) : ℝ) ^ 2 := by
      push_cast; rw [sq_abs]
    rw [h3, ← h2, this]; push_cast; rfl
  obtain ⟨hvind, hpos, y, ⟨z, hz0, hy⟩, hzmin, hzG⟩ :=
    lattice_abstract (fun i => ((b i : ↥(Submodule.span ℤ (Nh η h))) : Euc))
      (fun j => ((bLof hh j : (LS hh).toIntSubmodule) : Euc)) (wL_indep hh) M ((3 : ℝ) ^ eh h)
      hMdet (by positivity) hb
  refine ⟨hvind, hpos, y, ?_, ?_, ?_, hzG⟩
  · exact (Lh_iff_comb hh _).2 ⟨z, hy⟩
  · intro h0
    apply hz0
    rw [h0] at hy
    exact funext fun i => by
      simpa using Fintype.linearIndependent_iff.1 (wL_indep hh) (fun i => (z i : ℝ)) hy.symm i
  · intro y' hy' hy'0
    obtain ⟨z', hz'⟩ := (Lh_iff_comb hh y').1 hy'
    have hz'0 : z' ≠ 0 := by
      intro h0
      apply hy'0
      rw [hz']
      simp only [h0, Pi.zero_apply, Int.cast_zero, zero_smul, Finset.sum_const_zero]
    exact hzmin y' ⟨z', hz'0, hz'⟩

end Collatz.L3668
end
