import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.CoreSummedVariation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Time.WholeHistoryOrdinaryClock

/-!
# L715 support: Time.CoreOrdinaryElevenClock

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricCoreOrdinaryElevenClock.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Ordinary eleven clock on the retained parent core

Only central depths are restricted. The terminal packet, its native shift,
every source digit and the frozen seed's final valuation remain unchanged.
The original geometric floor sum pays the unrestricted terminal depth once.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section


namespace NDGeom2ShiftedWideSymmetricRootSideUniformFloorState

theorem fullClockFloorSum_eq_coreBaseSum_add_terminalFloor
    (U : NDGeom2ShiftedWideSymmetricRootSideUniformFloorState)
    (cap : ℕ → ℕ) (n : ℕ) :
    U.fullClockFloorSum cap n = U.coreBaseSum cap n + (U.forwardIterate cap n).floor := by
  induction n generalizing U cap with
  | zero => simp [fullClockFloorSum, coreBaseSum, forwardIterate]
  | succ n ih => simp only [fullClockFloorSum, coreBaseSum, forwardIterate, ih, Nat.add_assoc]


/-- Physical path length is the original parent word plus the entire terminal word. -/
theorem fullTerminalPath_depth_eq_forward_length_add_terminal_depth
    (U : NDGeom2ShiftedWideSymmetricRootSideUniformFloorState)
    (cap : ℕ → ℕ) (n : ℕ)
    (shift : (U.forwardIterate cap n).state.Label → ℕ) (K : ℕ)
    (z : U.FullTerminalAt cap n shift K) :
    (U.fullTerminalPath cap n shift K z).depth =
      (U.forwardWord cap n (ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel z)).length +
        ndGeom2PredictableRootSideBoundedOvershootIncidenceDepth z := by
  rw [← (U.fullTerminalPath cap n shift K z).word_length,
    U.fullTerminalPath_word_eq_reverse, List.length_reverse]
  simp only [fullTerminalWord, List.length_append,
    ndGeom2PredictableRootSideBoundedOvershootIncidence_word_length]


end NDGeom2ShiftedWideSymmetricRootSideUniformFloorState
end
end Collatz.L715.ND.PositiveDensity
