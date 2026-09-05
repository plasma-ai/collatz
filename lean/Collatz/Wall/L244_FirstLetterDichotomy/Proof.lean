/-
Collatz/Wall/L244_FirstLetterDichotomy/Proof.lean -- the proof of
claim L244 (first-letter dichotomy), following the wiki proof page
(collatz/theory/wall/wallb/d1/L244_first_letter_dichotomy/_proof.md): qv odd
makes qv + 1 and qv - 1 consecutive even integers; v_2 = 1 picks out
the residue 2 (mod 4), which exactly one neighbor occupies, and the
owner congruence c == 2 - qv (mod 4) is the same residue statement
read from c.

The two displays are delivered by the vocabulary theorems in this
folder's `NeighborValuations.lean` (the mod-4 valuation test
`padicValInt_two_eq_one_iff` read along the consecutive evens); the
claim packages them onto the named statement parts.
-/
import Collatz.Wall.L244_FirstLetterDichotomy.Statement
import Collatz.Wall.L244_FirstLetterDichotomy.NeighborValuations

namespace Collatz.L244

/-- **Part 1 holds**: the dichotomy, from the neighbor vocabulary
theorem. -/
theorem dichotomy_holds : dichotomy :=
  fun _ _ hq3 hq hv => wallFirstLetter_dichotomy hq3 hq hv

/-- **Part 2 holds**: the owner form, from the neighbor vocabulary
theorem. -/
theorem owner_holds : owner :=
  fun _ _ _ hq3 hq hv hc => wallFirstLetter_owner hq3 hq hv hc

/-- **Claim L244**: the dichotomy and the owner form, packaged. -/
theorem claim : L244.statement :=
  ⟨dichotomy_holds, owner_holds⟩

end Collatz.L244
