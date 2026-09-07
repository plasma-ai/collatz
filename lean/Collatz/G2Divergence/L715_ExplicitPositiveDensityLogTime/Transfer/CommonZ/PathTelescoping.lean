import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.ReverseGenerator
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.FirstPassageInterval
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.LogTimeBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ValuationDistribution

/-!
# L715 support: Transfer.CommonZ.PathTelescoping

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/CommonZPathTelescoping.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Pathwise Common-Z telescoping

Along one genuine Syracuse path, attach to time `k` the geometric mass of
the first `k` valuations and conductor level `k`.  The transported term of
the `k`-th Common-Z edge is then definitionally the source term at time
`k+1`.  Summing the positive one-edge defects therefore telescopes from the
initial reciprocal `1/N` to the terminal geometric Common-Z mass.

This is the pathwise normalizer identity needed before the literal A5 paths
are assembled across endpoints and times.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-- The actual edge at time `k` of an odd Syracuse orbit. -/
def ndCommonZOrbitEdge (N : ℕ) (hN : Odd N) (k : ℕ) :
    NDCommonZReverseEdge :=
  ndCommonZActualReverseEdge ((Tao.syracuse^[k]) N)
    (Odd.pos (Tao.syracuse_iterate_odd_trajectory k N hN))

@[simp] theorem ndCommonZOrbitEdge_source
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    (ndCommonZOrbitEdge N hN k).source = (Tao.syracuse^[k]) N :=
  rfl

@[simp] theorem ndCommonZOrbitEdge_target
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    (ndCommonZOrbitEdge N hN k).target =
      (Tao.syracuse^[k + 1]) N := by
  unfold ndCommonZOrbitEdge ndCommonZActualReverseEdge
  simp only
  rw [Function.iterate_succ_apply']

@[simp] theorem ndCommonZOrbitEdge_exponent
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    (ndCommonZOrbitEdge N hN k).exponent =
      Tao.syracuseExponent ((Tao.syracuse^[k]) N) :=
  rfl

/-- Product Geom(2) mass of the actual first `k` valuations. -/
noncomputable def ndCommonZOrbitPrefixGeomMass
    (N : ℕ) (hN : Odd N) (k : ℕ) : ℝ :=
  Tao.geom2PNatListMass (Tao.syracuseValuationPNatList k N hN)

/-- The path mass at time `k`: prefix probability times the conductor-`k`
Common-Z reciprocal. -/
noncomputable def ndCommonZOrbitPrefixMass
    (N : ℕ) (hN : Odd N) (k : ℕ) : ℝ :=
  ndCommonZOrbitPrefixGeomMass N hN k *
    ndCommonZEdgeSourceWeight k (ndCommonZOrbitEdge N hN k)

/-- Positive defect paid on the `k`-th orbit edge, with the same prefix
probability. -/
noncomputable def ndCommonZOrbitStepDefect
    (N : ℕ) (hN : Odd N) (k : ℕ) : ℝ :=
  ndCommonZOrbitPrefixGeomMass N hN k *
    ndCommonZEdgeDefect k (ndCommonZOrbitEdge N hN k)

theorem ndCommonZOrbitPrefixGeomMass_nonneg
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    0 ≤ ndCommonZOrbitPrefixGeomMass N hN k := by
  unfold ndCommonZOrbitPrefixGeomMass
  rw [Tao.geom2PNatListMass_eq_inv_pow]
  positivity


/-! The path mass is strictly positive on every genuine odd orbit.  This is
the small fact needed before asking for a quantitative continuation floor. -/


theorem ndCommonZOrbitStepDefect_nonneg
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    0 ≤ ndCommonZOrbitStepDefect N hN k := by
  exact mul_nonneg (ndCommonZOrbitPrefixGeomMass_nonneg N hN k)
    (ndCommonZEdgeDefect_nonneg k (ndCommonZOrbitEdge N hN k))

/-- One more actual valuation multiplies the prefix mass by the matching
Geom(2) factor. -/
theorem ndCommonZOrbitPrefixGeomMass_succ
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    ndCommonZOrbitPrefixGeomMass N hN (k + 1) =
      ndCommonZOrbitPrefixGeomMass N hN k /
        (2 : ℝ) ^ Tao.syracuseExponent ((Tao.syracuse^[k]) N) := by
  unfold ndCommonZOrbitPrefixGeomMass
  rw [Tao.geom2PNatListMass_eq_inv_pow,
    Tao.geom2PNatListMass_eq_inv_pow,
    Tao.taoTupleWeight_syracuseValuationPNatList_succ]
  rw [pow_add]
  simp [Tao.syracuseTerminalExponentPNat]
  rw [div_eq_mul_inv]
  ring

/-- The transported edge term at time `k` is exactly the next path mass. -/
theorem ndCommonZOrbit_transport_eq_nextMass
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    ndCommonZOrbitPrefixGeomMass N hN k *
        ndCommonZEdgeTransportedWeight k (ndCommonZOrbitEdge N hN k) =
      ndCommonZOrbitPrefixMass N hN (k + 1) := by
  unfold ndCommonZOrbitPrefixMass
  rw [ndCommonZOrbitPrefixGeomMass_succ]
  unfold ndCommonZEdgeTransportedWeight
    ndCommonZEdgeSourceWeight
  simp only [ndCommonZOrbitEdge_exponent, ndCommonZOrbitEdge_target,
    ndCommonZOrbitEdge_source]
  rw [pow_succ]
  ring

/-- Exact telescoping step. -/
theorem ndCommonZOrbitPrefixMass_eq_next_add_defect
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    ndCommonZOrbitPrefixMass N hN k =
      ndCommonZOrbitPrefixMass N hN (k + 1) +
        ndCommonZOrbitStepDefect N hN k := by
  change
    ndCommonZOrbitPrefixGeomMass N hN k *
        ndCommonZEdgeSourceWeight k (ndCommonZOrbitEdge N hN k) =
      ndCommonZOrbitPrefixMass N hN (k + 1) +
        ndCommonZOrbitPrefixGeomMass N hN k *
          ndCommonZEdgeDefect k (ndCommonZOrbitEdge N hN k)
  rw [ndCommonZEdge_source_eq_transport_add_defect]
  rw [mul_add, ndCommonZOrbit_transport_eq_nextMass]


@[simp] theorem ndCommonZOrbitPrefixMass_zero
    (N : ℕ) (hN : Odd N) :
    ndCommonZOrbitPrefixMass N hN 0 = 1 / (N : ℝ) := by
  change
    Tao.geom2PNatListMass [] * ((3 : ℝ) ^ 0 / (N : ℝ)) =
      1 / (N : ℝ)
  simp [Tao.geom2PNatListMass]

/-- Path masses decrease with time because every telescoping defect is
nonnegative. -/
theorem ndCommonZOrbitPrefixMass_antitone_step
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    ndCommonZOrbitPrefixMass N hN (k + 1) ≤
      ndCommonZOrbitPrefixMass N hN k := by
  rw [ndCommonZOrbitPrefixMass_eq_next_add_defect N hN k]
  exact le_add_of_nonneg_right (ndCommonZOrbitStepDefect_nonneg N hN k)

theorem ndCommonZOrbitPrefixMass_le_zero
    (N : ℕ) (hN : Odd N) (k : ℕ) :
    ndCommonZOrbitPrefixMass N hN k ≤
      ndCommonZOrbitPrefixMass N hN 0 := by
  induction k with
  | zero => exact le_rfl
  | succ k ih =>
      exact (ndCommonZOrbitPrefixMass_antitone_step N hN k).trans ih


end

end PositiveDensity
end ND
end Collatz.L715
