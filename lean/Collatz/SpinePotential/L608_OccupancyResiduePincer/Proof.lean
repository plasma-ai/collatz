/-
Collatz/SpinePotential/L608_OccupancyResiduePincer/Proof.lean -- the proof
of claim L608 (the occupancy-residue pincer): the conjunction of the
section leaves.

Leaves: `WordCount` (N22), `Certificate` (N22.C), `Pincer` (N23, N23*),
`Uniform` (N23**, N23.1). The proof consumes L607's proof leaves
(injectivity, N16, N18, N20).
-/
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Uniform

namespace Collatz.L608

/-- **L608 (the occupancy-residue pincer)**, proved. -/
theorem claim : statement :=
  ⟨wordCount_holds, certificate_holds, driftArmEmpty_holds, visitCount_holds,
    uniformBounds_holds, cascade_holds⟩

end Collatz.L608
