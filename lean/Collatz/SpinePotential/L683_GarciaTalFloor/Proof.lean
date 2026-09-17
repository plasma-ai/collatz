/-
Collatz/SpinePotential/L683_GarciaTalFloor/Proof.lean -- the kernel
proof of claim L683 (the Garcia--Tal FLOOR).

Two plain-namespace assembly routes are retained -- two packagings of one
census core (both rest on `o3d_dyadic_card_le`), not independent proofs.  The
rigid claim surface chooses the qualitative-census route; the explicit dyadic
route reaches the same exact statement with explicit constants.  Neither
route enters another `Collatz.L<m>` namespace.
-/
import Collatz.SpinePotential.L683_GarciaTalFloor.Statement
import Collatz.SpinePotential.L683_GarciaTalFloor.Dyadic

namespace Collatz.L683

/-- The named-part statement is definitionally the plain reduction target. -/
theorem statement_iff_garciaTalFloor : statement ↔ GarciaTalFloor := Iff.rfl

/-- First assembly: the direct synchronized-collision-free census. -/
theorem claim_from_census : statement :=
  Collatz.o3d_garciaTalFloor

/-- Second assembly, explicitly constanted: the dyadic GT(6) estimate.  It
shares the census core (`o3d_dyadic_card_le`) with `claim_from_census` and is
not an independent proof. -/
theorem claim_from_dyadic : statement :=
  Collatz.cvg_garciaTalFloor

/-- **L683, kernel proof.** -/
theorem claim : L683.statement := claim_from_census

#print axioms statement_iff_garciaTalFloor
#print axioms claim_from_census
#print axioms claim_from_dyadic
#print axioms claim

end Collatz.L683
