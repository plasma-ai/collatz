/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Proof.lean --
the proof of claim L607 (carry sustainability on the base-3/2 halving
machine): the conjunction of the section leaves.

Leaves: `Basic` (AFS recursion, length classes, `M`, the doubling run,
the pass enumeration), `Growth` (D1, D2, N1, N2, N21.1), `Restatement`
(D3), `Window` (D4, D5), `Automata` (D6), `ExactRelation` (N3),
`Rotation` (N5, N6, N8, N15.0, N15), `Phase` (N4, N9, N16), `Occupancy`
(N18, N21), `Fence` (N14, N14.1), `Factors` (N10-N13), `Boundary` (N17,
N19, N20).
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Restatement
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Window
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Automata
import Collatz.SpinePotential.L607_TransducerCarrySustainability.ExactRelation
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Factors
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Boundary

namespace Collatz.L607

/-- **L607 (carry sustainability on the halving machine)**, proved. -/
theorem claim : statement :=
  ⟨growthLaw_holds, scaleLaw_holds, l527Restatement_holds, blockForm_holds,
    windowSoundness_holds, k4Theorem_holds, automataTable_holds, languageChain_holds,
    cycleBand_holds, lengthClasses_holds, offsetCriterion_holds, exactRelation_holds,
    blockCharacterisation_holds, meanPin_holds, rotationCoding_holds,
    consecutiveHalvingBan_holds, sturmDiscrepancy_holds, phaseEngine_holds, ban121_holds,
    ban2222_holds, ban2221222_holds, ban1221221221_holds, lpFence_holds, lpTable_holds,
    subshiftCeiling_holds, jitterInterior_holds, thresholdDiscrepancy_holds,
    conservation_holds, excursion_holds, boundaryEntry_holds, returnSet_holds,
    driftOccupancy_holds, threeArm_holds, interceptPinning_holds, gapSparsity_holds,
    criticalSlowness_holds, deficitHeight_holds⟩

end Collatz.L607
