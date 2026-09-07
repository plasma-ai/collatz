import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.PathTelescoping
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2TerminalMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.FiveStepCompression
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineOdd
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.FirstPassageInterval
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ParityBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.List.OfFn
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Tactic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith

/-!
# L715 support: Transfer.CommonZ.EndpointPrefixFactorization

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/CommonZEndpointPrefixFactorization.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Concatenating a reverse prefix with a Section 5 endpoint tail

The endpoint harmonic factorization is useful downstream only if a newly
adjoined reverse Syracuse word can be kept separate from the endpoint's
existing first-hit word.  This file proves that separation exactly.

The full terminal Common-Z mass is the product of

* the Geom(2) mass of the adjoined prefix, multiplied by its conductor factor
  `3^d`; and
* the terminal Common-Z mass of the literal Section 5 endpoint.

Consequently the endpoint-relative error remains relative after adjoining an
arbitrary compatible prefix.  The finite-family theorem allows completely
arbitrary nonnegative event weights, so no lower bound on the mass of the
selected terminal event is required.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-- Geom(2) word mass is multiplicative under concatenation. -/
theorem ndGeom2PNatListMass_append (as bs : List ℕ+) :
    Tao.geom2PNatListMass (as ++ bs) =
      Tao.geom2PNatListMass as * Tao.geom2PNatListMass bs := by
  unfold Tao.geom2PNatListMass
  simp

/-- The actual orbit's Geom(2) prefix mass splits at every deterministic
time. -/
theorem ndCommonZOrbitPrefixGeomMass_add
    (N : ℕ) (hN : Odd N) (d m : ℕ) :
    ndCommonZOrbitPrefixGeomMass N hN (d + m) =
      ndCommonZOrbitPrefixGeomMass N hN d *
        ndCommonZOrbitPrefixGeomMass ((Tao.syracuse^[d]) N)
          (Tao.syracuse_iterate_odd_trajectory d N hN) m := by
  unfold ndCommonZOrbitPrefixGeomMass
  rw [Tao.syracuseValuationPNatList_add]
  exact ndGeom2PNatListMass_append _ _

/-- Prefix likelihood contributed by a compatible reverse word.  This is the
Geom(2) word probability multiplied by the conductor increment `3^d`. -/
noncomputable def ndCommonZOrbitPrefixLikelihood
    (N : ℕ) (hN : Odd N) (d : ℕ) : ℝ :=
  ndCommonZOrbitPrefixGeomMass N hN d * (3 : ℝ) ^ d


/-- **EXACT PATH CONCATENATION.**  Common-Z terminal mass at time `d+m`
is the prefix likelihood through time `d` times the terminal mass of the
remaining orbit tail. -/
theorem ndCommonZOrbitPrefixMass_add
    (N : ℕ) (hN : Odd N) (d m : ℕ) :
    ndCommonZOrbitPrefixMass N hN (d + m) =
      ndCommonZOrbitPrefixLikelihood N hN d *
        ndCommonZOrbitPrefixMass ((Tao.syracuse^[d]) N)
          (Tao.syracuse_iterate_odd_trajectory d N hN) m := by
  unfold ndCommonZOrbitPrefixMass ndCommonZOrbitPrefixLikelihood
    ndCommonZEdgeSourceWeight
  simp only [ndCommonZOrbitEdge_source]
  rw [ndCommonZOrbitPrefixGeomMass_add, pow_add]
  rw [Function.iterate_add_apply]
  have hiter :
      (Tao.syracuse^[d]) ((Tao.syracuse^[m]) N) =
        (Tao.syracuse^[m]) ((Tao.syracuse^[d]) N) := by
    rw [← Function.iterate_add_apply, ← Function.iterate_add_apply,
      Nat.add_comm]
  rw [hiter]
  ring


end

end PositiveDensity
end ND
end Collatz.L715
