import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SChiActualQ
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.AffineSourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FiniteFourierCollision
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatedSourceConvolution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.ModulusProjection
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Combinatorics.Enumerative.Composition
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Nat.Lattice
import Mathlib.Data.Set.PowersetCard
import Mathlib.Data.Sym.Card
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith

/-!
# L715 support: Basic.Probability.WeightedExpectation

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/Fourier/FixedTotalReferenceRatio.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Fixed-Total Head Law Versus The Endpoint Reference

This leaf starts the post-D6 likelihood-ratio pilot.  It exposes the
conditioned prefix-total law on `Nat` and proves its exact atom factorization
against the unconditioned Geom(2) endpoint law.  The statement includes every
`u`, so impossible low and high totals vanish without a support facade.

The later central likelihood-ratio estimate will compare this law with
`ndGeom2EndpointPMF j`.  No full-L1 replacement is made here.
-/

namespace Collatz.L715
namespace ND

open scoped BigOperators

open Tao

noncomputable section


/-- A bounded nonnegative test integrated against a countable PMF. -/
noncomputable def ndPMFWeightedExpectation
    {alpha : Type*} (p : PMF alpha) (phi : alpha → ℝ) : ℝ :=
  ∑' u, (p u).toReal * phi u


end

end ND
end Collatz.L715
