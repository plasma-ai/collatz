import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.WeightedExpectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.LogTimeSets
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2FiniteTwoEventTail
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
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Prop114Assembly
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.UniformLift
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineEnvelope
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineOdd
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineResidue
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.OrdinaryBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.FirstPassageInterval
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.LogTimeBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.OddSource
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ParityBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationPacking
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.TruncatedValuationTV
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.ValuationDistribution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.StandardMap
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Counting.NaturalCount
import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Group.Finset.Interval
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Field.GeomSum
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.GeomSum
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Algebra.Order.Round
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Algebra.Ring.Parity
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Complex.Circle
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Fourier.AddCircle
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Real.Pi.Wallis
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Monotone
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SumIntegralComparisons
import Mathlib.Combinatorics.Enumerative.Composition
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Pairwise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.Data.Int.Interval
import Mathlib.Data.Int.NatAbs
import Mathlib.Data.List.OfFn
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Nat.Choose.Factorization
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Lattice
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.PowersetCard
import Mathlib.Data.Sym.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
import Mathlib.Order.Filter.AtTopBot.Archimedean
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Probability.Moments.SubGaussian
import Mathlib.Probability.ProbabilityMassFunction.Basic
import Mathlib.Probability.ProbabilityMassFunction.Constructions
import Mathlib.Probability.ProbabilityMassFunction.Integrals
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Topology.Algebra.Polynomial
import Mathlib.Topology.Instances.AddCircle.Real

/-!
# L715 support: Counting.Target

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/TargetCounting.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Syracuse counting interface for the positive-density target

This module closes the deterministic final-clock conversion.  A positive
density of odd inputs reaching `1` in logarithmically many Syracuse steps is
already a positive density of inputs reaching `1` in logarithmically many raw
Collatz steps, with the explicit clock constant from `ND13`.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open Filter

/-- Positive odd inputs that reach `1` within `Csyr * log N` accelerated
Syracuse steps. -/
def oddSyracuseLogTimeOneSet (Csyr : ℝ) : Set ℕ :=
  {N : ℕ | 0 < N ∧ Odd N ∧ ∃ m : ℕ,
    (m : ℝ) ≤ Csyr * Real.log (N : ℝ) ∧
      (Tao.syracuse^[m]) N = 1}


end PositiveDensity
end ND
end Collatz.L715
