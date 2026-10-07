---
name: theory/wall/wallb/d4_d5/L257_f3_bar_verdict
desc: |
  L257 (f3 bar verdict): in the invariant one-map presentation the
  C2'b shift identity carries NO pole slot — it aligns the two
  fixed-point fibers of ONE signed system under E-translation by the
  c-free offset 3^{r-1} — so the shift transports every
  fixed-integer statement (SPA == MA exactly, zero mismatches) and
  is never consumed; every named shift-reading class (eight classes)
  fails the flip-atom admission bar. Proved; map: charter family
  (Syracuse at q = 3).
tags: []
sources: []
id: L257
statement: |
  Charter family conventions at q = 3 (Syracuse form): INTO-1 odd
  chains v_{i+1} = (3 v_i + c)/2^{e_i}, e_i = nu_2(3 v_i + c) >= 1
  (full extraction), ORBIT letter order, length-r chains end at
  v_r = 1; word (e_0, ..., e_{r-1}), partial sums E_i with
  E_{-1} = 0 and E = E_{r-1}; rho = sum_i 3^{r-1-i} 2^{E_{i-1}}
  (word-only; rho never reads the last letter); margin identity
  2^E - 3^r v_0 = c*rho (L252's M0 at q_3); delta_3(r) = 3^{r-1};
  bar_3(r) = 3^r - 2^r; mu_c(r, E) = min rho over realized chains of
  the class (r, E, c), undefined if none. Realized = the backward
  walk from v_r = 1 is integral at every step (positivity and
  oddness automatic, asserted fail-loud). MEMBER of (r, E, c) =
  margin-integral word: 3^r | 2^E - c*rho. BLOCKED is used in TWO
  senses kept apart loud: strict (member and not realized) — proved
  EMPTY here; and the down-shift sense (realized with
  e_last <= delta_3(r), the Direction-B threat population of the
  C2'b lane) — inventoried here as a c-free skeleton bit. THEOREM OF
  RECORD (cited, never re-derived): the C2'b mu-shift identity
  mu_c(r, E) = mu_{-c}(r, E + 3^{r-1}) at q = 3, a theorem for ALL
  r <= 6, uncapped E, both directions (L245 for r <= 5, L224 at
  r = 6); consumption-testing only, r <= 6 loud everywhere. WINDOW
  FENCES per r: r = 2: E <= 40; r = 3: E <= 30; r = 4: E <= 45;
  r = 5: E <= 16 plus the three shifted aggregate-only cells
  E in {86, 87, 88}; r = 6: E <= 14 same-cell census anchors ONLY —
  shifted r = 6 cells (E + 243) computed nowhere, the identity at
  r = 6 is cited; r >= 7 checked nowhere (the open lane); q = 3
  only. STRUCTURAL LEMMAS (exact, uncapped). F3-P (the last letter
  is a parity bit): realization at c requires 3 | 2^{e_last} - c,
  i.e. c = (-1)^{e_last} — exactly the mod-3 layer of the C2'a
  membership congruence rho == c*2^E (mod 3^r); hence NO word is
  realized at both signs, and every realization/attainment flip is
  forced by ONE BIT of word skeleton. F3-M (membership IS
  realization): a word w of shape (r, E) is realized at c IFF
  3^r | 2^E - c*rho(w) — a walk break at step j leaves the margin's
  3-adic valuation < r, and margin-integrality forces every
  intermediate integral with positivity automatic — so the
  realization read IS the C2'a congruence at full depth and the
  strict-sense blocked set is EMPTY. F3-T (one invariant system; the
  row's center): v -> -v conjugates the (3, -1) system on positive
  odds into the (3, +1) system on negative odds letterwise (same
  word, same rho); every labeled object reconstructs in ONE signed
  (3, +1)-system over all odd integers with the c-slot as
  TARGET-POINT LOCATION — DEF_c(r, E) = [some signed chain of shape
  (r, E) ends at the fixed point c], mu_c(r, E) = M~(r, E; c) = min
  rho over signed chains into c; the shift identity rewritten
  invariantly says the two fixed-point fibers of ONE map are
  E-phase-aligned at the c-free offset delta_3(r) = 3^{r-1} =
  ord(2 mod 3^r)/2 (2^{3^{r-1}} == -1 mod 3^r) — a statement with
  NO c-slot at all. F3-W (the shift pairing never co-locates): for
  2 <= r <= 6 (the cited identity's range) the (r, E, c) and
  (r, E + delta_3(r), -c) mu-witnesses are different integers —
  equal v_0 would force 2^E (2^{delta} - 1) = 2*rho, impossible
  since rho is odd and E >= 2 (4 | LHS, 2 || RHS); their words
  always differ (letter sums E vs E + delta); at r = 1
  the degenerate pairing is the two self-loops at v = 1 with loop
  letters v_2(3 + c) in {2, 1} — pole geometry. THEOREM F3 (shape
  verdict; named-class NO). On the theorem range (q = 3, r <= 6,
  identity cited): (1) rewritten in the invariant one-map
  presentation the shift identity carries NO c-slot — a statement
  with no pole slot cannot be consumed as a pole read; (2) every
  labeled f3 observable factorizes as (invariant fiber/table data of
  the one system) x (target/selector location: the sign of an
  invariant fixed point, or the F2-D margin bit of a c-selected
  realized chain) x (C2'a membership congruence layers — the F3-P
  parity bit is its mod-3 layer and, by F3-M, the ENTIRE realization
  read) x (c-free word/order skeleton); (3) the shift TRANSPORTS
  every fixed-integer statement across the c-swap — machine: the
  shift-paired attainment read SPA equals the plain attainment read
  MA on ALL 10154 in-window (word, sign) evaluations, zero
  mismatches — and is never consumed. Each named class dies with its
  killing leg: f3-a min-attainment MA(c; w) — bar-FAIL leg (iv)
  (every flip forced by the F3-P parity bit; 230 attaining
  (word, sign) reads in-window, minimizers unique per realized
  cell-sign, every one a flip; secondary (iii) T2: on realized data
  c is the F2-D coordinate); f3-b shift-paired attainment SPA(c; w)
  — bar-FAIL leg (ii) for the shift-marginal read (SPA == MA
  pointwise, the blindness datum; the residual flip of SPA is f3-a's
  parity flip); f3-c labeled table reads PH(c; r, E) — bar-FAIL leg
  (iii) T3 for cross-cell reads (mu_c(r, E) = M~(r, E; c) exactly:
  one invariant system, c = target-point location); same-cell
  comparisons additionally bar-FAIL leg (iv) (the two minima sit in
  FORCED distinct C2'a residue classes +-2^E mod 3^r, 2*2^E never
  == 0; all 111 both-realized cells; exhibit (2,10): mu_+ = 7 vs
  mu_- = 11); f3-d witness reads WP(c; r, E) — bar-FAIL leg (iii)
  T2/T3 for value reads (selector bit sign(2^E - 3^r W_c) = c on all
  236 realized window witnesses — the F2-D margin sign of the
  SELECTED chain; exhibit W_+(2,10) = 113 word (2,8) vs W_-(2,10) =
  115 word (3,7)) and legs (i)/(ii) for the pairing read (F3-W: no
  common domain; 127 witness pairs checked); f3-e
  realization/blocked RB(c; w) — bar-FAIL leg (iv) (by F3-M the
  realization read IS the C2'a congruence at full depth; the
  down-shift blockedness bit on top is the c-FREE skeleton
  comparison [e_last <= 3^{r-1}], 6094 instances on the full-window
  cells, first instance the (2,2,-1) word (1,1); strict-sense
  blocked EMPTY); f3-f append/pacing AP(c) — bar-FAIL leg (i) for
  the pacing read (P(c) = v_2(3 + c) reads NO fixed integer data —
  the flip [P = 2] is the pole label itself, T1 chart choice; the
  append law's coefficients are c-free: rho' = 3*rho + 2^E exact on
  6588 realized chains r <= 5, the general-q form rho' = q*rho + 2^E
  is L253's general append law; the 2-vs-1 E-pacing (L253's E-shifts
  2 at c = +1, 1 at c = -1) discharged at leg (iv) as C2'a-genre
  transport); f3-g ladder bracket LAD(c; r, E) =
  [mu_c(r+1, E+1) = 3*mu_c(r, E) + 2^E] — bar-FAIL leg (iii) T3 (the
  ladder LAW is observed-grade on L224 and the bracket is evaluated
  exactly with NO reliance on it; every mu term reconstructs through
  M~ fibers, so the bracket is a Boolean of invariant-fiber reads at
  c-selected target points; named both-defined flip at (2, 6):
  LAD(-1) = [169 = 3*35 + 64] TRUE, LAD(+1) = [47 != 121] FALSE; 14
  both-defined flips in-window, all with L(+1) = FALSE / L(-1) =
  TRUE); f3-h definedness read DEF(c; r, E) — bar-FAIL leg (iii) T3
  + leg (iv) (the labeled definedness tables are NOT mutual
  E-translates — machine exhibit: (2,2,-1) realized implies
  (2,5,+1) realized while (2,6,+1) is realized and (2,3,-1) is not —
  so the honest kill is F3-T's location reconstruction, exact on all
  260 (cell, sign) window reads, with the flip exhibit DEF(-1; 2, 2)
  TRUE (word (1,1), chain 1 -> 1 -> 1) vs DEF(+1; 2, 2) FALSE; by
  F3-M the read is ALSO the solvability of the C2'a congruence over
  the (r, E) word population — doubly dead). MACHINE CORROBORATION
  SCOPE (stated exactly): the six per-chain integrity flags (forward
  replay, margin identity, rho odd, realized => member, parity bit,
  non-membership at -c) run on the 6609 realized chains of the 130
  full-window cells; on the 80583 realized chains of the three
  shifted r = 5 aggregate-only cells (12771/12834, 13391/13453,
  14035/14099 at c = +1/-1 per cell) the same facts hold as theorems
  (F3-P, F3-M, M0 — exact and uncapped) and the member <=> realized
  bracket (87192 = 87192 members, strict-blocked = 0) is verified
  cell-exactly on all 133 cells; the shift identity is cross-checked
  on all 127 realized in-window cell reads with 18 partner-only
  cells confirming transport is one-directional; published anchors
  reproduce (mu_+(2,10) = 7 / mu_-(2,10) = 11; bar classes mu_- =
  bar_3(r) = 19/65/211/665 at r = 3..6; the r <= 5 and r = 6
  censuses of L245/L224); the independent evaluator reproduces the
  C2'b lane's executed blocked-population count exactly, 2573 =
  18/292/2263 at r = 2/3/4 — the down-shift reading of "blocked" is
  definitionally aligned with the executed sweep. FENCE (loud): a
  verdict on the EIGHT NAMED CLASSES under the intrinsicness
  (mu-covariance) hypothesis; machine range r <= 5 windows plus
  r = 6 same-cell census anchors; the identity at r = 6 is cited,
  its shifted cells computed nowhere; r >= 7 and q != 3 are outside;
  the lemmas F3-P/M/T are exact and uncapped, F3-W exact for
  2 <= r <= 6 with E uncapped; a fence-bounded not-found outside the
  named classes is a fence datum, never a non-existence datum. [map:
  charter family (Syracuse at q = 3), ORBIT words]
status: proved
tier: 0
depends_on: [L224, L245, L252, L255, L256]
created: 2026-07-24T04:20:00Z
updated: 2026-10-07T20:40:54Z
---

# theory/wall/wallb/d4_d5/L257_f3_bar_verdict

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L257_f3_bar_verdict/_proof|_proof]]: Proof of L257: the exact lemmas F3-P (last-letter parity bit),
F3-M (membership IS realization; strict-sense blocked empty),
F3-T (one invariant system — the shift identity has no c-slot),
F3-W (the shift pairing never co-locates), and the eight
named-class kills — the C2'b shift identity cannot be consumed as
a pole read at fixed integers.

[[theory/wall/wallb/d4_d5/L257_f3_bar_verdict/evidence/_index|evidence/]]: Machine evidence for L257: window population with the corrected
integrity-flag scope (6609 full-window chains flag-checked; the
87192 member <=> realized bracket cell-exact on all 133 cells);
published-anchor citation checks; the 127-read shift cross-check
with 18 partner-only cells; the eight class kills with the 230 /
10154 / 111 / 236 / 127 / 6094 / 6588 / 14 counts and the 2573 =
18/292/2263 cross-lane reproduction; the 144-window mechanical
gate. ~5 s both modes (--quick == full).

***

**Significance.** The third of the three shape post-mortems of the
flip-atom program (the program charge, five-leg admission bar, and
leg-(iii) T1/T2/T3 protocol are stated once on the program page,
[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]], and
bind here). The f3 shape asked whether the C2'b shift
identity — the one theorem-grade cross-sign statement on the wall's
q = 3 terrain — can itself be consumed as a pole read at fixed
integers. The answer is the sharpest of the three: rewritten in the
invariant one-map presentation (F3-T), the identity has NO c-slot at
all — it aligns the two fixed-point fibers of ONE signed system
under an E-translation by the c-free constant delta_3(r) = 3^{r-1} =
ord(2 mod 3^r)/2. A statement with no pole slot cannot be consumed
as a pole read; machine-witnessed, the shift transports the
attainment read exactly (SPA == MA, zero mismatches on the full
in-window domain).

**Conventions.** The door-5 conventions block and order-coupling
line are stated once on L206 and bind here; the chain conventions
above are the C2'b lane's, restated in full so this page stands
alone; the exact identity M0 is L252's; F2-D and F2-S are L255's;
F1-COH and F1-SK are L256's. Verdict words are spelled in full:
bar-PASS / bar-FAIL(leg).

**Cited records.** The C2'b mu-shift identity is cited from its
committed pages —
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] (r <= 5) and
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] (r = 6) — as the
theorem of record: all r <= 6, uncapped E, both directions; this row
is consumption-testing only and never re-proves or re-derives it (the
window tables in the evidence are evaluator work, cross-checked
against the pages' published anchors). The open-face statement of
record is [[theory/wall/chains/L234_wall_datum_point/_index|L234]]'s
_proof sec 8 ("What is not proved"; L234 is proved, tier 0). The append
law's general-q form rho' = q*rho + 2^E is the general append law of
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]]
(proved, tier 0; the q = 3 instance is machine-checked in this folder's
evidence). The E-pacing datum inside f3-f is L253's pair of E-shifts
(2 at c = +1, 1 at c = -1); its leg-(iv) discharge as C2'a-genre
transport is this row's classification, not L253's.
F2-D carries its provenance bracket as on
L255: the corollary is entailed at theorem grade by the F2-S
dichotomy with recoveries via the step equation and L252's M0; the
genuinely new content is the coordinate/determinacy framing and its
kill application.

**Scope corrigendum folded in (instructive).** An earlier print of
this verdict scoped the six per-chain integrity flags over all 87192
realized window chains. The correct scope, stated primarily here: the
flags run per-chain on the 6609 realized chains of the 130
full-window cells; the 80583 chains of the three shifted r = 5
aggregate-only cells carry the same facts as theorems (F3-P and F3-M
are proved uncapped; the margin identity is L252's M0), and the
member <=> realized bracket runs unconditionally and cell-exactly on
all 133 cells. The distinction matters because it separates what a
finite evaluator flag-checked from what the exact lemmas guarantee —
the theorems are the stronger statement, but the machine scope is
part of the committed record and is restated exactly in the
statement above.

**Order-coupling compliance.** No congruence coordinate enters any
certificate anywhere on this row (no certificates exist); f3-a and
f3-e are classified INTO the walled C2'a congruence genre and die
there; f3-c/d/g/h die by the order/location factorization (invariant
fibers plus selector bits), f3-b by exact transport, f3-f by
definition-level emptiness — not by congruence stacking. No
certificate class is enriched.

**Scope and fences (loud).** The verdict is a NAMED-CLASS no under
the intrinsicness hypothesis — the residual outside the eight
classes is OPEN, probed by the sibling shape verdicts
([[theory/wall/wallb/d4_d5/L255_f2_bar_verdict/_index|L255]],
[[theory/wall/wallb/d4_d5/L256_f1_bar_verdict/_index|L256]])
and priced on the program page. Window fences per r as in the
statement; r = 6 shifted cells are computed nowhere (the identity at
r = 6 is cited); r >= 7 is the open lane of the C2'b program itself
and nothing is claimed there; q = 3 only.

**BS-3 floor compliance.** No class resolves beyond (shell, phase)
in a consuming direction: f3-a/e read the C2'a congruence (walled
genre), f3-b's marginal read is empty, f3-c/g/h read invariant
tables/fibers at a located target, f3-d reads the F2-D coordinate of
a selected object or has no domain, f3-f reads the pole label. The
BS-3 fence (the atlas floor: candidates need MORE than
(shell, phase) resolution) remains the floor any surviving candidate
must clear; nothing here clears it in a consuming direction.

**Mechanical gate.** No class emits certificates. Per the gate's
rule for non-certificate candidates, this row's independent T-window
evaluator is cross-checked against the canonical window evaluator
maintained in L167's evidence (runtime import from its committed
home — cited, never copied, per the custody rule) on 144 overlapping
windows. The INTO-1 class arithmetic is NEW surface with no
canonical analog — stated loud; its correctness legs are the
forward-replay and margin-identity integrity checks on the
full-window chains plus the published-anchor citation checks against
the committed C2'b pages.

**What would refute this row.** (1) A word realized at both signs,
or a member that fails the backward walk (either kills F3-P/F3-M and
with them the f3-a/e verdicts). (2) A labeled/invariant evaluator
mismatch at any cell (kills the F3-T reconstruction and the
f3-c/g/h verdicts). (3) An in-window (word, sign) evaluation with
SPA != MA — by the cited theorem this would be a C2'b counterexample
at r <= 5, which routes to the identity's own pages before any local
repair. (4) A shift-paired witness pair sharing v_0 at 2 <= r <= 6
(kills F3-W). (5) A named exact observable outside the eight classes
passing all five legs — the open residual any replacement candidate
must probe; nothing here forecloses it. (6) A failure of any machine
leg on re-run of this folder's evidence. (7) The blocked-population
reproduction breaking (2573 or its per-r split 18/292/2263) — a
definitional misalignment of the blocked bit, routing to the C2'b
lane for coordination before any local repair.

**Area frame.** [[theory/wall/_index|The wall chapter's no-slot verdict for
the f3 shape: rewritten in the invariant one-map presentation, the
one theorem-grade cross-sign identity on the q = 3 terrain carries no
pole slot at all — it aligns two fixed-point fibers of ONE signed
system under a c-free translation — so a statement with no slot
cannot be consumed as a pole read, and all eight named shift-reading
classes fail the admission bar]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The prior corpus carried this claim at its highest
non-kernel scrutiny tier after an independent fresh-context
adversarial verification — the richest of the cluster: the verifier
re-derived F3-M by an independent valuation argument run on 322k
(word, sign) membership evaluations, re-derived F3-P and F3-W by
hand, and reproduced every mu, member count, and argmin multiplicity
at all 260 (cell, sign) reads with an independent subset-sum dynamic
program carrying residue state (no words built) — in-window content
verified directly, not via the identity. The refutation attempt
failed on the machine range; the one finding priced the
beyond-window reach of the theorem-of-record citation against the
tier of its then-frozen source page and was resolved when that page
(L224) reached full standing in the prior corpus — the verdict then
passed at full scope; on this tree L245 and L224 are proved at tier 0.
No tier transfers: the machine evidence of this folder
re-establishes every load-bearing numeric from scratch on this tree,
with the corrected integrity-flag scope implemented directly. The
frozen prior claim row was pointer-grade (the audited claim surface
was the program page's section); the statement above is rebuilt from
that section with its dated corrigenda folded in. In-cluster inputs:
[[theory/wall/wallb/d4_d5/L252_margin_residual_identity/_index|L252]] (the
M0 identity; the congruence-coordinate wall),
[[theory/wall/wallb/d4_d5/L255_f2_bar_verdict/_index|L255]] (F2-D
determinacy — the secondary kill on f3-a and f3-d),
[[theory/wall/wallb/d4_d5/L256_f1_bar_verdict/_index|L256]] (F1-COH
coherence, F1-SK skeleton). Inputs outside this cluster: L245 and
L224 (the C2'b theorem of record, consumed by F3-W and Theorem
F3 (3)). Cited in prose, outside this cluster: L234 (the open-face
statement of record), L253 (the append law and the E-shifts), L206 (the
door conventions), the BS-3 atlas fence; the program page
[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]]
carries the shared preamble. On 2026-10-07 the statement's f3-f glosses
were corrected: the general-q append law is cited as L253's proved law
(it had been called tandem-verified execution), and the leg-(iv)
E-pacing discharge, formerly attributed to L253, is this row's own
classification; the L234 locator, given as sec 7, was corrected the
same day to _proof sec 8, where the open-face sentence stands. On
2026-10-07 the statement's F3-W range was corrected from r >= 2 to
2 <= r <= 6, and the fence's uncapped lemmas from F3-P/M/T/W to
F3-P/M/T, since the F3-W proof's step rho' = rho consumes the C2'b
identity, a theorem only for r <= 6 (L245 clause (A) for r <= 5,
L224 clause (A6) at r = 6); the proof's range was restricted to
match. On 2026-10-07 depends_on was completed from
[L252, L255, L256] to [L224, L245, L252, L255, L256], since F3-W and
Theorem F3 (3) consume that identity.

## Roadmap

- [x] Proved: the exact lemmas F3-P/F3-M/F3-T/F3-W and Theorem F3 —
  the shift identity carries no c-slot in the invariant one-map
  presentation; all eight named shift-reading classes fail the
  admission bar with killing legs named.
- [x] Evidence green: SPA == MA on all 10154 in-window evaluations,
  the 87192 member <=> realized bracket cell-exact on all 133
  cells, published anchors reproduced, the 2573 = 18/292/2263
  cross-lane blocked-population reproduction, and the 144-window
  mechanical gate.
- [x] Scope corrigendum folded in as primary: the integrity-flag
  scope is the 6609 full-window chains; the aggregate-only cells
  carry the same facts as uncapped theorems.
- [ ]
  [[research/wall/wallb/d4_d5/f3_bar_verdict_l257/doors/outside_named_classes/_index|outside_named_classes]]
  open: exact shift-reading observables beyond the eight named classes, and the
  beyond-fence terrain (r >= 7 at q = 3 is the C2'b program's own lane; shifted
  r = 6 cells computed nowhere; q != 3 not on this terrain).
- [ ] Tier 0: author-recorded; the prior corpus's adversarial
  verification does not transfer, so the tier must be re-earned on
  this tree before the claim goes load-bearing.

**Next:**

1. Any survivor on the open residual must read c from data on which
   c is not determined — F3-P/M/T/W wall membership-congruence,
   location, empty-domain, and skeleton readers alike; price it
   through the program page's replacement spec (L258).
2. Independent fresh-context verification to re-earn the tier; the
   recorded attack surfaces are F3-M by independent valuation
   argument and the 260 (cell, sign) reads by an independent
   dynamic program.
3. If the C2'b lane extends the identity past r = 6, re-run this
   row's consumption test on the new range — the verdict is
   consumption-testing only and inherits the theorem of record's
   reach.

## Research

Approaches and exploratory work concerning L257 are collected in
[[research/wall/wallb/d4_d5/f3_bar_verdict_l257/_index|its research collection]].
