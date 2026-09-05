/-
Collatz/Wall/L213_LastLetterShift/Statement.lean -- the statement of
claim L213 (last-letter shift).

Wiki claim: collatz/theory/wall/chains/L213_last_letter_shift.
Statement field: conventions as in L212 (charter family at q = 3,
sign c in {+1, -1}, INTO-1 odd chains under full extraction, ORBIT
words, margin identity 2^E - 3^r v_0 = c rho; S_c(r, E), mu_c(r, E),
bar_3(r), delta_3(r)); the mu-shift conjecture C2'b. LEMMA L (level
transfer and canonicity): (i) {x >= 1 : 2^x == -1 mod 3^r} is the AP
x == 3^{r-1} (mod 2 3^{r-1}) with minimal element delta_3(r);
(ii) 2^{delta_3(r)} == -1 (mod 3^s) for every 1 <= s <= r;
consequently delta_3(r) is the minimal positive shift for which an
E-shift-with-sign-flip can preserve the completion congruence
classwise. THEOREM S (shift isomorphism): Phi (last letter
+= delta_3(r), sign flip) maps realized chains injectively and
rho-preservingly, image = the unblocked chains, blocked chains have
rho >= 2^E (none at r = 1); so S_c(r, E) is a subset of
S_{-c}(r, E + delta_3(r)) and below 2^E the rho-sets coincide.
THEOREM S+ (Direction A of C2'b): equality on every realized +1
class. COROLLARY B: the inequality, exact strictness (blocked
undercut), HIGH necessity, the exact residue of C2'b, congruence
pinning to the lattice mu_- - t 3^r, outright closure where
mu_- - 2^E < 3^r, and the census (exactly 9 high classes within
r <= 4, E <= 20, necessarily all at c = -1 by the +1 positivity cap).

Rendering notes:

* The conventions are the shared chains layer (Wall/Common.lean,
  Tower.lean) and the class objects of Shift.lean: `rhoSetE` is the
  card's `S_c(r, E)`, `muE` its `mu_c(r, E)` (ℕ `sInf`, attained on
  realized classes), `lastMod e r (delta3 r)` is the word action of
  the card's Phi. Congruences `== -1` are rendered subtraction-free
  as divisibilities of `2^x + 1`.
* Lemma L(i) is the card's set identity, literally: the solution set
  {x >= 1} EQUALS the AP set (membership in the AP forces x >= 1, so
  the two sets agree exactly), plus `IsLeast` for the minimal-element
  clause.
* The canonicity consequence quantifies preservation as the
  congruence implication at every (E, rho, c): a shift Delta
  preserves the completion congruence classwise iff it lies on Lemma
  L(i)'s progression -- from which minimality among positive shifts
  is the second conjunct. (The proof page's reduction: preservation
  forces 2^Delta == -1 (mod 3^r) by cancelling the unit 2^E.)
* Theorem S is rendered chain-level. Injectivity is word-level
  injectivity of Phi plus value-track uniqueness over a fixed word
  (chains are their words; the L212 towerUnique part supplies the
  value half). The image characterization returns the down-shifted
  chain together with the recovery identity `Phi(e') = e`. S.3's
  floor is stated on chains (the card's subjects) though the bound is
  pure word arithmetic; the r = 1 clause says every chain of the
  shifted class is unblocked (the card's "no blocked chains exist",
  using E >= r = 1 from the card's "fix E >= r").
* Corollary B's lattice pinning is subtraction-free:
  `rho + t 3^r = mu_-(r, E)` with `t >= 1`, and membership in
  `[2^E, mu_-)` carried by `2^E <= rho` plus the undercut hypothesis.
  The census is the card's own caps; `highList` carries the nine
  pairs in the card's order. The +1 positivity cap is subtraction-
  free (`n + 3^r <= 2^E`).
* Junk values documented (none load-bearing): `delta3 0 = 1` and
  `bar3 0 = 0` (every consumer has `1 <= r`); `muE` of an unrealized
  class is `sInf ∅ = 0` (every statement part guards with
  `RealizedClass` or membership).
-/
import Collatz.Wall.L213_LastLetterShift.Shift
import Mathlib.Order.Bounds.Basic

namespace Collatz

namespace L213

/-! ## The claim's vocabulary: the shift, the conjecture, the census
list -/

/-- The card's `delta_3(r) = 3^{r-1}` (the level-transfer shift).
Junk value: `delta3 0 = 1`; every consumer has `1 <= r`. -/
def delta3 (r : ℕ) : ℕ := 3 ^ (r - 1)

/-- The card's `bar_3(r) = 3^r - 2^r` (conventions; the blind bar the
all-ones classes attain, cf. Wall/Common's `rho_const_one`). -/
def bar3 (r : ℕ) : ℕ := 3 ^ r - 2 ^ r

/-- The mu-shift conjecture C2'b (an L186-lineage object; DEFINED
here, never asserted): `mu_c(r, E) = mu_{-c}(r, E + delta_3(r))` on
all realized classes. -/
def C2b : Prop :=
  ∀ (c : ℤ), c = 1 ∨ c = -1 → ∀ (r E : ℕ), 1 ≤ r →
    RealizedClass c r E → muE c r E = muE (-c) r (E + delta3 r)

/-- A +1-realized BLOCKED undercut on the `(r, E, -1)` class: a
blocked chain of the partner class `(r, E + delta_3(r), +1)` whose
rho undercuts `mu_-(r, E)` -- the card's C2'b-counterexample shape. -/
def Undercut (r E : ℕ) : Prop :=
  ∃ v e, Realized 1 r v e ∧ wE e r = E + delta3 r ∧
    e (r - 1) ≤ delta3 r ∧ rho r e < muE (-1) r E

/-- The card's census: the HIGH `(r, E)` classes at c = -1 within the
caps `r <= 4`, `E <= 20`, in the card's order. -/
def highList : List (ℕ × ℕ) :=
  [(2, 2), (3, 3), (3, 5), (3, 7), (4, 4), (4, 6), (4, 8), (4, 9),
    (4, 10)]

/-! ## The named statement parts -/

/-- **Lemma L(i)**: for r >= 1, `{x >= 1 : 2^x == -1 (mod 3^r)}` IS
the arithmetic progression `x == 3^{r-1} (mod 2 3^{r-1})`, with
minimal element `delta_3(r) = 3^{r-1}` (congruence subtraction-free
as `3^r ∣ 2^x + 1`). -/
def lemmaLi : Prop :=
  ∀ r, 1 ≤ r →
    {x : ℕ | 1 ≤ x ∧ 3 ^ r ∣ 2 ^ x + 1}
        = {x : ℕ | x % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1)} ∧
      IsLeast {x : ℕ | 1 ≤ x ∧ 3 ^ r ∣ 2 ^ x + 1} (delta3 r)

/-- **Lemma L(ii)**: `2^{delta_3(r)} == -1 (mod 3^s)` for EVERY
`1 <= s <= r`. -/
def lemmaLii : Prop :=
  ∀ r s, 1 ≤ s → s ≤ r → 3 ^ s ∣ 2 ^ delta3 r + 1

/-- **Lemma L, canonicity** (the card's "consequently"): an E-shift
`Delta` with sign flip preserves the completion congruence
`rho == c 2^E (mod 3^r)` classwise -- at every (E, rho, c) -- iff it
lies on Lemma L(i)'s progression; hence `delta_3(r)` is the minimal
positive shift that can preserve it. -/
def lemmaLCanonicity : Prop :=
  ∀ r, 1 ≤ r →
    (∀ Δ : ℕ,
      ((∀ (E ρ : ℕ) (c : ℤ), c = 1 ∨ c = -1 →
          (3 : ℤ) ^ r ∣ 2 ^ E - c * ρ →
          (3 : ℤ) ^ r ∣ 2 ^ (E + Δ) - (-c) * ρ) ↔
        Δ % (2 * delta3 r) = delta3 r)) ∧
    ∀ Δ : ℕ, 1 ≤ Δ →
      (∀ (E ρ : ℕ) (c : ℤ), c = 1 ∨ c = -1 →
        (3 : ℤ) ^ r ∣ 2 ^ E - c * ρ →
        (3 : ℤ) ^ r ∣ 2 ^ (E + Δ) - (-c) * ρ) →
      delta3 r ≤ Δ

/-- **Theorem S.1**: the up-shift Phi (last letter `+= delta_3(r)`,
sign flip `c -> -c`) maps realized `(r, E, c)` chains to realized
`(r, E + delta_3(r), -c)` chains, preserving rho (rho never reads
the last letter). -/
def shiftRealizes : Prop :=
  ∀ (c : ℤ) (r E : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    Realized c r v e → wE e r = E →
    ∃ v', Realized (-c) r v' (lastMod e r (delta3 r)) ∧
      wE (lastMod e r (delta3 r)) r = E + delta3 r ∧
      rho r (lastMod e r (delta3 r)) = rho r e

/-- **Theorem S.1, injectivity**: Phi is injective on words, and a
word carries one value track -- chains are their words (the value
half is L212's towerUnique). -/
def shiftInjective : Prop :=
  (∀ (r Δ : ℕ) (e e' : ℕ → ℕ),
      lastMod e r Δ = lastMod e' r Δ → e = e') ∧
    ∀ (c : ℤ) (r : ℕ) (v v' e : ℕ → ℕ), c = 1 ∨ c = -1 →
      Realized c r v e → Realized c r v' e → ∀ i ≤ r, v i = v' i

/-- **Theorem S.2**: the image of the up-shift is exactly the
UNBLOCKED chains of the target class (last letter
`>= delta_3(r) + 1`): forward, every up-shifted positive-letter word
is unblocked; back, every unblocked chain of
`(r, E + delta_3(r), -c)` down-shifts to a realized `(r, E, c)` chain
with the same rho, and Phi recovers it (`Phi(e') = e`). -/
def shiftImage : Prop :=
  (∀ (r : ℕ) (e : ℕ → ℕ), 1 ≤ r → (∀ i < r, 1 ≤ e i) →
      delta3 r + 1 ≤ lastMod e r (delta3 r) (r - 1)) ∧
    ∀ (c : ℤ) (r E : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
      Realized (-c) r v e → wE e r = E + delta3 r →
      delta3 r + 1 ≤ e (r - 1) →
      ∃ v' e', Realized c r v' e' ∧ wE e' r = E ∧
        rho r e' = rho r e ∧ lastMod e' r (delta3 r) = e

/-- **Theorem S.3**: every BLOCKED chain of `(r, E + delta_3(r), -c)`
(last letter `<= delta_3(r)`) has `rho >= 2^E`; and at r = 1 (with
the card's `E >= r`) no blocked chains exist -- every chain of the
shifted class is unblocked. -/
def blockedFloor : Prop :=
  (∀ (c : ℤ) (r E : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
      Realized (-c) r v e → wE e r = E + delta3 r →
      e (r - 1) ≤ delta3 r → 2 ^ E ≤ rho r e) ∧
    ∀ (c : ℤ) (E : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ E →
      Realized (-c) 1 v e → wE e 1 = E + delta3 1 →
      delta3 1 + 1 ≤ e 0

/-- **Theorem S, consequence**:
`S_c(r, E) ⊆ S_{-c}(r, E + delta_3(r))`, and below `2^E` the two
rho-sets coincide exactly. -/
def rhoSetShift : Prop :=
  ∀ (c : ℤ) (r E : ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    rhoSetE c r E ⊆ rhoSetE (-c) r (E + delta3 r) ∧
      ∀ n < 2 ^ E,
        (n ∈ rhoSetE c r E ↔ n ∈ rhoSetE (-c) r (E + delta3 r))

/-- **Theorem S+ (Direction A of C2'b, an equality theorem)**: for
every realized `(r, E, +1)` class, `(r, E + delta_3(r), -1)` is
realized and `mu_-(r, E + delta_3(r)) = mu_+(r, E)`. -/
def directionA : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass 1 r E →
    RealizedClass (-1) r (E + delta3 r) ∧
      muE (-1) r (E + delta3 r) = muE 1 r E

/-- **Corollary B, the inequality**: for every realized `(r, E, -1)`
class the partner `(r, E + delta_3(r), +1)` is realized and
`mu_+(r, E + delta_3(r)) <= mu_-(r, E)`. -/
def corBLe : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E →
    RealizedClass 1 r (E + delta3 r) ∧
      muE 1 r (E + delta3 r) ≤ muE (-1) r E

/-- **Corollary B, exact strictness**: the inequality is strict -- a
C2'b counterexample -- iff some blocked chain of
`(r, E + delta_3(r), +1)` has `rho < mu_-(r, E)`. -/
def corBStrictIff : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E →
    (muE 1 r (E + delta3 r) < muE (-1) r E ↔ Undercut r E)

/-- **Corollary B, undercuts need HIGH**: strictness forces
`mu_-(r, E) > 2^E` -- only HIGH classes can carry a counterexample. -/
def corBHigh : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E →
    muE 1 r (E + delta3 r) < muE (-1) r E → 2 ^ E < muE (-1) r E

/-- **Corollary B, the exact residue of C2'b**: C2'b holds in full
iff no +1-realized blocked undercut exists on any HIGH `(r, E, -1)`
class. -/
def c2bResidue : Prop :=
  C2b ↔ ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E →
    2 ^ E < muE (-1) r E → ¬ Undercut r E

/-- **Corollary B, congruence pinning**: every undercut candidate is
congruence-pinned, `rho == mu_-(r, E) (mod 3^r)`: it sits on the
lattice `mu_-(r, E) - t 3^r` (`t >= 1`) within `[2^E, mu_-(r, E))`,
subtraction-free. -/
def corBPinned : Prop :=
  ∀ (r E : ℕ) (v e : ℕ → ℕ), 1 ≤ r → RealizedClass (-1) r E →
    Realized 1 r v e → wE e r = E + delta3 r →
    e (r - 1) ≤ delta3 r → rho r e < muE (-1) r E →
    2 ^ E ≤ rho r e ∧
      ∃ t, 1 ≤ t ∧ rho r e + t * 3 ^ r = muE (-1) r E

/-- **Corollary B, outright closure**: where `mu_-(r, E) - 2^E < 3^r`
(subtraction-free) the candidate lattice is empty and Direction B
closes: `mu_+(r, E + delta_3(r)) = mu_-(r, E)`. -/
def corBClosesLow : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E →
    muE (-1) r E < 2 ^ E + 3 ^ r →
    muE 1 r (E + delta3 r) = muE (-1) r E

/-- **Corollary B, the census**: within the caps `r <= 4`, `E <= 20`
the HIGH classes -- realized `(r, E, -1)` with `mu_- > 2^E` -- are
exactly the card's nine. -/
def highCensus : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → r ≤ 4 → E ≤ 20 →
    ((RealizedClass (-1) r E ∧ 2 ^ E < muE (-1) r E) ↔
      (r, E) ∈ highList)

/-- **Corollary B, the +1 positivity cap**: `rho <= 2^E - 3^r`
(subtraction-free) on every member of `S_+(r, E)`, forcing
`mu_+(r, E) < 2^E` on every realized +1 class -- HIGH classes are
necessarily at c = -1. -/
def plusCap : Prop :=
  ∀ (r E : ℕ),
    (∀ n ∈ rhoSetE 1 r E, n + 3 ^ r ≤ 2 ^ E) ∧
      (RealizedClass 1 r E → muE 1 r E < 2 ^ E)

/-- **L213 (last-letter shift)**: Lemma L (the AP characterization
with its minimal element, the simultaneous level transfer, and the
canonicity of the shift); Theorem S (the up-shift on chains,
injectivity, the unblocked image with the rho-preserving inverse,
the blocked floor with the r = 1 vacuity, and the rho-set
consequence); Theorem S+ (Direction A of C2'b as an equality
theorem); Corollary B (the inequality, exact strictness, HIGH
necessity, the exact residue of C2'b, congruence pinning, outright
closure, the nine-class census, and the +1 positivity cap). -/
def statement : Prop :=
  lemmaLi ∧ lemmaLii ∧ lemmaLCanonicity ∧ shiftRealizes ∧
    shiftInjective ∧ shiftImage ∧ blockedFloor ∧ rhoSetShift ∧
    directionA ∧ corBLe ∧ corBStrictIff ∧ corBHigh ∧ c2bResidue ∧
    corBPinned ∧ corBClosesLow ∧ highCensus ∧ plusCap

end L213

end Collatz
