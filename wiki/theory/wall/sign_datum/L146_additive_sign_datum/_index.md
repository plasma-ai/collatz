---
name: theory/wall/sign_datum/L146_additive_sign_datum
desc: |
  L146 (additive sign datum): for the charter-form family M_{q,c}
  (q odd >= 3, c = +-1) the datum is the coupled value
  delta_F = -c/q, proved equal across three exact presentations
  (backward displacement; chain cocycle with side of 1 = sign(c);
  orbit-affine channel c*rho, rho word-determined and c-free).
  A schema consumes the datum iff its truth flips under the swap
  M_{q,c} <-> M_{q,-c}; grades and atom-classified attribution
  price every consumption. Proved; map: charter family.
tags: []
sources: []
id: L146
statement: |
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
status: proved
tier: 0
lean: Collatz.L146.claim
depends_on: []
created: 2026-07-23T20:15:00Z
updated: 2026-10-07T16:43:38Z
---

# theory/wall/sign_datum/L146_additive_sign_datum

[[theory/wall/sign_datum/_index|..]]

[[theory/wall/sign_datum/L146_additive_sign_datum/_proof|_proof]]: Proof of L146 (additive sign datum): family well-posedness; P1 by
solving the branch congruence; P2 by telescoping the chain
relations and factoring the cocycle; P3 by induction on the orbit
with the c-free rho recursion; Proposition 1 by reading the three
displays against each other; Lemma D by soundness in the two sign
structures, with the interpreted-c fence.

[[theory/wall/sign_datum/L146_additive_sign_datum/evidence/_index|evidence/]]: Machine evidence for L146 (exact arithmetic, exit 0 = green;
--quick ~0.1 s, full ~0.2 s): P1 branch nodes, preimages,
displacement -c/q, completeness sweeps; P2 cleared chain law,
side of 1 = sign(c); P3 display, rho positivity, word-only rho;
Prop. 1 agreement and one-step c-recovery; cylinder bijection;
delta_F distinctness -- all four instance maps. A second route
covers the full-scope P2 box (both parities, sigma_j >= 0),
matched-pair rho past the fence, three-channel c-recovery.

***

**Significance.** The central object of the wall area: the exact
mathematical content of "consuming the +1". Certificate families that
fail on the charter map C = M_{3,+1} while their machinery runs
verbatim on the twin C^- = M_{3,-1} are missing exactly what
distinguishes the two systems, and this page pins that distinguisher
as an object: the coupled value delta_F = -c/q with its three exact
couplings, plus the criterion that decides -- by truth-value flip
under the sign swap -- whether any given statement or argument
actually reads it. The criterion would be vacuous without witnesses:
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]] supplies the
first two (a window schema and the cycle side law, each true on one
sign and false on the other). Its fragment-relativity is the content
of [[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]]: a
sign-blind fragment with enough induction proves the raw 2-adic form
of the datum outright, so the grades of clause (III) carry the wall
content, not bare sign-freeness. The stress-test verdict
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]] fixes the datum's
surviving role: the universal reading ("the one datum every
certificate family is missing") is refuted -- the cycle-exclusion
family already reads the term in full and stays blocked -- and what
survives is family-typed: a closure selector bit priced by the
verified floor. The criterion's operational successor, the
machine-run consumption battery, is
[[theory/wall/wallb/excursion/L333_consumption_battery/_index|L333]].

**Conventions.** The family of Definition-grade objects here is the
charter-form family M_{q,c} of the statement; the shared `tools`
package fixes the step (`c_step` with `m = q`, `b = c`), and the
named instances are C = M_{3,+1} (charter), C^- = M_{3,-1}
(equivalently 3n+1 on the negative domain via n <-> -n), and
M_{5,+1}. The restriction c in {+1, -1} is deliberate: every
committed wall instance and every named cousin lives there. The
definitions extend verbatim to any odd c with gcd(c, 2q) = 1; that
extension is out of this claim (no instance requires it; it costs
quantifier surface with no test). alpha_q := log2 q appears only
through the identity 2^{alpha_q} = q, never as a real number. The
shortcut map T (odd n -> (qn + c)/2) appears only where named;
cylinder-class statements below are native to T.

**The instances.** All entries exact:

| System | forward odd step | branch node / odd preimage (P1) | displacement (P1) | cocycle side (P2) | orbit channel (P3) | cycle remainder sign |
| --- | --- | --- | --- | --- | --- | --- |
| C = M_{3,+1} | n -> 3n+1 | z == 1 (3), u = (z-1)/3 | -1/3 | P > 1 | +rho_j | + |
| C^- = M_{3,-1} | n -> 3n-1 | z == 2 (3), u = (z+1)/3 | +1/3 | P < 1 | -rho_j | - |
| M_{5,+1} | n -> 5n+1 | z == 1 (5), u = (z-1)/5 | -1/5 | P > 1 | +rho_j (q = 5 recursion) | + |
| abstract class engine BX(eps, K) (L103; quoted, not derived here) | abstract O-step | O-child exists iff lambda_1(v) = 2 eps (mod 3) | label shift (2 lambda_3(v) - eps)/3 | not entailed by the class axioms at the engine-hypothesis subset (L156); full-class non-entailment OPEN | eps * (label algebra) | n/a (member-dependent) |

The cycle-remainder column is the side law of
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]] (c).
Distinctness is why delta_F, not the bare bit c, is the object: in delta_F
coordinates the four rows carry pairwise different values (-1/3,
+1/3, -1/5, and an eps-parameterized window), while as a bare bit C
and M_{5,+1} would carry the same value +1 and the distinctness would
fail. The class-engine row is the structural contrast the definition
must fit: the abstract class does not pin the datum -- it admits both
signs (the eps-gauge) and an additive slack -- while every concrete
M_{q,c} pins it exactly, so an engine run inside the class cannot
read the datum unless a beyond-class input injects it. That injection
point is the wall program's target mechanism.

**Why the swap is well-posed at the grammar level.** sigma is a
priori a map-level involution; what makes it act on a certificate
family's statements is that family's own blindness result, which
matches the sign-blind data across the two systems: the map from
residues mod 2^N to first-N-parity words is a bijection for both signs (the
mod-2 increment never reads c; machine-checked here at N <= 12, both
signs, shortcut coordinates -- the cylinder normal form of L118), the
level-3 class engine's negation a -> -a (mod 27) carries the
(-1)-label system onto the (+1)-system (L103), and the chain law
transports with the product sign flipped (L105's two-sided form is
exactly P2's sigma-image). So "swap c, keep everything the grammar
sees" is well-posed precisely because the committed instances prove
the grammar's data is c-free; a grammar on which sigma were NOT
well-defined would already be reading the datum. The datum's
definitions themselves (the family, delta_F, P1-P3) are elementary
and independent of that footing.

**Grading the first witnesses.** The window schema W of
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]] restricted to
chains of generation <= d is PORT-BOUNDED with d* <= d: each instance's
derivation uses the chain identity (definitional), the side of P_F at
interpreted c, and R_j for exactly the generations j <= d on that chain; the
sigma-variance witness already fires at d = 1. The UNIVERSAL W (all realized
chains, all lengths) quantifies over the full generation inventory, and its
placements are open in three linked shapes -- that Port_d alone does not yield W
for chains longer than d is conjectured (no countermodel construction exists);
hence "W-full is PORT-UNBOUNDED for inventory-induction-free A_F" is
conjectured, not derived; and with generation-inventory induction in A_F the
verdict is conjectured PORT-UNBOUNDED at (A_F + generation induction), since the
uniform one-step law plus induction derives W-full FROM the instance schema --
the induction organizes the instances rather than replacing them, which
motivates but does not prove that no finite-d derivation exists. These are the
[[research/wall/sign_datum/additive_sign_datum_l146/doors/port_depth_separation/_index|port_depth_separation]]
door. The cycle side law grades the same way with periodic-orbit instances in
place of chain instances.

**Convention invariance.** The datum attaches to the map F, its
couplings to backward chains (P2) and orbit segments (P3). No size
functional enters the definition: all three presentations are exact
integer/rational identities, so log-base, size-bracket, and
backward-versus-forward convention changes cannot move the datum --
P2 and P3 are literally the same identity read in opposite
directions. Gauge presentations (e.g. the log-gauge additive term
log2(1 + c/(qv)) of the odd-step size law) are derived views; any
gauge in which the odd step is written as multiply-by-q-then-shift
presents the same c with a positive weight, and c is recoverable from
any single odd step in any such gauge.

**Why the datum is not a bare label.** Conceded and priced in: c
alone, as a label, separates nothing. The object is c WITH its exact
couplings, and the content is where those couplings produce
orbit-indexed, grammar-facing quantities: the cocycle P_F is
value-dependent, not word-only -- at (q, c) = (3, +1) the two
one-step chains (1, 1) and (7, 9) share the exponent word (2) yet
carry P = 4/3 and P = 28/27 respectively -- and the channel c*rho_j
enters class labels and cycle remainders as c times word data, a
factor in exact Diophantine identities rather than a detached name.
"Consuming" is defined on statement truth values, not on knowing the
map: a family may know which map it runs on and still be blind (no
expressible statement flips). The taped-coin objection -- any
constant taped to the map also flips under the swap -- is answered by
the criterion itself: variance must be exhibited by a
grammar-expressible statement flipping truth value, and a taped coin
couples to nothing expressible, while the window schema of
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]] is stated in
word data (E, r) plus root size (v_0) -- data every committed grammar
carries.

**Absorption by normalization.** The known absorptions, stated so the risk has
its true target. (1) Rational: over Z[1/(q-1)] the single odd step linearizes --
with h(x) = x + c/(q-1), h^{-1}(q h(x)) = qx + c; for q = 3, 5 that ring is
Z[1/2], while general q needs more (q = 7 needs 1/6). The datum's per-step
footprint is a coboundary once q - 1 is invertible. (2) Not on Z_2: the shift
needs c/(q-1) with q - 1 even, not a 2-adic integer scaled into place -- and no
affine linearization of C on Z_2 exists at all
([[theory/wall/foundations/L66_no_affine_linearization/_index|L66]]'s entropy
obstruction, cited as the reason the absorption stops at the rational ring). (3)
The full system (odd and even steps together) does not linearize under any
single shift even rationally: the halving step conjugates to x/2 - s/2 != x/2,
so any absorbing object is forced to be word-position-dependent. The
definitional stance: the invariant content of the datum on integral orbits is
its class modulo the coboundaries the ambient module actually admits --
absorbable over Z[1/6] at q = 3, obstructed over Z (2-adically). The live risk
-- a NON-affine integral absorber taking out the window, cycle-side, and
class-label channels simultaneously -- is the
[[research/wall/sign_datum/additive_sign_datum_l146/doors/nonaffine_z2_absorber/_index|nonaffine_z2_absorber]]
door.

**Word-data functionality.** Split by presentation: c is map data,
not word data. P_F is not a function of word data alone (the
same-word pair above). The word-functional parts are exactly rho_j
(the c-free magnitude) and the SIGN of log P_F (constant = sign(c):
map data again). So no presentation makes the datum-plus-coupling a
function of the parity word alone on any cylinder; what is
word-functional is deliberately factored out, and that factorization
is the definition's honesty: the grammars keep rho, the object is
the c against it.

**Calibration footprint.** Two distinct finite-level quantities
circulate near this object and must never be conflated: (A) the
engine-format delta -- certified floor minus one-step ceiling,
7/16 - log2(1307500/10^6) = 0.05068..., bracketed exactly in
(0.0506, 0.0507) -- which is what the stress-test calibration of
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]] certifies; and
(B) the additive-budget price -- gamma(C1=0) - gamma_w, the C1 = 0
control's exponent in [0.6092, 0.6102] minus the windowed bracket
gamma_w in (0.4393, 0.4495) of the L130 format -- pinned
unconditionally to [0.1597, 0.1708] (L160, L175); the decimal
differences of {0.6113, 0.5820} against that bracket are display
distances bracketing (B), not (B) itself (L160 (iv)). Both are calibration
context only; nothing on this page builds on them.

**Computability.** Everything in P1-P3 is exact integer arithmetic,
computable along any finite orbit segment or backward chain: c is
read off any single odd step (three consecutive values determine
it, c = 2^{sigma} v_j - q v_{j+1}); rho_j by the P3 recursion; P_F
as an exact rational; cylinder class labels mod 2^N by iterating
P3. The evidence implements all of these for (q, c) in {(3, +1),
(3, -1), (5, +1), (5, -1)}.

**Scope.** This page defines and proves the object and the
criterion; it asserts no blindness theorem (those are per-family
results, cited above as footing) and no consumption event (the
witnesses are [[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]]).
What would refute it: a committed-grammar statistic proved to
determine sign(c) from word data alone would contradict the
c-freeness split of P3 and collapse the swap's footing on that
grammar; an integral absorber on all of
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]]'s channels
simultaneously would demote the datum to bookkeeping (see the doors).

**Area frame.** [[theory/wall/_index|The wall chapter's separator — the
+1-specific input a resolving argument must consume rather than
transport — is this claim's object delta_F with its three exact
couplings, and the chapter's grading of every method class (walling
brick or instance-supported judgment) is a statement about
consumption in exactly this claim's truth-flip sense]].

**Standing.** Proved (see [_proof.md](_proof.md)); all proofs are self-contained
elementary integer arithmetic; no in-tree claim is load-bearing (the q = 3
shortcut specialization of P3 is the orbit-affine form long used by the cycle
program, L2, cited for orientation only). The declaration named in the
`lean:` field, `Collatz.L146.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained. Recorded by its author
(tier 0). This
card describes a fresh-context refutation review that pressed two attack legs
without refutation — a symbolic re-derivation treating the chain root as an
indeterminate, under which the P3 display and the P2 cleared law vanish
identically in Q(t) for every exponent word in the boxes r <= 4 with sigma <= 8
and r <= 6 with sigma <= 3 (all four instance maps) with the retrace rho equal
to its closed sum and both wrong-weight mutants rejected already at r = 1; and
an original swap-well-formedness leg certifying that the consumption criterion
has teeth (a vacuous schema and a sign-degenerate schema classify NON-consuming,
a bounded-window control flips), that rho is STRUCTURALLY c-free (the display
defect is exactly linear in a symbolic c with zero constant term, all 2^10
words), and that on matched cylinder pairs past the filed fence the rho trace is
bit-identical while three independent channels recover c exactly at scale. The
review's clause-by-clause kernel fidelity audit found the statement matches
the proof's delivery: the (III) placements are labeled definition/conjecture
only, Lemma D carries the one-sentence soundness form, and the interpreted-c
fence declares the stronger sign-blind-barred reading FALSE as filed. Review
precision folded where it bites: the evidence page states the exact stratum its
enumerator generates, and the review's full-scope P2 box — both root parities
and sigma_0 = 0, the page's own coverage gap — is preserved runnable as
[evidence/verify/main.py](evidence/verify/main.py) together with the
matched-pair and three-channel legs, a reviewer harness without a report or
grade, so it confers no tier. No record of that review (revision, scope,
verdict, grade) is retained. The (III) clause's sign-blind-provability
direction rests on L159's fragment-entailment theorem, recorded there. Doors:
the
[[research/wall/sign_datum/additive_sign_datum_l146/doors/port_depth_separation/_index|port_depth_separation]]
conjectures and the
[[research/wall/sign_datum/additive_sign_datum_l146/doors/nonaffine_z2_absorber/_index|nonaffine_z2_absorber]]
risk, both open.

## Roadmap

- [x] Proved: the three presentations proved one exact object
  (Proposition 1), the consumption criterion, Lemma D with the
  interpreted-c fence, and the atom-classified attribution; the card
  describes a fresh-context review that pressed two attack legs
  without refutation and audited kernel fidelity clause by clause,
  with no retained record.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject revision, paths and verdict, graded by a separate grader.
  The review described in Standing has none; the retained harness is
  a leg, not a report.
- [x] Machine evidence green in quick and full modes, with the
  review's full-scope P2 box and matched-pair/three-channel legs
  preserved runnable as the reviewer harness under `evidence/verify/`.
- [ ]
  [[research/wall/sign_datum/additive_sign_datum_l146/doors/port_depth_separation/_index|port_depth_separation]]
  -- the universal window schema's three linked placements in the grade
  stratification, conjectured and unproved.
- [ ]
  [[research/wall/sign_datum/additive_sign_datum_l146/doors/nonaffine_z2_absorber/_index|nonaffine_z2_absorber]]
  -- the live demotion risk: a non-affine integral absorber taking out the
  window, cycle-side, and class-label channels simultaneously.

**Next:**

1. port_depth_separation: construct the countermodel showing Port_d
   alone does not yield W for chains longer than d -- the missing
   step behind all three conjectured placements.
2. nonaffine_z2_absorber: either exhibit an absorber on all three of
   L147's channels at once or sharpen the word-position-dependence
   obstruction the absorption analysis already records against it.

## Research

Approaches and exploratory work concerning L146 are collected in
[[research/wall/sign_datum/additive_sign_datum_l146/_index|its research collection]].
