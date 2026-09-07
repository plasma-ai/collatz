import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.WeightedExpectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.ThreeUnitResidue
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Counting.Terminal.TotalCancellation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SChiActualQ
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2CenteredMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Endpoint.PascalGaussian
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.ConductorFrequency
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.ModulusProjection
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Group.Finset.Interval
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.Round
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Real.Pi.Wallis
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Monotone
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SumIntegralComparisons
import Mathlib.Combinatorics.Enumerative.Composition
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Int.Interval
import Mathlib.Data.Int.NatAbs
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Lattice
import Mathlib.Data.Set.PowersetCard
import Mathlib.Data.Sym.Card
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Order.Filter.AtTopBot.Archimedean
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Probability.Moments.SubGaussian
import Mathlib.Probability.ProbabilityMassFunction.Integrals
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith

/-!
# L715 support: Selection.UnitSupport.CoarseResidues

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/A5CoarseUnitSupport.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Unit support of the coarse Section-7 laws

Every positive-level Section-7 offset is a unit modulo three: after projection
to level one it is an inverse power of two.  Consequently the complete
Syracuse law, every valid fixed-total fibre, and both translated coarse
profiles vanish off the unit residues.

This closes a small but load-bearing interface mismatch.  The analytic coarse
factorization theorem is naturally proved only on unit residues, whereas its
Common-Z consumer sums over the whole residue space.  The vanishing statements
below extend the estimate to every residue without a residue-count loss or a
new analytic hypothesis.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-- A residue modulo a positive power of three is a unit whenever its
projection modulo three is nonzero. -/
theorem ndThreeUnitResidue_of_projection_ne_zero
    {m : ℕ} (hm : 0 < m) (x : ZMod (3 ^ m))
    (hproj : Tao.taoZModThreeProjection (Nat.one_le_iff_ne_zero.mpr hm.ne') x ≠ 0) :
    ndThreeUnitResidue x := by
  unfold ndThreeUnitResidue
  intro hmod
  apply hproj
  rw [Tao.taoZModThreeProjection_eq_natCast_val]
  exact (ZMod.natCast_eq_zero_iff x.val 3).2
    ((Nat.dvd_iff_mod_eq_zero).2 hmod)

/-- At level one the Section-7 offset is an inverse power of two, hence is
nonzero modulo three. -/
theorem taoSection7OffsetZMod_one_ne_zero (as : List ℕ+) :
    Tao.taoSection7OffsetZMod 1 as ≠ 0 := by
  simp [Tao.taoSection7OffsetZMod]
  intro h
  exfalso
  have hdvd : 3 ∣ 2 := (ZMod.natCast_eq_zero_iff 2 3).1 h
  norm_num at hdvd

/-- Every positive-level Section-7 offset is supported on a unit residue. -/
theorem ndThreeUnitResidue_taoSection7OffsetZMod
    {m : ℕ} (hm : 0 < m) (as : List ℕ+) :
    ndThreeUnitResidue (Tao.taoSection7OffsetZMod m as) := by
  apply ndThreeUnitResidue_of_projection_ne_zero hm
  rw [Tao.taoSection7OffsetZMod_projection_eq_take_of_le]
  exact taoSection7OffsetZMod_one_ne_zero (as.take 1)

/-- The complete positive-level Syracuse source law vanishes outside the unit
residues. -/
theorem syracPMF_toReal_eq_zero_of_not_unit
    {m : ℕ} (hm : 0 < m) (x : ZMod (3 ^ m))
    (hx : ¬ ndThreeUnitResidue x) :
    (Tao.syracPMF m x).toReal = 0 := by
  classical
  rw [Tao.syracPMF_eq_geom2PNatListPMF_map_taoSection7OffsetZMod,
    Tao.pmf_map_apply_toReal_tsum]
  calc
    (∑' as : List ℕ+,
        if x = Tao.taoSection7OffsetZMod m as then
          (Tao.geom2PNatListPMF m as).toReal else 0) =
        ∑' _as : List ℕ+, (0 : ℝ) := by
      apply tsum_congr
      intro as
      have hne : x ≠ Tao.taoSection7OffsetZMod m as := by
        intro h
        apply hx
        rw [h]
        exact ndThreeUnitResidue_taoSection7OffsetZMod hm as
      simp [hne]
    _ = 0 := tsum_zero


end

end PositiveDensity
end ND
end Collatz.L715
