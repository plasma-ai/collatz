---
name: theory/g2_divergence/L562_saturated_stretch_survival
desc: |
  L562 (saturated-stretch survival): an exact binary seam proves
  that a 00-free odd Syracuse point has a 00-free image exactly
  on words 1^a(01)^m, with the exceptional a=1 power-of-two
  branch isolated, non-boundary re-entry only at a=2, and no
  three consecutive saturated points above 1.
tags: []
sources: []
id: L562
statement: |
  Let S be the plus odd Syracuse map on positive odd integers,
      S(x) = (3x+1)/2^v,  v = v_2(3x+1).
  Call a positive odd integer 00-free when its canonical binary word has no
  two adjacent zero digits.  Call it positionally saturated when its canonical
  word has the form
      x = 1^a (01)^m,  a >= 1, m >= 0.
  Thus 1 = 1^1(01)^0 is the boundary saturated word.  If x >= 3 is 00-free,
  write its word, from most to least significant digit, uniquely as
      x = 1^(a_0) 0 1^(a_1) 0 ... 0 1^(a_m),
      a_i >= 1, m >= 0.
  Then:
  (a) SURVIVAL DICHOTOMY.  S(x) is 00-free if and only if
      a_1 = ... = a_m = 1, equivalently if and only if x is positionally
      saturated, x = 1^a(01)^m with a = a_0.
  (b) THE a >= 2 BRANCH.  If x = 1^a(01)^m and a >= 2, then
      3x+1 = 2^(2m+1) (3*2^(a-1) - 1),
      v_2(3x+1) = 2m+1, and
      S(x) = 3*2^(a-1) - 1,
      whose binary word is 10 1^(a-1).  The normalized image S(x), unlike
      the displayed valuation, is independent of m.
  (c) THE a = 1 SIGN-SITE BRANCH.  If x = 1(01)^m >= 3 (so m >= 1), then
      x = (2^(2m+2)-1)/3 and 3x+1 = 2^(2m+2) exactly.  Consequently
      v_2(3x+1) = 2m+2 and S(x) = 1.  The unrestricted formula
      "v_2(3x+1) = 2m+1" is FALSE on this branch and would contradict
      S(x) = 1 by giving the even quotient 2.  Its smallest witnesses are
      x = 5,21,85,341, with valuations 4,6,8,10 rather than 3,5,7,9.
  (d) NON-BOUNDARY RE-ENTRY ONLY AT a = 2.  If x >= 3 is positionally
      saturated, then S(x) is positionally saturated and S(x) > 1 if and
      only if a = 2; in that case S(x) = 5 = 1(01)^1, independently of m.
      For a = 1 the image is the boundary fixed point 1, not a re-entry above
      1.
  (e) CONSECUTIVE STRETCH BOUND.  For every r >= 0 and every stretch of
      successive odd Syracuse points x_0,...,x_r with x_(i+1)=S(x_i) and
      x_i > 1 for every i, no three consecutive points are positionally
      saturated.  Equivalently, the stretch has at most two CONSECUTIVE
      positionally saturated points.  The bound is tight:
      13 -> 5 -> 1 and 53 -> 5 -> 1 each have two consecutive saturated
      points above 1.  "All points exceed 1" cannot be weakened to "only the
      initial point exceeds 1": 5,1,1,1 consists of saturated word shapes and
      can be extended indefinitely because S(1)=1.
  FENCES.  "Consecutive" is load-bearing: the stretch
      7 -> 11 -> 17 -> 13 -> 5
  has every point greater than 1 and three positionally saturated points
  7,13,5, while the stretch from x_0=1819 through 5 has five, namely
  2047,127,29,13,5; both have maximum consecutive run two.  No clause bounds
  a total number of saturated returns, orbit length, or descent, and no clause
  bears on Collatz divergence.
  [map: plus odd Syracuse map S; canonical binary words; v_2(3x+1);
  non-boundary means >1]
status: proved
tier: 0
lean: Collatz.L562.claim
depends_on: []
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T20:17:23Z
---

# theory/g2_divergence/L562_saturated_stretch_survival

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L562_saturated_stretch_survival/_proof|_proof]]: Elementary proof of L562 from a digit-by-digit seam identity
for 3x+1, including the exceptional a=1 carry branch,
survival dichotomy, non-boundary re-entry, consecutive bound,
and all boundary and total-count fences.

[[theory/g2_divergence/L562_saturated_stretch_survival/evidence/_index|evidence/]]: Deterministic exact-integer corroboration of L562 on every odd
00-free input below 2^18 in quick mode and below 2^22 in full
mode, including the exceptional a=1 sign-site, re-entry,
consecutive-run, total-count fence, and boundary witnesses.

***

**Significance.** On the \(00\)-free binary stratum, one Syracuse step retains
\(00\)-freeness on exactly the much thinner word family
\(1^a(01)^m\).  The surviving family then collapses to an image depending only
on \(a\), and a second non-boundary survival is possible only through the
single image \(5\).  This gives a universal local obstruction to three
consecutive saturated odd points above the fixed point.

**Vocabulary and relation to L541.** L541 is context only and is not a premise:
its phrase *full positional saturation* denotes the entire \(00\)-free
golden-mean language and its seam clause records a digit-sum identity.
Here *positionally saturated* is defined more narrowly as the surviving
subfamily \(1^a(01)^m\), and `_proof.md` proves the stronger digit-by-digit seam
from scratch.  The empty `depends_on` list is therefore intentional.  This
terminological distinction also prevents L541's separate four-triplings DFA
obstruction from being mistaken for the one-step dynamical result here.

**Sign-site.** Write \(3x+1=x+(2x+1)\).  The added \(1\) makes column zero sum
to \(2\), igniting a carry that \(00\)-freeness keeps alive through the whole
word.  At \(a=1\) that carry encounters no equal adjacent input digits before
the top, and the whole number becomes \(3x+1=2^{2m+2}\).  This is precisely
where the tempting unrestricted valuation \(2m+1\) fails; deleting or hiding
the \(+1\) loses the exceptional branch.

**How to verify.** From this claim directory, run
`python3 evidence/main.py --quick` for every odd \(00\)-free
\(3\le x<2^{18}\), or `python3 evidence/main.py --full` (also the default)
for every such \(x<2^{22}\).  The expected input/survivor counts are
6,763/89 and 46,366/131.  The checker uses exact integers, compares the seam
bit for bit, exercises both sides of the dichotomy, isolates both \(a\)
branches, and checks the re-entry, consecutive-run, boundary, and total-count
fences.  These finite runs corroborate; the proof carries the universal
quantifiers.

**What this claim does NOT assert.** The word **consecutive** cannot be
dropped.  The explicit \(7\)-stretch contains three saturated points, and the
\(1819\)-stretch contains five, while neither has a consecutive run longer
than two.  The result gives neither a bound on total saturated returns nor a
bound on orbit length.  It supplies no descent estimate, termination theorem,
density statement, or consequence for Collatz divergence.  The fixed point
\(1\) is deliberately outside the non-boundary re-entry clause; otherwise
\(5,1,1,1,\ldots\) destroys the consecutive bound.

**Area frame.** Within [[theory/g2_divergence/_index|the g2_divergence chapter]]
this is a local binary-language survival law, not a divergence mechanism.

**Standing and provenance.** Author-recorded (tier 0): no report or grade of
an independent verification is retained under `evidence/verify/`; what is
retained there is the reviewer's harness, the commissioner's corroboration leg
and the commissioner's disposition note, described below, with the reviewed
pages preserved under `evidence/assets/frozen_subject/`.  The
universal argument is elementary and self-contained; the executable grids are
finite corroboration and have not been substituted for proof.

The declaration named in the `lean:` field, `Collatz.L562.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide).  No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded.

**The described review.**  This card describes a review whose report and grade
are retained nowhere in this repository or its history: the commissioning
manager graded the report of an isolated fresh-context verifier against the
whole five-clause row plus its fences, frozen on 2026-07-27.  The verifier was
charged to refute; it read only bytes extracted from the tree of that date by
`git archive`, was isolated from the author throughout, and shared no
primitive with the author leg.  Its verdict was **refutation-failed**, and the
grade recorded the report contract-complete.

Clause (d) was adjudicated in its proved parse,
\[
 \bigl[S(x)\text{ positionally saturated}\ \wedge\ S(x)>1\bigr]\iff a=2,
\]
which is the reading fixed by the clause heading NON-BOUNDARY RE-ENTRY, by the
two flanking sentences, and by `_proof.md` §5.  The verifier's strongest attack
was the alternate English parse that detaches the biconditional from the first
conjunct; under that reading the row would be refuted at \(x=7=1^3\), since
\(S(7)=11=1011_2\) is not saturated.  The attack was mounted in full and failed
against the row as canonically read.  The verifier additionally flagged, as a
wording nit rather than a defect, that inserting *both* would close the
misreading; the graded bytes were the pinned bytes and the grade rode the parse
above, so no statement byte was changed by that promotion.

The \(a=1\) sign-site was re-derived from scratch by geometric sum —
\(x=(4^{m+1}-1)/3\), hence \(3x+1=4^{m+1}=2^{2m+2}\) exactly — confirming the
valuation \(2m+2\) and refuting the tempting unrestricted \(2m+1\), which would
emit the even value \(2\).  Both displayed fences were recomputed arrow by
arrow, including the long stretch from \(1819\), whose saturated members are
exactly \(2047,127,29,13,5\) with maximum consecutive run two.

**What is retained.**  Under
[[theory/g2_divergence/L562_saturated_stretch_survival/evidence/verify/_index|evidence/verify/]]
sit the verifier's harness `main.py`, adopted byte for byte, the commissioner's
corroboration leg `independent_nuclei.py`, and the commissioner's disposition
note (subject pin, verdict, grade outcome).  Both programs are legs, not a
report; the disposition is the commissioner's paraphrase, not the report or a
grade document, and its sentence that the filing promotes L562 to tier 1
describes that filing, not present standing; and the
verifier's report itself — its subject block, independence section and parts
(a)–(e) — is retained nowhere in the tree or its history, nor is any
countersign.  The grading leg's docstring speaks of
"the SEAM IDENTITY that carries my proof", so by its own words the grader was
the proof's author, not a grader distinct from author and reviewer as the tier
law requires.  The text of 2026-07-27 is not in this repository's history; the
reviewed pages are preserved as plain files under
`evidence/assets/frozen_subject/`, and the current statement is
byte-identical to the frozen statement while `_proof.md` differs from its
frozen copy only in its path prefix and the separator line below its heading,
so the subject text a future review would read is the text that was reviewed.

## Roadmap

- [x] The positional seam and survival dichotomy are proved from scratch.
- [x] The \(a\ge2\) and exceptional \(a=1\) branches are separated exactly.
- [x] Non-boundary re-entry, the consecutive bound, and every stated fence
  and boundary example are proved and have executable checks.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject date, paths
  and verdict, graded by a grader distinct from author and reviewer.
  The review described in Standing has none: the retained harness and
  corroboration leg there are legs, not a report, the disposition note is
  not a grade document, and the grader, by the grading leg's own words, was
  the proof's author.

**Next:** Nothing mathematical is open on this row: the statement is proved and
every fence has an executable check.  The open item is the verification record
above.
