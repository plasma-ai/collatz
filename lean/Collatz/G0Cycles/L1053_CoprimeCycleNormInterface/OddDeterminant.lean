/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/OddDeterminant.lean -- helper module of the
proof of claim L1053: oddness of a determinant of an integer matrix power-sum.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormBounds

open Polynomial

namespace Collatz.L1053

theorem odd_det_aeval {n : ℕ} (Cz : Matrix (Fin n) (Fin n) ℤ) (hCn : Cz ^ n = (2 : Matrix (Fin n) (Fin n) ℤ))
    (p : ℤ[X]) (hp : Odd (p.coeff 0)) : Odd (Matrix.det (aeval Cz p)) := by
  set f : Matrix (Fin n) (Fin n) ℤ →+* Matrix (Fin n) (Fin n) (ZMod 2) :=
    (Int.castRingHom (ZMod 2)).mapMatrix with hf
  set C2 : Matrix (Fin n) (Fin n) (ZMod 2) := f Cz with hC2
  have h2 : (1 : Matrix (Fin n) (Fin n) (ZMod 2)) + 1 = 0 := by
    ext i j
    simp only [Matrix.add_apply, Matrix.one_apply, Matrix.zero_apply]
    split_ifs <;> decide
  have hnil : IsNilpotent C2 := by
    refine ⟨n, ?_⟩
    rw [hC2, ← map_pow, hCn, map_ofNat]
    exact one_add_one_eq_two.symm.trans h2
  -- p = C (p.coeff 0) + X * q
  obtain ⟨q, hq⟩ : X ∣ p - C (p.coeff 0) := X_dvd_sub_C
  have hpq : p = C (p.coeff 0) + X * q := by rw [← hq]; ring
  have hmap : ∀ r : ℤ[X], f (aeval Cz r) = aeval C2 (r.map (Int.castRingHom (ZMod 2))) := by
    intro r
    simp only [aeval_def]
    rw [hom_eval₂, eval₂_map]
    congr 1
    exact RingHom.ext_int _ _
  have hcast : ((p.coeff 0 : ℤ) : ZMod 2) = 1 := by
    rcases hp with ⟨k, hk⟩
    rw [hk]; push_cast
    have : (2 : ZMod 2) = 0 := by decide
    rw [this]; simp
  have h1 : f (aeval Cz p) = 1 + C2 * aeval C2 (q.map (Int.castRingHom (ZMod 2))) := by
    have hcast' : (Int.castRingHom (ZMod 2)) (p.coeff 0) = 1 := by simpa using hcast
    rw [hmap, hpq]
    simp only [Polynomial.map_add, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_X,
      map_add, map_mul, aeval_C, aeval_X, hcast', map_one]
  have hcomm : Commute C2 (aeval C2 (q.map (Int.castRingHom (ZMod 2)))) := by
    have := (Commute.all (X : (ZMod 2)[X]) (q.map (Int.castRingHom (ZMod 2)))).map
      (aeval C2 : (ZMod 2)[X] →ₐ[ZMod 2] Matrix (Fin n) (Fin n) (ZMod 2))
    simpa using this
  have hunit : IsUnit (f (aeval Cz p)) := by
    rw [h1]
    exact (hcomm.isNilpotent_mul_right hnil).isUnit_add_left_of_commute isUnit_one
      (Commute.one_right _)
  have hdet := (Matrix.isUnit_iff_isUnit_det _).mp hunit
  rw [← RingHom.map_det] at hdet
  rw [← ZMod.intCast_eq_one_iff_odd]
  have hdet' : IsUnit (((Matrix.det (aeval Cz p) : ℤ)) : ZMod 2) := by simpa using hdet
  revert hdet'
  generalize (((Matrix.det (aeval Cz p) : ℤ)) : ZMod 2) = x
  revert x
  decide

end Collatz.L1053
