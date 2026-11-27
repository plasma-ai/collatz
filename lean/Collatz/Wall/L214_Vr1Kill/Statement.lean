/-
Collatz/Wall/L214_Vr1Kill/Statement.lean -- the statement of claim
L214 (VR1 kill, sharp both ways).

Wiki claim: wiki/theory/wall/chains/L214_vr1_kill.
Statement field: Conventions as in L212: charter family at q = 3, sign
c in {+1, -1}, odd v maps to (3v + c)/2^e with e = v2(3v + c)
(full extraction), INTO-1 odd chains, ORBIT words, margin
identity 2^E - 3^r v_0 = c rho; bar_3(r) = 3^r - 2^r,
delta_3(r) = 3^{r-1}; Phi = (last letter += delta_3(r), sign
flip) as in L213. A VR1 FLOOR with data (k, g), g: Z/2^k -> Z,
at sign c is the statement F(c; k, g): every realized (r, E, c)
chain has rho >= bar_3(r) + g(v_0 mod 2^k). Per-residue minima:
nu_c(r, E, x) = min{rho : realized (r, E, c) chain with
v_0 == x mod 2^k} (modulus carried by context). The blind bar
bound rho >= bar_3(r) holds on every realized chain, sign-blind.
Then: LEMMA M (master value transport): for r >= 1,
u_r = (2^{delta_3(r)} + 1)/3^r is an integer with 3 nmid u_r,
and for every realized (r, E, c) chain with start value v_0 the
Phi-partner chain has start value v_0' = u_r 2^E - v_0.
COROLLARY M2 (negation pairing): for k <= E,
v_0' == -v_0 (mod 2^k). COROLLARY M3 (3-adic face): for every j,
v_0' == u_r 2^E - v_0 (mod 3^j) -- one explicit affine
relabeling depending only on (r, E). LEMMA A (anchor rigidity):
fix (r, E, c) with E in the attainment AP (c = +1:
E == r + delta_3(r) mod 2 delta_3(r); c = -1: E == r mod
2 delta_3(r); both APs nonempty at every r). The class's
bar-attaining chain is UNIQUE (word (1, ..., 1, E - r + 1)) and
its start value satisfies, for every k <= E,
v_0 == -c 3^{-r} bar_3(r) (mod 2^k) -- a fixed residue
x*_c(r, k) independent of E; for k <= r it reduces to
x*_c == -c (mod 2^k), and at every (r, k) the two signs'
residues are exact negatives: x*_+ + x*_- == 0 (mod 2^k).
THEOREM K1 (the VR1 kill): fix k >= 1 and g. (1) (Collapse, L212
Theorem V.) On classes with E >= k the floor F(c; k, g) reads
only margin data: v_0 == -c 3^{-r} rho (mod 2^k). (2) (Anchor
constraint.) If F(c; k, g) holds then g(x*_c(r, k)) <= 0 for
every r; any g positive at either sign's fixed anchor residue is
dead at that sign at every r simultaneously. (3) (Per-residue
Direction A -- a theorem.) For every realized (r, E, +1) class
with E >= k and every residue x realized there,
nu_-(r, E + delta_3(r), -x) = nu_+(r, E, x), and on residues not
realized at (r, E, +1) the partner class carries only blocked
chains, all with rho >= 2^E. Consequently F(-1; k, g) restricted
to the unblocked parts of the shifted band is EQUIVALENT to
F(+1; k, g(-.)) on the source band: away from the blocked
corner, the sign structure of VR1 is exactly the relabeling
g <-> g(-.). (4) (Fringe.) The chains with E < k form a finite
set for each k (E < k forces r <= E <= k - 1): the E < k
restriction of any floor is a finite conjunction of closed
integer inequalities. THEOREM K2 (sharpness: the blocked corner
is real at the per-residue grade): the per-residue extension of
C2'b Direction B is FALSE. For t >= 1 define, in ORBIT order,
W_t = (2t, 1, 8, 26) at (r, E) = (4, 2t + 35), c = +1, and
S_t = (2t + 5, 1, 1, 1) at (r, E) = (4, 2t + 8), c = -1. Then
(i) both words are realized for EVERY t >= 1 (the t-dependence
sits only in tower level 0, where it cancels); (ii) W_t is
BLOCKED (last letter 26 <= delta_3(4) = 27) with
rho*_t = 27 + 527 2^{2t}, while rho(S_t) = 27 + 608 2^{2t}: the
gap is EXACTLY 3^4 2^{2t}, one mod-3^4 step; (iii) S_t's start
value is (2^{2t+5} + 1)/3 -- the r = 1 minus-family value riding
the 1-loop three times -- and the residue-match depth is EXACTLY
k = 2t: v_0(W_t) + v_0(S_t) == 2^{2t} (mod 2^{2t+1}), so the
pair matches under negation mod 2^{2t} and no deeper; (iv) at
t = 1, 2, 3, rho(S_t) IS the per-residue minimum
nu_-(4, 2t + 8, x_t) at its residue x_t mod 2^{2t}, and
rho*_t < nu: the transported per-residue floor FAILS at the +1
partner; (v) at every verified t the CLASS minimum is
unaffected: rho*_t > mu_-(4, 2t + 8) (= 1325, 197, 221 at
t = 1, 2, 3), so C2'b as posed (class-min form) survives every
witness. LEMMA Q (lattice skeleton): on every doubly-realized
(source class, k, residue) cell -- (r, E, -1) source, blocked +1
partner mass at (r, E + delta_3(r)) on the negated residue --
both rho-populations lie in ONE common residue class mod
3^r 2^k, so per-residue offsets are quantized to steps of
3^r 2^k; K2's gap at depth k = 2t is exactly one step. The
offset SIGN is the free content: within the enumeration caps
exactly 3 cells are negative (the K2 hits at t = 1, 2, 3); all
other doubly-realized cells sit at >= 0 steps. FENCES:
enumeration primary caps r <= 4, E <= 20, residue depths k <= 6;
extended sweep caps r = 2: E <= 40, r = 3: E <= 40, r = 4:
E <= 45; proofs uncapped. Per-residue MINIMALITY (nu) of the K2
family is verified at t <= 3 only; t >= 4 members are
tower-certified candidate undercuts with nu unverified. r = 5
(delta = 81) is checked nowhere. [map: charter C at q = 3,
INTO-1 odd domain, full extraction, ORBIT words]

Rendering notes:

* The conventions are the shared chains layer: `Realized`, `wE`,
  `rho` (Wall/Common.lean; `wE e r` is the card's `E`, the step
  identity with odd `v (i+1)` IS full extraction), the L213 class
  objects `lastMod` (the word action of Phi), `rhoSetE`,
  `RealizedClass`, `muE` (the card's `mu_c(r, E)`), and L213's
  `delta3`, `bar3`. A "realized (r, E, c) chain" is
  `Realized c r v e` with `wE e r = E`; chains have `r >= 1` odd
  steps (L212's "r >= 1"), so every floor and minimum quantifies over
  `1 <= r`.
* `g : Z/2^k -> Z` is `g : ZMod (2 ^ k) → ℤ`, read at the cast of
  `v_0`; `g(-.)` is `fun x => g (-x)`. The card's `3^{-r}` is the
  `ZMod (2^k)` inverse of the unit `3^r` (as in L212's (V.1)), and
  `x*_c(r, k)` is `xStar c r k`, a function of `(c, r, k)` alone --
  that IS "independent of E".
* `nu_c(r, E, x)` is `nu c r E k x`, the ℕ infimum of the residue
  rho-set `resRhoSet c r E k x` (the modulus `2^k` carried as the
  explicit `k`); `sInf ∅ = 0` is junk, and every part that reads a
  `nu` guards it with a nonempty residue set or a named member.
* Lemma M's integrality is `3^r * u_r = 2^{delta_3(r)} + 1` with
  `u_r` the ℕ quotient `uR r`. "The Phi-partner chain" is the
  realized `(r, E + delta_3(r), -c)` chain over the word
  `lastMod e r (delta3 r)`: its existence is stated, and the value
  formula is stated for every realizing value track (there is one).
  M2 and M3 are `Int.ModEq` over the same partner. M3's "one
  explicit affine relabeling depending only on (r, E)" is carried by
  `uR r * 2 ^ E`, which reads nothing but `(r, E)`.
* Lemma A: the attainment AP is `attainAP c r E` (`Nat.ModEq` modulo
  `2 delta_3(r)`). Uniqueness is stated on every bar-attaining chain
  of an AP class: its word is `barWord r E` = (1, ..., 1, E - r + 1)
  on positions `< r`, any two such chains agree letterwise and
  valuewise, and the residue clause holds for every `k <= E`.
  Existence ("the class's bar-attaining chain", "both APs nonempty")
  is stated at every AP member with `r <= E` (a class with `E < r`
  is empty, the conventions' "fix E >= r" of L213; the only AP
  member below `r` is `(r, E, c) = (1, 0, +1)`), and nonemptiness as
  attainment at some AP member `E >= k` for every depth `k`, the
  form Theorem K1 (2) consumes. `rho = bar_3(r)` is ℕ equality with
  `bar3 r = 3^r - 2^r` (exact, `2^r <= 3^r`).
* K1 (1) is the congruence on every realized chain with `k <= E` plus
  the floor's pointwise reading through it. K1 (2) is the constraint
  `g(x*_c(r, k)) <= 0` at every `r >= 1`, and "dead at every r
  simultaneously" is rendered per r: whenever `g(x*_c(r, k)) > 0`
  the floor is violated by a realized `(r, E, c)` chain with
  `E >= k` -- at each such r on its own; for `k <= r` the anchor is
  the fixed `-c` (`xStarLow`).
* K1 (3): "the partner class carries only blocked chains, all with
  rho >= 2^E" is stated on the negated residue `-x` of every
  unrealized source residue `x`. "The source band" is every
  `(r, E, +1)` class with `r >= 1`, `E >= k`; "the unblocked parts of
  the shifted band" are the unblocked (last letter
  `>= delta_3(r) + 1`) chains of the `(r, E + delta_3(r), -1)`
  classes for the same `(r, E)`.
* K1 (4): a chain of the fringe is its word, carried as a pair
  `(r, w)` with `w : List ℕ` of length `r` read through `getD`; the
  "finite conjunction of closed integer inequalities" is a finite set
  of triples `(r, rho, v_0)`, independent of `g`, whose inequalities
  `bar_3(r) + g(v_0) <= rho` are together equivalent to the fringe
  floor for every `g`.
* K2: `wordW t`, `wordS t` are the ORBIT-order words read through
  `getD`. (i) is existence of realizing value tracks plus the class
  sums; the parenthetical "the t-dependence sits only in tower
  level 0" is proof commentary, not rendered. "Riding the 1-loop
  three times" is `v_1 = ... = v_4 = 1`, and "the r = 1 minus-family
  value" is a realized `r = 1`, c = -1 chain at `E = 2t + 5` with
  the same start value. Match depth is the three congruences.
  (iv) carries x_t as the cast of `v0S t`; "the transported
  per-residue floor FAILS at the +1 partner" is
  `nu_+(4, 2t + 35, -x_t) < nu_-(4, 2t + 8, x_t)`. The headline
  "the per-residue extension of C2'b Direction B is FALSE" is
  `¬ perResidueDirB`, the K1 (3) shape with the signs swapped.
  (v) states the three class minima and `rho*_t > mu`; "C2'b ...
  survives every witness" is that inequality (no `W_t` undercuts the
  class minimum).
* Lemma Q: a cell is `(r, E, k, x)` with `k <= E`, source residue
  set `resRhoSet (-1) r E k x` and blocked partner mass `blkSet`
  (blocked +1 chains of `(r, E + delta_3(r))` at residue `-x`);
  doubly realized is both nonempty. The common residue class is
  pairwise congruence of the two populations mod `3^r 2^k`, and the
  quantized offset is the divisibility of `blkMin - nu`. "K2's gap
  at depth k = 2t is exactly one step" is K2 (ii)'s gap identity
  (`3^4 2^{2t}` = `3^r 2^k` at `r = 4`, `k = 2t`), not restated.
  The census reads "the enumeration caps" as the caps the census
  runs over (the card's Scope): `r = 2, 3, 4` with partner class
  `E + delta_3(r) <= 40, 40, 45` and depths `1 <= k <= min(E, 6)`;
  the three K2 cells are doubly realized, and on every capped doubly
  realized cell the offset is negative iff the cell is one of them
  (a non-negative offset is ">= 0 steps"). At `r = 1` no blocked
  chain exists (L213 S.3), so no cell is doubly realized there.
* The FENCES sentences (caps, verification depths, "checked
  nowhere") are scope disclosures, not mathematical assertions; the
  capped parts above carry their caps.
-/
import Collatz.Wall.L213_LastLetterShift.Statement
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Data.ZMod.Basic

namespace Collatz.L214

/-! ## The claim's vocabulary -/

/-- The card's `u_r = (2^{delta_3(r)} + 1)/3^r` (ℕ quotient; exact by
Lemma M). -/
def uR (r : ℕ) : ℕ := (2 ^ L213.delta3 r + 1) / 3 ^ r

/-- The VR1 floor `F(c; k, g)`: every realized `(r, E, c)` chain
(`r >= 1`) has `rho >= bar_3(r) + g(v_0 mod 2^k)`. -/
def VR1Floor (c : ℤ) (k : ℕ) (g : ZMod (2 ^ k) → ℤ) : Prop :=
  ∀ (r : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized c r v e →
    (L213.bar3 r : ℤ) + g (v 0 : ZMod (2 ^ k)) ≤ rho r e

/-- The residue rho-set: rhos of realized `(r, E, c)` chains with
`v_0 == x (mod 2^k)`. -/
def resRhoSet (c : ℤ) (r E k : ℕ) (x : ZMod (2 ^ k)) : Set ℕ :=
  {R | ∃ v e, Realized c r v e ∧ wE e r = E ∧ (v 0 : ZMod (2 ^ k)) = x ∧ rho r e = R}

/-- The per-residue minimum `nu_c(r, E, x)` at modulus `2^k`. -/
noncomputable def nu (c : ℤ) (r E k : ℕ) (x : ZMod (2 ^ k)) : ℕ :=
  sInf (resRhoSet c r E k x)

/-- The anchor residue `x*_c(r, k) = -c 3^{-r} bar_3(r)` in `ZMod (2^k)`. -/
def xStar (c : ℤ) (r k : ℕ) : ZMod (2 ^ k) :=
  -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * (L213.bar3 r : ℕ))

/-- The attainment AP: `E == r + delta_3(r)` (c = +1), `E == r`
(c = -1), modulo `2 delta_3(r)`. -/
def attainAP (c : ℤ) (r E : ℕ) : Prop :=
  (c = 1 ∧ E ≡ r + L213.delta3 r [MOD 2 * L213.delta3 r]) ∨
    (c = -1 ∧ E ≡ r [MOD 2 * L213.delta3 r])

/-- The bar-attainer's word `(1, ..., 1, E - r + 1)` on positions `< r`. -/
def barWord (r E : ℕ) : ℕ → ℕ := fun i => if i < r - 1 then 1 else E - r + 1

/-- K1 (3), the left side: `F(-1; k, g)` restricted to the unblocked
chains of the shifted band classes `(r, E + delta_3(r), -1)`, `E >= k`. -/
def floorMinusUnblocked (k : ℕ) (g : ZMod (2 ^ k) → ℤ) : Prop :=
  ∀ (r E : ℕ) (v e : ℕ → ℕ), 1 ≤ r → k ≤ E → Realized (-1) r v e →
    wE e r = E + L213.delta3 r → L213.delta3 r + 1 ≤ e (r - 1) →
    (L213.bar3 r : ℤ) + g (v 0 : ZMod (2 ^ k)) ≤ rho r e

/-- K1 (3), the right side: `F(+1; k, g')` on the source band classes
`(r, E, +1)`, `E >= k`. -/
def floorPlusSource (k : ℕ) (g : ZMod (2 ^ k) → ℤ) : Prop :=
  ∀ (r E : ℕ) (v e : ℕ → ℕ), 1 ≤ r → k ≤ E → Realized 1 r v e → wE e r = E →
    (L213.bar3 r : ℤ) + g (v 0 : ZMod (2 ^ k)) ≤ rho r e

/-- K1 (4): the fringe chains (`E < k`) at sign `c`, as words `(r, w)`. -/
def fringeChains (c : ℤ) (k : ℕ) : Set (ℕ × List ℕ) :=
  {p | 1 ≤ p.1 ∧ p.2.length = p.1 ∧
    (∃ v, Realized c p.1 v (fun i => p.2.getD i 0)) ∧
    wE (fun i => p.2.getD i 0) p.1 < k}

/-- K1 (4): the floor `F(c; k, g)` restricted to the fringe `E < k`. -/
def fringeFloor (c : ℤ) (k : ℕ) (g : ZMod (2 ^ k) → ℤ) : Prop :=
  ∀ (r : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized c r v e → wE e r < k →
    (L213.bar3 r : ℤ) + g (v 0 : ZMod (2 ^ k)) ≤ rho r e

/-- K2's blocked word `W_t = (2t, 1, 8, 26)` (ORBIT order). -/
def wordW (t : ℕ) : ℕ → ℕ := fun i => [2 * t, 1, 8, 26].getD i 0

/-- K2's source word `S_t = (2t + 5, 1, 1, 1)` (ORBIT order). -/
def wordS (t : ℕ) : ℕ → ℕ := fun i => [2 * t + 5, 1, 1, 1].getD i 0

/-- K2's start value `(2^{2t+5} + 1)/3` of `S_t`. -/
def v0S (t : ℕ) : ℕ := (2 ^ (2 * t + 5) + 1) / 3

/-- The per-residue extension of C2'b Direction B:
`nu_+(r, E + delta_3(r), -x) = nu_-(r, E, x)` on every realized
`(r, E, -1)` residue with `E >= k`. -/
def perResidueDirB : Prop :=
  ∀ (r E k : ℕ) (x : ZMod (2 ^ k)), 1 ≤ r → 1 ≤ k → k ≤ E →
    (resRhoSet (-1) r E k x).Nonempty →
    nu 1 r (E + L213.delta3 r) k (-x) = nu (-1) r E k x

/-- Lemma Q: the blocked +1 partner mass of the cell `(r, E, k, x)` --
blocked chains of `(r, E + delta_3(r), +1)` on the negated residue. -/
def blkSet (r E k : ℕ) (x : ZMod (2 ^ k)) : Set ℕ :=
  {R | ∃ v e, Realized 1 r v e ∧ wE e r = E + L213.delta3 r ∧
    e (r - 1) ≤ L213.delta3 r ∧ (v 0 : ZMod (2 ^ k)) = -x ∧ rho r e = R}

/-- The blocked cell minimum. -/
noncomputable def blkMin (r E k : ℕ) (x : ZMod (2 ^ k)) : ℕ := sInf (blkSet r E k x)

/-- A doubly-realized cell: source residue and blocked partner mass
both nonempty. -/
def DoublyRealized (r E k : ℕ) (x : ZMod (2 ^ k)) : Prop :=
  (resRhoSet (-1) r E k x).Nonempty ∧ (blkSet r E k x).Nonempty

/-- The census caps: `r = 2, 3, 4` with partner class
`E + delta_3(r) <= 40, 40, 45`. -/
def censusCap (r E : ℕ) : Prop :=
  (r = 2 ∧ E + L213.delta3 r ≤ 40) ∨ (r = 3 ∧ E + L213.delta3 r ≤ 40) ∨
    (r = 4 ∧ E + L213.delta3 r ≤ 45)

/-! ## The named statement parts -/

/-- **Blind bar bound**: `rho >= bar_3(r)` on every realized chain,
either sign. -/
def blindBar : Prop :=
  ∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → Realized c r v e →
    L213.bar3 r ≤ rho r e

/-- **Lemma M, the unit**: `u_r` is an integer (`3^r u_r =
2^{delta_3(r)} + 1`) with `3 ∤ u_r`. -/
def lemmaMUnit : Prop :=
  ∀ r, 1 ≤ r → 3 ^ r * uR r = 2 ^ L213.delta3 r + 1 ∧ ¬ 3 ∣ uR r

/-- **Lemma M, the transport**: every realized `(r, E, c)` chain has a
Phi-partner chain, and its start value is `u_r 2^E - v_0`. -/
def lemmaMTransport : Prop :=
  ∀ (c : ℤ) (r E : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    Realized c r v e → wE e r = E →
    (∃ v', Realized (-c) r v' (lastMod e r (L213.delta3 r))) ∧
      ∀ v', Realized (-c) r v' (lastMod e r (L213.delta3 r)) →
        (v' 0 : ℤ) = uR r * 2 ^ E - v 0

/-- **Corollary M2**: for `k <= E`, `v_0' == -v_0 (mod 2^k)`. -/
def corM2 : Prop :=
  ∀ (c : ℤ) (r E : ℕ) (v e v' : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    Realized c r v e → wE e r = E →
    Realized (-c) r v' (lastMod e r (L213.delta3 r)) →
    ∀ k, k ≤ E → (v' 0 : ℤ) ≡ -(v 0 : ℤ) [ZMOD 2 ^ k]

/-- **Corollary M3**: for every `j`, `v_0' == u_r 2^E - v_0 (mod 3^j)`. -/
def corM3 : Prop :=
  ∀ (c : ℤ) (r E : ℕ) (v e v' : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    Realized c r v e → wE e r = E →
    Realized (-c) r v' (lastMod e r (L213.delta3 r)) →
    ∀ j : ℕ, (v' 0 : ℤ) ≡ uR r * 2 ^ E - v 0 [ZMOD 3 ^ j]

/-- **Lemma A, uniqueness and residue**: on an AP class, a
bar-attaining chain has the word `(1, ..., 1, E - r + 1)`, is the
only one, and sits at `x*_c(r, k)` for every `k <= E`. -/
def lemmaAUnique : Prop :=
  ∀ (c : ℤ) (r E : ℕ) (v e : ℕ → ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    attainAP c r E → Realized c r v e → wE e r = E → rho r e = L213.bar3 r →
    (∀ i < r, e i = barWord r E i) ∧
    (∀ v' e' : ℕ → ℕ, Realized c r v' e' → wE e' r = E →
      rho r e' = L213.bar3 r → (∀ i < r, e' i = e i) ∧ ∀ i ≤ r, v' i = v i) ∧
    ∀ k, k ≤ E → (v 0 : ZMod (2 ^ k)) = xStar c r k

/-- **Lemma A, attainment**: every AP class (with `E >= r`) has a
bar-attaining chain. -/
def lemmaAExists : Prop :=
  ∀ (c : ℤ) (r E : ℕ), c = 1 ∨ c = -1 → 1 ≤ r → attainAP c r E → r ≤ E →
    ∃ v e, Realized c r v e ∧ wE e r = E ∧ rho r e = L213.bar3 r

/-- **Lemma A, both APs nonempty at every r**: attained at some AP
member `E >= k`, for every depth `k`. -/
def lemmaAAPs : Prop :=
  ∀ (c : ℤ) (r k : ℕ), c = 1 ∨ c = -1 → 1 ≤ r →
    ∃ E, k ≤ E ∧ attainAP c r E ∧
      ∃ v e, Realized c r v e ∧ wE e r = E ∧ rho r e = L213.bar3 r

/-- **Lemma A, low depth**: for `k <= r`, `x*_c(r, k) = -c`. -/
def xStarLow : Prop :=
  ∀ (c : ℤ) (r k : ℕ), c = 1 ∨ c = -1 → k ≤ r → xStar c r k = -(c : ZMod (2 ^ k))

/-- **Lemma A, sign negation**: `x*_+ + x*_- = 0` at every `(r, k)`. -/
def xStarNeg : Prop :=
  ∀ r k : ℕ, xStar 1 r k + xStar (-1) r k = 0

/-- **Theorem K1 (1), collapse**: on classes with `E >= k`,
`v_0 == -c 3^{-r} rho (mod 2^k)`, and the floor reads through it. -/
def k1Collapse : Prop :=
  ∀ (c : ℤ) (k r : ℕ) (v e : ℕ → ℕ) (g : ZMod (2 ^ k) → ℤ), c = 1 ∨ c = -1 →
    1 ≤ k → Realized c r v e → k ≤ wE e r →
    (v 0 : ZMod (2 ^ k))
        = -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * (rho r e : ℕ)) ∧
      ((L213.bar3 r : ℤ) + g (v 0 : ZMod (2 ^ k)) ≤ rho r e ↔
        (L213.bar3 r : ℤ)
            + g (-((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * (rho r e : ℕ)))
          ≤ rho r e)

/-- **Theorem K1 (2), anchor constraint**: a valid floor has
`g(x*_c(r, k)) <= 0` at every `r`. -/
def k1Anchor : Prop :=
  ∀ (c : ℤ) (k : ℕ) (g : ZMod (2 ^ k) → ℤ), c = 1 ∨ c = -1 → 1 ≤ k →
    VR1Floor c k g → ∀ r, 1 ≤ r → g (xStar c r k) ≤ 0

/-- **Theorem K1 (2), dead floors**: a `g` positive at the anchor
residue of `(c, r, k)` is violated by a realized `(r, E, c)` chain with
`E >= k` -- at each such `r`. -/
def k1AnchorDead : Prop :=
  ∀ (c : ℤ) (k : ℕ) (g : ZMod (2 ^ k) → ℤ) (r : ℕ), c = 1 ∨ c = -1 → 1 ≤ k →
    1 ≤ r → 0 < g (xStar c r k) →
    ∃ v e, Realized c r v e ∧ k ≤ wE e r ∧
      (rho r e : ℤ) < L213.bar3 r + g (v 0 : ZMod (2 ^ k))

/-- **Theorem K1 (3), per-residue Direction A**: on every realized
`(r, E, +1)` class with `E >= k`, `nu_-(r, E + delta_3(r), -x) =
nu_+(r, E, x)` at every realized residue `x`, and on the negation of
every unrealized residue the partner class carries only blocked
chains, all with `rho >= 2^E`. -/
def k1DirectionA : Prop :=
  ∀ (r E k : ℕ), 1 ≤ r → 1 ≤ k → k ≤ E → RealizedClass 1 r E →
    (∀ x : ZMod (2 ^ k), (resRhoSet 1 r E k x).Nonempty →
      nu (-1) r (E + L213.delta3 r) k (-x) = nu 1 r E k x) ∧
    ∀ x : ZMod (2 ^ k), ¬ (resRhoSet 1 r E k x).Nonempty →
      ∀ v e : ℕ → ℕ, Realized (-1) r v e → wE e r = E + L213.delta3 r →
        (v 0 : ZMod (2 ^ k)) = -x →
        e (r - 1) ≤ L213.delta3 r ∧ 2 ^ E ≤ rho r e

/-- **Theorem K1 (3), the relabeling**: `F(-1; k, g)` on the unblocked
parts of the shifted band iff `F(+1; k, g(-.))` on the source band. -/
def k1Relabel : Prop :=
  ∀ (k : ℕ) (g : ZMod (2 ^ k) → ℤ), 1 ≤ k →
    (floorMinusUnblocked k g ↔ floorPlusSource k (fun x => g (-x)))

/-- **Theorem K1 (4), the fringe**: the `E < k` chains form a finite
set, `E < k` forces `r <= E <= k - 1`, and the fringe floor is a
finite conjunction of closed integer inequalities. -/
def k1Fringe : Prop :=
  ∀ (c : ℤ) (k : ℕ), c = 1 ∨ c = -1 → 1 ≤ k →
    (fringeChains c k).Finite ∧
    (∀ (r : ℕ) (v e : ℕ → ℕ), 1 ≤ r → Realized c r v e → wE e r < k →
      r ≤ wE e r ∧ wE e r ≤ k - 1) ∧
    ∃ S : Finset (ℕ × ℕ × ℕ), ∀ g : ZMod (2 ^ k) → ℤ,
      (fringeFloor c k g ↔
        ∀ p ∈ S, (L213.bar3 p.1 : ℤ) + g (p.2.2 : ZMod (2 ^ k)) ≤ p.2.1)

/-- **Theorem K2 (i)**: `W_t` is realized at `(4, 2t + 35, +1)` and
`S_t` at `(4, 2t + 8, -1)`, for every `t >= 1`. -/
def k2Realized : Prop :=
  ∀ t, 1 ≤ t →
    (∃ v, Realized 1 4 v (wordW t)) ∧ wE (wordW t) 4 = 2 * t + 35 ∧
      (∃ v, Realized (-1) 4 v (wordS t)) ∧ wE (wordS t) 4 = 2 * t + 8

/-- **Theorem K2 (ii)**: `W_t` is blocked (last letter
`26 <= delta_3(4) = 27`, its class the Phi-partner of `(4, 2t + 8)`),
`rho*_t = 27 + 527 2^{2t}`, `rho(S_t) = 27 + 608 2^{2t}`, and the gap is
exactly `3^4 2^{2t}`. -/
def k2Rho : Prop :=
  ∀ t, 1 ≤ t →
    wordW t 3 = 26 ∧ L213.delta3 4 = 27 ∧ wordW t 3 ≤ L213.delta3 4 ∧
      2 * t + 35 = (2 * t + 8) + L213.delta3 4 ∧
      rho 4 (wordW t) = 27 + 527 * 2 ^ (2 * t) ∧
      rho 4 (wordS t) = 27 + 608 * 2 ^ (2 * t) ∧
      rho 4 (wordS t) = rho 4 (wordW t) + 3 ^ 4 * 2 ^ (2 * t)

/-- **Theorem K2 (iii)**: `S_t`'s start value is `(2^{2t+5} + 1)/3`,
the `r = 1` minus-family value riding the 1-loop three times, and the
residue-match depth of the pair is exactly `2t`. -/
def k2Start : Prop :=
  ∀ t, 1 ≤ t →
    (∀ v, Realized (-1) 4 v (wordS t) →
      v 0 = v0S t ∧ (∀ i, 1 ≤ i → i ≤ 4 → v i = 1) ∧
        ∃ v', Realized (-1) 1 v' (fun _ => 2 * t + 5) ∧ v' 0 = v 0) ∧
    ∀ vW vS, Realized 1 4 vW (wordW t) → Realized (-1) 4 vS (wordS t) →
      (vW 0 + vS 0 : ℤ) ≡ 2 ^ (2 * t) [ZMOD 2 ^ (2 * t + 1)] ∧
      (vW 0 : ℤ) ≡ -(vS 0 : ℤ) [ZMOD 2 ^ (2 * t)] ∧
      ¬ (vW 0 : ℤ) ≡ -(vS 0 : ℤ) [ZMOD 2 ^ (2 * t + 1)]

/-- **Theorem K2 (iv)**: at `t = 1, 2, 3`, `rho(S_t)` is the per-residue
minimum `nu_-(4, 2t + 8, x_t)`, `rho*_t` undercuts it, and the
transported per-residue floor fails at the +1 partner. -/
def k2PerResidue : Prop :=
  ∀ t, 1 ≤ t → t ≤ 3 →
    nu (-1) 4 (2 * t + 8) (2 * t) (v0S t) = rho 4 (wordS t) ∧
      rho 4 (wordW t) < nu (-1) 4 (2 * t + 8) (2 * t) (v0S t) ∧
      nu 1 4 (2 * t + 35) (2 * t) (-(v0S t : ZMod (2 ^ (2 * t))))
        < nu (-1) 4 (2 * t + 8) (2 * t) (v0S t)

/-- **Theorem K2, headline**: the per-residue extension of C2'b
Direction B is false. -/
def k2DirectionBFalse : Prop := ¬ perResidueDirB

/-- **Theorem K2 (v)**: the class minima `mu_-(4, 10) = 1325`,
`mu_-(4, 12) = 197`, `mu_-(4, 14) = 221` sit below `rho*_t`. -/
def k2ClassMin : Prop :=
  muE (-1) 4 10 = 1325 ∧ muE (-1) 4 12 = 197 ∧ muE (-1) 4 14 = 221 ∧
    ∀ t, 1 ≤ t → t ≤ 3 → muE (-1) 4 (2 * t + 8) < rho 4 (wordW t)

/-- **Lemma Q, the lattice**: on a cell, the source and blocked
partner populations lie in one residue class mod `3^r 2^k`. -/
def lemmaQLattice : Prop :=
  ∀ (r E k : ℕ) (x : ZMod (2 ^ k)) (v e v' e' : ℕ → ℕ), 1 ≤ r → k ≤ E →
    Realized (-1) r v e → wE e r = E → (v 0 : ZMod (2 ^ k)) = x →
    Realized 1 r v' e' → wE e' r = E + L213.delta3 r → e' (r - 1) ≤ L213.delta3 r →
    (v' 0 : ZMod (2 ^ k)) = -x →
    (rho r e : ℤ) ≡ rho r e' [ZMOD 3 ^ r * 2 ^ k]

/-- **Lemma Q, quantized offsets**: on every doubly-realized cell the
offset `blkMin - nu` is a multiple of `3^r 2^k`. -/
def lemmaQQuantized : Prop :=
  ∀ (r E k : ℕ) (x : ZMod (2 ^ k)), 1 ≤ r → k ≤ E → DoublyRealized r E k x →
    (3 ^ r * 2 ^ k : ℤ) ∣ (blkMin r E k x : ℤ) - nu (-1) r E k x

/-- **Lemma Q, the census**: the three K2 cells are doubly realized,
and within the caps a doubly-realized cell has negative offset iff it
is one of them. -/
def lemmaQCensus : Prop :=
  (∀ t, 1 ≤ t → t ≤ 3 → DoublyRealized 4 (2 * t + 8) (2 * t) (v0S t)) ∧
    ∀ (r E k : ℕ) (x : ZMod (2 ^ k)), censusCap r E → 1 ≤ k → k ≤ 6 → k ≤ E →
      DoublyRealized r E k x →
      (blkMin r E k x < nu (-1) r E k x ↔
        ∃ t, 1 ≤ t ∧ t ≤ 3 ∧ r = 4 ∧ E = 2 * t + 8 ∧ k = 2 * t ∧
          x = (v0S t : ZMod (2 ^ k)))

/-- **L214 (VR1 kill)**: the blind bar bound; Lemma M (the unit, the
transport) with Corollaries M2 and M3; Lemma A (uniqueness and
residue, attainment, the APs, the low-depth anchor, sign negation);
Theorem K1 (collapse, anchor constraint and dead floors, per-residue
Direction A, the relabeling, the fringe); Theorem K2 (realization,
rho formulas and gap, start values and match depth, per-residue
minima, the false per-residue Direction B, class minima); Lemma Q
(the lattice, quantized offsets, the census). -/
def statement : Prop :=
  blindBar ∧ lemmaMUnit ∧ lemmaMTransport ∧ corM2 ∧ corM3 ∧
    lemmaAUnique ∧ lemmaAExists ∧ lemmaAAPs ∧ xStarLow ∧ xStarNeg ∧
    k1Collapse ∧ k1Anchor ∧ k1AnchorDead ∧ k1DirectionA ∧ k1Relabel ∧
    k1Fringe ∧ k2Realized ∧ k2Rho ∧ k2Start ∧ k2PerResidue ∧
    k2DirectionBFalse ∧ k2ClassMin ∧ lemmaQLattice ∧ lemmaQQuantized ∧
    lemmaQCensus

end Collatz.L214
