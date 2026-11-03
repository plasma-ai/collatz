/-
Collatz/SpinePotential/L609_LifetimeOccupancyDensity/Proof.lean -- the
proof of claim L609 (lifetime occupancy density): the conjunction of the
section leaves.

Leaves: `Closure` (the four-piece closure computations), `Bootstrap`
(N24), `Lifetime` (N24.1), `RunningMax` (N24.2). The proof consumes
L608's pincer counts and L607's proof leaves.
-/
import Collatz.SpinePotential.L609_LifetimeOccupancyDensity.RunningMax

namespace Collatz.L609

/-- **L609 (lifetime occupancy density)**, proved. -/
theorem claim : statement :=
  ⟨bootstrap_holds, lifetimeOccupation_holds, runningMaxBound_holds⟩

end Collatz.L609
