/-
Collatz/Core.lean -- the shared-core facade.

Core is the corpus's shared vocabulary: the three maps, orbits and the
conjecture forms, the parity-vector / stopping-time skeleton, and the
cycle-equation statement forms. Claim folders import `Collatz.Core`
(this facade) and never edit Core; machinery needed by a single claim
lives in that claim's own folder, never here. A non-author auditing a
claim statement reads Core plus the claim's `Statement.lean` and
nothing else -- keep Core small, stable, and self-explanatory.

FREEZE: Core is frozen; extending it is a corpus-level decision, not a
claim-level convenience.
-/
import Collatz.Core.Maps
import Collatz.Core.Orbits
import Collatz.Core.ParityVec
import Collatz.Core.CycleEquation
