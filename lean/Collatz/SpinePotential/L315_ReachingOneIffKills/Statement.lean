/-
Collatz/SpinePotential/L315_ReachingOneIffKills/Statement.lean -- the
statement of claim L315 (the reaching-one iff). OPEN: statement only,
no claim.

Wiki claim: math/spine_potential/L315_reaching_one_iff_kills.
Statement field: the charter conjecture is equivalent to the
conjunction of the three kills -- every positive C-orbit reaches 1
iff (G0) there is no nontrivial T-cycle, and (G1) no divergent orbit
realizes the tower horn, and (G2') no divergent orbit realizes the
top-density horn. [map: C/T]

The right-hand side is literally the conjunction of the sibling
shell statements (claims L526, L527, L528), so this claim is exactly
the equivalence between the campaign's target and its three-front
decomposition; `CollatzConjectureC` is Core's charter form.
-/
import Collatz.SpinePotential.L526_NoNontrivialTCycles.Statement
import Collatz.SpinePotential.L527_G1TowerKill.Statement
import Collatz.SpinePotential.L528_G2PrimeTopDensityKill.Statement

namespace Collatz.L315

/-- **L315 (the reaching-one iff).** The charter conjecture holds iff
all three kills hold: no nontrivial T-cycle (L526), the G1 tower
kill (L527), and the G2' top-density kill (L528). -/
def statement : Prop :=
  CollatzConjectureC ↔ (L526.statement ∧ L527.statement ∧ L528.statement)

end Collatz.L315
