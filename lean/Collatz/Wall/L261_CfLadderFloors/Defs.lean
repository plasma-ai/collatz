/-
Collatz/Wall/L261_CfLadderFloors/Defs.lean -- the defect calculus
and ladder vocabulary of claim L261: the defect predicate against a
rotated periodic profile (decidable, so defect counts kernel-
evaluate), the window defect count, the rotation-constant maximum
c_max, the exponent clock e(n) and the canonical mechanical word
letter W(n) = e(n+1) - e(n), and the committed CF convergent tables
of log2(3). Plain `namespace Collatz` vocabulary, gathered in this
leaf so the Statement leaf can read the defs.
-/
import Collatz.Wall.L260_ScheduleRigidity.Words

namespace Collatz

/-! ## The defect calculus (Theorem A's carrier) -/

/-- Defect predicate: position `i` of the orbit word of `x` differs
from the periodic extension of `w0` read at phase `ph`. -/
def DefectAt (w0 : List Bool) (ph : ℕ) (x : ℤ) (i : ℕ) : Prop :=
  ¬ (Odd ((TInt 3 1)^[i] x) ↔ w0.getD ((i + ph) % w0.length) false = true)

/-- `DefectAt` is decidable (one parity comparison), so defect
counts can be kernel-evaluated. -/
instance instDecidableDefectAt (w0 : List Bool) (ph : ℕ) (x : ℤ) (i : ℕ) :
    Decidable (DefectAt w0 ph x i) := by
  unfold DefectAt
  infer_instance

/-- Defect count over the window `[0, L)`. -/
def defectCard (w0 : List Bool) (ph : ℕ) (x : ℤ) (L : ℕ) : ℕ :=
  ((Finset.range L).filter (DefectAt w0 ph x)).card

/-- The rotation-constant maximum `c_max` (over one period). -/
def cMax (w0 : List Bool) : ℤ :=
  ((List.range w0.length).map (fun r => wordC 3 (w0.rotate r))).foldr
    max 0

/-! ## The mechanical word (Theorem Z's adversary) -/

/-- `e(n) = max {j : 3^j ≤ 2^n}` (the exponent clock). -/
def eL3 (n : ℕ) : ℕ := Nat.log 3 (2 ^ n)

/-- The canonical mechanical word of slope `1/log2 3`:
`W(n) = e(n+1) - e(n)` (a `0/1` letter). -/
def mechLetter (n : ℕ) : ℕ := eL3 (n + 1) - eL3 n

/-! ## The committed CF convergents of `log2 3` -/

/-- Partial quotients of `CF(log2 3)`, first ten (as committed). -/
def cfQuots : List ℕ := [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]

/-- Convergent numerators (word lengths `p` of the rungs). -/
def cfNums : List ℕ := [1, 2, 3, 8, 19, 65, 84, 485, 1054, 24727]

/-- Convergent denominators (ones counts `k` of the rungs). -/
def cfDens : List ℕ := [1, 1, 2, 5, 12, 41, 53, 306, 665, 15601]

end Collatz
