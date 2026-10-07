---
name: theory/wall/sign_datum/L154_signed_term_stress_test
desc: |
  L154 (stress-test verdict): the candidate "the signed additive
  term is the +1-consuming input every certificate family is
  missing" is REFUTED in the universal reading -- the
  cycle-exclusion family already reads every channel of the term
  (sign, Archimedean magnitude, integrality) and stays blocked --
  and survives family-typed only as a closure-coupled one-bit
  selector. What is missing is an input TYPE (m-aware margin
  floors), not a datum. Proved verdict; four instance legs as
  scope.
tags: []
sources: []
id: L154
statement: |
  Map convention: the shortcut-form sign family T_eps(x) =
  (3x + eps)/2 for odd x, x/2 for even x, eps in {+1, -1} (the
  shared tools package fixes the definitions; at charter grade the
  odd backward step from branch node z carries the exact additive
  correction z/3 - eps/3, the L105 face data). THE CANDIDATE under
  stress: "this signed additive term is the +1-consuming input
  every certificate family is missing." THE TERM'S EXACT CONTENT
  (what an argument would have to read): along any T_eps-orbit,
  2^j x_j = 3^{a_j} x_0 + eps rho_j for all j, where a_j counts odd
  steps and rho_j is the word function rho_0 = 0, rho_{j+1} =
  3 rho_j + 2^j at odd steps (else unchanged) -- a_j and rho_j
  IDENTICAL for both signs; per maximal circuit 2^{k+e} z' =
  3^k z + eps (3^k - 2^k); at closure x_0 (2^n - 3^k) = eps rho_n
  with rho_n > 0, hence the closure sign law sign(x_0)
  sign(2^n - 3^k) = eps. So the term is ONE global unit eps
  multiplying a word-entailed magnitude, first readable at
  closure. VERDICT (proved on the four instance legs below):
  REFUTED in the universal reading. The refuting instance is the
  cycle-exclusion family (the quantified-residual-window chain,
  L116 context): it ALREADY READS the term in full, channel by
  channel -- (i) Archimedean magnitude: around any T_eps-cycle
  with n steps and k odd members y_i, the margin identity
  2^n PROD_i (3 y_i) = 3^k PROD_i (3 y_i + eps) holds exactly,
  i.e. the term's entire Archimedean footprint is the correction
  product PROD (1 + eps/(3 y_i)) = 2^n/3^k, the same quantity the
  family's own step already consumes (Lambda < K/(3 x_min),
  L3-grade), and the best term-only lower face equals the upper
  face's expression at the family's own floor -- the term can
  never cross that step; (ii) sign: Lambda > 0 iff eps = +1 on
  positive cycles = rho-positivity = 2^n > 3^k, already consumed
  (L2 context); (iii) integrality: the term's only unconditional
  floor, Lambda >= ln(1 + 3^{-K}), is certified strictly below the
  printed transcendence-grade floor C K^{-13.3} (C =
  e^{-13.3 * 0.46057}) for EVERY K >= 54, with the crossover
  pinned at K = 53/54 by two-sided exact enclosures, and is
  vacuous against the family's flat crossing at every
  (K >= 1, m >= 1, R >= 1); the K < 54 range is void against the
  m-free cycle floors (K > 7.2e10 printed; L4 context);
  (iv) closure integrality (D | rho composed with the size window)
  reproduces the window that produced it -- self-referentially
  vacuous. The family reads the term in full and REMAINS BLOCKED:
  what it lacks is an m-aware margin lower bound (Lambda >
  eta^{-K/m} grade), an input the term cannot supply through any
  admissible channel. FAMILY-TYPED SURVIVAL (the other three
  legs): the candidate survives in a strictly narrower form at the
  sub-closure formalisms, each of which provably CANNOT read the
  term at all -- (1) parity-word cylinder systems (L118 context):
  the cylinder collapse is eps-UNIFORM (for both signs the
  class-to-word map Z/2^N -> {0,1}^N is a bijection and the joint
  local system is exactly the parity-word cylinder, one class mod
  2^{n(w)}), the value recursion is eps-covariant with SHARED rho,
  so no word-data function computes eps and adjoining the term
  changes no local entailment; (2) mod-p congruence frames (L85
  context): adjoining eps is CONSERVATIVE -- it acts as the unit
  substitution t -> eps t, an internal symmetry of the frame's
  unit quantifier; the k = 2 spike condition is the UNFLIPPED
  congruence 2^g == -3 (mod p) for both signs (internal staircase
  signs never flip; only the global unit does), the naive flipped
  criterion 2^g == +3 is genuinely different (separators exist
  both directions; the +3-only separators below 200 are exactly
  23, 47, 71, 167, 191), and the parity dichotomy holds verbatim
  both signs; (3) window-lattice hunts (L125 context): the term is
  NOT a mod-D datum (eps is constant across the hunt box; the
  objective reads only the shared word function rho(u), already a
  lattice coordinate), so the term-conditioned prediction is
  floor-tracking with no concentration -- confirmed on the
  committed exact data: all 42 MITM window optima at rungs
  (k, n) = (971, 1539) and (15601, 24727) have closeness_den =
  2^n - 3^k exactly, the exact-hit stratum is EMPTY, and the
  ratio-to-floor band is [2.0e-3, 1.16], inside [1e-3, 1e2]
  (best-of-W dips only). THE SURVIVING RESIDUAL: the term is a
  closure-coupled one-bit SELECTOR -- eps, readable exactly once
  (at closure/positivity), deciding which side of the 2^n = 3^k
  line an argument must price, with the pricing done by the
  verified floor's mechanism -- necessary bookkeeping,
  genuinely inexpressible below closure, but not an engine:
  consuming it moves no margin, kills no tower, certifies no
  counting exponent beyond format. WHAT IS MISSING IS AN INPUT
  TYPE, NOT A DATUM: by elimination across the four legs, the wall
  is the absence of m-aware margin floors (lower bounds of
  transcendence grade, independent of the correction product), not
  a missed word/congruence/window datum. CALIBRATION (certified):
  the in-format delta of the windowed engine grade over the
  one-step ceiling is 7/16 - log2(1307500/10^6) in
  (0.0506, 0.0507), by integer-power inequalities; the engine
  floor log2(1307498/10^6) carries the same bracket (floor and
  ceiling agree to all four printed digits); 2^{27/64} and
  2^{7/16} both exceed 1307500/10^6 with 7/16 = 28/64 > 27/64, so
  the windowed grade clears exactly the grade the one-step format
  cannot certify (L103 context). The once-announced "~0.17 sign
  contribution" is NOT this quantity and does not reproduce from
  these endpoints (gap factor ~3.4): it measures the
  different-baseline gap between the C1 = 0 windowed control grade
  (L160) and the windowed grade, certified as the two-sided bracket
  [0.1597, 0.1708] (L175's leg, with the windowed engine itself at
  L130) -- two baselines, both certified, no discrepancy. [map:
  shortcut-form sign family T_eps; the shared tools package fixes
  the definitions]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T21:10:00Z
updated: 2026-10-07T20:11:58Z
---

# theory/wall/sign_datum/L154_signed_term_stress_test

[[theory/wall/sign_datum/_index|..]]

[[theory/wall/sign_datum/L154_signed_term_stress_test/_proof|_proof]]: Proof of L154 (stress-test verdict): the covariance invariant
and closure sign law; the three unreadability legs (cylinder
collapse eps-uniform, congruence conservativity, window-lattice
floor-tracking); the absorption theorem at the cycle-exclusion
family (margin identity, sign, integrality crossover, closure
self-vacuity) -- the refuting instance; the assembled verdict
(missing input TYPE, not datum); the certified calibration.

[[theory/wall/sign_datum/L154_signed_term_stress_test/evidence/_index|evidence/]]: Machine evidence for L154 (exact integer/rational arithmetic,
exit 0 = green; --quick ~1 s, full ~9 s, 32 checks): covariance
and the k = 2 numerator; cycle inventory with closure law and
margin identity (full: |x_0| <= 200000 both signs); the
congruence-leg dichotomy, separators, and p = 7; the
integrality-floor crossover at K = 53/54 with the closed
dominance chain and vacuity grid; floor-tracking on the pinned
window data (assets/, 42 MITM windows); the calibration
brackets.

***

**Significance.** The wall program's stress-test verdict: the most
natural "missing +1 input" candidate -- the signed additive term
itself, the exact per-step correction that distinguishes 3n + 1
from 3n - 1 -- is put through four committed formalisms and fails
the universal reading. The one family whose blocking question lives
where the term is readable already consumes every channel of it and
stays blocked; every formalism operating below closure provably
cannot read it at all. A datum that is either already-consumed or
unreadable, family by family, is not the missing input. The
positive content is sharper than the refutation: the term's entire
irreducible residue is one bit (eps) read exactly once (at
closure), and what certificate families actually lack is an input
TYPE -- m-aware margin lower bounds of transcendence grade -- that
no amount of word, congruence, window, or signed-term bookkeeping
supplies. The verdict page also fixes a reusable kill-test: any
future "missing input" candidate must exhibit a channel whose
Archimedean content is NOT a function of the correction product
2^n/3^k, else the absorption argument applies verbatim. The
sign-datum theory of [[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]
names what consuming the +1 means; this page proves where that
consumption CANNOT come from.

**Conventions.** T_eps is the shortcut-form sign family (odd x to
(3x + eps)/2, even x to x/2) on the integers; eps = +1 is the
shortcut map T of the charter family, eps = -1 its 3n - 1 mirror
(the shared `tools` package fixes the definitions). Words, a_j,
rho_j are the map-independent word functions of the statement;
cycles are T_eps-cycles with n steps, k odd members, margin
Lambda = n ln 2 - k ln 3; D = 2^n - 3^k. The four instance
formalisms and the pricing/floor rows are other areas' claims,
cited throughout as bare ids (L118, L85, L116, L125; L105, L103,
L2, L3, L4, L119, L130, L175), and the verified floor (the
computationally verified range of starts) is a consumed record
with no claim card here: this page consumed them as search
targets and proves its own analyses over them.

**The candidate and the invariant.** The candidate arose from the
exact odd-step face data (L105): the charter-grade backward step
carries the exact correction z/3 - eps/3, while counting-format
class engines carry only a sign-free multiplicative 2/3 with
additive slack. "Reading the term" is made exact by the orbit
covariance in the statement: the term's entire content is the
global unit eps times the word-entailed magnitude rho, first
constrained at closure, where the sign law couples eps to the side
of the 2^n = 3^k line.

**The four legs.** Instance 1 (cylinders): survives -- the term is
not word data (the word layer is eps-blind at every scale,
including realizable profile shapes) and not new local input (the
joint system carries it explicitly and still collapses to the bare
cylinder); its first reading constraint is closure coupled to the
size window. Instance 2 (congruence frames): survives -- adjoining
eps is conservative at the mod-p layer, the spike congruence is
unflipped, and the frame erases the term even when handed it.
Instance 3 (the cycle-exclusion family): REFUTED-for-family, the
verdict's crux -- full absorption, channel by channel, against the
family's own consumption inventory, detailed in
[_proof.md](_proof.md); the family stays blocked for want of an
m-aware margin floor the term cannot supply. Instance 4
(window-lattice hunts): survives -- the term-conditioned
prediction is floor-tracking, and the committed exact data
confirms it (42 windows, empty exact-hit stratum, ratio band
[2.0e-3, 1.16]).

**The selector, not an engine.** The surviving family-typed form:
eps is a SELECTOR bit -- it decides which side of the 2^n = 3^k
line an argument must price, and the pricing itself is the
verified floor's mechanism (at an exact hit x_0 = rho/D, the hit is
live only above the verified floor). Necessary bookkeeping
for any endgame, genuinely new input to sub-closure formalisms
(they cannot express it) -- but consuming it moves no margin. Where
the term does buy format constants is the counting side: the
certified in-format delta (0.0506, 0.0507) of the windowed engine
grade over the one-step ceiling.

**Calibration, both baselines.** The in-format delta is certified
(0.0506, 0.0507) by integer-power inequalities (this page's
evidence re-certifies it end to end, including the grade
separations). The once-announced "~0.17" is a different quantity:
the additive-budget price (B) = gamma(C1=0) - gamma_w, the gap
between the C1 = 0 windowed control grade (additive channel
switched off, L160) and the windowed engine grade, certified
[0.1597, 0.1708] on L175's leg (the windowed engine is L130). The
two figures measure different baselines and both are certified;
there is no discrepancy and nothing left to reconcile.

**Scope.** The verdict is proved relative to its four instance legs: the
universal refutation is the absorption theorem at the cycle-exclusion family
plus the three unreadability theorems at the sub-closure formalisms -- refuting
the candidate as "what EVERY certificate family is missing" requires exactly the
refuting instance, and the four legs jointly cover the committed word-data
surfaces (cylinders, congruences, residual windows, window lattices). The page
asserts no verdict about formalisms outside those surfaces; the genuinely open
input families after the test are the
[[research/wall/sign_datum/signed_term_stress_test_l154/doors/open_input_families/_index|open_input_families]]
door. What would refute this page: a channel of the term whose Archimedean
content is not a function of the correction product (would break the absorption
identity -- machine-swept on the full cycle inventory both signs); a derivation
of an m-aware margin floor FROM the term through an admissible channel; or an
arithmetic failure in the certified enclosures (integer certificates,
machine-checked).

**Area frame.** [[theory/wall/_index|The wall chapter names the signed
additive term of the size law among its sharpest candidates for
what a +1-consuming argument must read; this claim is the stress
test that prices the candidate — refuted in the universal reading,
surviving family-typed as the closure-coupled selector bit, with
the chapter's squeeze frame sharpened to a typed gap (m-aware
margin floors), not a missed datum]].

**Standing.** Proved as a verdict theorem over the four legs (see
[_proof.md](_proof.md)); the refuting instance is the absorption at the
cycle-exclusion family; the survivals are structure theorems in the instance
formalisms' own languages. Machine evidence green in quick and full modes (exact
arithmetic throughout: the covariance and closure sign law on the full
small-cycle inventory both signs, the margin identity, the conservativity and
separator facts of the congruence leg, the integrality-floor crossover
enclosures and flat-crossing vacuity, the floor-tracking verification on the
pinned window data, and the calibration brackets). Recorded by its author
(tier 0). This card describes an adversarial review that failed to refute after
a genuine attempt. One leg enumerated every T_eps cycle independently with LOUD
cap semantics (an unresolved start aborts the sweep rather than being silently
skipped), both eps and both signs to |x0| <= 400000 -- twice the evidence
bound -- pinning the inventory {1} / {1, 5, 17} / {-1, -5, -17} / {-1} with the
closure law, sign law, margin identity, and step-by-step covariance exact on
every cycle, the mirror transport x -> -x cycle-by-cycle with identical (n, k,
odd positions) hence identical words, and two planted mutants (the eps flip in
the margin product; the rho-recursion flip at eps = -1) each detected --
preserved runnable as [evidence/verify/main.py](evidence/verify/main.py), a
reviewer harness without a report or grade, so it confers no tier. A second leg
rebuilt every W4 constant from the committed CSV bytes alone: exactly 42 MITM
optima with the pinned group counts, both denominators recomputed as 2^n - 3^k
(bit lengths 1530 and 24712), the exact-hit stratum empty, and the
ratio-to-floor band endpoints inside the pinned brackets (0.0019, 0.0021) and
(1.15, 1.17). A third leg -- the review's own design -- ran the page's reusable
kill-test
against the page itself on the inventory to 200000: the absorption identity
PROD(1 + eps/(3 y_i)) = 2^n/3^k exact on every cycle both eps, the face sandwich
exact on positive cycles, closure-locality machine-witnessed (two partial
circuits with equal partial (n', k') carrying different partial correction
products, so the footprint is not a function of sub-closure data), and a
fifth-channel functional battery finding zero constructible witnesses on the
committed inventory. Statement precision noted where it is benign: the W3.4
self-vacuity fence "once K >= 3" is conservative -- the sufficient inequality
3(3^k - 2^k) <= k 3^k holds for all k in [1, 5000], so the conclusion holds at
every K = k >= 1 (weaker-not-wrong; the proof's fence stands as filed). Review
scope disclosed: the crossover/calibration integer-power certificates and the
congruence-leg separator facts were exercised through this page's own 32 checks
re-run green in both modes, not independently reimplemented; the three legs
above plus full statement-and-proof re-derivation ground the review's verdict.
No record of that review (revision, scope, verdict, grade) is retained; the
second and third legs survive only in this description, and the harness page
names no audited revision. On 2026-09-17 the statement text was reworded to
remove predecessor identifiers and stale standing glosses; its mathematical
content is unchanged (see the rewording note on the
[[theory/wall/sign_datum/L154_signed_term_stress_test/evidence/verify/_index|evidence/verify/]]
page). On 2026-10-07 the calibration paragraph and the proof's
section 6 were corrected to name the ~0.17 baseline as L160's
C1 = 0 windowed control grade, not a one-step grade. On
2026-10-07 the statement's calibration clause was corrected from
"the C1-free one-step grade" to "the C1 = 0 windowed control grade
(L160)", per L160 statement (iii) and L175 consequence (ii). Door:
[[research/wall/sign_datum/signed_term_stress_test_l154/doors/open_input_families/_index|open_input_families]]
(open).

## Roadmap

- [x] Verdict proved over the four instance legs: the universal
  reading refuted at the cycle-exclusion family (full absorption,
  channel by channel), the three sub-closure unreadability
  survivals, the selector residual, and the certified calibration
  with both baselines reconciled.
- [x] Described scrutiny: the review's three legs (independent
  cycle enumeration to twice the evidence bound, W4 constants
  rebuilt from the committed bytes, the page's own kill-test run
  against itself) all green, one preserved runnable as the reviewer
  harness under `evidence/verify/`; no record of it is retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject revision, paths and verdict, graded by a separate grader.
  The review described in Standing has none; the retained harness is
  a leg, not a report.
- [x] Machine evidence green in quick and full modes, exact
  arithmetic throughout.
- [ ]
  [[research/wall/sign_datum/signed_term_stress_test_l154/doors/open_input_families/_index|open_input_families]]
  -- the input families the stress test leaves standing: m-aware margin floors
  (the typed gap itself), the verified floor V, and the windowed-format channel.

**Next:**

1. Run the door's untested families through the page's reusable
   kill-test: any candidate must exhibit a channel whose Archimedean
   content is not a function of the correction product 2^n/3^k.
2. The typed gap directly: hunt an m-aware margin lower bound of
   transcendence grade -- the one input the verdict identifies as
   missing.

## Research

Approaches and exploratory work concerning L154 are collected in
[[research/wall/sign_datum/signed_term_stress_test_l154/_index|its research collection]].
