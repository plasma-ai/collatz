/-
Collatz/Wall/L216_DirectionBConfinement/Statement.lean -- the statement
of claim L216 (Direction-B confinement).

Wiki claim: wiki/theory/wall/chains/L216_direction_b_confinement.
Statement field: Conventions as in L212: charter family at q = 3, sign
c in {+1, -1}, odd v maps to (3v + c)/2^e with e = v2(3v + c)
(full extraction), INTO-1 odd chains, ORBIT words, margin
identity 2^E - 3^r v_0 = c rho; bar_3(r) = 3^r - 2^r,
delta_3(r) = 3^{r-1}. Direction B (L213 Corollary B): does any
BLOCKED chain of (r, E + delta_3(r), +1) have
rho* < mu_-(r, E)? "No everywhere" = C2'b in full. Then:
LEMMA O (oddness): rho is odd on every chain (the i = 0 term of
rho's word formula is 3^{r-1} 2^0; every other term is even).
LEMMA P (last-letter parity IS the sign): on every realized
(r, E, c) chain, e_{r-1} == 0 (mod 2) at c = +1 and
e_{r-1} == 1 (mod 2) at c = -1. LEMMA U (universal margin
bound): every (r, E) word has rho <= 2^{E-r} bar_3(r); hence
mu_c(r, E) <= 2^{E-r} bar_3(r) on every realized class.
PARITY-SHARPENED BLOCKED FLOOR: every blocked chain of
(r, E + delta_3(r), +1) has e_{r-1} even and
e_{r-1} <= delta_3(r) with delta_3(r) odd, so
e_{r-1} <= delta_3(r) - 1, E_{r-2} >= E + 1, and
rho* >= 2^{E+1} -- one octave above L213 Theorem S.3; the
undercut terrain shrinks from HIGH classes (mu_- > 2^E) to
VERY-HIGH classes (mu_- > 2^{E+1}). THEOREM D2: Direction B
holds on every realized (r, E, -1) class with r <= 2, uncapped.
THEOREM Dbar: Direction B holds on every bar-attaining -1 class
(mu_-(r, E) = bar_3(r); every r, every member of the attainment
AP E == r mod 2 delta_3(r)), uncapped; consequently the shift
identity mu_+(r, E + delta_3(r)) = mu_-(r, E) = bar_3(r) is a
THEOREM on that face. THEOREM Dnvh: Direction B holds on every
realized -1 class with mu_-(r, E) <= 2^{E+1}, uncapped. THEOREM
D46/D48: the only very-high non-bar -1 classes within the
extended caps (r = 2: E <= 40, r = 3: E <= 40, r = 4: E <= 45)
are (4, 6) (mu_- = 179) and (4, 8) (mu_- = 635); Direction B
holds on both by the window lattice: any candidate rho* lies in
[2^{E+1}, mu_-), is odd (Lemma O), and satisfies
rho* == -2^E (mod 3^4); at (4, 6) the residue 17 mod 81 misses
[128, 179) entirely, and at (4, 8) the only member 554 of the
residue 68 mod 81 in [512, 635) is even -- both candidate sets
EMPTY. COROLLARY (state of C2'b): Direction A is an equality
theorem everywhere (L213 Theorem S+); Direction B is proved on
every realized -1 class within the extended caps -- the census
assigns each of the 113 in-cap -1 classes its closing theorem
(37 at r <= 2, 4 bar-attaining, 70 non-very-high, 2
window-lattice) -- by theorem, not enumeration. The OPEN
residual is exactly: very-high non-bar classes at r >= 3 outside
the caps (and any r >= 5 territory); no member is known. C2'b AS
POSED remains OPEN -- this page is a confinement, not a
resolution. The possible failure locus is r >= 3,
mu_-(r, E) in (2^{E+1}, 2^{E-r} bar_3(r)], non-bar-attaining,
passing the odd + mod-3^r lattice window filter; the allowed
mu_- /2^E band (2, (3/2)^r (1 - (2/3)^r)] is nonempty only for
r >= 3. FENCES: the three closures and the sharpened floor are
uncapped theorems; enumeration instantiates them at r <= 4,
E <= 20 primary and the extended caps above (319310 words, 2370
blocked +1 partner chains, 0 undercuts). r = 5 (delta = 81) is
checked nowhere; residual membership beyond caps is unexplored.
[map: charter C at q = 3, INTO-1 odd domain, full extraction,
ORBIT words]

Rendering notes:

* Transcription: the field writes the band's ratio with no space
  between `mu_-` and `/2^E`; it is transcribed `mu_- /2^E` above (one
  inserted space), since a hyphen directly followed by a slash
  would close this comment block.
* The conventions are the shared chains layer: `Realized`, `wE`,
  `rho` (Wall/Common.lean; `wE e r` is the card's `E`, `wE e (r - 1)`
  its `E_{r-2}`, and the step identity with odd `v (i+1)` IS full
  extraction), and the L213 class objects `rhoSetE`, `RealizedClass`,
  `muE` (the card's `mu_c(r, E)`, an ℕ `sInf`, attained on realized
  classes), `L213.delta3`, `L213.bar3`, `L213.C2b`. A "realized
  (r, E, c) chain" is `Realized c r v e` with `wE e r = E`; chains
  have `r >= 1` odd steps, so the parts quantify over `1 <= r`.
* Direction B at `(r, E)` is `¬ L213.Undercut r E`: L213's
  `Undercut r E` is exactly the card's question -- a realized chain
  of `(r, E + delta_3(r), +1)` that is BLOCKED (last letter
  `<= delta_3(r)`, L213's blocked side of the shift) with
  `rho < mu_-(r, E)`. "No everywhere = C2'b in full" is the part
  `noEverywhere`, an equivalence with L213's `C2b`.
* Lemma O is stated on every realized chain at either sign. Lemma P
  is stated as parity (`Even` / `Odd`) of the last letter
  `e (r - 1)`. Lemma U's "(r, E) word" is any letter function with
  `r` positive letters summing to `E`; `2^{E-r}` is ℕ subtraction,
  exact since such a word has `E >= r`.
* The sharpened floor's chain of conclusions is stated conjunct by
  conjunct (`e_{r-1}` even, `delta_3(r)` odd, `e_{r-1} <=
  delta_3(r) - 1` in ℕ, `E_{r-2} >= E + 1`, `rho* >= 2^{E+1}`); "the
  undercut terrain shrinks to VERY-HIGH classes" is: an undercut on a
  realized `(r, E, -1)` class forces `mu_-(r, E) > 2^{E+1}`. "One
  octave above L213 Theorem S.3" is commentary, not rendered.
* Theorem Dbar: "bar-attaining" is `muE (-1) r E = bar3 r` on a
  realized class, and the parenthetical identifies these classes with
  the attainment AP: the part `barAP` states that a `-1` class is
  realized and bar-attaining iff `E ≡ r [MOD 2 delta_3(r)]` (every
  `r >= 1`). The shift identity carries the partner's realization
  together with both equalities.
* Theorem D46/D48: "very-high non-bar" is `2^{E+1} < mu_-` and
  `mu_- ≠ bar_3(r)` on a realized class; the extended caps are
  `inCap` (`r = 2, 3` with `E <= 40`, `r = 4` with `E <= 45`; the
  caps name no `r = 1` range). The window lattice is the candidate
  set `candSet r E`: odd `n` in `[2^{E+1}, mu_-)` with
  `n == -2^E (mod 3^r)`, rendered subtraction-free as
  `3^r ∣ n + 2^E`; the part `windowFilter` states that the rho of
  every undercutting chain lies in it at every `r >= 1` (at `r = 4`
  this is the card's mod-`3^4` congruence). The residue arithmetic is
  stated literally (`-2^6 % 81 = 17`, `-2^8 % 81 = 68` in ℤ; the
  residue-17 members of `[128, 179)` form the empty set, the
  residue-68 members of `[512, 635)` are exactly `{554}`, and 554 is
  even), and both candidate sets are empty.
* Corollary: Direction A is restated (L213 Theorem S+). "Direction B
  on every realized -1 class within the extended caps" is
  `inCapDirectionB`. The census is rendered as cardinalities
  (`Set.ncard`) of the in-cap realized `-1` classes and of the four
  closing categories, assigned in the card's order: `r <= 2` (D2);
  `r >= 3` bar-attaining (Dbar); `r >= 3`, non-bar,
  `mu_- <= 2^{E+1}` (Dnvh); `r >= 3`, non-bar, `mu_- > 2^{E+1}`
  (the window lattice, D46/D48).
* "The OPEN residual is exactly ..." and "the possible failure locus
  is ..." are rendered together as `failureLocus`: an undercut on any
  realized `(r, E, -1)` class forces `r >= 3`, `(r, E)` outside the
  caps, `mu_- ∈ (2^{E+1}, 2^{E-r} bar_3(r)]`, `mu_- ≠ bar_3(r)`, and
  a nonempty candidate set (the odd + mod-`3^r` window filter). "Any
  r >= 5 territory" lies outside the caps by definition. The band
  `(2, (3/2)^r (1 - (2/3)^r)]` is the rational interval `Set.Ioc`,
  and "nonempty only for r >= 3" is stated as an iff at every `r`
  (the converse holds and is stated too).
* FENCES: the extended sweep's counts are `fenceCounts`. "319310
  words" counts every word of `r` positive letters with `(r, E)` in
  the extended caps once per sign (`sweepWords`, triples
  `(c, r, w)`); "2370 blocked +1 partner chains" counts the blocked
  realized chains of the partner classes `(r, E + delta_3(r), +1)` of
  realized in-cap `(r, E, -1)` classes whose partner is also in the
  caps, each chain as its word (L213: a chain is its word, its value
  track unique), read through `getD` (`blockedPartners`, triples
  `(r, E, w)`); "0 undercuts" is `inCapDirectionB`.
* Not rendered (status, history and scope prose with no mathematical
  content): "no member is known", "C2'b AS POSED remains OPEN -- this
  page is a confinement, not a resolution", "by theorem, not
  enumeration", and the remaining FENCES sentences (which theorems are
  uncapped, the primary caps `r <= 4`, `E <= 20` the evidence also
  runs, "checked nowhere", "unexplored") -- the capped parts above
  carry their caps.
* Junk values documented (none load-bearing): `muE` of an unrealized
  class is `sInf ∅ = 0`; every part that reads a minimum guards it
  with `RealizedClass` or an undercut (which forces realization).
-/
import Collatz.Wall.L213_LastLetterShift.Statement
import Mathlib.Data.Set.Card
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Order.Interval.Set.Basic

namespace Collatz.L216

/-! ## The claim's vocabulary -/

/-- Direction B at `(r, E)`: no blocked chain of
`(r, E + delta_3(r), +1)` undercuts `mu_-(r, E)` (L213 Corollary B). -/
def DirectionB (r E : ℕ) : Prop := ¬ L213.Undercut r E

/-- The card's extended caps: `r = 2: E <= 40`, `r = 3: E <= 40`,
`r = 4: E <= 45`. -/
def inCap (r E : ℕ) : Prop :=
  (r = 2 ∧ E ≤ 40) ∨ (r = 3 ∧ E ≤ 40) ∨ (r = 4 ∧ E ≤ 45)

/-- The window-lattice candidate set of the `(r, E, -1)` class: odd
`n` in `[2^{E+1}, mu_-(r, E))` with `n == -2^E (mod 3^r)`. -/
def candSet (r E : ℕ) : Set ℕ :=
  {n | 2 ^ (E + 1) ≤ n ∧ n < muE (-1) r E ∧ Odd n ∧ 3 ^ r ∣ n + 2 ^ E}

/-! ## The named statement parts -/

/-- **"No everywhere" = C2'b in full**: C2'b holds iff Direction B
holds on every realized `(r, E, -1)` class. -/
def noEverywhere : Prop :=
  L213.C2b ↔ ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E → DirectionB r E

/-- **Lemma O (oddness)**: `rho` is odd on every realized chain. -/
def lemmaO : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    Realized c r v e → Odd (rho r e)

/-- **Lemma P (last-letter parity IS the sign)**: on every realized
chain the last letter `e_{r-1}` is even at `c = +1` and odd at
`c = -1`. -/
def lemmaP : Prop :=
  (∀ (r : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized 1 r v e → Even (e (r - 1))) ∧
    ∀ (r : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized (-1) r v e → Odd (e (r - 1))

/-- **Lemma U (universal margin bound)**: every `(r, E)` word has
`rho <= 2^{E-r} bar_3(r)`; hence `mu_c(r, E) <= 2^{E-r} bar_3(r)` on
every realized class. -/
def lemmaU : Prop :=
  (∀ (r E : ℕ) (e : ℕ → ℕ), (∀ i < r, 1 ≤ e i) → wE e r = E →
      rho r e ≤ 2 ^ (E - r) * L213.bar3 r) ∧
    ∀ (c : ℤ) (r E : ℕ), c = 1 ∨ c = -1 → RealizedClass c r E →
      muE c r E ≤ 2 ^ (E - r) * L213.bar3 r

/-- **The parity-sharpened blocked floor**: every blocked chain of
`(r, E + delta_3(r), +1)` has `e_{r-1}` even and `<= delta_3(r)` with
`delta_3(r)` odd, so `e_{r-1} <= delta_3(r) - 1`, `E_{r-2} >= E + 1`,
and `rho* >= 2^{E+1}`. -/
def sharpFloor : Prop :=
  ∀ (r E : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized 1 r v e →
    wE e r = E + L213.delta3 r → e (r - 1) ≤ L213.delta3 r →
    Even (e (r - 1)) ∧ Odd (L213.delta3 r) ∧ e (r - 1) ≤ L213.delta3 r - 1 ∧
      E + 1 ≤ wE e (r - 1) ∧ 2 ^ (E + 1) ≤ rho r e

/-- **The undercut terrain is VERY-HIGH**: an undercut on a realized
`(r, E, -1)` class forces `mu_-(r, E) > 2^{E+1}`. -/
def veryHighTerrain : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E → L213.Undercut r E →
    2 ^ (E + 1) < muE (-1) r E

/-- **Theorem D2**: Direction B holds on every realized `(r, E, -1)`
class with `r <= 2`, uncapped. -/
def theoremD2 : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → r ≤ 2 → RealizedClass (-1) r E → DirectionB r E

/-- **Theorem Dbar, the attainment AP**: a `-1` class is realized and
bar-attaining (`mu_-(r, E) = bar_3(r)`) iff `E == r (mod 2 delta_3(r))`. -/
def barAP : Prop :=
  ∀ (r E : ℕ), 1 ≤ r →
    (RealizedClass (-1) r E ∧ muE (-1) r E = L213.bar3 r ↔
      E ≡ r [MOD 2 * L213.delta3 r])

/-- **Theorem Dbar**: Direction B holds on every bar-attaining `-1`
class, uncapped; consequently the partner is realized and
`mu_+(r, E + delta_3(r)) = mu_-(r, E) = bar_3(r)`. -/
def theoremDbar : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E → muE (-1) r E = L213.bar3 r →
    DirectionB r E ∧ RealizedClass 1 r (E + L213.delta3 r) ∧
      muE 1 r (E + L213.delta3 r) = muE (-1) r E ∧ muE (-1) r E = L213.bar3 r

/-- **Theorem Dnvh**: Direction B holds on every realized `-1` class
with `mu_-(r, E) <= 2^{E+1}`, uncapped. -/
def theoremDnvh : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E → muE (-1) r E ≤ 2 ^ (E + 1) →
    DirectionB r E

/-- **Theorem D46/D48, the census**: within the extended caps the
very-high non-bar `-1` classes are exactly `(4, 6)` and `(4, 8)`. -/
def d46Census : Prop :=
  ∀ (r E : ℕ), inCap r E →
    (RealizedClass (-1) r E ∧ 2 ^ (E + 1) < muE (-1) r E ∧
        muE (-1) r E ≠ L213.bar3 r ↔
      (r = 4 ∧ E = 6) ∨ (r = 4 ∧ E = 8))

/-- **Theorem D46/D48, the minima**: `mu_-(4, 6) = 179` and
`mu_-(4, 8) = 635` (both classes realized). -/
def d46Minima : Prop :=
  RealizedClass (-1) 4 6 ∧ muE (-1) 4 6 = 179 ∧
    RealizedClass (-1) 4 8 ∧ muE (-1) 4 8 = 635

/-- **The window lattice**: the rho of every undercutting chain lies
in `[2^{E+1}, mu_-)`, is odd (Lemma O), and satisfies
`rho* == -2^E (mod 3^r)`. -/
def windowFilter : Prop :=
  ∀ (r E : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized 1 r v e →
    wE e r = E + L213.delta3 r → e (r - 1) ≤ L213.delta3 r →
    rho r e < muE (-1) r E → rho r e ∈ candSet r E

/-- **Theorem D46/D48, the window arithmetic**: `-2^6 == 17` and
`-2^8 == 68 (mod 81)`; the residue 17 misses `[128, 179)`, the only
residue-68 member of `[512, 635)` is 554, which is even; both
candidate sets are empty. -/
def d46Windows : Prop :=
  (-(2 : ℤ) ^ 6) % 81 = 17 ∧ (-(2 : ℤ) ^ 8) % 81 = 68 ∧
    {n : ℕ | 128 ≤ n ∧ n < 179 ∧ n % 81 = 17} = ∅ ∧
    {n : ℕ | 512 ≤ n ∧ n < 635 ∧ n % 81 = 68} = {554} ∧ Even 554 ∧
    candSet 4 6 = ∅ ∧ candSet 4 8 = ∅

/-- **Theorem D46/D48, the closure**: Direction B holds on both
window-lattice classes. -/
def d46DirectionB : Prop := DirectionB 4 6 ∧ DirectionB 4 8

/-- **Corollary, Direction A** (L213 Theorem S+): an equality theorem
on every realized `(r, E, +1)` class. -/
def corDirectionA : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass 1 r E →
    RealizedClass (-1) r (E + L213.delta3 r) ∧
      muE (-1) r (E + L213.delta3 r) = muE 1 r E

/-- **Corollary, Direction B in caps**: Direction B holds on every
realized `-1` class within the extended caps. -/
def inCapDirectionB : Prop :=
  ∀ (r E : ℕ), inCap r E → RealizedClass (-1) r E → DirectionB r E

/-- **Corollary, the census**: 113 in-cap realized `-1` classes,
closed 37 at `r <= 2` (D2), 4 bar-attaining (Dbar), 70 non-very-high
(Dnvh), 2 by the window lattice (D46/D48). -/
def censusCounts : Prop :=
  {p : ℕ × ℕ | inCap p.1 p.2 ∧ RealizedClass (-1) p.1 p.2}.ncard = 113 ∧
    {p : ℕ × ℕ | inCap p.1 p.2 ∧ RealizedClass (-1) p.1 p.2 ∧
      p.1 ≤ 2}.ncard = 37 ∧
    {p : ℕ × ℕ | inCap p.1 p.2 ∧ RealizedClass (-1) p.1 p.2 ∧ 3 ≤ p.1 ∧
      muE (-1) p.1 p.2 = L213.bar3 p.1}.ncard = 4 ∧
    {p : ℕ × ℕ | inCap p.1 p.2 ∧ RealizedClass (-1) p.1 p.2 ∧ 3 ≤ p.1 ∧
      muE (-1) p.1 p.2 ≠ L213.bar3 p.1 ∧
      muE (-1) p.1 p.2 ≤ 2 ^ (p.2 + 1)}.ncard = 70 ∧
    {p : ℕ × ℕ | inCap p.1 p.2 ∧ RealizedClass (-1) p.1 p.2 ∧ 3 ≤ p.1 ∧
      muE (-1) p.1 p.2 ≠ L213.bar3 p.1 ∧
      2 ^ (p.2 + 1) < muE (-1) p.1 p.2}.ncard = 2

/-- **Corollary, the residual and the failure locus**: an undercut on
a realized `(r, E, -1)` class forces `r >= 3`, `(r, E)` outside the
caps, `mu_-(r, E) ∈ (2^{E+1}, 2^{E-r} bar_3(r)]`, non-bar-attaining,
and a nonempty odd + mod-`3^r` window. -/
def failureLocus : Prop :=
  ∀ (r E : ℕ), 1 ≤ r → RealizedClass (-1) r E → L213.Undercut r E →
    3 ≤ r ∧ ¬ inCap r E ∧ 2 ^ (E + 1) < muE (-1) r E ∧
      muE (-1) r E ≤ 2 ^ (E - r) * L213.bar3 r ∧
      muE (-1) r E ≠ L213.bar3 r ∧ (candSet r E).Nonempty

/-- **Corollary, the band**: `(2, (3/2)^r (1 - (2/3)^r)]` is nonempty
exactly when `r >= 3`. -/
def bandNonempty : Prop :=
  ∀ r : ℕ, (Set.Ioc (2 : ℚ) ((3 / 2) ^ r * (1 - (2 / 3) ^ r))).Nonempty ↔ 3 ≤ r

/-- The extended sweep's domain: every word of `r` positive letters
with `(r, E)` in the caps, once per sign `c`. -/
def sweepWords : Set (ℤ × ℕ × List ℕ) :=
  {q | (q.1 = 1 ∨ q.1 = -1) ∧ inCap q.2.1 q.2.2.sum ∧ q.2.2.length = q.2.1 ∧
    ∀ a ∈ q.2.2, 1 ≤ a}

/-- The blocked +1 partner chains within the caps, each as its source
pair and word `(r, E, w)`: `(r, E, -1)` realized in the caps, the
partner `(r, E + delta_3(r))` in the caps, and `w` the word of a
realized blocked chain of `(r, E + delta_3(r), +1)`. -/
def blockedPartners : Set (ℕ × ℕ × List ℕ) :=
  {q | inCap q.1 q.2.1 ∧ RealizedClass (-1) q.1 q.2.1 ∧
    inCap q.1 (q.2.1 + L213.delta3 q.1) ∧ q.2.2.length = q.1 ∧
    (∃ v, Realized 1 q.1 v (fun i => q.2.2.getD i 0)) ∧
    wE (fun i => q.2.2.getD i 0) q.1 = q.2.1 + L213.delta3 q.1 ∧
    q.2.2.getD (q.1 - 1) 0 ≤ L213.delta3 q.1}

/-- **FENCES, the extended sweep's counts**: 319310 words and 2370
blocked +1 partner chains (the 0 undercuts are `inCapDirectionB`). -/
def fenceCounts : Prop :=
  sweepWords.ncard = 319310 ∧ blockedPartners.ncard = 2370

/-- **L216 (Direction-B confinement)**: "no everywhere" = C2'b;
Lemmas O, P, U; the parity-sharpened blocked floor and the
VERY-HIGH terrain; Theorems D2, Dbar (with its attainment AP and
shift identity), Dnvh; Theorem D46/D48 (census, minima, window
filter, window arithmetic, closure); the Corollary (Direction A,
Direction B in caps, the census counts, the failure locus, the
band); the FENCES counts. -/
def statement : Prop :=
  noEverywhere ∧ lemmaO ∧ lemmaP ∧ lemmaU ∧ sharpFloor ∧ veryHighTerrain ∧
    theoremD2 ∧ barAP ∧ theoremDbar ∧ theoremDnvh ∧ d46Census ∧ d46Minima ∧
    windowFilter ∧ d46Windows ∧ d46DirectionB ∧ corDirectionA ∧
    inCapDirectionB ∧ censusCounts ∧ failureLocus ∧ bandNonempty ∧ fenceCounts

end Collatz.L216
