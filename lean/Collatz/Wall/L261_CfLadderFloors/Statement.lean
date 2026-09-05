/-
Collatz/Wall/L261_CfLadderFloors/Statement.lean -- the statement of
claim L261 (the CF ladder: profile-uniform floors, the
chained defect certificate, the quasi-cycle value cap, the CF
ladder of log2(3), the per-scale Theorem-Z kills, and the
sign-asymmetry datum).

Wiki claim: collatz/theory/wall/wallb/d1/L261_cf_ladder. The card's statement
field packages: THEOREM B (the sign law by formula -- every
periodic core is -c_w/D with odd denominator dividing D, negative
exactly on the supercritical side at c = +1 and positive there
under the 3n-1 transport, nonnegative on the subcritical side --
and the profile-uniform floor D x + c_w >= 2^{pR} with the
tightness-iff and the (110) worked family); THEOREM A (the chained
defect floor 2^{L-d} <= (D X + c_max)^{d+1}, rotation/phase-uniform,
boundary-truncated runs included); LEMMA QC (the quasi-cycle value
cap x_{s+N} 123^O <= x_s 124^O on subcritical windows with odd
points >= 41, plus the anchored density-floor replay
2^N 123^O <= x_s 372^O); the CF LADDER (ten certified convergents
of log2(3) -- recurrence, alternation through 3^15601 < 2^24727,
the rung D values/brackets, the 84/53 < log2 3 < 485/306
enclosure); RUNG 0 (the climb-anchor congruence 2^R | x + 1 with
floor and tightness) and RUNG 1 (the (110)/(-5) floor and
tightness); THEOREM Z (the canonical mechanical word of slope
1/log2 3 is unrealizable below value 2^{b0} at each certified cell
-- the full 14-cell table); and SIGN ASYMMETRY (the (8,5)
subcritical rung: D' = 13, Christoffel core 842/13 > 0, and the
descent witness 242 -> 233).

Rendering notes:

* Map convention: T = `TInt 3 1` on ℤ (Lemma QC reads the ℕ-side
  `collatzT` of Core, the same map on positives); parity words
  record the parity BEFORE each step; L3 = log2 3 appears in the
  `cfEnclosure` display only -- every committed sign or kill
  decision below is an integer power comparison. q = 3 throughout.
* Parts marked "packaged" state the packaged theorem's conjunct
  types verbatim; the sign-law parts
  `supercriticalCoreNeg` / `subcriticalCoreNonneg` and the
  rung/D-value/sign-asymmetry parts render card sentences directly
  as standalone parts.
* THEOREM Z: the card's kill predicate is orbit-nonexistence -- no
  integral T-orbit with window values <= 2^{b0} has parity word
  matching the mechanical word on [0, L) -- against the CLOSED-FORM
  word `mechLetter` (the parenthetical "kill = some phase violates
  Theorem A's certificate" names the mechanism, not the
  proposition). The table's 14 cells are named defs conjoined in
  `theoremZ`; per-cell proof provenance (kernel-certified vs
  derived by the cell statement's two monotonicities) is disclosed
  in `Cells.lean` and `Fidelity.lean`.
* The card's MECHANISM, FENCE, SURVIVING FACES, and HONEST SCOPE
  paragraphs are fences and narrative: the fences are quantifier
  fences on the parts (10 CF terms only, exactly these 14 cells,
  odd points >= 41 on QC); the all-scale statement G2'-Z is NOT a
  part (it is the card's named open leg).
-/
import Collatz.Wall.L260_ScheduleRigidity.Tables
import Collatz.Wall.L261_CfLadderFloors.Defs
import Collatz.Wall.L261_CfLadderFloors.Literals
import Mathlib.Analysis.SpecialFunctions.Log.Base

namespace Collatz.L261

/-! ### Theorem B: the sign law by formula and the uniform floor -/

/-- **B(i), the core formula**: the periodic core is
`x_w = -c_w/D`, with reduced denominator odd and dividing `D`. -/
def coreFormula : Prop :=
  ∀ w : List Bool, w ≠ [] →
    xwQ 3 1 w =
      -((wordC 3 w : ℚ) / ((3 ^ wordK w - 2 ^ w.length : ℤ) : ℚ)) ∧
    ((xwQ 3 1 w).den : ℤ) ∣ 3 ^ wordK w - 2 ^ w.length ∧
    Odd ((xwQ 3 1 w).den : ℤ)

/-- **B(i), the sign law, supercritical side**: every supercritical
core is negative at `c = +1`, and positive exactly on the minus
sign (the 3n-1 transport `x <-> -x`). -/
def supercriticalCoreNeg : Prop :=
  ∀ w : List Bool, w ≠ [] → (2 : ℤ) ^ w.length < 3 ^ wordK w →
    xwQ 3 1 w < 0 ∧ 0 < xwQ 3 (-1) w

/-- **B(i), the sign law, subcritical side**: every subcritical core
is nonnegative at `c = +1`. -/
def subcriticalCoreNonneg : Prop :=
  ∀ w : List Bool, w ≠ [] → (3 : ℤ) ^ wordK w < 2 ^ w.length →
    0 ≤ xwQ 3 1 w

/-- **B(ii), the profile-uniform floor**: sustaining `l = pR` letters
of ANY supercritical profile costs `2^{pR} ≤ D x + c_w`, with the
profile-uniform constants named for the entire class. -/
def uniformFloor : Prop :=
  ∀ w0 : List Bool, w0 ≠ [] →
    (2 : ℤ) ^ w0.length < 3 ^ wordK w0 → ∀ x : ℤ, 1 ≤ x → ∀ R : ℕ,
    RealizesWord 3 1 x ((List.replicate R w0).flatten) →
      (2 : ℤ) ^ (w0.length * R) ≤
        (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0

/-- **B tightness**: the floor at `w0^R` is attained iff
`(2^{pR} - c_{w0})/D` is a POSITIVE integer -- divisibility alone is
not enough. -/
def floorTightIff : Prop :=
  ∀ w0 : List Bool, w0 ≠ [] →
    (2 : ℤ) ^ w0.length < 3 ^ wordK w0 → ∀ R : ℕ,
    ((∃ x : ℤ, 1 ≤ x ∧
        RealizesWord 3 1 x ((List.replicate R w0).flatten) ∧
        (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0 =
          2 ^ (w0.length * R)) ↔
      ((3 ^ wordK w0 - 2 ^ w0.length : ℤ) ∣
          2 ^ (w0.length * R) - wordC 3 w0 ∧
        (3 ^ wordK w0 - 2 ^ w0.length : ℤ) ≤
          2 ^ (w0.length * R) - wordC 3 w0))

/-! ### Theorem A: the chained defect floor -/

/-- **Theorem A** (chained defect floor, `c_max` display): on any
length-`L` window at any phase, with defect-free maximal runs
starting `≤ X` (boundary-truncated runs INCLUDED), the exact integer
certificate `2^{L-d} ≤ (D X + c_max)^{d+1}` holds. -/
def chainedDefectFloor : Prop :=
  ∀ w0 : List Bool, w0 ≠ [] →
    (2 : ℤ) ^ w0.length < 3 ^ wordK w0 → ∀ X : ℤ, 1 ≤ X →
    ∀ (L ph : ℕ) (x : ℤ), 1 ≤ x →
    (∀ i < L, ¬ DefectAt w0 ph x i →
      (i = 0 ∨ DefectAt w0 ph x (i - 1)) → (TInt 3 1)^[i] x ≤ X) →
    (2 : ℤ) ^ (L - defectCard w0 ph x L) ≤
      ((3 ^ wordK w0 - 2 ^ w0.length) * X + cMax w0) ^
        (defectCard w0 ph x L + 1)

/-! ### Lemma QC: the quasi-cycle value cap -/

/-- **Lemma QC** (quasi-cycle value cap, subcritical side): on any
window with odd points `≥ 41` at-or-below critical density,
`x_{s+N} 123^O ≤ x_s 124^O`. -/
def qcValueCap : Prop :=
  ∀ n s N : ℕ,
    (∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n) →
    3 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card ≤ 2 ^ N →
    collatzT^[s + N] n * 123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card
      ≤ collatzT^[s] n * 124 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card

/-- **Lemma QC, second display** (the anchored density-floor
replay): on every window with odd points `≥ 41`,
`2^N 123^O ≤ x_s 372^O`. -/
def qcAnchoredFloor : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ s N : ℕ,
    (∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n) →
    2 ^ N * 123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card
      ≤ collatzT^[s] n * 372 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card

/-! ### The CF ladder -/

/-- **CF recurrence**: the ten committed convergents satisfy
`p_i = a_i p_{i-1} + p_{i-2}` (and likewise for denominators). -/
def cfRecurrence : Prop :=
  ∀ i, 2 ≤ i → i < 10 →
    cfNums.getD i 0 =
      cfQuots.getD i 0 * cfNums.getD (i - 1) 0 + cfNums.getD (i - 2) 0 ∧
    cfDens.getD i 0 =
      cfQuots.getD i 0 * cfDens.getD (i - 1) 0 + cfDens.getD (i - 2) 0

/-- **CF alternation** around `log2 3` in exact integer-power form:
even-index convergents are supercritical rungs, odd-index
subcritical -- through `3^15601 < 2^24727`. -/
def cfAlternation : Prop :=
  ∀ i, i < 10 →
    (i % 2 = 0 → 2 ^ cfNums.getD i 0 < 3 ^ cfDens.getD i 0) ∧
    (i % 2 = 1 → 3 ^ cfDens.getD i 0 < 2 ^ cfNums.getD i 0)

/-- **CF rung D values**: `D(19,12) = 7153` exactly;
`2^75 < D(84,53) < 2^76`; `2^1039 < D(1054,665) < 2^1040` (the
near-critical rungs' exponentially small denominators). -/
def cfRungD : Prop :=
  ((3 : ℤ) ^ 12 - 2 ^ 19 = 7153) ∧
  ((2 : ℤ) ^ 75 < 3 ^ 53 - 2 ^ 84 ∧ (3 : ℤ) ^ 53 - 2 ^ 84 < 2 ^ 76) ∧
  ((2 : ℤ) ^ 1039 < 3 ^ 665 - 2 ^ 1054 ∧
    (3 : ℤ) ^ 665 - 2 ^ 1054 < 2 ^ 1040)

/-- **The enclosure** `84/53 < log2 3 < 485/306` (`Real.logb`
display form of the integer certificates `2^84 < 3^53` and
`3^306 < 2^485`). -/
def cfEnclosure : Prop :=
  (84 : ℝ) / 53 < Real.logb 2 3 ∧ Real.logb 2 3 < (485 : ℝ) / 306

/-! ### Rungs 0 and 1 -/

/-- **Rung 0, the climb-anchor congruence**: agreement with `1^∞`
to `R` is the ADMISSION BAR congruence `2^R ∣ x + 1` (the family
`x ≡ -1 mod 2^t` is rung 0 of the ladder). -/
def rung0Congruence : Prop :=
  ∀ (x : ℤ) (R : ℕ), AgreesTo 3 1 x [true] R → (2 : ℤ) ^ R ∣ x + 1

/-- **Rung 0, floor and tightness**: positive sustainers obey
`2^R ≤ x + 1`, attained by `x = 2^R - 1` at every `R`. -/
def rung0FloorTight : Prop :=
  (∀ x : ℤ, 1 ≤ x → ∀ R : ℕ, AgreesTo 3 1 x [true] R →
    (2 : ℤ) ^ R ≤ x + 1) ∧
  (∀ R : ℕ, AgreesTo 3 1 ((2 : ℤ) ^ R - 1) [true] R ∧
    (2 : ℤ) ^ R = ((2 : ℤ) ^ R - 1) + 1)

/-- **Rung 1, floor and tightness** (the `(110)/(-5)` machinery, the
card's `(p, k) = (3, 2)` worked family): sustaining `R` blocks costs
`2^{3R} ≤ x + 5`, and the minimal witness `x = 2^{3R} - 5` attains
at every `R ≥ 1`. -/
def rung1FloorTight : Prop :=
  (∀ x : ℤ, 1 ≤ x → ∀ R : ℕ,
    RealizesWord 3 1 x ((List.replicate R w110).flatten) →
      (2 : ℤ) ^ (3 * R) ≤ x + 5) ∧
  (∀ R : ℕ, 1 ≤ R → ∃ x : ℤ, 1 ≤ x ∧
    RealizesWord 3 1 x ((List.replicate R w110).flatten) ∧
    (3 ^ wordK w110 - 2 ^ w110.length) * x + wordC 3 w110 =
      2 ^ (w110.length * R))

/-! ### Theorem Z: the per-scale kill cells (the full 14-cell table)

Each cell `(rung, L, b0)`: no integral T-orbit `x ≥ 1` with window
values `≤ 2^{b0}` on `[0, L)` has parity word matching the canonical
mechanical word `mechLetter` there. -/

/-- Cell `(84,53), L = 600, b0 = 60`. -/
def zKill8453L600B60 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 600, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 600, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 2400, b0 = 60`. -/
def zKill1054L2400B60 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 2400, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 2400, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 4200, b0 = 60`. -/
def zKill1054L4200B60 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 12000, b0 = 60`. -/
def zKill1054L12000B60 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 12000, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 12000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 18000, b0 = 60`. -/
def zKill1054L18000B60 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 18000, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 18000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 26000, b0 = 60`. -/
def zKill1054L26000B60 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 26000, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 26000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 4200, b0 = 180`. -/
def zKill1054L4200B180 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
    (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 12000, b0 = 180`. -/
def zKill1054L12000B180 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 12000, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
    (∀ i < 12000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 18000, b0 = 180`. -/
def zKill1054L18000B180 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 18000, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
    (∀ i < 18000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 26000, b0 = 180`. -/
def zKill1054L26000B180 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 26000, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
    (∀ i < 26000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 4200, b0 = 1000`. -/
def zKill1054L4200B1000 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
    (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 12000, b0 = 1000`. -/
def zKill1054L12000B1000 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 12000, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
    (∀ i < 12000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 18000, b0 = 1000`. -/
def zKill1054L18000B1000 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 18000, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
    (∀ i < 18000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- Cell `(1054,665), L = 26000, b0 = 1000`. -/
def zKill1054L26000B1000 : Prop :=
  ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 26000, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
    (∀ i < 26000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))

/-- **Theorem Z**: the full 14-cell kill table -- `b0 = 60` at rung
`(84,53)` with `L = 600` and at rung `(1054,665)` with
`L ∈ {2400, 4200, 12000, 18000, 26000}`; `b0 ∈ {180, 1000}` at rung
`(1054,665)` with `L ∈ {4200, 12000, 18000, 26000}`. -/
def theoremZ : Prop :=
  zKill8453L600B60 ∧ zKill1054L2400B60 ∧ zKill1054L4200B60 ∧
    zKill1054L12000B60 ∧ zKill1054L18000B60 ∧ zKill1054L26000B60 ∧
    zKill1054L4200B180 ∧ zKill1054L12000B180 ∧ zKill1054L18000B180 ∧
    zKill1054L26000B180 ∧ zKill1054L4200B1000 ∧ zKill1054L12000B1000 ∧
    zKill1054L18000B1000 ∧ zKill1054L26000B1000

/-! ### Sign asymmetry -/

/-- **Sign asymmetry** (the door-thesis datum): the `(8,5)`
subcritical rung has `c_w = 842`, `D' = 13`, POSITIVE Christoffel
core `842/13`, and its sustaining cost is value-DESCENT -- the
witness orbit `242 → 233` across one `(8,5)` block. -/
def signAsymmetry : Prop :=
  wordC 3 w85 = 842 ∧ wordD 3 w85 = 13 ∧
    xwQ 3 1 w85 = 842 / 13 ∧ 0 < xwQ 3 1 w85 ∧
    RealizesWord 3 1 (242 : ℤ) w85 ∧
    (TInt 3 1)^[8] (242 : ℤ) = 233 ∧ (233 : ℤ) < 242

/-! ### The packaged statement -/

/-- **L261 (the CF ladder)**: Theorem B (sign law by formula +
profile-uniform floor + tightness), Theorem A (chained defect
floor), Lemma QC (value cap + anchored replay), the CF ladder
(recurrence, alternation, rung D values, enclosure), rungs 0 and 1,
Theorem Z (the 14-cell kill table), and the sign-asymmetry datum --
the card's package as a conjunction of the named parts above. -/
def statement : Prop :=
  coreFormula ∧ supercriticalCoreNeg ∧ subcriticalCoreNonneg ∧
    uniformFloor ∧ floorTightIff ∧ chainedDefectFloor ∧
    qcValueCap ∧ qcAnchoredFloor ∧ cfRecurrence ∧ cfAlternation ∧
    cfRungD ∧ cfEnclosure ∧ rung0Congruence ∧ rung0FloorTight ∧
    rung1FloorTight ∧ theoremZ ∧ signAsymmetry

end Collatz.L261
