import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.ReverseGenerator
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Definitions
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.UniformLift
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineReverse
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
# L715 support: Transfer.CommonZ.FullReverseKernel

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/CommonZFullReverseKernel.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Full reverse Syracuse/Common-Z kernel

The unit-only reverse kernel is not mass preserving: at level two its exact
average death rate is `4/21`.  The genuine reverse law is different.  It
retains the lower-level Syracuse mass and conditions the complete
`syracPMF` recursion on the upper residue.

This file first exposes that full posterior before any natural-number shell
or first-passage restriction is imposed.  The normalization theorem is exact:
all lower residues and all positive exponents lying over one upper residue
sum to its `syracPMF` mass.  This is the source-specific normalization needed
before the one-edge Common-Z generator can be summed over a reverse fiber.

The file does not yet prove that a prescribed macro source shell retains a
fixed fraction of this posterior mass.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-- Unnormalized mass of one complete reverse Syracuse label over `x`.
The label retains both the lower residue and the positive exponent. -/
def ndSyracuseFullReverseLabelMass
    (q : ℕ) (x : ZMod (3 ^ (q + 1)))
    (y : ZMod (3 ^ q)) (a : ℕ+) : ℝ :=
  if Tao.syracStep q y a = x then
    (Tao.syracPMF q y).toReal * (Tao.geom2PNat a).toReal
  else 0

theorem ndSyracuseFullReverseLabelMass_nonneg
    (q : ℕ) (x : ZMod (3 ^ (q + 1)))
    (y : ZMod (3 ^ q)) (a : ℕ+) :
    0 ≤ ndSyracuseFullReverseLabelMass q x y a := by
  unfold ndSyracuseFullReverseLabelMass
  split_ifs
  · positivity
  · exact le_rfl

/-- Natural predecessor selected by a target and a positive reverse
exponent.  It is used only after divisibility by three has been proved. -/
def ndSyracuseFullReversePredecessor (u : ℕ) (a : ℕ+) : ℕ :=
  (2 ^ (a : ℕ) * u - 1) / 3

/-- A residue label over the natural target `u` gives the expected affine
congruence before division by three. -/
theorem ndSyracuseFullReverseLabel_modEq
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    3 * y.val + 1 ≡ 2 ^ (a : ℕ) * u [MOD 3 ^ (q + 1)] := by
  let p : ZMod (3 ^ (q + 1)) := (2 : ZMod (3 ^ (q + 1))) ^ (a : ℕ)
  have hpinv : p * p⁻¹ = 1 := by
    rw [mul_comm]
    exact Tao.taoZModThreePow_inv_two_pow_mul (q + 1) (a : ℕ)
  have hcast :
      ((3 * y.val + 1 : ℕ) : ZMod (3 ^ (q + 1))) =
        ((2 ^ (a : ℕ) * u : ℕ) : ZMod (3 ^ (q + 1))) := by
    have hstep' : p⁻¹ *
          ((3 : ZMod (3 ^ (q + 1))) *
            (y.val : ZMod (3 ^ (q + 1))) + 1) =
        (u : ZMod (3 ^ (q + 1))) := by
      simpa [p, Tao.syracStep] using hstep
    calc
      ((3 * y.val + 1 : ℕ) : ZMod (3 ^ (q + 1))) =
          (3 : ZMod (3 ^ (q + 1))) *
            (y.val : ZMod (3 ^ (q + 1))) + 1 := by norm_num
      _ = p * (p⁻¹ *
          ((3 : ZMod (3 ^ (q + 1))) *
            (y.val : ZMod (3 ^ (q + 1))) + 1)) := by
            rw [← mul_assoc, hpinv, one_mul]
      _ = p * (u : ZMod (3 ^ (q + 1))) := by rw [hstep']
      _ = ((2 ^ (a : ℕ) * u : ℕ) : ZMod (3 ^ (q + 1))) := by
            simp [p, Nat.cast_pow, Nat.cast_mul]
  exact (ZMod.natCast_eq_natCast_iff _ _ _).mp hcast

/-- Modulo three, every full reverse label selects the admissible exponent
parity for its natural target. -/
theorem ndSyracuseFullReverseLabel_product_modEq_one
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    2 ^ (a : ℕ) * u ≡ 1 [MOD 3] := by
  have hmod := ndSyracuseFullReverseLabel_modEq q u y a hstep
  have hdivpow : 3 ∣ 3 ^ (q + 1) :=
    dvd_pow_self 3 (by omega)
  have hmod3 := hmod.of_dvd hdivpow
  calc
    2 ^ (a : ℕ) * u ≡ 3 * y.val + 1 [MOD 3] := hmod3.symm
    _ ≡ 1 [MOD 3] := by simp [Nat.ModEq]

/-- A natural target carrying a full reverse label is necessarily positive. -/
theorem ndSyracuseFullReverseLabel_target_pos
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    0 < u := by
  have hprod :=
    ndSyracuseFullReverseLabel_product_modEq_one q u y a hstep
  by_contra hu
  have hu0 : u = 0 := Nat.eq_zero_of_not_pos hu
  subst u
  norm_num [Nat.ModEq] at hprod

/-- Every full reverse label is arithmetically admissible: its natural
reverse numerator is divisible by three. -/
theorem three_dvd_ndSyracuseFullReverseNumerator
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    3 ∣ 2 ^ (a : ℕ) * u - 1 := by
  have hprod :=
    ndSyracuseFullReverseLabel_product_modEq_one q u y a hstep
  have hu : 0 < u :=
    ndSyracuseFullReverseLabel_target_pos q u y a hstep
  have hpositive : 1 ≤ 2 ^ (a : ℕ) * u :=
    Nat.one_le_iff_ne_zero.mpr
      (mul_ne_zero (pow_ne_zero _ (by norm_num)) (Nat.ne_of_gt hu))
  exact Nat.modEq_zero_iff_dvd.mp
    (by simpa using hprod.sub hpositive (by norm_num) Nat.ModEq.rfl)

/-- Clearing the exact division in a full reverse label recovers the
one-step affine equation. -/
theorem ndSyracuseFullReversePredecessor_affine
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    2 ^ (a : ℕ) * u =
      3 * ndSyracuseFullReversePredecessor u a + 1 := by
  have hdvd := three_dvd_ndSyracuseFullReverseNumerator q u y a hstep
  unfold ndSyracuseFullReversePredecessor
  have hmul :
      3 * ((2 ^ (a : ℕ) * u - 1) / 3) =
        2 ^ (a : ℕ) * u - 1 := Nat.mul_div_cancel' hdvd
  have hu : 0 < u :=
    ndSyracuseFullReverseLabel_target_pos q u y a hstep
  have hpositive : 1 ≤ 2 ^ (a : ℕ) * u :=
    Nat.one_le_iff_ne_zero.mpr
      (mul_ne_zero (pow_ne_zero _ (by norm_num)) (Nat.ne_of_gt hu))
  omega

/-- The natural predecessor represented by a full reverse label has exactly
the lower residue carried by that label. -/
theorem ndSyracuseFullReversePredecessor_modEq
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    y.val ≡ ndSyracuseFullReversePredecessor u a [MOD 3 ^ q] := by
  have hmod := ndSyracuseFullReverseLabel_modEq q u y a hstep
  have haffine :=
    ndSyracuseFullReversePredecessor_affine q u y a hstep
  have hplus :
      3 * y.val + 1 ≡
        3 * ndSyracuseFullReversePredecessor u a + 1
          [MOD 3 ^ (q + 1)] := by
    simpa [haffine] using hmod
  have hthree :
      3 * y.val ≡ 3 * ndSyracuseFullReversePredecessor u a
        [MOD 3 ^ (q + 1)] :=
    Nat.ModEq.add_right_cancel (Nat.ModEq.refl 1) hplus
  have hpower : 3 ^ (q + 1) = 3 * 3 ^ q := by
    rw [pow_succ']
  rw [hpower] at hthree
  exact Nat.ModEq.mul_left_cancel' (by norm_num) hthree

theorem ndSyracuseFullReversePredecessor_residue
    (q u : ℕ) (y : ZMod (3 ^ q)) (a : ℕ+)
    (hstep : Tao.syracStep q y a =
      (u : ZMod (3 ^ (q + 1)))) :
    (ndSyracuseFullReversePredecessor u a : ZMod (3 ^ q)) = y := by
  rw [← ZMod.natCast_zmod_val y]
  exact (ZMod.natCast_eq_natCast_iff _ _ _).mpr
    (ndSyracuseFullReversePredecessor_modEq q u y a hstep).symm


/-- Real-valued form of a countable PMF bind at one atom. -/
private theorem ndFullReverse_pmf_bind_apply_toReal_eq_tsum
    {α β : Type*} (p : PMF α) (K : α → PMF β) (z : β) :
    ((p.bind K) z).toReal =
      ∑' u, (p u).toReal * (K u z).toReal := by
  rw [PMF.bind_apply, ENNReal.tsum_toReal_eq]
  · apply tsum_congr
    intro u
    rw [ENNReal.toReal_mul]
  · intro u
    exact ENNReal.mul_ne_top
      (p.apply_ne_top u) ((K u).apply_ne_top z)

/-- **FULL REVERSE NORMALIZATION.**  The complete lower-residue/exponent
fiber over `x` has total mass exactly `syracPMF (q+1) x`.

This is the normalization missing from the refuted unit-only kernel: invalid
or low-mass predecessor classes receive exactly the weight supplied by the
recursive Syracuse law rather than a separately normalized geometric law. -/
theorem sum_ndSyracuseFullReverseLabelMass_eq_syracPMF
    (q : ℕ) (x : ZMod (3 ^ (q + 1))) :
    (∑ y : ZMod (3 ^ q),
        ∑' a : ℕ+, ndSyracuseFullReverseLabelMass q x y a) =
      (Tao.syracPMF (q + 1) x).toReal := by
  rw [Tao.syracPMF]
  rw [ndFullReverse_pmf_bind_apply_toReal_eq_tsum]
  rw [tsum_fintype]
  apply Finset.sum_congr rfl
  intro y _hy
  rw [Tao.pmf_map_apply_toReal_tsum]
  unfold ndSyracuseFullReverseLabelMass
  rw [← tsum_mul_left]
  apply tsum_congr
  intro a
  by_cases h : x = Tao.syracStep q y a
  · simp only [h, if_true]
  · have h' : Tao.syracStep q y a ≠ x := by
      exact fun hx => h hx.symm
    simp [h, h']


theorem summable_ndSyracuseFullReverseLabelMass
    (q u : ℕ) (y : ZMod (3 ^ q)) :
    Summable fun a : ℕ+ =>
      ndSyracuseFullReverseLabelMass q
        (u : ZMod (3 ^ (q + 1))) y a := by
  apply Summable.of_nonneg_of_le
  · exact fun a => ndSyracuseFullReverseLabelMass_nonneg q
      (u : ZMod (3 ^ (q + 1))) y a
  · intro a
    unfold ndSyracuseFullReverseLabelMass
    split_ifs
    · exact le_rfl
    · positivity
  · exact (Tao.pmf_summable_toReal Tao.geom2PNat).mul_left
      (Tao.syracPMF q y).toReal


end

end PositiveDensity
end ND
end Collatz.L715
