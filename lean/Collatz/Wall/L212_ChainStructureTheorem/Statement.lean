/-
Collatz/Wall/L212_ChainStructureTheorem/Statement.lean -- the
statement of claim L212 (chain-structure theorem).

Wiki claim: collatz/theory/wall/chains/L212_chain_structure_theorem.
Statement field: charter family at q = 3, sign c in {+1, -1}, INTO-1
odd chains under full extraction, ORBIT words; margin identity
2^E - 3^r v_0 = c rho. (D) DETERMINATION: for fixed c and r >= 1 the
map (realized chain) -> (r, E, rho) is injective, with explicit
2-adic peeling inverse. (T) REALIZATION TOWER: a positive-letter word
is realized at sign c iff every suffix congruence
2^{S_i} == c rho_i (mod 3^{r-i}) holds; the realizing chain is unique
with v_i = (2^{S_i} - c rho_i)/3^{r-i}; level 0 is the completion
congruence rho == c 2^E (mod 3^r). (V) VALUE-RESIDUE COLLAPSE: the
2-adic (unconditional and, exactly for k <= E, simplified), 3-adic,
and Archimedean data of v_0 are explicit in (r, E, rho, c).
COROLLARY VR: every value-reading floor of the four classes VR1-VR4
is extensionally a floor over (r, E, rho, c), uniformly; per-class
minima are exactly mu_c(r, E) = min S_c(r, E). COROLLARY A: for
k <= E, v_0 == -1 (mod 2^k) iff rho == c 3^r (mod 2^k); bar-attaining
+1 chains anchor at every k <= r.

Rendering notes:

* The conventions block (INTO-1 odd chains, full extraction, ORBIT
  words, `E_i` partial sums, `rho`) is the shared chains layer:
  `Realized`, `wE`, `rho` from Wall/Common.lean (`wE e i` is the
  card's `E_{i-1}`; the step identity `3 v_i + c = 2^{e_i} v_{i+1}`
  with `v (i+1)` odd IS full extraction; a chain may pass through 1
  before its end -- `Realized` carries no earlier-visit fence). The
  parenthetical "e >= 1 on the odd domain" is the part `letterPos`.
* The peel sequence is carried in its closed form
  `peelR r e i = sum_{k=i}^{r-1} 3^{r-1-k} 2^{E_{k-1}}`; the part
  `peelRecursion` certifies it against the card's display (R_1 =
  rho - 3^{r-1}, the subtraction recursion, termination R_r = 0),
  subtraction-free and with the recursion quantified over all i < r
  (the card displays i = 1, ..., r-1; i = 0 is the R_1 identity
  again). The card's "E_{i-1} = v2(R_i)" is the part
  `peelValuation`, rendered as an exact odd factorization
  `R_i = 2^{E_{i-1}} * odd` (the corpus's exact-valuation idiom, cf.
  Wall/Common.lean's `exists_exact`). The letter differencing
  ("e_0 = E_0, e_i = E_i - E_{i-1}, e_{r-1} = E - E_{r-2}") is the
  word-level part `letterRecovery`, subtraction-free.
* Divisions are rendered subtraction-safe: chain-value formulas
  appear multiplied through (`3^{r-i} v_i = 2^{S_i} - c rho_i`,
  matching the corpus's step-identity shape) except where the card
  itself asserts the division -- `valueFormula` renders
  `v_0 = (2^E - c rho)/3^r` with `Int` division, exact by the margin
  identity. The card displays this formula twice (in (D) and as
  (V.3) Archimedean); the statement carries one copy serving both.
* The tower is rendered in congruence form (`Int.ModEq`, the card's
  `==`); suffix data are read off `eSh e i` (Tower.lean): suffix sum
  `S_i = wE (eSh e i) (r - i)`, suffix rho
  `rho_i = rho (r - i) (eSh e i)`. `completionCongruence` states the
  card's "level i = 0 IS the completion congruence" literally: the
  i = 0 instance (spelled `eSh e 0`, `r - 0`) iff
  `rho == c 2^E (mod 3^r)`.
* (V.1) carries the card's `3^{-r}` as the `ZMod (2^k)` inverse of
  the unit `3^r` (odd, hence invertible at every 2-power modulus);
  the unconditional form is an equality in `ZMod (2^k)`. The card's
  "for k <= E, and only there" is the iff part `v1SimplifiedIff`:
  on every realized chain the simplified form holds iff k <= E (the
  failure past E is universal -- the two sides differ by the unit
  multiple `3^{-r} 2^E`, nonzero in `ZMod (2^k)` exactly when
  E < k). (V.2) uses `Int` emod/ediv; the numerator
  `2^E - c rho = 3^r v_0` is positive, so Euclidean and truncating
  readings agree.
* COROLLARY VR is rendered class-by-class, transcript-level: each
  class is a floor schema over an arbitrary bound function `g` (and
  the class's read parameters), and the collapse part states that on
  every realized chain the floor's truth value equals that of the
  SAME schema evaluated through `v0Of c r E R = (2^E - c R)/3^r` --
  the ONE explicit translation formula, shared by all four classes
  (uniformity). Reads are `Int`-valued (`x % 2^k`, `x % 3^j`,
  `x % m`); VR3's "m bounded" is carried by m being a fixed floor
  parameter; VR4's size-bracket read is carried as an arbitrary
  function of the value itself (`g x`), which every bracket family
  factors through -- the rendered class contains the card's class,
  so the collapse asserted here implies the card's. The mu clause is
  `muCharacterization`: `mu c r E = sInf (rhoSet c r E)` is attained
  on nonempty classes and a per-class bound is valid (below every
  realized rho) iff it is at most mu -- the card's "per-class minima
  are exactly mu_c(r, E) = min S_c(r, E)".
* COROLLARY A's bar-attainment hypothesis `rho = bar_3(r) = 3^r-2^r`
  is carried subtraction-free (`rho + 2^r = 3^r`, cf. Common's
  `rho_const_one`); the anchor iff carries no k >= 1 fence (at k = 0
  both sides are trivially true mod 1).
* Junk values documented (none load-bearing): `peelR r e i = 0` for
  i >= r (empty sum); `rhoSet`/`mu` at r = 0 describe the empty
  chain sitting at 1 (`rhoSet c 0 0 = {0}`); `v0Of` with junk
  (E, R, c) not satisfying a margin identity is an arbitrary
  truncated division, consumed only through the collapse iffs.
-/
import Collatz.Wall.L212_ChainStructureTheorem.Tower
import Mathlib.Order.Lattice.Nat

namespace Collatz

namespace L212

/-! ## The claim's vocabulary: the peel, the tower congruences, the
floor classes, the realized rho-set -/

/-- The card's peel sequence in closed form:
`R_i = sum_{k=i}^{r-1} 3^{r-1-k} 2^{E_{k-1}}` (the part of `rho`
surviving after the first `i` staircase terms are consumed). The
part `peelRecursion` certifies this against the card's display.
Junk value: `peelR r e i = 0` for `i >= r`. -/
def peelR (r : ℕ) (e : ℕ → ℕ) (i : ℕ) : ℕ :=
  ∑ k ∈ Finset.Ico i r, 3 ^ (r - 1 - k) * 2 ^ wE e k

/-- The card's realization tower in congruence form: for every
`i < r`, `2^{S_i} == c rho_i (mod 3^{r-i})`, with `S_i` and `rho_i`
the suffix sum and suffix rho read off the suffix word `eSh e i`. -/
def towerHolds (c : ℤ) (r : ℕ) (e : ℕ → ℕ) : Prop :=
  ∀ i < r, (2 : ℤ) ^ wE (eSh e i) (r - i)
    ≡ c * rho (r - i) (eSh e i) [ZMOD (3 : ℤ) ^ (r - i)]

/-- The card's `bar_3(r) = 3^r - 2^r` (exact in ℕ). -/
def bar3 (r : ℕ) : ℕ := 3 ^ r - 2 ^ r

/-- **The one explicit translation formula** (Corollary VR's
"uniformly"): the start value as a function of the margin coordinates
`(r, E, rho, c)` -- exact `Int` division, licensed on realized chains
by the margin identity (part `valueFormula`). All four collapse parts
translate through this single formula. -/
def v0Of (c : ℤ) (r E R : ℕ) : ℤ := ((2 : ℤ) ^ E - c * R) / 3 ^ r

/-- VR1 floor schema: `rho >= bar_3(r) + g(v_0 mod 2^k)`. -/
def vr1Floor (g : ℤ → ℤ) (k r : ℕ) (x R : ℤ) : Prop :=
  (bar3 r : ℤ) + g (x % 2 ^ k) ≤ R

/-- VR2 floor schema: `rho >= bar_3(r) + g(v_0 mod 3^j)`. -/
def vr2Floor (g : ℤ → ℤ) (j r : ℕ) (x R : ℤ) : Prop :=
  (bar3 r : ℤ) + g (x % 3 ^ j) ≤ R

/-- VR3 floor schema (mixed): `rho >= g(r, E, v_0 mod m)` with the
modulus `m` a fixed parameter of the floor (the card's "m bounded"). -/
def vr3Floor (g : ℕ → ℕ → ℤ → ℤ) (m r E : ℕ) (x R : ℤ) : Prop :=
  g r E (x % m) ≤ R

/-- VR4 floor schema (size-bracket-times-residue):
`rho >= g(v_0) * h(v_0 mod m)`, the bracket read carried as an
arbitrary function of the value (every bracket family factors
through it). -/
def vr4Floor (g h : ℤ → ℤ) (m : ℕ) (x R : ℤ) : Prop :=
  g x * h (x % m) ≤ R

/-- The realized rho-set `S_c(r, E)` of the `(r, E, c)` class. -/
def rhoSet (c : ℤ) (r E : ℕ) : Set ℕ :=
  {R | ∃ v e, Realized c r v e ∧ wE e r = E ∧ rho r e = R}

/-- The card's `mu_c(r, E) = min S_c(r, E)` (ℕ infimum; the part
`muCharacterization` certifies attainment and the valid-floor
characterization on nonempty classes). -/
noncomputable def mu (c : ℤ) (r E : ℕ) : ℕ := sInf (rhoSet c r E)

/-! ## The named statement parts -/

/-- **Letters are positive** (the conventions' "full extraction;
e >= 1 on the odd domain"): on realized chains at sign c in {+1, -1}
every letter is >= 1. -/
def letterPos : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → ∀ i < r, 1 ≤ e i

/-- **The margin identity** (the conventions' "the margin identity on
realized chains is 2^E - 3^r v_0 = c rho"), subtraction-free over ℤ. -/
def marginIdentity : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e →
    (2 : ℤ) ^ wE e r = 3 ^ r * v 0 + c * rho r e

/-- **Theorem D, injectivity**: for fixed c in {+1, -1} and r >= 1,
two realized chains with equal E and equal rho have equal words and
equal values -- the map (realized chain) -> (r, E, rho) is injective
per sign. -/
def determination : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e v' e' : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    Realized c r v e → Realized c r v' e' →
    wE e r = wE e' r → rho r e = rho r e' →
    (∀ i < r, e i = e' i) ∧ ∀ i ≤ r, v i = v' i

/-- **Theorem D, the peel display**: `R_1 = rho - 3^{r-1}`, the
subtraction recursion `R_{i+1} = R_i - 3^{r-1-i} 2^{E_{i-1}}`, and
termination `R_r = 0` -- subtraction-free, word-level. -/
def peelRecursion : Prop :=
  ∀ (r : ℕ) (e : ℕ → ℕ), 1 ≤ r →
    peelR r e 1 + 3 ^ (r - 1) = rho r e ∧
    (∀ i < r, peelR r e (i + 1) + 3 ^ (r - 1 - i) * 2 ^ wE e i = peelR r e i) ∧
    peelR r e r = 0

/-- **Theorem D, the 2-adic staircase** (the card's
"E_{i-1} = v2(R_i) for i = 1, ..., r-1"): on positive-letter words
each `R_i` factors exactly as `2^{E_{i-1}}` times an odd cofactor. -/
def peelValuation : Prop :=
  ∀ (r : ℕ) (e : ℕ → ℕ), (∀ i < r, 1 ≤ e i) →
    ∀ i, 1 ≤ i → i < r → ∃ u, Odd u ∧ peelR r e i = 2 ^ wE e i * u

/-- **Theorem D, letter differencing** (the card's "e_0 = E_0,
e_i = E_i - E_{i-1}, e_{r-1} = E - E_{r-2}", with `E_{-1} = 0`),
subtraction-free and word-level. -/
def letterRecovery : Prop :=
  ∀ e : ℕ → ℕ, wE e 0 = 0 ∧ ∀ i, wE e (i + 1) = wE e i + e i

/-- **The value formula** `v_0 = (2^E - c rho)/3^r` (exact `Int`
division) -- the card displays it both as Theorem D's value recovery
and as (V.3) Archimedean; one copy serves both. -/
def valueFormula : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e →
    (v 0 : ℤ) = ((2 : ℤ) ^ wE e r - c * rho r e) / 3 ^ r

/-- **Theorem T, the characterization**: a positive-letter word is
realized at sign c in {+1, -1} iff every suffix congruence
`2^{S_i} == c rho_i (mod 3^{r-i})` holds. -/
def towerCharacterization : Prop :=
  ∀ (c : ℤ), c = 1 ∨ c = -1 → ∀ (r : ℕ) (e : ℕ → ℕ),
    (∀ i < r, 1 ≤ e i) →
    ((∃ v, Realized c r v e) ↔ towerHolds c r e)

/-- **Theorem T, the value ladder** (the card's
"v_i = (2^{S_i} - c rho_i)/3^{r-i}"), multiplied through. -/
def towerValues : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → ∀ i ≤ r,
    (3 : ℤ) ^ (r - i) * v i
      = 2 ^ wE (eSh e i) (r - i) - c * rho (r - i) (eSh e i)

/-- **Theorem T, uniqueness** (the card's "the realizing chain is
then unique"): two realized value tracks over the same word agree. -/
def towerUnique : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v v' e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → Realized c r v' e → ∀ i ≤ r, v i = v' i

/-- **Theorem T, level 0** (the card's "Level i = 0 is the completion
congruence rho == c 2^E (mod 3^r)"): the i = 0 tower congruence,
spelled as the tower spells it, iff the completion congruence as the
card displays it. -/
def completionCongruence : Prop :=
  ∀ (c : ℤ), c = 1 ∨ c = -1 → ∀ (r : ℕ) (e : ℕ → ℕ), 0 < r →
    ((2 : ℤ) ^ wE (eSh e 0) (r - 0)
        ≡ c * rho (r - 0) (eSh e 0) [ZMOD (3 : ℤ) ^ (r - 0)] ↔
      (rho r e : ℤ) ≡ c * 2 ^ wE e r [ZMOD (3 : ℤ) ^ r])

/-- **(V.1) 2-adic, unconditional**: for every k >= 1,
`v_0 = 3^{-r} (2^E - c rho)` in `ZMod (2^k)` (the card's
`v_0 == 3^{-r}(2^E - c rho) (mod 2^k)`; `3^r` is a unit there). -/
def v1Unconditional : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → ∀ k, 1 ≤ k →
    (v 0 : ZMod (2 ^ k))
      = ((3 : ZMod (2 ^ k)) ^ r)⁻¹
        * (2 ^ wE e r - (c : ZMod (2 ^ k)) * (rho r e : ℕ))

/-- **(V.1) simplified, with the quantifier fence** (the card's "for
k <= E, and only there, this simplifies to
v_0 == -c 3^{-r} rho (mod 2^k)"): on every realized chain the
simplified form holds iff k <= E. -/
def v1SimplifiedIff : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → ∀ k, 1 ≤ k →
    ((v 0 : ZMod (2 ^ k))
        = -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * (rho r e : ℕ)) ↔
      k ≤ wE e r)

/-- **(V.2) 3-adic**: for every j >= 1,
`v_0 mod 3^j = ((2^E - c rho) mod 3^{r+j}) / 3^r` (Int emod/ediv;
the numerator is `3^r v_0 > 0`, so the reading is exact). -/
def v2Triadic : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → ∀ j, 1 ≤ j →
    (v 0 : ℤ) % 3 ^ j
      = (((2 : ℤ) ^ wE e r - c * rho r e) % 3 ^ (r + j)) / 3 ^ r

/-- **Corollary VR, class VR1**: every VR1 floor is extensionally a
floor over (r, E, rho, c) -- on every realized chain its truth value
equals that of the same schema translated through `v0Of`. -/
def vr1Collapse : Prop :=
  ∀ (g : ℤ → ℤ) (k : ℕ) (c : ℤ) (r : ℕ) (v e : ℕ → ℕ),
    c = 1 ∨ c = -1 → Realized c r v e →
    (vr1Floor g k r (v 0) (rho r e) ↔
      vr1Floor g k r (v0Of c r (wE e r) (rho r e)) (rho r e))

/-- **Corollary VR, class VR2**: as VR1, through the same `v0Of`. -/
def vr2Collapse : Prop :=
  ∀ (g : ℤ → ℤ) (j : ℕ) (c : ℤ) (r : ℕ) (v e : ℕ → ℕ),
    c = 1 ∨ c = -1 → Realized c r v e →
    (vr2Floor g j r (v 0) (rho r e) ↔
      vr2Floor g j r (v0Of c r (wE e r) (rho r e)) (rho r e))

/-- **Corollary VR, class VR3** (mixed reads): as VR1, through the
same `v0Of`. -/
def vr3Collapse : Prop :=
  ∀ (g : ℕ → ℕ → ℤ → ℤ) (m : ℕ) (c : ℤ) (r : ℕ) (v e : ℕ → ℕ),
    c = 1 ∨ c = -1 → Realized c r v e →
    (vr3Floor g m r (wE e r) (v 0) (rho r e) ↔
      vr3Floor g m r (wE e r) (v0Of c r (wE e r) (rho r e)) (rho r e))

/-- **Corollary VR, class VR4** (size-bracket-times-residue): as VR1,
through the same `v0Of`. -/
def vr4Collapse : Prop :=
  ∀ (g h : ℤ → ℤ) (m : ℕ) (c : ℤ) (r : ℕ) (v e : ℕ → ℕ),
    c = 1 ∨ c = -1 → Realized c r v e →
    (vr4Floor g h m (v 0) (rho r e) ↔
      vr4Floor g h m (v0Of c r (wE e r) (rho r e)) (rho r e))

/-- **Corollary VR, the mu terrain** (the card's "whose per-class
minima are exactly mu_c(r, E) = min S_c(r, E)"): on every nonempty
class the infimum is attained, and a per-class rho-floor bound is
valid (at most every realized rho) iff it is at most mu. -/
def muCharacterization : Prop :=
  ∀ (c : ℤ) (r E : ℕ), (rhoSet c r E).Nonempty →
    mu c r E ∈ rhoSet c r E ∧
    ∀ b : ℕ, (∀ R ∈ rhoSet c r E, b ≤ R) ↔ b ≤ mu c r E

/-- **Corollary A, the anchor identity**: for k <= E,
`v_0 == -1 (mod 2^k)` iff `rho == c 3^r (mod 2^k)`. -/
def anchor : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 →
    Realized c r v e → ∀ k, k ≤ wE e r →
    ((v 0 : ℤ) ≡ -1 [ZMOD (2 : ℤ) ^ k] ↔
      (rho r e : ℤ) ≡ c * 3 ^ r [ZMOD (2 : ℤ) ^ k])

/-- **Corollary A, bar-attainers**: every bar-attaining +1 chain
(`rho = bar_3(r)`, carried subtraction-free) satisfies
`v_0 == -1 (mod 2^k)` for all k <= r. -/
def anchorBar : Prop :=
  ∀ (r : ℕ) (v e : ℕ → ℕ), Realized 1 r v e →
    rho r e + 2 ^ r = 3 ^ r →
    ∀ k ≤ r, (v 0 : ℤ) ≡ -1 [ZMOD (2 : ℤ) ^ k]

/-- **L212 (chain-structure theorem)**: the conventions' letter
positivity and margin identity; Theorem D (injectivity, the peel
display, the 2-adic staircase, letter differencing, the value
formula); Theorem T (the tower characterization, value ladder,
uniqueness, and level-0/completion identification); Theorem V (the
2-adic unconditional and fenced simplified forms, the 3-adic
reading; the Archimedean reading is the shared `valueFormula`);
Corollary VR (the four class collapses through the one translation
formula, and the mu characterization); Corollary A (the anchor
identity and the bar-attainer anchor). -/
def statement : Prop :=
  letterPos ∧ marginIdentity ∧ determination ∧ peelRecursion ∧
    peelValuation ∧ letterRecovery ∧ valueFormula ∧
    towerCharacterization ∧ towerValues ∧ towerUnique ∧
    completionCongruence ∧ v1Unconditional ∧ v1SimplifiedIff ∧
    v2Triadic ∧ vr1Collapse ∧ vr2Collapse ∧ vr3Collapse ∧
    vr4Collapse ∧ muCharacterization ∧ anchor ∧ anchorBar

end L212

end Collatz
