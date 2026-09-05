/-
Collatz/Wall/L260_ScheduleRigidity/Statement.lean -- the statement
of claim L260 (schedule rigidity, the supercritical sign theorem,
and the defect floor).

Wiki claim: collatz/theory/wall/wallb/d1/L260_schedule_rigidity. The card's
statement field packages: T1 (the periodic-schedule realizer: the
affine composite, the rational fixed point with uniqueness, the
words<->residues bijection legs, the 2-adic determination
congruence, and rigidity -- an eventually periodic parity word makes
the orbit eventually a cycle); T2 (the supercritical sign theorem --
no positive integer realizes any supercritical periodic schedule,
even eventually -- with the q = 3 census fenced at p <= 12: negative
realizers are exactly the member sets of the three known 3n-1
cycles, positive realizers exactly {1, 2}); T3 (the exact defect
floor 2^l <= (q^k - 2^p) x + c_w, the tight family x = 2^l - 5 at
ALL l >= 3, the phase-uniform floor 2^l <= x + 10, and the window
legs: the exact odd step 2(Tx + 1) = 3(x + 1) and the growth ledger
2^o (x_j + 1) <= 3^o (x + 1)); T4 (the q-uniform sign law with
censuses at q in {5, 9} fenced at p <= 8, sound and attained: the
negative realizers are exactly the 5n-1 / 9n-1 cycles, negated); T2-sigma (the sign law
both signs: the sigma involution x_w(-c) = -x_w(c) and the kill
read as criticality-side forcing for c in {+1, -1}); and the S5
cells (the 17-cycle denominator -139 = 2^11 - 3^7).

Rendering notes:

* Each conjunct of the card's package is a NAMED part def below;
  `statement` is their conjunction in the card's order. The part
  bodies are stated over the vocabulary leaves `Words.lean` /
  `Tables.lean` of this folder. The two T4 attainment parts
  (`censusQ5Attained` / `censusQ9Attained`) exist because the card
  asserts the q in {5, 9} realizer sets as EQUALITIES ("realizers
  {-1, -2}" / "{-1, -2, -4}"), which needs the attainment direction
  alongside the sound half (the q = 3 censuses carry both); their
  witnesses are the `q5Table` / `q9Table` lists in `Tables.lean`.
* The card's PER-WINDOW COROLLARY is prose-side of the kernel
  delivery BY THE CARD'S OWN WORDS ("its composition lives on this
  page, prose-side of the kernel delivery"): the kernel delivers
  the exact odd step and the growth ledger (parts `oddStepExact`,
  `growthLedger`); the block cap and defect pigeonhole the
  composition reads are standalone theorems in `Proof.lean`.
* The HONESTY CLAUSE and WHAT IS NOT CLAIMED fences are quantifier
  fences on the parts (censuses quantify over `wordsUpTo 12` /
  `wordsUpTo 8` only; no G2'-kill or cycle-free part exists here).
* Map convention: `TInt q c` is the c-signed q-analog shortcut map
  on ℤ; the row's T is `TInt 3 1` (`TInt_three_one_eq_collatzT`
  recovers Core's `collatzT` on ℕ). Parity words record the parity
  BEFORE each step (`true` = odd).
-/
import Collatz.Wall.L260_ScheduleRigidity.Tables

namespace Collatz.L260

/-! ### T1: the periodic-schedule realizer -/

/-- **T1a**: the affine composite in cleared integer form --
realizing a word of length `p` with `k` ones gives
`2^p x_p = q^k x + c c_w`. -/
def compositeIdentity : Prop :=
  ∀ (q c : ℤ), Odd q → Odd c → ∀ (u : List Bool) (x : ℤ),
    RealizesWord q c x u →
      2 ^ u.length * (TInt q c)^[u.length] x =
        q ^ wordK u * x + c * wordC q u

/-- **T1b**: the rational fixed point `x_w(c)`, existence and
uniqueness. -/
def fixedPointUnique : Prop :=
  ∀ (q c : ℤ), Odd q → ∀ w : List Bool, w ≠ [] →
    affineA q c w (xwQ q c w) = xwQ q c w ∧
      ∀ t : ℚ, affineA q c w t = t → t = xwQ q c w

/-- **T1c, injectivity leg**: two realizers of one length-`l` word
agree mod `2^l` (the words<->residues bijection, one direction). -/
def residueInjective : Prop :=
  ∀ (q c : ℤ), Odd q → Odd c → ∀ (u : List Bool) (x y : ℤ),
    RealizesWord q c x u → RealizesWord q c y u →
      (2 : ℤ) ^ u.length ∣ x - y

/-- **T1c, existence leg**: every word is realized by some integer
(the bijection's other direction). -/
def realizerExists : Prop :=
  ∀ (q c : ℤ), Odd q → Odd c → ∀ u : List Bool,
    ∃ x : ℤ, RealizesWord q c x u

/-- **T1c, determination**: agreement with `w^∞` to length `n`
forces the companion congruence `2^n ∣ D x - c c_w` (the 2-adic
realizer in residue-tower form: the realizer set of `w^∞` is a
nested intersection of single residue classes). -/
def companionCongruence : Prop :=
  ∀ (q c : ℤ), Odd q → Odd c → ∀ (n : ℕ) (w : List Bool), w ≠ [] →
    ∀ x : ℤ, RealizesWord q c x (infPrefix w n) →
      (2 : ℤ) ^ n ∣ wordD q w * x - c * wordC q w

/-- **T1d, RIGIDITY**: an integer realizing the full periodic word
`w^∞` is a periodic point of the composite -- an eventually periodic
parity word makes the orbit eventually a cycle. -/
def rigidity : Prop :=
  ∀ (q c x : ℤ), Odd q → Odd c → ∀ w : List Bool,
    RealizesInf q c x w → (TInt q c)^[w.length] x = x

/-! ### T2 and the sigma strengthening: the sign theorem -/

/-- **T2**: the supercritical sign kill at `c = 1` -- no positive
integer realizes any supercritical periodic schedule, even
eventually. -/
def supercriticalKill : Prop :=
  ∀ (q x : ℤ), Odd q → 3 ≤ q → 1 ≤ x → ∀ w : List Bool, w ≠ [] →
    2 ^ w.length < q ^ wordK w → ∀ s : ℕ,
      ¬ RealizesInf q 1 ((TInt q 1)^[s] x) w

/-- **T2-sigma (S3), the kill both signs, q-uniform**: a positive
integer periodic core at `c = +1` forces a SUBcritical schedule, at
`c = -1` a SUPERcritical one. -/
def signKillBothSigns : Prop :=
  ∀ (q c x : ℤ), Odd q → 1 ≤ q → (c = 1 ∨ c = -1) → 1 ≤ x →
    ∀ w : List Bool, w ≠ [] → RealizesInf q c x w →
      (c = 1 → q ^ wordK w < 2 ^ w.length) ∧
        (c = -1 → 2 ^ w.length < q ^ wordK w)

/-- **T2-sigma (S1), the involution**: `x_w(-c) = -x_w(c)`. -/
def sigmaInvolution : Prop :=
  ∀ (q c : ℤ) (w : List Bool), xwQ q (-c) w = - xwQ q c w

/-! ### T3: the defect floor, tightness, and the window legs -/

/-- **T3, the floor** (exact, unreduced primary form): agreement
with a supercritical `w^∞` to length `l` costs
`2^l ≤ (q^k - 2^p) x + c_w`. -/
def defectFloor : Prop :=
  ∀ (q x : ℤ), Odd q → 1 ≤ q → ∀ w : List Bool, w ≠ [] →
    2 ^ w.length < q ^ wordK w → 1 ≤ x → ∀ l : ℕ, AgreesTo q 1 x w l →
      (2 : ℤ) ^ l ≤ (q ^ wordK w - 2 ^ w.length) * x + wordC q w

/-- **T3, TIGHT** (the family `x = 2^l - 5`, ALL `l ≥ 3`): positive,
agreeing with `(1,1,0)^∞` to exactly `l`, attaining `x + 5 = 2^l`. -/
def tightFamily : Prop :=
  ∀ l : ℕ, 3 ≤ l →
    1 ≤ (2 : ℤ) ^ l - 5 ∧
      AgreesTo 3 1 (2 ^ l - 5) w110 l ∧
      ¬ AgreesTo 3 1 (2 ^ l - 5) w110 (l + 1) ∧
      1 * ((2 : ℤ) ^ l - 5) + 5 = 2 ^ l

/-- **T3, phase-uniform**: agreement with ANY rotation of
`(1,1,0)^∞` obeys `2^l ≤ x + 10` (realizers -5, -7, -10). -/
def phaseUniformFloor : Prop :=
  ∀ x : ℤ, 1 ≤ x → ∀ l : ℕ,
    (AgreesTo 3 1 x w110 l ∨ AgreesTo 3 1 x [true, false, true] l ∨
      AgreesTo 3 1 x [false, true, true] l) → (2 : ℤ) ^ l ≤ x + 10

/-- **T3, window leg (exact odd step)**: odd steps are exact on the
`(x+1)`-clock: `2 (T x + 1) = 3 (x + 1)`. -/
def oddStepExact : Prop :=
  ∀ x : ℤ, Odd x → 2 * (TInt 3 1 x + 1) = 3 * (x + 1)

/-- **T3, window leg (growth ledger)**: values obey the exact
ledger `2^o (x_j + 1) ≤ 3^o (x + 1)` (`o` = odd steps so far). -/
def growthLedger : Prop :=
  ∀ x : ℤ, 1 ≤ x → ∀ j : ℕ,
    2 ^ oddCount 3 1 x j * ((TInt 3 1)^[j] x + 1) ≤
      3 ^ oddCount 3 1 x j * (x + 1)

/-! ### The censuses (kernel-decided, FENCED at p ≤ 12 / p ≤ 8) -/

/-- **T2 census, negative side, SOUND** (q = 3, fenced at p ≤ 12,
all 8190 words): every negative integer realizer value is one of the
15 (the three 3n-1 cycles' members, negated), and every
negative-realizer word is supercritical. -/
def censusNegSound : Prop :=
  ∀ w ∈ wordsUpTo 12, wordC 3 w % wordD 3 w = 0 →
    wordC 3 w / wordD 3 w < 0 →
      wordC 3 w / wordD 3 w ∈ negValues ∧ 2 ^ w.length < 3 ^ wordK w

/-- **T2 census, negative side, ATTAINED**: each of the 15 tabled
realizers fully realizes its own word rotation (`RealizesInf`). -/
def censusNegAttained : Prop :=
  ∀ pr ∈ negTable, RealizesInf 3 1 pr.1 pr.2

/-- **T2 census, positive side, SOUND** (q = 3, fenced at p ≤ 12):
every positive integer realizer value is in `{1, 2}`, and every
positive-realizer word is subcritical. -/
def censusPosSound : Prop :=
  ∀ w ∈ wordsUpTo 12, wordC 3 w % wordD 3 w = 0 →
    0 < wordC 3 w / wordD 3 w →
      wordC 3 w / wordD 3 w ∈ ([1, 2] : List ℤ) ∧
        3 ^ wordK w < 2 ^ w.length

/-- **T2 census, positive side, ATTAINED**: `{1, 2}` fully realize
their word rotations (the trivial cycle; S4's `c = +1` side). -/
def censusPosAttained : Prop :=
  ∀ pr ∈ posTable, RealizesInf 3 1 pr.1 pr.2

/-- **T4 census at q = 5, SOUND** (fenced at p ≤ 8): every negative
integer realizer value is in `{-1, -2}` (the 5n-1 cycle, negated),
and every negative-realizer word is supercritical. -/
def censusQ5Sound : Prop :=
  ∀ w ∈ wordsUpTo 8, wordC 5 w % wordD 5 w = 0 →
    wordC 5 w / wordD 5 w < 0 →
      wordC 5 w / wordD 5 w ∈ ([-1, -2] : List ℤ) ∧
        2 ^ w.length < 5 ^ wordK w

/-- **T4 census at q = 5, ATTAINED**: `{-1, -2}` fully realize their
word rotations (`RealizesInf`; the 5n-1 cycle, negated) -- with
`censusQ5Sound`, the negative realizers are EXACTLY the table. -/
def censusQ5Attained : Prop :=
  ∀ pr ∈ q5Table, RealizesInf 5 1 pr.1 pr.2

/-- **T4 census at q = 9, SOUND** (fenced at p ≤ 8): every negative
integer realizer value is in `{-1, -2, -4}` (the 9n-1 cycle,
negated), and every negative-realizer word is supercritical. -/
def censusQ9Sound : Prop :=
  ∀ w ∈ wordsUpTo 8, wordC 9 w % wordD 9 w = 0 →
    wordC 9 w / wordD 9 w < 0 →
      wordC 9 w / wordD 9 w ∈ ([-1, -2, -4] : List ℤ) ∧
        2 ^ w.length < 9 ^ wordK w

/-- **T4 census at q = 9, ATTAINED**: `{-1, -2, -4}` fully realize
their word rotations (`RealizesInf`; the 9n-1 cycle, negated) -- with
`censusQ9Sound`, the negative realizers are EXACTLY the table. -/
def censusQ9Attained : Prop :=
  ∀ pr ∈ q9Table, RealizesInf 9 1 pr.1 pr.2

/-- **S5 cells**: the 17-cycle word sits at cell `(k, p) = (7, 11)`
with realizer denominator `-139 = 2^11 - 3^7`. -/
def seventeenCycleCells : Prop :=
  wordD 3 w17 = -139 ∧ (3 : ℤ) ^ 7 - 2 ^ 11 = 139

/-! ### The packaged statement -/

/-- **L260 (schedule rigidity)**: T1 (realizer + rigidity), T2 (the
supercritical sign theorem with the fenced q = 3 census), T2-sigma
(the sign law both signs), T3 (defect floor, tightness,
phase-uniform form, window legs), T4 (general-q censuses), and the
S5 cells -- the card's package as a conjunction of the named parts
above, in the card's order. -/
def statement : Prop :=
  compositeIdentity ∧ fixedPointUnique ∧ residueInjective ∧
    realizerExists ∧ companionCongruence ∧ rigidity ∧
    supercriticalKill ∧ signKillBothSigns ∧ sigmaInvolution ∧
    defectFloor ∧ tightFamily ∧ phaseUniformFloor ∧ oddStepExact ∧
    growthLedger ∧ censusNegSound ∧ censusNegAttained ∧
    censusPosSound ∧ censusPosAttained ∧ censusQ5Sound ∧
    censusQ5Attained ∧ censusQ9Sound ∧ censusQ9Attained ∧
    seventeenCycleCells

end Collatz.L260
