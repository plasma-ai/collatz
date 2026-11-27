/-
Collatz/Wall/L146_AdditiveSignDatum/Statement.lean -- the statement of claim L146
(additive sign datum).

Wiki claim: wiki/theory/wall/sign_datum/L146_additive_sign_datum.
Statement field:
Map convention: the charter-form family M_{q,c} on the positive
integers, for q odd >= 3 and c in {+1, -1}: M_{q,c}(n) = qn + c
for odd n, M_{q,c}(n) = n/2 for even n. Named instances: the
charter map C = M_{3,+1}, its twin C^- = M_{3,-1}, and M_{5,+1}
(the shared tools package fixes the definitions; the odd/even
step is c_step with m = q, b = c). (I) THE DATUM. The additive
sign datum of F = M_{q,c} is the coupled per-map rational
delta_F = -c/q (equivalently the pair (q, c); the bare sign bit
c at fixed q is NOT the object), carried by three exact
presentations. (P1) BACKWARD-POINTWISE: the branch nodes of F
(even z with an odd F-preimage under the odd step) are exactly
the even z == c (mod q); the odd preimage u = (z - c)/q is
unique, and its displacement from the q-division point is the
constant u - z/q = -c/q. (P2) CHAIN-COCYCLE: every backward
F-chain (v_0, ..., v_r), r >= 1, with all v_{j+1} odd,
q v_{j+1} + c = 2^{sigma_j} v_j (sigma_j >= 0), and
E = sigma_0 + ... + sigma_{r-1}, satisfies the exact cleared law
q^r v_r prod_{j=1..r} (q v_j + c) = 2^E v_0 prod_{j=1..r} (q v_j),
equivalently q^r v_r P_F = 2^E v_0 with the correction cocycle
P_F = prod_{j=1..r} (1 + c/(q v_j)): multiplicative under chain
concatenation, dependent on the chain VALUES (not only the
parity word), with side of 1 constant equal to sign(c) (P_F > 1
iff c = +1). (P3) ORBIT-AFFINE: along the forward F-orbit of
x_0, after j steps of which a_j were odd steps and e_j halvings,
x_j = (q^{a_j} x_0 + c rho_j) / 2^{e_j}, where the additive
channel magnitude rho_j is determined by the length-j parity
word alone (c-free, q-dependent): rho_0 = 0, odd step
rho -> q rho + 2^e, even step rho unchanged; rho_j > 0 once
a_j >= 1. PROPOSITION 1: the three presentations are one exact
object -- each carries the constant c against a positive
word/value-determined weight (1/q; 1/(q v_j); 2^e), c is
recoverable from any single odd step in any one of them, P2 and
P3 are the same identity read in opposite directions (on the
chain's forward segment, 2^E v_0 = q^r v_r + c rho exactly), and
every display is exact in Z or Q -- no inequality, approximation,
or size gauge enters the definition. (II) THE CONSUMPTION
CRITERION. sigma is the involution M_{q,c} <-> M_{q,-c}, acting
on statements by replacing c with -c in every P1-P3 occurrence
(branch congruence, preimage formula, cocycle factor, orbit
channel) while holding q, parity-word data, and size data fixed.
A statement schema S consumes the additive sign datum iff its
truth value is not sigma-invariant: S true over F and sigma(S)
false over sigma(F), or vice versa. An argument consumes the
datum iff at least one of its steps, sigma-transported, becomes
unsound (its conclusion's truth value flips while its premises'
do not). A grammar is blind iff no expressible statement
consumes the datum. (III) GRADES (defined at interpreted c
only). The port instance inventory of F is the two-sorted schema
family over the REALIZED inventory (words/chains realized by
integral F-orbits; realizability is part of each instance):
I_j (integrality): 2^{e_j} | q^{a_j} x_0 + c rho_j at generation
j; R_j (rho-positivity): rho_j > 0 once a_j >= 1. Port_d(F) :=
all instances with j <= d, where d is SEMANTIC depth
(generations of the instance inventory used, never lines of a
proof); Port_inf(F) their union. Relative to a base fragment A_F
(the arithmetic the grammar's own language carries) and the
family's committed sign-blind class data Blind_F, a
Definition-consuming schema S is PORT-BOUNDED at (A_F, d*)
(d* minimal with A_F + Blind_F + Port_{d*} entailing S),
PORT-UNBOUNDED at A_F (Port_inf entails S, no finite d does), or
BEYOND-PORT at A_F (Port_inf does not entail S); the verdict for
S is the pair (A_F, d*), fragment first. DEGENERACY (Lemma D,
structure-relative): read c as a constant symbol interpreted +1
by the structure for F and -1 by the structure for sigma(F), the
two structures sharing their arithmetic reduct; then no set B of
sentences true in both structures entails a sentence whose truth
values in the two structures differ. Hence with c symbolic, all
separating power lives in conjuncts that interpret c (port
instances; the diagram axiom), and BEYOND-PORT would be
vacuously universal -- grades are therefore defined at
interpreted c only. At interpreted c there is NO such barrier in
general: a sign-blind fragment can outright prove a c-free
arithmetic form of the datum, so SIGN-FREE is not PORT-DEPTH-0;
what attaches such a theorem to the map's own datum is exactly
one oriented atom -- the diagram axiom c = <value> -- at
generation 0, and blindness theorems, quantifying over
oriented-atom-free sentences, exclude that attachment step by
grammar, not by depth. (IV) ATTRIBUTION (atom-classified).
B-atoms (sign-blind): parity-word data, magnitudes |x| and rho,
integrality and divisibility relations. Oriented atoms: sign(x),
the fiber label c (including the diagram axiom c = <value>), and
their products (e.g. c*sign(x)). A derivation consumes the datum
WITH ATTRIBUTION iff some step reads an oriented atom.
Schema-level truth-flip under sigma is map-inequivalence:
necessary, never sufficient, for attribution. mu-invariance
(under (c, x, V) -> (-c, -x, V)) does not draw the line:
c*sign(x) is mu-invariant and oriented. No syntactic or symmetry
criterion substitutes for the atom classification. [map:
charter-form family M_{q,c}; the shared tools package fixes the
definitions]

Rendering notes:

* The family: `IsFamily q c` is `q` odd, `q ≥ 3`, `c = 1 ∨ c = -1`;
  `famMap q c` is `M_{q,c}` on `ℤ`, with the positive-integer domain
  carried as hypotheses (`0 < n`, `0 < x₀`, positive chain values).
  "On the positive integers" is `wellPosed` (with the odd step landing
  on an even value). The named instances are `charterC`, `twinC`,
  `map51`; `charterC` agrees with the corpus charter map `collatzC` on
  the positive naturals. The tools package's `c_step` (the same
  formula, `m = q`, `b = c`) is a Python reference and is not rendered.
* (I): `delta q c = -c/q` in `ℚ`; "equivalently the pair (q, c)" is the
  injectivity of `(q, c) ↦ delta q c` on the family (`datumPair`), which
  also carries "the bare sign bit c at fixed q is NOT the object" (C and
  `M_{5,+1}` share `c = +1` but not `delta`).
* (P1): a branch node is an even `z > 0` with an odd positive `u`,
  `famMap q c u = z`; "z == c (mod q)" is `z ≡ c [ZMOD q]`;
  `u = (z - c)/q` is integer division (exact), which carries the
  uniqueness; the displacement is an identity in `ℚ`.
* (P2): a backward chain is `IsBackChain` (values positive, every
  `v_{j+1}` odd, `q v_{j+1} + c = 2^{σ_j} v_j` with `σ : ℕ → ℕ`, so
  `σ_j ≥ 0`; `v_0` of either parity); `E` is `chainE`; the products run
  over `Finset.Icc 1 r`. The cleared law is in `ℤ`, the cocycle form in
  `ℚ`. "Multiplicative under chain concatenation": the concatenation
  `glueV`/`glueσ` of a chain ending at `v_r` with a chain starting at
  `w_0 = v_r` is a chain, and its cocycle is the product. "Dependent on
  the chain VALUES (not only the parity word)": for every family member
  no function of `(r, exponent word)` agrees with `P_F` on all chains --
  the parity word of a backward chain is read as its exponent word
  `(σ_0, ..., σ_{r-1})`, which fixes the forward parity word (Prop. 1
  (b)). "Side of 1 constant equal to sign(c)" is `1 < P_F ↔ c = 1` and
  `P_F < 1 ↔ c = -1`, for `r ≥ 1`.
* (P3): `x_j` is `orbit` (the `j`-th iterate of `famMap`); the parity
  word is `parityWord` (`true` = odd step); `a_j`, `e_j` are its counts
  of `true`, `false`. `rho_j` is `wordRho q (parityWord ..)`, a function
  of `q` and the word alone, so "determined by the word alone (c-free,
  q-dependent)" holds by its type; its recursion (`rho_0 = 0`, odd step
  `rho -> q rho + 2^e`, even step unchanged) is stated as a part. The
  display is in `ℚ`. "rho_j > 0 once a_j >= 1" is stated for every word
  with an odd letter (realized or not).
* Proposition 1: (a) the three weights `1/q`, `1/(q v_j)`, `2^e` are
  positive, and "c is recoverable from any single odd step" is one
  recovery identity per presentation (branch pair, chain step, orbit odd
  step). (b) "P2 and P3 are the same identity read in opposite
  directions": the forward orbit of `v_r` reaches `v_0` after `r + E`
  steps with `a = r` odd steps and `e = E` halvings, the P3 display reads
  `2^E v_0 = q^r v_r + c rho` there, and with P2 it gives
  `P_F = 1 + c rho / (q^r v_r)`. (c) "every display is exact in Z or Q"
  describes the displays, all of which are equalities here; it is not a
  separate proposition.
* (II): a statement schema is `Schema := ℕ → ℤ → Prop`, its truth value
  over `M_{q,c}`; sigma-transport replaces `c` by `-c` and holds `q` and
  every other datum inside the schema fixed, so "sigma(S) over sigma(F)"
  is `S q (-c)`. `ConsumesAt` is the card's disjunction; `Consumes` asks
  it at some family member. An argument is a list of `ArgStep`s
  (premises, conclusion); `StepUnsoundAt` is "its conclusion's truth
  value flips while its premises' do not"; a grammar is a set of
  schemas. The stated facts: `swapF` is an involution of the family
  carrying `M_{q,c}` to `M_{q,-c}`; the criterion does not depend on
  which side is called `F`; a blind grammar carries no consuming argument
  whose conclusions it expresses.
* (III) port inventory: `I_j`, `R_j` are `portI`, `portR` over the
  realized inventory (the orbit of `x₀ > 0` with its own parity word);
  `Port_d`, `Port_inf` are `portD`, `portInf`; the part states that every
  instance holds over every family map.
* (III) grades: first-order logic is Mathlib's `ModelTheory`, entailment
  is semantic consequence `⊨ᵇ`, languages and carriers live in universe
  0. A fragment `A`, the blind class data `Bl` and a grammar's encoding
  `inst j` of the generation-`j` instances are arbitrary theories;
  `PortBounded A Bl inst S d` (minimal `d`), `PortUnbounded`, `BeyondPort`
  include `A ∪ Bl` throughout. "The verdict for S is the pair (A_F, d*)"
  is rendered as well-definedness (`gradeVerdict`): exactly one grade
  holds and the bounded depth is unique.
* (III) Lemma D: the family language is `L[[Unit]]` (the reduct's
  language plus the constant `c`); the two structures are `SignExp M a`
  and `SignExp M b` on one reduct, `c` read as `a`, `b`; it is stated
  for all `a`, `b` (`+1`, `-1` is the instance). "BEYOND-PORT would be
  vacuously universal" is `degeneracy`. "Grades are therefore defined at
  interpreted c only" is a definitional stance, not a proposition.
* (III) the interpreted-c fence is rendered in a concrete c-free
  exponent-arithmetic language `expL` on `ℤ` (numerals `1`, `-1`, `3^x`
  reading the exponent `x` as a natural number, `+`, and `8 ∣ ·`, so
  `¬ 8 ∣ y` is `v2(y) <= 2`). "A c-free arithmetic form of the datum" is
  the cap `∀ N, ¬ 8 ∣ 3^N + 1` (L159's raw datum); "a sign-blind
  fragment" is `blindTheory`, every c-free sentence true in the reduct,
  with zero port instances; "can outright prove" is semantic entailment,
  as in Lemma D. "What attaches such a theorem to the map's own datum is
  exactly one oriented atom" is: the diagram axiom `c = 1` together with
  `blindTheory` entails `S_att` (`∀ N, ¬ 8 ∣ 3^N + c`), which separates
  the sign structures, while `blindTheory` alone neither proves nor
  refutes it.
* (IV): `Atom` is the card's inventory (parity-word data, `|x|`, `rho`,
  divisibility `2^k ∣ x`; `sign(x)`, the label `c`, `c * sign(x)`), with
  `Atom.Oriented` its classification and `Atom.read` the reading at
  `(c, x, V)`. A derivation is a list of `DerivStep`s with the atoms each
  reads; "consumes WITH ATTRIBUTION" is `ConsumesWithAttribution` (the
  schema consumes and some step reads an oriented atom), so the
  truth-flip is necessary by definition. "Never sufficient" is carried by
  the fence: the cap's interpreted instances flip between `c = +1` and
  `c = -1` while `blindTheory`, which contains no oriented atom, decides
  both. "mu-invariance does not draw the line" is the witness:
  `c * sign(x)` is oriented and `mu`-invariant. "No syntactic or symmetry
  criterion substitutes for the atom classification" is a methodological
  remark, rendered only through that witness.
-/
import Collatz.Core
import Mathlib.ModelTheory.Satisfiability
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Rat.Defs

namespace Collatz.L146

open FirstOrder FirstOrder.Language

/-! ### The charter-form family -/

/-- The family parameters: `q` odd, `q ≥ 3`, `c ∈ {+1, -1}`. -/
def IsFamily (q : ℕ) (c : ℤ) : Prop :=
  Odd q ∧ 3 ≤ q ∧ (c = 1 ∨ c = -1)

/-- `M_{q,c}(n) = q n + c` for odd `n`, `n / 2` for even `n` (the
intended domain is the positive integers). -/
def famMap (q : ℕ) (c : ℤ) (n : ℤ) : ℤ :=
  if n % 2 = 0 then n / 2 else q * n + c

/-- The charter map `C = M_{3,+1}`. -/
def charterC : ℤ → ℤ := famMap 3 1

/-- The twin `C^- = M_{3,-1}`. -/
def twinC : ℤ → ℤ := famMap 3 (-1)

/-- The cousin `M_{5,+1}`. -/
def map51 : ℤ → ℤ := famMap 5 1

/-- Map convention: `M_{q,c}` maps the positive integers to the positive
integers, and an odd step lands on an even value. -/
def wellPosed : Prop :=
  ∀ q c, IsFamily q c → ∀ n : ℤ, 0 < n →
    0 < famMap q c n ∧ (n % 2 = 1 → famMap q c n % 2 = 0)

/-- The named instances are family members, and the charter map `C` is
the corpus charter map `collatzC` on the positive integers. -/
def namedInstances : Prop :=
  IsFamily 3 1 ∧ IsFamily 3 (-1) ∧ IsFamily 5 1 ∧
    (∀ n : ℕ, 0 < n → charterC n = (collatzC n : ℤ)) ∧
    twinC = famMap 3 (-1) ∧ map51 = famMap 5 1

/-! ### (I) The datum -/

/-- The additive sign datum `delta_F = -c/q`. -/
def delta (q : ℕ) (c : ℤ) : ℚ :=
  -(c : ℚ) / q

/-- (I) "equivalently the pair (q, c)": on the family, `delta_F`
determines and is determined by the pair `(q, c)`. -/
def datumPair : Prop :=
  ∀ q c q' c', IsFamily q c → IsFamily q' c' →
    (delta q c = delta q' c' ↔ q = q' ∧ c = c')

/-! ### (P1) Backward-pointwise -/

/-- A branch node of `F`: an even `z` with an odd (positive) `F`-preimage
under the odd step. -/
def IsBranchNode (q : ℕ) (c : ℤ) (z : ℤ) : Prop :=
  z % 2 = 0 ∧ ∃ u : ℤ, 0 < u ∧ u % 2 = 1 ∧ famMap q c u = z

/-- (P1) The branch nodes are exactly the even `z ≡ c (mod q)`; the odd
preimage is `u = (z - c)/q` (hence unique), and `u - z/q = -c/q`. -/
def p1 : Prop :=
  ∀ q c, IsFamily q c → ∀ z : ℤ, 0 < z →
    (IsBranchNode q c z ↔ z % 2 = 0 ∧ z ≡ c [ZMOD q]) ∧
    ∀ u : ℤ, 0 < u → u % 2 = 1 → famMap q c u = z →
      u = (z - c) / q ∧ (u : ℚ) - (z : ℚ) / q = -(c : ℚ) / q

/-! ### (P2) Chain-cocycle -/

/-- A backward `F`-chain `(v_0, ..., v_r)` of positive integers with
exponents `σ_0, ..., σ_{r-1}`: every `v_{j+1}` is odd and
`q v_{j+1} + c = 2^{σ_j} v_j`. -/
def IsBackChain (q : ℕ) (c : ℤ) (r : ℕ) (v : ℕ → ℤ) (σ : ℕ → ℕ) : Prop :=
  (∀ j ≤ r, 0 < v j) ∧
    ∀ j < r, v (j + 1) % 2 = 1 ∧ (q : ℤ) * v (j + 1) + c = 2 ^ σ j * v j

/-- `E = σ_0 + ... + σ_{r-1}`. -/
def chainE (r : ℕ) (σ : ℕ → ℕ) : ℕ :=
  ∑ j ∈ Finset.range r, σ j

/-- The correction cocycle `P_F = prod_{j=1..r} (1 + c/(q v_j))`. -/
def cocycle (q : ℕ) (c : ℤ) (r : ℕ) (v : ℕ → ℤ) : ℚ :=
  ∏ j ∈ Finset.Icc 1 r, (1 + (c : ℚ) / ((q : ℚ) * v j))

/-- The concatenation of a chain `(v_0, ..., v_r)` with a chain
`(w_0, ..., w_s)` starting at `w_0 = v_r`: values. -/
def glueV (r : ℕ) (v w : ℕ → ℤ) (j : ℕ) : ℤ :=
  if j ≤ r then v j else w (j - r)

/-- The concatenation's exponents. -/
def glueσ (r : ℕ) (σ τ : ℕ → ℕ) (j : ℕ) : ℕ :=
  if j < r then σ j else τ (j - r)

/-- (P2) The cleared law, the cocycle form, multiplicativity under
concatenation, value-dependence, and the side of 1. -/
def p2 : Prop :=
  -- the exact cleared law
  (∀ q c, IsFamily q c → ∀ r v σ, 1 ≤ r → IsBackChain q c r v σ →
    (q : ℤ) ^ r * v r * ∏ j ∈ Finset.Icc 1 r, ((q : ℤ) * v j + c)
      = 2 ^ chainE r σ * v 0 * ∏ j ∈ Finset.Icc 1 r, ((q : ℤ) * v j)) ∧
  -- equivalently `q^r v_r P_F = 2^E v_0`
  (∀ q c, IsFamily q c → ∀ r v σ, 1 ≤ r → IsBackChain q c r v σ →
    (q : ℚ) ^ r * v r * cocycle q c r v = 2 ^ chainE r σ * v 0) ∧
  -- multiplicative under chain concatenation
  (∀ q c, IsFamily q c → ∀ r s v w σ τ, IsBackChain q c r v σ →
    IsBackChain q c s w τ → w 0 = v r →
    IsBackChain q c (r + s) (glueV r v w) (glueσ r σ τ) ∧
      cocycle q c (r + s) (glueV r v w) = cocycle q c r v * cocycle q c s w) ∧
  -- dependent on the chain values, not only the exponent word
  (∀ q c, IsFamily q c →
    ¬ ∃ f : ℕ → List ℕ → ℚ, ∀ r v σ, 1 ≤ r → IsBackChain q c r v σ →
      cocycle q c r v = f r ((List.range r).map σ)) ∧
  -- side of 1 constant equal to sign(c)
  (∀ q c, IsFamily q c → ∀ r v σ, 1 ≤ r → IsBackChain q c r v σ →
    (1 < cocycle q c r v ↔ c = 1) ∧ (cocycle q c r v < 1 ↔ c = -1))

/-! ### (P3) Orbit-affine -/

/-- The forward `F`-orbit `x_j = F^j(x_0)`. -/
def orbit (q : ℕ) (c : ℤ) (x₀ : ℤ) (j : ℕ) : ℤ :=
  (famMap q c)^[j] x₀

/-- The length-`j` parity word of the orbit (`true` = odd step). -/
def parityWord (q : ℕ) (c : ℤ) (x₀ : ℤ) (j : ℕ) : List Bool :=
  (List.range j).map fun i => decide (orbit q c x₀ i % 2 = 1)

/-- One letter of the channel recursion on the pair `(e, rho)`: an odd
step sends `rho -> q rho + 2^e`, an even step sends `e -> e + 1`. -/
def rhoStep (q : ℕ) (p : ℕ × ℕ) (b : Bool) : ℕ × ℕ :=
  if b then (p.1, q * p.2 + 2 ^ p.1) else (p.1 + 1, p.2)

/-- The additive channel magnitude `rho` of a parity word: a function of
`q` and the word alone (no `c`, no `x_0`). -/
def wordRho (q : ℕ) (w : List Bool) : ℕ :=
  (w.foldl (rhoStep q) (0, 0)).2

/-- (P3) The recursion, the orbit-affine display, and positivity. -/
def p3 : Prop :=
  -- rho_0 = 0, odd step rho -> q rho + 2^e, even step rho unchanged
  (∀ q : ℕ, wordRho q [] = 0 ∧ ∀ w : List Bool,
    wordRho q (w ++ [true]) = q * wordRho q w + 2 ^ w.count false ∧
      wordRho q (w ++ [false]) = wordRho q w) ∧
  -- x_j = (q^{a_j} x_0 + c rho_j) / 2^{e_j}
  (∀ q c, IsFamily q c → ∀ x₀ : ℤ, 0 < x₀ → ∀ j : ℕ,
    (orbit q c x₀ j : ℚ)
      = ((q : ℚ) ^ (parityWord q c x₀ j).count true * x₀
          + c * wordRho q (parityWord q c x₀ j))
        / 2 ^ (parityWord q c x₀ j).count false) ∧
  -- rho_j > 0 once a_j >= 1
  (∀ q c, IsFamily q c → ∀ w : List Bool, 1 ≤ w.count true → 0 < wordRho q w)

/-! ### Proposition 1 -/

/-- Proposition 1: positive weights, one-step recovery of `c` in each
presentation, and P2 = P3 read in opposite directions. -/
def prop1 : Prop :=
  -- (a) the weights 1/q, 1/(q v_j), 2^e are positive
  (∀ q c, IsFamily q c →
    0 < (1 : ℚ) / q ∧ (∀ v : ℤ, 0 < v → 0 < (1 : ℚ) / (q * v)) ∧
      ∀ e : ℕ, 0 < (2 : ℤ) ^ e) ∧
  -- (a) c is recoverable from one odd step: P1
  (∀ q c, IsFamily q c → ∀ z u : ℤ, 0 < u → u % 2 = 1 → famMap q c u = z →
    c = z - q * u) ∧
  -- (a) ... P2
  (∀ q c, IsFamily q c → ∀ r v σ, IsBackChain q c r v σ → ∀ j < r,
    c = 2 ^ σ j * v j - q * v (j + 1)) ∧
  -- (a) ... P3
  (∀ q c, IsFamily q c → ∀ x₀ : ℤ, ∀ j : ℕ, orbit q c x₀ j % 2 = 1 →
    c = orbit q c x₀ (j + 1) - q * orbit q c x₀ j) ∧
  -- (b) the forward orbit of v_r retraces the chain: 2^E v_0 = q^r v_r + c rho
  (∀ q c, IsFamily q c → ∀ r v σ, 1 ≤ r → IsBackChain q c r v σ →
    orbit q c (v r) (r + chainE r σ) = v 0 ∧
      (parityWord q c (v r) (r + chainE r σ)).count true = r ∧
      (parityWord q c (v r) (r + chainE r σ)).count false = chainE r σ ∧
      (2 : ℤ) ^ chainE r σ * v 0
        = q ^ r * v r + c * wordRho q (parityWord q c (v r) (r + chainE r σ)) ∧
      cocycle q c r v
        = 1 + (c : ℚ) * wordRho q (parityWord q c (v r) (r + chainE r σ))
            / ((q : ℚ) ^ r * v r))

/-! ### (II) The consumption criterion -/

/-- The involution `sigma : M_{q,c} <-> M_{q,-c}` on family parameters. -/
def swapF (F : ℕ × ℤ) : ℕ × ℤ :=
  (F.1, -F.2)

/-- A statement schema: its truth value read over `M_{q,c}`, for every
parameter pair (the `c`-occurrences are the second argument; `q` and the
schema's other data are held fixed by the transport). -/
def Schema : Type :=
  ℕ → ℤ → Prop

/-- `S` consumes the datum at `F = M_{q,c}`: `S` true over `F` and its
transport false over `sigma(F)`, or vice versa. -/
def ConsumesAt (S : Schema) (q : ℕ) (c : ℤ) : Prop :=
  (S q c ∧ ¬ S q (-c)) ∨ (¬ S q c ∧ S q (-c))

/-- `S` consumes the additive sign datum (somewhere on the family). -/
def Consumes (S : Schema) : Prop :=
  ∃ q c, IsFamily q c ∧ ConsumesAt S q c

/-- One step of an argument: premises and conclusion. -/
structure ArgStep where
  premises : List Schema
  conclusion : Schema

/-- A step, `sigma`-transported at `F`, becomes unsound: its conclusion's
truth value flips while its premises' do not. -/
def StepUnsoundAt (s : ArgStep) (q : ℕ) (c : ℤ) : Prop :=
  (∀ p ∈ s.premises, ¬ ConsumesAt p q c) ∧ ConsumesAt s.conclusion q c

/-- An argument consumes the datum iff one of its steps becomes unsound. -/
def ArgConsumes (A : List ArgStep) : Prop :=
  ∃ q c, IsFamily q c ∧ ∃ s ∈ A, StepUnsoundAt s q c

/-- A grammar (a set of expressible schemas) is blind iff no expressible
statement consumes the datum. -/
def GrammarBlind (G : Set Schema) : Prop :=
  ∀ S ∈ G, ¬ Consumes S

/-- (II) `sigma` is an involution of the family carrying `M_{q,c}` to
`M_{q,-c}`; the criterion does not depend on which side is called `F`; a
blind grammar carries no consuming argument. -/
def criterion : Prop :=
  (∀ F, swapF (swapF F) = F) ∧
  (∀ q c, IsFamily q c → IsFamily (swapF (q, c)).1 (swapF (q, c)).2) ∧
  (∀ q c, famMap (swapF (q, c)).1 (swapF (q, c)).2 = famMap q (-c)) ∧
  (∀ (S : Schema) q c, ConsumesAt S q c ↔ ConsumesAt S q (-c)) ∧
  (∀ (s : ArgStep) q c, StepUnsoundAt s q c ↔ StepUnsoundAt s q (-c)) ∧
  (∀ G, GrammarBlind G → ∀ A : List ArgStep, (∀ s ∈ A, s.conclusion ∈ G) →
    ¬ ArgConsumes A)

/-! ### (III) Grades: the port instance inventory -/

/-- `I_j` (integrality) at the realized orbit of `x_0`, generation `j`:
`2^{e_j} | q^{a_j} x_0 + c rho_j`. -/
def portI (q : ℕ) (c : ℤ) (x₀ : ℤ) (j : ℕ) : Prop :=
  (2 : ℤ) ^ (parityWord q c x₀ j).count false ∣
    (q : ℤ) ^ (parityWord q c x₀ j).count true * x₀
      + c * wordRho q (parityWord q c x₀ j)

/-- `R_j` (rho-positivity): `rho_j > 0` once `a_j >= 1`. -/
def portR (q : ℕ) (c : ℤ) (x₀ : ℤ) (j : ℕ) : Prop :=
  1 ≤ (parityWord q c x₀ j).count true → 0 < wordRho q (parityWord q c x₀ j)

/-- `Port_d(F)`: all instances with `j <= d` over the realized inventory. -/
def portD (q : ℕ) (c : ℤ) (d : ℕ) : Prop :=
  ∀ x₀ : ℤ, 0 < x₀ → ∀ j ≤ d, portI q c x₀ j ∧ portR q c x₀ j

/-- `Port_inf(F)`: their union. -/
def portInf (q : ℕ) (c : ℤ) : Prop :=
  ∀ d, portD q c d

/-- (III) The port instance inventory holds over every family map. -/
def portInventory : Prop :=
  ∀ q c, IsFamily q c → portInf q c

/-! ### (III) Grades: verdicts relative to a fragment -/

/-- The generation-`≤ d` port sentences of a grammar's encoding
`inst j` of the generation-`j` instances. -/
def portUpTo {L : Language.{0, 0}} (inst : ℕ → L.Theory) (d : ℕ) : L.Theory :=
  {φ | ∃ j ≤ d, φ ∈ inst j}

/-- All port sentences (`Port_inf`). -/
def portAll {L : Language.{0, 0}} (inst : ℕ → L.Theory) : L.Theory :=
  {φ | ∃ j, φ ∈ inst j}

/-- PORT-BOUNDED at `(A_F, d*)`: `d*` minimal with
`A_F + Blind_F + Port_{d*}` entailing `S`. -/
def PortBounded {L : Language.{0, 0}} (A Bl : L.Theory) (inst : ℕ → L.Theory)
    (S : L.Sentence) (d : ℕ) : Prop :=
  (A ∪ Bl ∪ portUpTo inst d) ⊨ᵇ S ∧ ∀ d' < d, ¬ (A ∪ Bl ∪ portUpTo inst d') ⊨ᵇ S

/-- PORT-UNBOUNDED at `A_F`: `Port_inf` entails `S`, no finite `d` does. -/
def PortUnbounded {L : Language.{0, 0}} (A Bl : L.Theory) (inst : ℕ → L.Theory)
    (S : L.Sentence) : Prop :=
  (A ∪ Bl ∪ portAll inst) ⊨ᵇ S ∧ ∀ d, ¬ (A ∪ Bl ∪ portUpTo inst d) ⊨ᵇ S

/-- BEYOND-PORT at `A_F`: `Port_inf` does not entail `S`. -/
def BeyondPort {L : Language.{0, 0}} (A Bl : L.Theory) (inst : ℕ → L.Theory)
    (S : L.Sentence) : Prop :=
  ¬ (A ∪ Bl ∪ portAll inst) ⊨ᵇ S

/-- (III) The verdict is well defined: exactly one of the three grades
holds, and the depth `d*` of a port-bounded verdict is unique. -/
def gradeVerdict : Prop :=
  ∀ (L : Language.{0, 0}) (A Bl : L.Theory) (inst : ℕ → L.Theory) (S : L.Sentence),
    ((∃ d, PortBounded A Bl inst S d) ∨ PortUnbounded A Bl inst S ∨
        BeyondPort A Bl inst S) ∧
      (∀ d d', PortBounded A Bl inst S d → PortBounded A Bl inst S d' → d = d') ∧
      (∀ d, PortBounded A Bl inst S d → ¬ PortUnbounded A Bl inst S ∧
        ¬ BeyondPort A Bl inst S) ∧
      (PortUnbounded A Bl inst S → ¬ BeyondPort A Bl inst S)

/-! ### (III) Lemma D: the two sign structures -/

/-- The carrier `M` of an arithmetic reduct, expanded by the constant
symbol `c` interpreted as `a` (a type synonym, so the two expansions of
one reduct are distinct structures). -/
def SignExp (M : Type) (_a : M) : Type :=
  M

/-- The shared arithmetic reduct. -/
instance signExpReductL146 {L : Language.{0, 0}} {M : Type} [L.Structure M] (a : M) :
    L.Structure (SignExp M a) :=
  inferInstanceAs (L.Structure M)

/-- The constant symbol `c` read as `a`. -/
instance signExpConstL146 {M : Type} (a : M) : (constantsOn Unit).Structure (SignExp M a) :=
  constantsOn.structure fun _ => a

instance signExpNonemptyL146 {M : Type} (a : M) : Nonempty (SignExp M a) :=
  ⟨a⟩

/-- Lemma D: in the family language `L[[Unit]]` (the reduct's language
plus the constant `c`), no theory true in both sign structures entails,
or refutes, a sentence whose truth values in the two differ. -/
def lemmaD : Prop :=
  ∀ (L : Language.{0, 0}) (M : Type) [L.Structure M] (a b : M)
    (B : L[[Unit]].Theory) (S : L[[Unit]].Sentence),
    SignExp M a ⊨ B → SignExp M b ⊨ B → (SignExp M a ⊨ S ↔ ¬ SignExp M b ⊨ S) →
      ¬ B ⊨ᵇ S ∧ ¬ B ⊨ᵇ ∼S

/-- Hence with `c` symbolic, BEYOND-PORT is vacuously universal: if the
fragment, the blind data and the whole port hold in both sign structures,
every sentence separating them is beyond-port. -/
def degeneracy : Prop :=
  ∀ (L : Language.{0, 0}) (M : Type) [L.Structure M] (a b : M)
    (A Bl : L[[Unit]].Theory) (inst : ℕ → L[[Unit]].Theory) (S : L[[Unit]].Sentence),
    SignExp M a ⊨ A ∪ Bl ∪ portAll inst → SignExp M b ⊨ A ∪ Bl ∪ portAll inst →
      (SignExp M a ⊨ S ↔ ¬ SignExp M b ⊨ S) → BeyondPort A Bl inst S

/-! ### (III) The interpreted-c fence, in exponent arithmetic -/

/-- Function symbols of a small exponent-arithmetic language: the
numerals `1`, `-1`, the base-3 exponential, and addition. -/
inductive ExpFun : ℕ → Type
  | one : ExpFun 0
  | mone : ExpFun 0
  | pow3 : ExpFun 1
  | add : ExpFun 2

/-- The relation symbol `8 | x` (so `¬ 8 | x` is `v2(x) <= 2`). -/
inductive ExpRel : ℕ → Type
  | div8 : ExpRel 1

/-- The exponent-arithmetic language (c-free). -/
abbrev expL : Language.{0, 0} :=
  ⟨ExpFun, ExpRel⟩

/-- Interpretation of the function symbols in `ℤ` (`3^x` reads the
exponent `x` as a natural number). -/
def expFunMap : ∀ {n : ℕ}, ExpFun n → (Fin n → ℤ) → ℤ
  | _, .one, _ => 1
  | _, .mone, _ => -1
  | _, .pow3, x => 3 ^ (x 0).toNat
  | _, .add, x => x 0 + x 1

/-- Interpretation of `8 | x` in `ℤ`. -/
def expRelMap : ∀ {n : ℕ}, ExpRel n → (Fin n → ℤ) → Prop
  | _, .div8, x => 8 ∣ x 0

/-- The arithmetic reduct `ℤ`. -/
instance expStructureL146 : expL.Structure ℤ where
  funMap := expFunMap
  RelMap := expRelMap

/-- The c-free cap `∀ N, ¬ 8 | 3^N + k` at a numeral `k`; at `k = 1`
it is the raw datum `v2(3^N + 1) <= 2` for all `N`. -/
def capL (k : ExpFun 0) : expL.Sentence :=
  BoundedFormula.all (BoundedFormula.not (Relations.boundedFormula₁ ExpRel.div8
    (Functions.apply₂ ExpFun.add (Functions.apply₁ ExpFun.pow3 (Term.var (Sum.inr 0)))
      (Constants.term k))))

/-- The attached schema `S_att`: `∀ N, ¬ 8 | 3^N + c`, `c` the constant
symbol. -/
def sAtt : expL[[Unit]].Sentence :=
  BoundedFormula.all (BoundedFormula.not (Relations.boundedFormula₁
    ((expL.lhomWithConstants Unit).onRelation ExpRel.div8)
    (Functions.apply₂ ((expL.lhomWithConstants Unit).onFunction ExpFun.add)
      (Functions.apply₁ ((expL.lhomWithConstants Unit).onFunction ExpFun.pow3)
        (Term.var (Sum.inr 0)))
      (Constants.term (expL.con ())))))

/-- The diagram axiom `c = 1`, an oriented atom. -/
def diagramPlus : expL[[Unit]].Sentence :=
  Term.equal (Constants.term (expL.con ()))
    (Constants.term ((expL.lhomWithConstants Unit).onFunction ExpFun.one))

/-- The sign-blind fragment: every c-free sentence true in the arithmetic
reduct, read in the family language. -/
def blindTheory : expL[[Unit]].Theory :=
  (expL.lhomWithConstants Unit).onTheory (expL.completeTheory ℤ)

/-- (III) The interpreted-c fence: the sign-blind fragment proves the
c-free raw datum and decides both interpreted instances of the cap
(true at `+1`, false at `-1`) with zero port instances and no oriented
atom; the attached schema `S_att` separates the two sign structures; the
one oriented atom `c = 1` attaches the c-free theorem to `S_att`; the
sign-blind fragment alone neither proves nor refutes `S_att`. -/
def fence : Prop :=
  blindTheory ⊨ᵇ (expL.lhomWithConstants Unit).onSentence (capL ExpFun.one) ∧
  blindTheory ⊨ᵇ ∼((expL.lhomWithConstants Unit).onSentence (capL ExpFun.mone)) ∧
  (SignExp ℤ 1 ⊨ sAtt ∧ ¬ SignExp ℤ (-1) ⊨ sAtt) ∧
  (blindTheory ∪ {diagramPlus}) ⊨ᵇ sAtt ∧
  (¬ blindTheory ⊨ᵇ sAtt ∧ ¬ blindTheory ⊨ᵇ ∼sAtt)

/-! ### (IV) Attribution -/

/-- The atom inventory: B-atoms (parity-word data, magnitudes `|x|` and
`rho`, divisibility relations) and oriented atoms (`sign(x)`, the fiber
label `c`, the product `c * sign(x)`). -/
inductive Atom
  | parityWord
  | magX
  | rhoMag
  | divides (k : ℕ)
  | signX
  | label
  | labelSignX

/-- The oriented atoms. -/
def Atom.Oriented : Atom → Prop
  | .signX => True
  | .label => True
  | .labelSignX => True
  | _ => False

/-- The reading of an atom at `(c, x, V)` (value or parity word). -/
def Atom.read (q : ℕ) : Atom → ℤ × ℤ × List Bool → ℤ ⊕ List Bool
  | .parityWord, (_, _, V) => Sum.inr V
  | .magX, (_, x, _) => Sum.inl |x|
  | .rhoMag, (_, _, V) => Sum.inl (wordRho q V)
  | .divides k, (_, x, _) => Sum.inl (if (2 : ℤ) ^ k ∣ x then 1 else 0)
  | .signX, (_, x, _) => Sum.inl (Int.sign x)
  | .label, (c, _, _) => Sum.inl c
  | .labelSignX, (c, x, _) => Sum.inl (c * Int.sign x)

/-- `mu`-invariance under `(c, x, V) -> (-c, -x, V)`. -/
def Atom.MuInvariant (q : ℕ) (a : Atom) : Prop :=
  ∀ c x : ℤ, ∀ V : List Bool, a.read q (-c, -x, V) = a.read q (c, x, V)

/-- One derivation step and the atoms it reads. -/
structure DerivStep where
  reads : List Atom

/-- A derivation of `S` consumes the datum WITH ATTRIBUTION: `S` consumes
and some step reads an oriented atom. -/
def ConsumesWithAttribution (S : Schema) (D : List DerivStep) : Prop :=
  Consumes S ∧ ∃ st ∈ D, ∃ a ∈ st.reads, a.Oriented

/-- (IV) Truth-flip is necessary for attribution; `mu`-invariance does
not draw the line: `c * sign(x)` is `mu`-invariant and oriented. -/
def attribution : Prop :=
  (∀ S D, ConsumesWithAttribution S D → Consumes S) ∧
  (∀ q, Atom.labelSignX.Oriented ∧ Atom.labelSignX.MuInvariant q)

/-- The full claim. -/
def statement : Prop :=
  wellPosed ∧ namedInstances ∧ datumPair ∧ p1 ∧ p2 ∧ p3 ∧ prop1 ∧ criterion ∧
    portInventory ∧ gradeVerdict ∧ lemmaD ∧ degeneracy ∧ fence ∧ attribution

end Collatz.L146
