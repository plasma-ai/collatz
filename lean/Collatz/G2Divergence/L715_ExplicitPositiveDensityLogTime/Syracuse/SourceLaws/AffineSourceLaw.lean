import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListReverse
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineResidue

/-!
# L715 support: Syracuse.SourceLaws.AffineSourceLaw

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section5/AffineSourceLaw.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 5 Unrestricted Affine Source Law

This leaf reverses only the unrestricted iid Geom(2) list law.  It identifies
the chronological affine residue map with the existing recursive Syracuse PMF
without reversing the prefix-typical finite family.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- The affine offset residue in an arbitrary ambient modulus `3^N`. -/
def taoAffineOffsetZModAt (N : ℕ) (as : List ℕ+) : ZMod (3 ^ N) :=
  (taoOffsetNum as : ZMod (3 ^ N)) *
    (((2 : ZMod (3 ^ N)) ^ taoTupleWeight as)⁻¹)

theorem taoAffineOffsetZModAt_self (q : ℕ) (as : List ℕ+) :
    taoAffineOffsetZModAt q as = taoAffineOffsetZMod q as := by
  rfl

/-- The fixed-ambient affine residue of a reversed cons obeys the chronological
Section 7 recurrence. -/
theorem taoAffineOffsetZModAt_reverse_cons
    (N : ℕ) (a : ℕ+) (as : List ℕ+) :
    taoAffineOffsetZModAt N (a :: as).reverse =
      (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
        (1 + 3 * taoAffineOffsetZModAt N as.reverse) := by
  have hweightCons :
      taoTupleWeight (a :: as) = (a : ℕ) + taoTupleWeight as := by
    exact taoTupleWeight_cons a as
  unfold taoAffineOffsetZModAt
  rw [taoOffsetNum_reverse_cons, taoTupleWeight_reverse (a :: as),
    hweightCons, taoTupleWeight_reverse as]
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
  rw [taoZModThreePow_inv_two_pow_add]
  calc
    ((2 : ZMod (3 ^ N)) ^ taoTupleWeight as +
          3 * (taoOffsetNum as.reverse : ZMod (3 ^ N))) *
        ((((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
          (((2 : ZMod (3 ^ N)) ^ taoTupleWeight as)⁻¹)) =
      (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
        ((((2 : ZMod (3 ^ N)) ^ taoTupleWeight as)⁻¹) *
            ((2 : ZMod (3 ^ N)) ^ taoTupleWeight as) +
          3 * ((taoOffsetNum as.reverse : ZMod (3 ^ N)) *
            (((2 : ZMod (3 ^ N)) ^ taoTupleWeight as)⁻¹))) := by
              ring
    _ = (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
        (1 + 3 * ((taoOffsetNum as.reverse : ZMod (3 ^ N)) *
          (((2 : ZMod (3 ^ N)) ^ taoTupleWeight as)⁻¹))) := by
      rw [taoZModThreePow_inv_two_pow_mul]

/-- The fixed-ambient Section 7 prefix has the same chronological cons
recurrence as the reversed affine residue. -/
theorem taoSection7OffsetPrefix_cons
    (N k : ℕ) (a : ℕ+) (as : List ℕ+) :
    taoSection7OffsetPrefix N (k + 1) (a :: as) =
      (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
        (1 + 3 * taoSection7OffsetPrefix N k as) := by
  unfold taoSection7OffsetPrefix taoSection7OffsetSummand
  rw [Finset.sum_range_succ']
  simp only [pow_zero, one_mul, List.take_succ_cons, List.take_zero,
    taoTupleWeight_cons, taoTupleWeight_nil, Nat.add_zero]
  have hshift :
    (∑ i ∈ Finset.range k,
        (3 : ZMod (3 ^ N)) ^ (i + 1) *
          (((2 : ZMod (3 ^ N)) ^
            ((a : ℕ) + taoTupleWeight (as.take (i + 1))))⁻¹)) =
      ∑ i ∈ Finset.range k,
        (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
          (3 * ((3 : ZMod (3 ^ N)) ^ i *
            (((2 : ZMod (3 ^ N)) ^
              taoTupleWeight (as.take (i + 1)))⁻¹))) := by
    apply Finset.sum_congr rfl
    intro i _hi
    rw [taoZModThreePow_inv_two_pow_add, pow_succ']
    ring
  rw [hshift]
  have hfactor :
      (∑ i ∈ Finset.range k,
        (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
          (3 * ((3 : ZMod (3 ^ N)) ^ i *
            (((2 : ZMod (3 ^ N)) ^
              taoTupleWeight (as.take (i + 1)))⁻¹)))) =
        (((2 : ZMod (3 ^ N)) ^ (a : ℕ))⁻¹) *
          (3 * (∑ i ∈ Finset.range k,
            (3 : ZMod (3 ^ N)) ^ i *
              (((2 : ZMod (3 ^ N)) ^
                taoTupleWeight (as.take (i + 1)))⁻¹))) := by
    rw [Finset.mul_sum]
    rw [Finset.mul_sum]
  rw [hfactor]
  ring

/-- In a fixed ambient modulus, reversing the affine list gives the Section 7
prefix with the original chronological order. -/
theorem taoAffineOffsetZModAt_reverse_eq_offsetPrefix
    (N : ℕ) (as : List ℕ+) :
    taoAffineOffsetZModAt N as.reverse =
      taoSection7OffsetPrefix N as.length as := by
  induction as with
  | nil =>
      simp [taoAffineOffsetZModAt, taoOffsetNum, taoTupleWeight,
        taoSection7OffsetPrefix]
  | cons a as ih =>
      rw [List.length_cons, taoAffineOffsetZModAt_reverse_cons,
        taoSection7OffsetPrefix_cons, ih]

/-- Exact orientation bridge between the chronological Section 7 offset and
the affine offset of the reversed valuation list. -/
theorem taoAffineOffsetZMod_reverse_eq_taoSection7OffsetZMod
    {n : ℕ} {as : List ℕ+} (hlen : as.length = n) :
    taoAffineOffsetZMod n as.reverse = taoSection7OffsetZMod n as := by
  rw [← taoAffineOffsetZModAt_self]
  rw [taoAffineOffsetZModAt_reverse_eq_offsetPrefix]
  rw [hlen]
  exact (taoSection7OffsetZMod_eq_offsetPrefix n as).symm


end

end Tao
end Collatz.L715
