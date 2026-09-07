import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.BranchEquations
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
# L715 support: Syracuse.SourceLaws.EndpointRatio

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section5/EndpointRatio.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 5 First-Passage Endpoint Ratios

This leaf compares the rounded first-passage endpoints using the genuine
terminal valuation coordinate.  The natural-number comparison is independent
of residue classes and probability laws.  Its real-valued consumers bound the
low and high logarithmic progression terms only when the corresponding fiber
is nonempty.
-/

namespace Collatz.L715
namespace Tao

noncomputable section


/-- Every positive-natural list splits into its dropped prefix and terminal
coordinate at the level of tuple weights.  The empty list is covered by the
zero extension of `geom2PNatListTerminalValue`. -/
theorem taoTupleWeight_eq_dropLast_add_terminalValue (bs : List ℕ+) :
    taoTupleWeight bs =
      taoTupleWeight bs.dropLast + geom2PNatListTerminalValue bs := by
  by_cases hbs : bs = []
  · simp [hbs, taoTupleWeight]
  · calc
      taoTupleWeight bs =
          taoTupleWeight (bs.dropLast ++ [bs.getLast hbs]) := by
        rw [List.dropLast_append_getLast hbs]
      _ = taoTupleWeight bs.dropLast +
          taoTupleWeight [bs.getLast hbs] :=
        taoTupleWeight_append_trajectory _ _
      _ = taoTupleWeight bs.dropLast +
          geom2PNatListTerminalValue bs := by
        rw [geom2PNatListTerminalValue_eq_getLast hbs]
        simp [taoTupleWeight]


end

end Tao
end Collatz.L715
