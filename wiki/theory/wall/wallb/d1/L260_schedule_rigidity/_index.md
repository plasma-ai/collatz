---
name: theory/wall/wallb/d1/L260_schedule_rigidity
desc: |
  L260 (schedule rigidity, partly kernel-checked): a period-p parity
  word with k ones composes to (3^k x + c_w)/2^p with unique 2-adic
  realizer x_w = c_w/(2^p - 3^k); eventually-periodic words force
  eventual cycles. Supercritical schedules (3^k > 2^p) have
  x_w < 0 — no positive integer realizes one, even eventually —
  with the exact defect floor 2^l <= d x + a, tight at
  x = 2^l - 5. Census-fenced 3n-1 and general-q legs; sigma sign
  law. Proved; map: T, q = 3 core.
tags: []
sources: []
id: L260
lean: Collatz.L260.claim
statement: |
  Map convention: T(x) = (3x+1)/2 for odd x, x/2 for even x (the
  shared tools package fixes the definitions); the parity word of
  an orbit records the parity BEFORE each step; the q-analog T_q
  uses (qx + 1)/2 on odd x; L3 = log2 3 appears in displays only —
  every committed sign decision is an integer power comparison.
  T1 (PERIODIC-SCHEDULE REALIZER). A period-p parity word w with
  k ones composes to the affine map A_w(x) = (3^k x + c_w)/2^p,
  where c_w = sum over one-positions i of 3^{k_i} 2^i and
  k_i = #{j > i : w_j = 1}. The denominator 2^p - 3^k is odd, so
  x_w := c_w/(2^p - 3^k) is well-defined in Q and in Z_2, is the
  unique fixed point of A_w, and is the UNIQUE 2-adic realizer of
  the infinite word w^inf (length-l words correspond bijectively
  to residues mod 2^l, so the realizer set of w^inf is a nested
  intersection of single residue classes). RIGIDITY consequence: a
  positive-integer T-orbit whose parity word is eventually
  periodic is eventually a cycle.
  T2 (SUPERCRITICAL SIGN THEOREM). Call a periodic schedule
  supercritical when 3^k > 2^p (equivalently k/p > 1/L3; equality
  3^k = 2^p is impossible). For k >= 1, c_w >= 1 > 0 while
  2^p - 3^k < 0, so x_w < 0: NO positive integer realizes ANY
  supercritical periodic schedule, even eventually. Under the
  negation conjugacy x -> -x (T on the negative integers is
  conjugate to the 3n-1 map on the positives), the integer
  realizers of supercritical schedules are exactly the 3n-1
  cycles. CENSUS, FENCED at p <= 12 (all 8190 words): the negative
  integer realizers are precisely the full member sets of the
  three known 3n-1 cycles — {1} (word (1)^inf, x_w = -1),
  {5, 7, 10} (the rotations of (1,1,0)^inf, x_w in {-5, -7, -10}),
  and the 11 members of the 11-step 17-cycle (7 ones;
  3^7 = 2187 > 2048 = 2^11) — each member realizing its own word
  rotation. Worked core: (1,1,0)^inf <-> x_w = 5/(8 - 9) = -5 <->
  the 3n-1 cycle {5, 7, 10}.
  T3 (DEFECT FLOOR, exact). Let w be supercritical with realizer
  x_w = -a/d in lowest terms (a, d > 0, d odd). If a positive
  integer x's parity word agrees with w^inf to length l, then
  x == x_w mod 2^l, i.e. 2^l divides d x + a with d x + a > 0,
  hence 2^l <= d x + a. TIGHT: x = 2^l - 5 agrees with (1,1,0)^inf
  to exactly l and attains x + 5 = 2^l. Phase-uniform form: the
  three rotations of (1,1,0) have realizers {-5, -7, -10}, so
  agreement with any phase obeys 2^l <= x + 10. PER-WINDOW
  COROLLARY (segment reading; its composition lives on this page,
  prose-side of the kernel delivery): over any N-step window of a
  positive orbit from x_s with ones-density alpha, every maximal
  agreement block starting at value x_b has 2^{l_b} <= d x_b + a,
  and values obey the exact growth ledger
  2^o (x_j + 1) <= 3^o (x_s + 1) (o = odd steps so far; odd steps
  have x'+1 = (3/2)(x+1) exactly), so l_b <= log2(x_s + 1) +
  o_b (L3 - 1) + log2(d + a); the window splits at defects into
  segments each of length at most the block cap plus one (a segment
  is a maximal agreement block plus its terminating defect step, or
  a bare zero-agreement position — possible only for profiles all
  of whose rotations start with the same parity, a case that only
  ADDS defects), so its
  DEFECT COUNT is at least N/(log2(x_s + 1) + alpha N (L3 - 1) +
  log2(d + a) + 1) - 1, tending to 1/(alpha (L3 - 1)) - 1 as N
  grows: a positive constant per window, independent of N. Window
  exhibit from x_0 = 2^60 - 5, N = 3000: 1447 agreement blocks
  (block count under the maximal-agreement greedy tiling that
  _proof.md and the evidence code fix; other block conventions count
  the same window differently), maximal block 60 (the constructed
  prefix, never again).
  T4 (GENERAL q). The sign law is q-uniform: at q in {5, 9},
  q^k > 2^p forces x_w^{(q)} = c_w^{(q)}/(2^p - q^k) < 0. Censuses
  FENCED at p <= 8: q = 5 negative integer realizers {-1, -2} =
  the 5n-1 cycle {1, 2}; q = 9 realizers {-1, -2, -4} = the 9n-1
  cycle {1, 4, 2}.
  T2-sigma (SIGN LAW, both signs). The c-signed composite
  A^c_w(x) = (3^k x + c c_w)/2^p (c in {+1, -1}) has unique fixed
  point x_w(c) = c c_w/(2^p - 3^k), with the involution
  x_w(-c) = -x_w(c); for k >= 1,
  sign(x_w(c)) = c sign(2^p - 3^k). READ AS KILL + INHABITATION,
  never per-schedule existence: (kill, both signs) positive
  integer periodic cores at c = +1 live only on SUBcritical
  schedules, at c = -1 only on SUPERcritical ones; (inhabitation,
  both sides) {1, 2} <-> (1, 0) subcritical at c = +1; {1},
  {5, 7, 10}, and the 17-cycle supercritical at c = -1. The
  hypothesis is sign-free (the schedule is quantified with no
  reference to c); the sigma-swap c -> -c flips the criticality
  side via the involution. Per-schedule existence is NOT claimed:
  the subcritical schedule (1, 0, 0) has x_w = 1/5, no integer
  core.
  HONESTY CLAUSE (part of the statement). T3 forces Omega(1)
  defects per window against each FIXED periodic profile; the H2
  wall's pinch tolerates O(log N) defect density. So T3 does NOT
  close G2' — no contradiction is produced and none is claimed.
  What is new and load-bearing: (1) the wall statement sharpens —
  a G2' killer must read the APERIODIC BULK of the entropy class
  (near-supercritical words minus all periodic cores), not any
  fixed profile; (2) the sign coordinate at the periodic cores is
  a theorem, not an instinct. Adaptive (block-varying) profiles
  and the entropy class itself are NOT covered by T3.
  WHAT IS NOT CLAIMED. (1) Not a G2' kill (honesty clause);
  word-level realizability of O(log N)-defect words stands. (2)
  The census facts are FENCED at p <= 12 (q = 3) and p <= 8
  (q in {5, 9}): "positive integer realizers = {1, 2}" is a
  census datum about short periodic words, NOT a
  no-nontrivial-cycles claim — a nontrivial 3n+1 cycle would be a
  subcritical realizer at its own period, far beyond the census.
  (3) No claim that a divergent orbit's word avoids all
  near-supercritical structure — only fixed-profile agreement is
  bounded. (4) The words<->residues bijection is folklore
  (parity-vector); novelty is claimed for the sign framing (T2)
  and the exact floor (T3), not for the bijection. Machine caps:
  census p <= 12 at q = 3, p <= 8 at q in {5, 9};
  parity-consistency depth 26; bijection leg l <= 14; tight
  witnesses l in [3, 60] and l = 180; window exhibit N = 3000
  from 2^60 - 5. [map: T; q = 3 committed domain, sign law
  q-uniform]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T21:32:45Z
---

# theory/wall/wallb/d1/L260_schedule_rigidity

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L260_schedule_rigidity/_proof|_proof]]: Proof of L260 (schedule rigidity): the affine composite by letter
induction, the odd-denominator fixed point and the words<->residues
bijection giving the unique 2-adic realizer and rigidity, the
three-line supercritical sign forcing with the negation-conjugacy
census, the exact defect floor with attained tightness and the
per-window segment corollary, the q-uniform sign law, and the
c-signed sigma strengthening (involution, kill + inhabitation).

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/_index|evidence/]]: Machine evidence for L260: the composite/realizer algebra and the
words<->residues bijection (two independent evaluators), the full
p <= 12 census (positives {1, 2}; negatives = the three 3n-1
cycles), tight defect-floor witnesses to l = 180 with the exact
growth ledger and the 1447-block window exhibit, the q in {5, 9}
censuses, and the sigma block. Exact arithmetic everywhere.
Quick < 1 s, full ~2 s, exit 0 = green.

***

**Significance.** The sign-coordinate theorem the door was chartered
for. T1 says periodic parity schedules are RIGID: each has exactly one
2-adic realizer, the rational fixed point of its affine composite, so
no orbit floats a periodic schedule off its cycle — an
eventually-periodic word forces an eventual cycle. That rigidity leg
is not 3n+1-special:
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|the back
half of L172's proof of Lemma A (its Steps 4-6) proves the same
eventually-periodic-word-forces-eventual-cycle statement uniformly in
(a, k, sigma) — every parity-driven affine system (ax+k)/2^sigma with
odd a >= 3 and odd k, both normalizations, all integer seeds]] — the
family-uniform form to cite off the 3n+1 diagonal. T2 reads the sign
of that realizer: every supercritical periodic schedule (ones-density
above 1/L3) has a NEGATIVE realizer, so the periodic core of the H2
wall's top-density shape — the canonical (1,1,0)^inf word among them —
is integrally realized only on the minus sign, where the negation
conjugacy identifies the realizers with the 3n-1 cycles. The schedule
space is thereby a sign-consuming datum: any G2' killer that reads the
periodic core reads the sign of c, exactly the coordinate that
separates the realizing integers and the coordinate sign-blind
certificate families transport across. T3 makes the forcing
quantitative: a positive integer can agree with a fixed supercritical
profile only to logarithmic length (2^l <= d x + a, attained), so
every positive orbit is defect-forced against every fixed periodic
profile at an exact per-window floor. The arithmetic core of T2 is
also the constructive exhibit of the per-cell consumption-necessity
read of L157 proved forced — the supercritical minus-witness cells
(1, 1), (2, 3), (7, 11) are exactly the census cycles, and the
(7, 11) factor 139 = 3^7 - 2^11 up to sign is T2's own realizer
denominator there. A later reopening in the same door program
consumed T2 as its calibration leg; that reopening's own record lives
with its own claims, not here.
The words<->residues bijection underneath is parity-vector folklore;
what this claim stakes is the sign framing and the exact floor.

**Conventions.** T-steps throughout; the parity word records the
parity BEFORE each step; supercritical means 3^k > 2^p as an integer
comparison (equality is impossible), and L3 = log2 3 never decides a
committed sign — every sign decision in statement and evidence is an
integer power comparison. Realizers of period-p words are fixed points
of the p-step affine composite; "realizes w^inf, even eventually"
means some tail of the orbit's word equals w^inf. The margin identity
of the door-1 lane (2^E - q^r v_0 = c rho) is the INTO-1 special case
of T1's realizer statement.

**Scope.** q = 3 is the committed domain; the sign law itself is
q-uniform and its general-q census legs are stated at q in {5, 9}
under their own p <= 8 fence. All census facts are fences, never
completeness claims beyond their caps. One dependency repair is part
of the record: T2's negation-conjugacy step had
been recorded against an external cite naming the WRONG OBJECT — a
gauge conjugacy of a windowed-format operator (L175's terrain), not
the integer-orbit negation conjugacy T2 invokes; the cite is
reclassified as non-load-bearing shape/context, the integer-orbit
pairing law lives at L70 (bare id), and the mathematics rests on this
claim's own census legs together with the kernel leg at negative
integers. G0 (nontrivial cycles) stays priced outside this door's
lane; nothing here touches it, per What-is-NOT-claimed item (2).

**Area frame.** [[theory/wall/_index|The wall statement's coordinate proved
rigid: every supercritical periodic schedule realizes only on the minus
sign, so a killer that reads the periodic cores is reading the sign of c
— the exact datum the chapter says sign-blind certificate families
transport across instead of consuming]].

**Standing.** Proved (see [_proof.md](_proof.md)); kernel-checked in part
and recorded by its author (tier 0) -- a partial kernel warrant. The
declaration named in the `lean:` field exists in the Lean corpus: the
packaged 23-conjunct claim delivered under
lean/Collatz/Wall/L260_ScheduleRigidity/ (statement in `Statement.lean`
with named part defs, fidelity pins in `Fidelity.lean`), re-runnable
in-corpus, passing the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). Its independent whole-statement fidelity
audit is retained under
[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity/_index|evidence/verify/statement_fidelity/]]:
as of 2026-09-17T18:18:48Z the reviewer (fresh-context session, Claude
Fable 5.1; `report.md`) returned **refuted-as-stated** for the assertion
that `Collatz.L260.claim` renders the whole statement -- "every clause the
Lean does render is rendered at equal or greater strength with the card's
conventions intact", with no false conjunct, added hypothesis, or map,
index, fence or namespace discrepancy, but the per-window corollary and
window exhibit, the three rational-sign sentences and the
negation-conjugacy identity are not conjuncts of the named declaration;
the grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) graded the review **PASS**, declined tier 2 at that revision
and asserted no tier. The reviewer disclosed printing the whole card rather
than the `statement:` field alone, so the card body beyond the statement
(the grader names the Significance, Scope, Standing and Roadmap prose; the
printed file also carried the Area frame and Research paragraphs) reached
its context — this Standing paragraph then asserting tier 2 on an
unretained non-author statement audit and recounting earlier reviews as
returning refutation failed or without refutation, the Roadmap summing them
up as "all without refutation"; the grader ruled the overreach
non-contaminating: "The card is the frozen subject page itself, public
corpus content, not the author's private plans or sibling verdicts"; the
four delivery nuances are "also stated in the allowed `Fidelity.lean`
header (lines 22-27) and `Statement.lean` header, so the exposure added no
fidelity information the allowed set lacked"; "The Standing paragraph's
summaries of earlier reviews concern the mathematics, not the Lean
rendering, and cannot have supplied any finding"; and "The findings run
against the author's fidelity assertion, not with it" — and the record's
filing page states the ruling. So the 23 conjuncts the Lean statement
renders (T1 realizer, bijection legs, residue tower, rigidity; T2 kill and
fenced censuses; T2-sigma kill on both signs and involution; T3 unreduced
floor, tight family, phase floor, odd step, growth ledger; T4 fenced
censuses; the S5 cell datum) are kernel-proved at equal or greater strength
with conventions intact, while the per-window corollary clauses, the window
exhibit, the rational-sign sentences and the negation-conjugacy identity of
the card statement are not conjuncts of the Lean statement: the whole
statement is author-recorded. A future tier 2 needs those clauses packaged
as conjuncts or the statement re-scoped, then a fresh fidelity audit at its
own revision, graded by a separate grader, with the clean-checkout Lean
gate run by a non-author at promotion. Until 2026-10-07 the statement text
was unchanged since the reviewed revision (the lowering change of
2026-09-17T20:31:07Z changed only standing prose). On 2026-10-07 the
statement's per-window DEFECT COUNT limit was corrected from "tending to
1/(alpha (L3 - 1))" to "tending to 1/(alpha (L3 - 1)) - 1", the limit of
the displayed bound N/(log2(x_s + 1) + alpha N (L3 - 1) + log2(d + a) +
1) - 1 itself (still positive, as alpha <= 1 < 1/(L3 - 1)), with
_proof.md's per-window corollary corrected for the same slip, so the
statement differs from the reviewed text in that clause alone. On
2026-10-07 _proof.md's T1 realization step was corrected from an appeal
to "the same induction" for the fixed point's parity consistency to a
complete argument (the nested prefix classes of w^inf meet in one
2-adic point y, T^p(y) = y by uniqueness, and T^p = A_w at y, so
y = x_w); the statement and the Lean declaration are unchanged. On
2026-09-19 the axiom audit program (`lean/Audit/Main.lean`) began
admitting compiler axioms of the `native_decide` shape under the rule of
`docs/compiler_trust.md`, recording them in `lean/Manifest.json`; the 23
conjuncts the Lean statement renders reach the kernel through the three
classical axioms only, so the audit's result for them is unchanged. This
page's own evidence is the fresh integer harness below. Four disclosed
delivery nuances, all fidelity-preserving:
(i) the packaged floor is the unreduced primary form 2^l <= (q^k - 2^p) x +
c_w; the lowest-terms d x + a form is the swept companion
`defect_floor_reduced` with explicit odd-gcd hypotheses (identical at the
(1,1,0)^inf tight case); (ii) rigidity is packaged at s = 0, the eventual
form being its instance at x_s; (iii) T1's 2-adic uniqueness is delivered
in residue-tower form with
NO Z_2-completion declaration — the tower is the inverse-limit content;
(iv) T2, the kill, and the floor are stated q-uniformly, a strengthening
over the q = 3 committed domain, and the kernel tight family covers ALL l
>= 3, strengthening the machine caps. Consumer note (part of the record):
the per-window DEFECT-COUNT corollary's maximal-block/segment composition
lives PROSE-SIDE on this page — the kernel delivery is the growth ledger,
the block cap, and the abstract pigeonhole; a consumer citing L260 for the
defect-count corollary composes those pieces prose-side. The c = -1 census
is formalized on the equivalent c = +1-at-negative-integers side (this
page's own derivation route). Described scrutiny, none of it with a
retained record (revision, scope, verdict, grade), so none of it confers a
tier: a full-census verification (17 checks, own machinery, refutation
attempts including a hunt for a positive supercritical realizer over all
8190 words) and a tandem census attack (realizer sets reproduced exactly)
both returned refutation failed, with the honesty clause verified AS STATED
— the H2-vs-T3 gap is stated, not papered. A fresh-context refutation
review pressed three attack legs without refutation. A blind statement-only
reproduction (retained runnable under
[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/_index|evidence/verify/]]
as a reviewer harness, without a report or grade) rebuilt every pinned
numeric on its own machinery — the 8190-word census with both realizer
sets, per-member own-rotation realization and p-step closure, tight
witnesses l in [3, 60] and l = 180 by 2-adic AND letterwise legs, the
1447-block window, the q in {5, 9} censuses, the sigma block, and parity
consistency to depth 26. A mutation battery ran six mutant families
(exponent rule, strict floor, shrunk phase bound, sign-law overreach,
17-cycle denominator/length, window 1446/second-60) and rejected each by an
explicit integer witness. An own-design window attack re-derived the
per-window corollary from the two exact legs on the ALL-ONES profile — the
profile where bare zero-agreement positions actually occur — and the floor
held verbatim (worst window: 47 defects against a floor of 0.23), then
swept a 65-window adversarial (x_s, N) grid under a certified rational L3
enclosure (3^53 > 2^84, 3^306 < 2^485) verifying the growth ledger and the
per-block floor at every step: no refutation. Fidelity legs: the area
chapter's cite maps clause-for-clause at matching strength ("on a positive
orbit" carries T1's hypothesis; "minus sign" reads the sign law, not a
census overreach); the L157 cells (1, 1), (2, 3), (7, 11) and the
139-up-to-sign factor check out; the negation conjugacy is self-contained
in _proof.md; the Z_2-vs-residue-tower gap is exactly delivery nuance
(iii); the unreduced and reduced floors coincide at the (1, 1, 0) tight
case. Doors judged: the aperiodic-bulk door stands as filed — the review
confirmed it is exactly the honesty clause's residue, and nothing new
opens. What remains of G2' — adaptive profiles and the aperiodic bulk of
the entropy class — is the open door below.

## Roadmap

- [x] Proved and kernel-checked: the packaged 23-conjunct Lean claim
  passes the axiom audit, with all four delivery nuances disclosed as
  fidelity-preserving.
- [ ] Tier 2: the independent whole-statement fidelity audit of
  `Collatz.L260.claim` as of 2026-09-17T18:18:48Z is retained under
  `evidence/verify/statement_fidelity/` (verdict
  refuted-as-stated for the whole-statement rendering; grade PASS, no
  tier asserted). Tier 2 needs the per-window corollary, the window
  exhibit, the rational-sign sentences and the negation-conjugacy
  identity packaged as conjuncts, or the statement re-scoped, then a
  fresh fidelity audit at its own revision, graded by a separate grader,
  with the clean-checkout Lean gate run by a non-author at promotion.
  Tier 1 needs a report of an independent fresh-context refutation
  review and a grade; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [x] The described scrutiny is deep: full-census verification, tandem
  census attack, fresh-context refutation review, a blind statement-only
  reproduction retained as the reviewer harness under
  `evidence/verify/`, a six-family mutation battery, and an own-design
  window attack — all without refutation, none with a retained record.
- [x] The wrong-object dependency cite on T2's negation-conjugacy
  step is reclassified non-load-bearing; the mathematics rests on
  this claim's own census and kernel legs.
- [ ] The residue of G2' after the sign theorem and the defect floor —
  [[research/wall/wallb/d1/schedule_rigidity_l260/doors/aperiodic_bulk/_index|aperiodic_bulk]]:
  adaptive profiles and the entropy class minus all periodic cores.

**Next:**
1. Read bulk structure rather than fixed profiles — many profiles
   at once, or profile-free word statistics; the chained-floor
   theory of L261 (same lane) walks the first steps of that
   program.
2. Any attack from the periodic cores' side must read the sign of c
   (T2/T2-sigma) — sign-blind certificate families cannot close the
   door from there; price that constraint into any new killer
   design.

## Research

Approaches and exploratory work concerning L260 are collected in
[[research/wall/wallb/d1/schedule_rigidity_l260/_index|its research collection]].
