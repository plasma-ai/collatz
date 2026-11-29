/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Finite.lean -- the finite `T = 255`
leg of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* A right inverse modulo `3` makes the contact matrix surjective over `Q` (`surj_of_cert`), so
  the contact kernel has rank `157 - 99 = 58` (`rank_contact`).
* A left inverse modulo `3` of the stack makes the forbidden-row map injective on the kernel
  (`forbidden_inj`); the forbidden-row map is the contact matrix times the partner
  (`forbidden_eq`), which gives the rank `58` of the image and the trivial intersection of
  the partner image with the kernel (`finite255_proof`).
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.FiniteLeft

namespace Collatz.L11745

open Matrix

/-- `det M != 0` when `M = 1` modulo 3. -/
theorem det_ne_zero_of_one {n : Type} [Fintype n] [DecidableEq n] (M : Matrix n n ℤ)
    (h : M.map (Int.castRingHom (ZMod 3)) = 1) : M.det ≠ 0 := by
  intro h0
  have h2 : (Int.castRingHom (ZMod 3)) M.det = (M.map (Int.castRingHom (ZMod 3))).det :=
    RingHom.map_det _ M
  rw [h, h0] at h2
  simp at h2

theorem det_ne_zero_rat {n : Type} [Fintype n] [DecidableEq n] (M : Matrix n n ℤ)
    (h : M.map (Int.castRingHom (ZMod 3)) = 1) : (M.map (Int.cast : ℤ → ℚ)).det ≠ 0 := by
  have hd := det_ne_zero_of_one M h
  have : (M.map (Int.cast : ℤ → ℚ)).det = ((M.det : ℤ) : ℚ) := by
    have := RingHom.map_det (Int.castRingHom ℚ) M
    simpa using this.symm
  rw [this]
  exact_mod_cast hd

/-- A mod-3 left inverse makes `A` injective over `Q`. -/
theorem inj_of_cert {m n : Type} [Fintype m] [Fintype n] [DecidableEq n]
    (A : Matrix m n ℤ) (L : Matrix n m ℤ)
    (h : (L * A).map (Int.castRingHom (ZMod 3)) = 1) (x : n → ℚ)
    (hx : A.map (Int.cast : ℤ → ℚ) *ᵥ x = 0) : x = 0 := by
  have hq := det_ne_zero_rat (L * A) h
  refine Matrix.eq_zero_of_mulVec_eq_zero hq ?_
  have e : (L * A).map (Int.cast : ℤ → ℚ) =
      L.map (Int.cast : ℤ → ℚ) * A.map (Int.cast : ℤ → ℚ) :=
    Matrix.map_mul (f := Int.castRingHom ℚ)
  rw [e, ← Matrix.mulVec_mulVec, hx, Matrix.mulVec_zero]

/-- A mod-3 right inverse makes `A` surjective over `Q`. -/
theorem surj_of_cert {m n : Type} [Fintype m] [Fintype n] [DecidableEq m]
    (A : Matrix m n ℤ) (L : Matrix n m ℤ)
    (h : (A * L).map (Int.castRingHom (ZMod 3)) = 1) (y : m → ℚ) :
    ∃ x : n → ℚ, A.map (Int.cast : ℤ → ℚ) *ᵥ x = y := by
  have hq := det_ne_zero_rat (A * L) h
  have hu : IsUnit ((A * L).map (Int.cast : ℤ → ℚ)) :=
    (Matrix.isUnit_iff_isUnit_det _).2 (isUnit_iff_ne_zero.2 hq)
  refine ⟨L.map (Int.cast : ℤ → ℚ) *ᵥ (((A * L).map (Int.cast : ℤ → ℚ))⁻¹ *ᵥ y), ?_⟩
  have e : (A * L).map (Int.cast : ℤ → ℚ) =
      A.map (Int.cast : ℤ → ℚ) * L.map (Int.cast : ℤ → ℚ) :=
    Matrix.map_mul (f := Int.castRingHom ℚ)
  rw [Matrix.mulVec_mulVec, ← e, Matrix.mulVec_mulVec]
  have := Matrix.mul_nonsing_inv _ ((Matrix.isUnit_iff_isUnit_det _).1 hu)
  rw [this, Matrix.one_mulVec]

theorem eps255_add (n : ℕ) : eps255 (n + 255) = eps255 n := by
  simp [eps255, Nat.add_mod_right]

theorem forbidden_eq : forbidden255 = contact255 * partner255 := by
  ext a j
  unfold forbidden255
  rw [Matrix.mul_apply]
  simp only [Matrix.of_apply, contact255]
  refine Finset.sum_congr rfl fun t _ => ?_
  have ht := t.2
  have : 156 + (a : ℕ) + 255 - (t : ℕ) = (156 + (a : ℕ) - (t : ℕ)) + 255 := by omega
  rw [this, eps255_add]

theorem contact255_eq : contact255 = contactInt.map (Int.cast : ℤ → ℚ) := by
  ext a j; rfl

theorem rank_contact : Module.finrank ℚ (LinearMap.ker contact255.mulVecLin) = 58 := by
  have hr : LinearMap.range contact255.mulVecLin = ⊤ := by
    rw [LinearMap.range_eq_top]
    intro y
    obtain ⟨x, hx⟩ := surj_of_cert contactInt L1m hcert1 y
    exact ⟨x, by rw [Matrix.mulVecLin_apply, contact255_eq]; exact hx⟩
  have := LinearMap.finrank_range_add_finrank_ker contact255.mulVecLin
  rw [hr, finrank_top] at this
  simp at this
  omega

theorem forbidden_inj (x : Fin 157 → ℚ) (hA : contact255 *ᵥ x = 0) (hF : forbidden255 *ᵥ x = 0) :
    x = 0 := by
  refine inj_of_cert Smat L2m hcert2 x ?_
  ext c
  simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, Pi.zero_apply]
  by_cases hc : c.val < 99
  · have h1 := congrFun hA ⟨c.val, hc⟩
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply, contact255, Matrix.of_apply] at h1
    rw [← h1]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [Smat, hc]
  · have h1 := congrFun hF ⟨c.val - 99, by have := c.2; omega⟩
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply, forbidden255, partner255,
      Matrix.of_apply] at h1
    have hj : ∀ j : Fin 157, ((Smat c j : ℤ) : ℚ) =
        2 * ∑ t : Fin 157, (eps255 (156 + (c.val - 99) + 255 - (t : ℕ)) : ℚ) *
          (if (t : ℕ) < 156 then (1 / 2 : ℚ) * eps255 (155 - (t : ℕ) + 255 - (j : ℕ)) else 0) := by
      intro j
      simp only [Smat, Matrix.of_apply, hc, if_false, F2int]
      push_cast
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun t _ => ?_
      split_ifs <;> ring
    simp_rw [hj]
    rw [show (∑ j : Fin 157, 2 * (∑ t : Fin 157, (eps255 (156 + (c.val - 99) + 255 - (t : ℕ)) : ℚ) *
        (if (t : ℕ) < 156 then (1 / 2 : ℚ) * eps255 (155 - (t : ℕ) + 255 - (j : ℕ)) else 0)) *
          x j) = 2 * ∑ j : Fin 157, (∑ t : Fin 157, (eps255 (156 + (c.val - 99) + 255 - (t : ℕ)) : ℚ) *
        (if (t : ℕ) < 156 then (1 / 2 : ℚ) * eps255 (155 - (t : ℕ) + 255 - (j : ℕ)) else 0)) *
          x j by rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring]
    rw [h1, mul_zero]

theorem finite255_proof : finite255 := by
  refine ⟨rank_contact, ?_, ?_⟩
  · have hinj : Function.Injective
        (forbidden255.mulVecLin.domRestrict (LinearMap.ker contact255.mulVecLin)) := by
      rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro x hx
      have hx' : forbidden255 *ᵥ (x : Fin 157 → ℚ) = 0 := by
        simpa [LinearMap.domRestrict_apply] using hx
      have hxk : contact255 *ᵥ (x : Fin 157 → ℚ) = 0 := by
        have := x.2
        rwa [LinearMap.mem_ker, Matrix.mulVecLin_apply] at this
      exact Subtype.ext (forbidden_inj x hxk hx')
    have h1 := LinearMap.finrank_range_of_inj hinj
    rw [LinearMap.range_domRestrict] at h1
    rw [h1]
    have := rank_contact
    simpa using this
  · rw [Submodule.disjoint_def]
    intro y hy hy'
    obtain ⟨x, hx, rfl⟩ := hy
    have hxk : contact255 *ᵥ x = 0 := by
      rwa [SetLike.mem_coe, LinearMap.mem_ker, Matrix.mulVecLin_apply] at hx
    have hpk : contact255 *ᵥ (partner255 *ᵥ x) = 0 := by
      rwa [LinearMap.mem_ker, Matrix.mulVecLin_apply] at hy'
    have hF : forbidden255 *ᵥ x = 0 := by
      rw [forbidden_eq, ← Matrix.mulVec_mulVec]
      exact hpk
    have := forbidden_inj x hxk hF
    simp [Matrix.mulVecLin_apply, this]

end Collatz.L11745
