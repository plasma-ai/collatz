import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.WeightedExpectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.EndpointAdaptiveCanonicalTotal
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.EndpointPrefixFactorization
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.FullReverseKernel
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.PathTelescoping
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CommonZ.ProjectionEnergyBound
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedFiberCovariance
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Definitions
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.OscillationAlgebra
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SChiActualQ
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmassComplement
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.GatedSubmassPartition
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2CenteredMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListProjectivity
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListReverse
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2TerminalMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Endpoint.PascalGaussian
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Outer.Outer736HoldExpectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Pointwise737
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.AffineSourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.EndpointRatio
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.SourceLaws.FiveStepCompression
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AdjacentOneStep
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AmbientTailDecay
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.EventAggregation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FiniteFourierCollision
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FixedAmbientSlice
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatePartition
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatedSourceConvolution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Geom2IntervalConcentration
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HeadEntropyScalar
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HighRegimeMixing
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.InversePowerTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.ModulusProjection
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.UniformLift
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineEnvelope
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineOdd
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineResidue
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.OrdinaryBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.FirstPassageInterval
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.OddSource
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.OffsetInjectivity
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ParityBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationTV
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ValuationDistribution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.Round
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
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
import Mathlib.Data.Finset.Pairwise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.Data.Int.Interval
import Mathlib.Data.Int.NatAbs
import Mathlib.Data.List.GetD
import Mathlib.Data.List.OfFn
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Lattice
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.PowersetCard
import Mathlib.Data.Sym.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Order.Filter.AtTopBot.Archimedean
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Probability.Moments.SubGaussian
import Mathlib.Probability.ProbabilityMassFunction.Constructions
import Mathlib.Probability.ProbabilityMassFunction.Integrals
import Mathlib.RingTheory.ZMod.UnitsCyclic
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# L715 support: Transfer.CommonZ.BalancedChainFirstEntryEnergyNoRate

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/CommonZBalancedChainFirstEntryEnergyNoRate.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Balanced successful chains obstruct carrier-blind first-entry energy

This file constructs genuine successful Syracuse histories whose retained
depths stay at one physical scale and eventually share one ordinary dyadic
descent.  It is the source-faithful negative test for a scalar emitted-state
column or energy estimate after complete zero-conductor expansion.

The construction is deliberately separated into three exact pieces.  First,
`2` generates the units modulo every positive power of `3`.  This realizes an
arbitrary finite positive valuation word with an arbitrarily large odd
endpoint whose next Syracuse step is `1`.  Second, binary ceiling logarithms
give a balanced reverse word with every prefix scale in `[1,2]`.  Finally the
resulting chain supplies many distinct original sources at one bounded scale
and comparable literal Common-Z path atoms.

This is not a counterexample inside the literal A5 selected first-spike
posterior.  It refutes only a carrier-blind cross-depth implication from
genuine successful histories, exact path atoms, pointwise original-source
load, and a logarithmic ordinary clock.  Fixed-depth/fixed-total estimates
and genuinely event-relative likelihood inputs remain open.  The separate
anti-spike covariance and geometric-mismatch terms are not absorbed here.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-! ## Powers of two modulo powers of three -/


/-! ## Arbitrarily large successful endpoints for any finite word -/


/-! ## A prefix-balanced reverse word -/

/-- The least binary exponent reaching `3^j`. -/
def ndBalancedTotal (j : ℕ) : ℕ := Nat.clog 2 (3 ^ j)

@[simp] theorem ndBalancedTotal_zero : ndBalancedTotal 0 = 0 := by
  simp [ndBalancedTotal]

/-- Every balanced total reaches its ternary scale. -/
theorem three_pow_le_two_pow_ndBalancedTotal (j : ℕ) :
    3 ^ j ≤ 2 ^ ndBalancedTotal j := by
  exact Nat.le_pow_clog (by norm_num) _

/-- Binary ceiling logarithm overshoots the ternary scale by at most a
factor of two. -/
theorem two_pow_ndBalancedTotal_le_two_mul_three_pow (j : ℕ) :
    2 ^ ndBalancedTotal j ≤ 2 * 3 ^ j := by
  apply two_pow_clog_two_le_two_mul
  positivity


/-- A convenient global upper bound on the balanced total. -/
theorem ndBalancedTotal_le_two_mul (j : ℕ) :
    ndBalancedTotal j ≤ 2 * j := by
  apply Nat.clog_le_of_le_pow
  calc
    3 ^ j ≤ 4 ^ j := by
      gcongr
      norm_num
    _ = (2 ^ 2) ^ j := by norm_num
    _ = 2 ^ (2 * j) := by rw [pow_mul]


/-! ## The actual chain and its exact path atoms -/


/-! ## Raw prefixes before a Syracuse stopping level -/


/-! ## The genuine common-emission counterpacket -/


/-! ## Exact labelled aggregation and literal suffix denominator -/


end

end PositiveDensity
end ND
end Collatz.L715
