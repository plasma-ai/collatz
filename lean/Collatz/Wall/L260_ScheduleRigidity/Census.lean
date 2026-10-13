/-
Collatz/Wall/L260_ScheduleRigidity/Census.lean -- the kernel-decided
census legs of claim L260, fenced at p ≤ 12 (q = 3) / p ≤ 8
(q ∈ {5, 9}): soundness and attainment for the q = 3 negative
census (the three 3n-1 cycles) and positive census ({1, 2}), the
T4 censuses at q = 5 and q = 9, and the S5 cells (the 17-cycle
denominator). Six `decide +kernel` censuses via the hand-rolled
`RealizesWord` Decidable instance (in `Words.lean`); the q = 3
censuses need `maxHeartbeats 4000000` and, since the kernel enforces
`maxRecDepth`, `maxRecDepth 4096` -- this leaf is the module's
build-cost driver and is isolated so targeted rebuilds stay small.
-/
import Collatz.Wall.L260_ScheduleRigidity.Tables

namespace Collatz

/-! ## Census legs (kernel-decided; fenced at p ≤ 12 / p ≤ 8) -/

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 4096 in
/-- q = 3 census, negative side, SOUND (fenced at p ≤ 12, all 8190
words): every negative integer realizer value is one of the 15, and
every negative-realizer word is supercritical. -/
theorem census_neg_q3 :
    ∀ w ∈ wordsUpTo 12, wordC 3 w % wordD 3 w = 0 →
      wordC 3 w / wordD 3 w < 0 →
        wordC 3 w / wordD 3 w ∈ negValues ∧
          2 ^ w.length < 3 ^ wordK w := by
  decide +kernel

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 4096 in
/-- q = 3 census, positive side, SOUND (fenced at p ≤ 12): every
positive integer realizer value is in `{1, 2}`, and every
positive-realizer word is subcritical. -/
theorem census_pos_q3 :
    ∀ w ∈ wordsUpTo 12, wordC 3 w % wordD 3 w = 0 →
      0 < wordC 3 w / wordD 3 w →
        wordC 3 w / wordD 3 w ∈ ([1, 2] : List ℤ) ∧
          3 ^ wordK w < 2 ^ w.length := by
  decide +kernel

set_option maxHeartbeats 1000000 in
/-- ATTAINMENT + witness leg for the negative census: each of the 15
values has its word in the census fence, is the exact realizer value
of that word, realizes it as an orbit, and returns in one period. -/
theorem negTable_checks :
    ∀ pr ∈ negTable, (1 ≤ pr.2.length ∧ pr.2.length ≤ 12) ∧
      wordC 3 pr.2 % wordD 3 pr.2 = 0 ∧
      wordC 3 pr.2 / wordD 3 pr.2 = pr.1 ∧
      RealizesWord 3 1 pr.1 pr.2 ∧
      (TInt 3 1)^[pr.2.length] pr.1 = pr.1 := by
  decide +kernel

set_option maxHeartbeats 1000000 in
/-- ATTAINMENT + witness leg for the positive census (`{1, 2}` at the
subcritical word `(1,0)` and its rotation; S4's `c = +1` side). -/
theorem posTable_checks :
    ∀ pr ∈ posTable, (1 ≤ pr.2.length ∧ pr.2.length ≤ 12) ∧
      wordC 3 pr.2 % wordD 3 pr.2 = 0 ∧
      wordC 3 pr.2 / wordD 3 pr.2 = pr.1 ∧
      RealizesWord 3 1 pr.1 pr.2 ∧
      (TInt 3 1)^[pr.2.length] pr.1 = pr.1 := by
  decide +kernel

/-- Each census witness realizes its own word rotation FULLY
(`RealizesInf`), by one agreed period plus the period return. -/
theorem negTable_realizesInf : ∀ pr ∈ negTable, RealizesInf 3 1 pr.1 pr.2 := by
  intro pr hpr
  obtain ⟨⟨hlen, _⟩, _, _, hrw, hcyc⟩ := negTable_checks pr hpr
  exact realizesInf_of_period (List.length_pos_iff_ne_nil.mp (by omega)) hcyc hrw

/-- Each positive-side witness realizes its own word rotation FULLY
(`RealizesInf`), by one agreed period plus the period return. -/
theorem posTable_realizesInf : ∀ pr ∈ posTable, RealizesInf 3 1 pr.1 pr.2 := by
  intro pr hpr
  obtain ⟨⟨hlen, _⟩, _, _, hrw, hcyc⟩ := posTable_checks pr hpr
  exact realizesInf_of_period (List.length_pos_iff_ne_nil.mp (by omega)) hcyc hrw

/-- Each q = 5 census witness checks: word in range, exact division
to its own value, one realized period, and the period return. -/
theorem q5Table_checks :
    ∀ pr ∈ q5Table, (1 ≤ pr.2.length ∧ pr.2.length ≤ 8) ∧
      wordC 5 pr.2 % wordD 5 pr.2 = 0 ∧
      wordC 5 pr.2 / wordD 5 pr.2 = pr.1 ∧
      RealizesWord 5 1 pr.1 pr.2 ∧
      (TInt 5 1)^[pr.2.length] pr.1 = pr.1 := by
  decide +kernel

/-- Each q = 9 census witness checks: word in range, exact division
to its own value, one realized period, and the period return. -/
theorem q9Table_checks :
    ∀ pr ∈ q9Table, (1 ≤ pr.2.length ∧ pr.2.length ≤ 8) ∧
      wordC 9 pr.2 % wordD 9 pr.2 = 0 ∧
      wordC 9 pr.2 / wordD 9 pr.2 = pr.1 ∧
      RealizesWord 9 1 pr.1 pr.2 ∧
      (TInt 9 1)^[pr.2.length] pr.1 = pr.1 := by
  decide +kernel

/-- Each q = 5 census witness realizes its own word rotation FULLY
(`RealizesInf`), by one agreed period plus the period return. -/
theorem q5Table_realizesInf : ∀ pr ∈ q5Table, RealizesInf 5 1 pr.1 pr.2 := by
  intro pr hpr
  obtain ⟨⟨hlen, _⟩, _, _, hrw, hcyc⟩ := q5Table_checks pr hpr
  exact realizesInf_of_period (List.length_pos_iff_ne_nil.mp (by omega)) hcyc hrw

/-- Each q = 9 census witness realizes its own word rotation FULLY
(`RealizesInf`), by one agreed period plus the period return. -/
theorem q9Table_realizesInf : ∀ pr ∈ q9Table, RealizesInf 9 1 pr.1 pr.2 := by
  intro pr hpr
  obtain ⟨⟨hlen, _⟩, _, _, hrw, hcyc⟩ := q9Table_checks pr hpr
  exact realizesInf_of_period (List.length_pos_iff_ne_nil.mp (by omega)) hcyc hrw

set_option maxHeartbeats 1000000 in
/-- T4 census at q = 5 (fenced at p ≤ 8, all 510 words): negative
integer realizers are exactly `{-1, -2}` (the 5n-1 cycle, negated),
all on supercritical words. -/
theorem census_q5 :
    (∀ w ∈ wordsUpTo 8, wordC 5 w % wordD 5 w = 0 →
      wordC 5 w / wordD 5 w < 0 →
        wordC 5 w / wordD 5 w ∈ ([-1, -2] : List ℤ) ∧
          2 ^ w.length < 5 ^ wordK w) ∧
    (∀ pr ∈ ([((-1 : ℤ), [true, false]), ((-2 : ℤ), [false, true])] :
        List (ℤ × List Bool)),
      wordC 5 pr.2 % wordD 5 pr.2 = 0 ∧ wordC 5 pr.2 / wordD 5 pr.2 = pr.1 ∧
        RealizesWord 5 1 pr.1 pr.2 ∧ (TInt 5 1)^[pr.2.length] pr.1 = pr.1) := by
  constructor
  · decide +kernel
  · decide +kernel

set_option maxHeartbeats 1000000 in
/-- T4 census at q = 9 (fenced at p ≤ 8): negative integer realizers
are exactly `{-1, -2, -4}` (the 9n-1 cycle, negated), all on
supercritical words. -/
theorem census_q9 :
    (∀ w ∈ wordsUpTo 8, wordC 9 w % wordD 9 w = 0 →
      wordC 9 w / wordD 9 w < 0 →
        wordC 9 w / wordD 9 w ∈ ([-1, -2, -4] : List ℤ) ∧
          2 ^ w.length < 9 ^ wordK w) ∧
    (∀ pr ∈ ([((-1 : ℤ), [true, false, false]),
        ((-2 : ℤ), [false, true, false]),
        ((-4 : ℤ), [false, false, true])] : List (ℤ × List Bool)),
      wordC 9 pr.2 % wordD 9 pr.2 = 0 ∧ wordC 9 pr.2 / wordD 9 pr.2 = pr.1 ∧
        RealizesWord 9 1 pr.1 pr.2 ∧ (TInt 9 1)^[pr.2.length] pr.1 = pr.1) := by
  constructor
  · decide +kernel
  · decide +kernel

/-- S5 + the census cells: the three cycles sit at `(k, p) = (1,1)`,
`(2,3)`, `(7,11)` with realizer denominators `-1`, `-1`, `-139`; the
17-cycle rho factor is `139 = 3^7 - 2^11` up to sign (the L157
minus-witness cells, constructively exhibited). -/
theorem s5_cells :
    wordK [true] = 1 ∧ ([true] : List Bool).length = 1 ∧
      wordD 3 [true] = -1 ∧
    wordK w110 = 2 ∧ w110.length = 3 ∧ wordD 3 w110 = -1 ∧
    wordK w17 = 7 ∧ w17.length = 11 ∧ wordD 3 w17 = -139 ∧
      (3 : ℤ) ^ 7 - 2 ^ 11 = 139 := by
  decide +kernel


end Collatz
