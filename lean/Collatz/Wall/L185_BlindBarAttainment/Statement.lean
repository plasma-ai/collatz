/-
Collatz/Wall/L185_BlindBarAttainment/Statement.lean -- the statement of
claim L185 (blind bar attainment).

Wiki claim: wiki/theory/wall/wallk/L185_blind_bar_attainment.
Statement field: Work in the charter family M_{q,c} at q = 3 (odd step
x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
the 3n-1 cousin -- the minus-sign member of the family pair), in
Syracuse block form on odd v: v -> (3v + c)/2^e with
e = v_2(3v + c) >= 1 (full extraction). An INTO-1 odd chain of
length r is v_0 -> v_1 -> ... -> v_r = 1 with all v_i odd; its
word V = (e_0, ..., e_{r-1}) in orbit order, partial sums
E_i = e_0 + ... + e_i, E = E_{r-1}, and
rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}} (E_{-1} = 0), so
that realized chains satisfy the margin identity
2^E - 3^r v_0 = c rho(V). Then: (I) BLIND BAR (word arithmetic,
c-free): every letter has e_i >= 1, so
rho(V) >= 3^r - 2^r = (q^r - 2^r)/(q - 2) at q = 3, with equality
iff e_0 = ... = e_{r-2} = 1 (all-ones prefix; rho does not read
the last letter). (II) ATTAINMENT AT EVERY r (q = 3, c = +1): put
j = (3^(r-1) + 1)/2 and t + 1 = (2^(3^(r-1)) + 1)/3^r; then
v_0 = 2^r (t + 1) - 1 realizes the word (1, ..., 1, 2j) (r - 1
ones), its chain ends at 1, and rho = 3^r - 2^r exactly. The
ingredients: the all-ones-prefix class at length r - 1 is exactly
v_0 == -1 mod 2^r; completion into 1 with last letter 2j holds
iff 2^(2j - 1) == -1 mod 3^r; 2 is a primitive root mod 3^r
(order 2*3^(r-1)), so the solutions are exactly
2j - 1 == 3^(r-1) mod 2*3^(r-1) and the congruence is solvable at
every r; LTE gives nu_3(2^(3^(r-1)) + 1) = r exactly, so t + 1 is
a positive integer prime to 3. The minimal witnesses reproduce
the known minima v_0 = 1, 3, 151, 26512143 at r = 1, 2, 3, 4.
(III) GAP OBJECT DIES: g(r; c) = min_{realized} rho - (3^r - 2^r)
satisfies g(r; +1) = 0 for all r (by (II)) and g(r; -1) = 0 for
all r (the c = -1 all-ones fixed chain at 1: 3*1 - 1 = 2, e = 1
at every step); g is identically zero at q = 3. (IV) FLOOR KILL,
SCOPED: any uniform floor f(r) > 3^r - 2^r at some r is refuted
by that r's witness; bar-attaining chains realize unboundedly
many E at fixed r (the last letter ranges over the arithmetic
progression 2j - 1 == 3^(r-1) mod 2*3^(r-1)), so floors above the
bar die on every bar-attaining (r, E) class as well. On realized
classes that are NOT bar-attaining, above-bar floors survive:
at (r, E) = (2, 10), c = +1, bar-attainment needs
9v = 2^10 - 5 = 1019, insolvable mod 9, and the class minimum is
mu_+(2, 10) = 7 > 5 = bar, attained by 113 -> 85 -> 1, word
(2, 8); the cousin has mu_-(2, 10) = 11 via 115 -> 43 -> 1, word
(3, 7). Per-class minima are sign-variant from (r, E) alone, and
that variance is congruence-forced bookkeeping
([[theory/wall/wallk/L186_realized_class_congruence/_index|L186]]).
(V) NOT q = 3-SPECIAL WHERE 2'S POWER RESIDUES ALLOW: the same
mechanism attains the general-q bar (q^r - 2^r)/(q - 2) at
q = 9, r = 2 (witness 101 -> 455 -> 1, word (1, 12),
rho = 11 = (81 - 4)/7) and q = 17, r = 2 (rho = 19 = (289-4)/15;
2^32 == 154 mod 289 supplies the completion); at general (q, r)
attainment reduces to an explicit power-residue condition on 2
at q-power moduli [map: charter family M_{q,c}, Syracuse block
form; the shared tools package fixes the definitions].

Rendering notes:

* The q = 3 conventions block is the shared chains layer of
  Wall/Common.lean: `Realized c r v e` (values `v 0, ..., v r` odd
  naturals, `v r = 1`, steps `3 v_i + c = 2^{e_i} v_{i+1}` over ℤ --
  with `v (i+1)` odd this IS full extraction `e_i = v_2(3 v_i + c)`),
  `wE e i` (the card's `E_{i-1}`, so `wE e r` is `E`) and `rho r e`
  (the card's display verbatim). Chain values are positive (odd
  naturals); as in the shared layer, a chain may pass through 1 before
  its end. The family pair is the hypothesis `c = 1 ∨ c = -1`.
* The margin identity is the part `marginIdentity`, over ℤ.
* (I): "every letter has e_i >= 1" is the realized-chain part of
  `blindBar`; the bar itself is word arithmetic over every word whose
  first `r` letters are `>= 1`. The bar `3^r - 2^r` is `bar r` in ℕ;
  the part `bar r + 2^r = 3^r` certifies that the subtraction never
  truncates, and `barQ 3 r = bar r` is "= (q^r - 2^r)/(q - 2) at
  q = 3". "rho does not read the last letter" is the part that `rho`
  agrees on any two words agreeing at indices `i` with `i + 1 < r`.
  The all-ones prefix is `AllOnesPrefix r e` (`e i = 1` for
  `i + 1 < r`, i.e. `e_0 = ... = e_{r-2} = 1`).
* (II): `j` is `jW r`, `t + 1` is `tW1 r`, `v_0` is `witness r` (ℕ
  divisions and subtraction, all exact: the parts
  `2 * jW r - 1 = 3^(r-1)` and `3^r * tW1 r = 2^(3^(r-1)) + 1`,
  `0 < tW1 r` certify this). The word `(1, ..., 1, L)` with `r - 1`
  ones is `onesThen r L` (letters past index `r - 1` are never read).
  All of (II) is quantified over `1 <= r`.
* "The all-ones-prefix class at length r - 1 is exactly
  v_0 == -1 mod 2^r" is read on the forward Syracuse block dynamics
  of Collatz.Core (`syracuse`, letters
  `padicValNat 2 (3 v + 1)`): for odd `v`, the first `r - 1` letters
  of `v`'s forward orbit are all 1 iff `v ≡ -1 [ZMOD 2^r]`.
* "Completion into 1 with last letter 2j holds iff ..." is: some
  realized c = +1 chain carries the word `(1, ..., 1, 2j)` iff
  `2^(2j-1) ≡ -1 [ZMOD 3^r]`, for every `j >= 1`. "2 is a primitive
  root mod 3^r (order 2*3^(r-1))" is `orderOf (2 : ZMod (3^r))`
  together with `totient (3^r) = 2*3^(r-1)`; "the solutions are
  exactly ..." is stated for every exponent `x` in place of `2j - 1`;
  "solvable at every r" is the congruence at `j = jW r`. "nu_3" is
  `padicValNat 3`.
* "The minimal witnesses reproduce the known minima": the witness
  values at r = 1..4 (`knownMinima`), and the witness is the minimum
  start value over all realized c = +1 bar-attaining chains of length
  r (the "minima of the bar-attaining class" the proof names).
* (III): "min_{realized} rho" is `sInf (realizedRhos c r)` (ℕ), and
  `gap c r` its excess over the bar in ℤ; the part states both
  `IsLeast` (the minimum exists and equals the bar) and `gap = 0`,
  for every r (r = 0 included: the empty chain at 1), plus the
  c = -1 all-ones fixed chain at 1 at every length.
* (IV): "any uniform floor f(r) > 3^r - 2^r at some r is refuted by
  that r's witness": for every `f` and `r >= 1` with `bar r < f r`,
  the (II) witness chain (start value `witness r`) has `rho < f r`
  (c = +1, the side of (II)). "The last letter ranges over the
  arithmetic progression" is the exact last-letter characterization
  of realized c = +1 words `(1, ..., 1, L)`. A bar-attaining (r, E)
  class (`BarAttainingClass r E`) is one carrying a realized c = +1
  chain with `wE e r = E` and `rho = bar`; the part characterizes
  them exactly (`E >= r`, `E - r ≡ 3^(r-1) [MOD 2*3^(r-1)]`, i.e.
  `E = (r - 1) + 2j` with `2j - 1` in the progression), states their
  E unbounded at every fixed r, and kills every above-bar floor
  `f r E` on each of them.
* The (2, 10) example: per-class realized rho sets
  `realizedClassRhos c r E` and minima `mu c r E = sInf` of them;
  "bar-attainment needs 9v = 2^10 - 5 = 1019" is that every realized
  c = +1 chain at (2, 10) with `rho = bar 2` has `9 v_0 = 1019`, and
  "insolvable mod 9" is `1019 % 9 = 2` with `¬ BarAttainingClass 2 10`.
  Chains are written as lists (`ofList`, junk `0` past the end, never
  read). "mu_+(2,10) = 7 > 5 = bar" is `IsLeast ... 7`, `mu = 7` and
  `bar 2 = 5` (so the floor 7 survives on that class); likewise 11 for
  the cousin.
* "That variance is congruence-forced bookkeeping (L186)" is rendered
  as the congruence the margin identity forces: realized chains at
  sign c satisfy `c rho ≡ 2^E [ZMOD 3^r]`, so for r >= 1 a realized
  +1 chain and a realized -1 chain with the same (r, E) have rho in
  distinct residue classes mod 3^r. L186's own further content is not
  part of this claim.
* (V): the general-q chains are `RealizedQ q r v e` (c = +1, the side
  of the witnesses: steps `q v_i + 1 = 2^{e_i} v_{i+1}` in ℕ, values
  odd, `v r = 1`) with `rhoQ q r e` the same display at general q and
  `barQ q r = (q^r - 2^r)/(q - 2)` (ℕ). q ranges over odd q >= 3 (odd
  so that the odd step is the family's; q >= 3 so that q - 2 >= 1).
  "The general-q bar" is stated as a bar (the q-analogue of (I) with
  its equality case) since (V) says it is attained. The q = 17
  instance is the existence of a realized chain with `rho = 19`, plus
  `2^32 ≡ 154 [MOD 289]`. "Attainment reduces to an explicit
  power-residue condition on 2 at q-power moduli" is the iff: some
  realized length-r chain has `rhoQ = barQ` iff `barQ q r` is a power
  of 2 in `ZMod (q^r)`, for every odd q >= 3 and r >= 1.
-/
import Mathlib
import Collatz.Core
import Collatz.Wall.Common

namespace Collatz.L185

/-- The orbit-order word `(1, ..., 1, L)` with `r - 1` ones: letter 1
at every index `i` with `i + 1 < r`, the last letter `L` at index
`r - 1` (and, never read, past it). -/
def onesThen (r L : ℕ) : ℕ → ℕ := fun i => if i + 1 < r then 1 else L

/-- A finite list read as a word or a chain-value sequence (junk `0`
past the end; never read). -/
def ofList (l : List ℕ) : ℕ → ℕ := fun i => l.getD i 0

/-- The all-ones prefix: `e_0 = ... = e_{r-2} = 1`. -/
def AllOnesPrefix (r : ℕ) (e : ℕ → ℕ) : Prop := ∀ i, i + 1 < r → e i = 1

/-- The blind bar `3^r - 2^r` at q = 3 (ℕ subtraction, exact). -/
def bar (r : ℕ) : ℕ := 3 ^ r - 2 ^ r

/-- The general-q bar `(q^r - 2^r)/(q - 2)` (ℕ, exact for q >= 3). -/
def barQ (q r : ℕ) : ℕ := (q ^ r - 2 ^ r) / (q - 2)

/-- `rho` at general q: `sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}}`. -/
def rhoQ (q r : ℕ) (e : ℕ → ℕ) : ℕ :=
  ∑ i ∈ Finset.range r, q ^ (r - 1 - i) * 2 ^ wE e i

/-- Realized INTO-1 odd chain of the charter family at general q, sign
c = +1: values odd, `v r = 1`, steps `q v_i + 1 = 2^{e_i} v_{i+1}`
(full extraction, since `v (i+1)` is odd). -/
def RealizedQ (q r : ℕ) (v e : ℕ → ℕ) : Prop :=
  (∀ i ≤ r, Odd (v i)) ∧ v r = 1 ∧ ∀ i < r, q * v i + 1 = 2 ^ e i * v (i + 1)

/-- `j = (3^(r-1) + 1)/2`. -/
def jW (r : ℕ) : ℕ := (3 ^ (r - 1) + 1) / 2

/-- `t + 1 = (2^(3^(r-1)) + 1)/3^r`. -/
def tW1 (r : ℕ) : ℕ := (2 ^ 3 ^ (r - 1) + 1) / 3 ^ r

/-- The witness start value `v_0 = 2^r (t + 1) - 1`. -/
def witness (r : ℕ) : ℕ := 2 ^ r * tW1 r - 1

/-- The realized rho values at sign c and length r. -/
def realizedRhos (c : ℤ) (r : ℕ) : Set ℕ :=
  {ρ | ∃ v e : ℕ → ℕ, Realized c r v e ∧ rho r e = ρ}

/-- The gap object `g(r; c) = min_{realized} rho - (3^r - 2^r)`. -/
noncomputable def gap (c : ℤ) (r : ℕ) : ℤ :=
  ((sInf (realizedRhos c r) : ℕ) : ℤ) - ((3 : ℤ) ^ r - 2 ^ r)

/-- The realized rho values of the (r, E) class at sign c. -/
def realizedClassRhos (c : ℤ) (r E : ℕ) : Set ℕ :=
  {ρ | ∃ v e : ℕ → ℕ, Realized c r v e ∧ wE e r = E ∧ rho r e = ρ}

/-- The class minimum `mu_c(r, E)`. -/
noncomputable def mu (c : ℤ) (r E : ℕ) : ℕ := sInf (realizedClassRhos c r E)

/-- A bar-attaining (r, E) class at c = +1: it carries a realized chain
with `rho = 3^r - 2^r`. -/
def BarAttainingClass (r E : ℕ) : Prop :=
  ∃ v e : ℕ → ℕ, Realized 1 r v e ∧ wE e r = E ∧ rho r e = bar r

/-- The margin identity `2^E - 3^r v_0 = c rho(V)` on realized chains. -/
def marginIdentity : Prop :=
  ∀ c : ℤ, (c = 1 ∨ c = -1) → ∀ (r : ℕ) (v e : ℕ → ℕ), Realized c r v e →
    (2 : ℤ) ^ wE e r - 3 ^ r * v 0 = c * rho r e

/-- (I) The blind bar: letters are `>= 1` on realized chains, the bar
`3^r - 2^r = (q^r - 2^r)/(q - 2)` at q = 3, `rho >= bar` with equality
iff the all-ones prefix, and rho blind to the last letter. -/
def blindBar : Prop :=
  (∀ c : ℤ, (c = 1 ∨ c = -1) → ∀ (r : ℕ) (v e : ℕ → ℕ), Realized c r v e →
    ∀ i < r, 1 ≤ e i) ∧
  (∀ r : ℕ, bar r + 2 ^ r = 3 ^ r ∧ barQ 3 r = bar r) ∧
  (∀ (r : ℕ) (e : ℕ → ℕ), (∀ i < r, 1 ≤ e i) →
    bar r ≤ rho r e ∧ (rho r e = bar r ↔ AllOnesPrefix r e)) ∧
  (∀ (r : ℕ) (e e' : ℕ → ℕ), (∀ i, i + 1 < r → e i = e' i) → rho r e = rho r e')

/-- (II) Attainment at every r (q = 3, c = +1), with its ingredients. -/
def attainment : Prop :=
  ∀ r : ℕ, 1 ≤ r →
    (∃ v : ℕ → ℕ, v 0 = witness r ∧ Realized 1 r v (onesThen r (2 * jW r)) ∧
      rho r (onesThen r (2 * jW r)) = bar r) ∧
    (∀ v : ℕ, Odd v →
      ((∀ i, i + 1 < r → padicValNat 2 (3 * syracuse^[i] v + 1) = 1) ↔
        (v : ℤ) ≡ -1 [ZMOD 2 ^ r])) ∧
    (∀ j : ℕ, 1 ≤ j →
      ((∃ v : ℕ → ℕ, Realized 1 r v (onesThen r (2 * j))) ↔
        (2 : ℤ) ^ (2 * j - 1) ≡ -1 [ZMOD 3 ^ r])) ∧
    (orderOf (2 : ZMod (3 ^ r)) = 2 * 3 ^ (r - 1) ∧
      Nat.totient (3 ^ r) = 2 * 3 ^ (r - 1)) ∧
    (∀ x : ℕ, (2 : ℤ) ^ x ≡ -1 [ZMOD 3 ^ r] ↔ x ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)]) ∧
    (1 ≤ jW r ∧ 2 * jW r - 1 = 3 ^ (r - 1) ∧
      (2 : ℤ) ^ (2 * jW r - 1) ≡ -1 [ZMOD 3 ^ r]) ∧
    (padicValNat 3 (2 ^ 3 ^ (r - 1) + 1) = r ∧
      3 ^ r * tW1 r = 2 ^ 3 ^ (r - 1) + 1 ∧ 0 < tW1 r ∧ ¬ 3 ∣ tW1 r) ∧
    (∀ v e : ℕ → ℕ, Realized 1 r v e → rho r e = bar r → witness r ≤ v 0)

/-- (II) The known minima `v_0 = 1, 3, 151, 26512143` at r = 1, 2, 3, 4. -/
def knownMinima : Prop :=
  witness 1 = 1 ∧ witness 2 = 3 ∧ witness 3 = 151 ∧ witness 4 = 26512143

/-- (III) The gap object dies at both signs, with the c = -1 all-ones
fixed chain at 1. -/
def gapDies : Prop :=
  (∀ r : ℕ, Realized (-1) r (fun _ => 1) (fun _ => 1)) ∧
  ∀ r : ℕ,
    IsLeast (realizedRhos 1 r) (bar r) ∧ gap 1 r = 0 ∧
    IsLeast (realizedRhos (-1) r) (bar r) ∧ gap (-1) r = 0

/-- (IV) The scoped floor kill. -/
def floorKill : Prop :=
  (∀ (f : ℕ → ℕ) (r : ℕ), 1 ≤ r → bar r < f r →
    ∃ v e : ℕ → ℕ, v 0 = witness r ∧ Realized 1 r v e ∧ rho r e < f r) ∧
  (∀ r : ℕ, 1 ≤ r → ∀ L : ℕ,
    (∃ v : ℕ → ℕ, Realized 1 r v (onesThen r L)) ↔
      ∃ j : ℕ, L = 2 * j ∧ 1 ≤ j ∧ 2 * j - 1 ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)]) ∧
  (∀ r : ℕ, 1 ≤ r → ∀ E : ℕ,
    BarAttainingClass r E ↔ r ≤ E ∧ E - r ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)]) ∧
  (∀ r : ℕ, 1 ≤ r → ∀ N : ℕ, ∃ E : ℕ, N ≤ E ∧ BarAttainingClass r E) ∧
  (∀ (f : ℕ → ℕ → ℕ) (r E : ℕ), BarAttainingClass r E → bar r < f r E →
    ∃ v e : ℕ → ℕ, Realized 1 r v e ∧ wE e r = E ∧ rho r e < f r E) ∧
  (bar 2 = 5 ∧ 2 ^ 10 - bar 2 = 1019 ∧ 1019 % 9 = 2 ∧
    (∀ v e : ℕ → ℕ, Realized 1 2 v e → wE e 2 = 10 → rho 2 e = bar 2 →
      9 * v 0 = 1019) ∧
    ¬ BarAttainingClass 2 10) ∧
  (Realized 1 2 (ofList [113, 85, 1]) (ofList [2, 8]) ∧ wE (ofList [2, 8]) 2 = 10 ∧
    rho 2 (ofList [2, 8]) = 7 ∧ IsLeast (realizedClassRhos 1 2 10) 7 ∧
    mu 1 2 10 = 7) ∧
  (Realized (-1) 2 (ofList [115, 43, 1]) (ofList [3, 7]) ∧ wE (ofList [3, 7]) 2 = 10 ∧
    rho 2 (ofList [3, 7]) = 11 ∧ IsLeast (realizedClassRhos (-1) 2 10) 11 ∧
    mu (-1) 2 10 = 11) ∧
  (∀ c : ℤ, (c = 1 ∨ c = -1) → ∀ (r : ℕ) (v e : ℕ → ℕ), Realized c r v e →
    c * (rho r e : ℤ) ≡ 2 ^ wE e r [ZMOD 3 ^ r]) ∧
  (∀ (r : ℕ) (v e v' e' : ℕ → ℕ), 1 ≤ r → Realized 1 r v e → Realized (-1) r v' e' →
    wE e r = wE e' r → ¬ (rho r e : ℤ) ≡ rho r e' [ZMOD 3 ^ r])

/-- (V) General q: the general-q bar with its equality case, the q = 9
and q = 17 instances, and the power-residue reduction. -/
def generalQ : Prop :=
  (∀ q : ℕ, Odd q → 3 ≤ q → ∀ (r : ℕ) (e : ℕ → ℕ), (∀ i < r, 1 ≤ e i) →
    barQ q r ≤ rhoQ q r e ∧ (rhoQ q r e = barQ q r ↔ AllOnesPrefix r e)) ∧
  (RealizedQ 9 2 (ofList [101, 455, 1]) (ofList [1, 12]) ∧
    rhoQ 9 2 (ofList [1, 12]) = 11 ∧ barQ 9 2 = 11) ∧
  ((∃ v e : ℕ → ℕ, RealizedQ 17 2 v e ∧ rhoQ 17 2 e = 19) ∧ barQ 17 2 = 19 ∧
    2 ^ 32 ≡ 154 [MOD 289]) ∧
  (∀ q r : ℕ, Odd q → 3 ≤ q → 1 ≤ r →
    ((∃ v e : ℕ → ℕ, RealizedQ q r v e ∧ rhoQ q r e = barQ q r) ↔
      ∃ n : ℕ, (2 : ZMod (q ^ r)) ^ n = (barQ q r : ZMod (q ^ r))))

/-- The full claim: the margin identity, (I) the blind bar, (II)
attainment at every r with the known minima, (III) the gap object's
death, (IV) the scoped floor kill, and (V) the general-q reduction. -/
def statement : Prop :=
  marginIdentity ∧ blindBar ∧ attainment ∧ knownMinima ∧ gapDies ∧ floorKill ∧
    generalQ

end Collatz.L185
