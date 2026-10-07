---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion
desc: |
  L411 (TP, beyond-pair Christoffel exclusion; open): for every
  same-sign Farey-adjacent pair of lower Christoffel words u, v with
  |D(u) D(v)| >= 2 and all m, n >= 1, gcd(rho(u^m v^n),
  D(u^m v^n)) <= |D|/2 -- no rotation of u^m v^n is an integer
  cycle word, both maps 3x +- 1. Proof absent, statement unresolved:
  refuted-as-stated as of 2026-09-18 on its escape sentence (the
  T_{-1} 17-cycle has |D| = 139), not disproved; the small-slope
  grid is base-case coverage. Map: T, both signs.
tags: []
sources: []
id: L411
statement: |
  Conventions: T_c(x) = (3x + c)/2 for odd x, x/2 for even x,
  c in {+1, -1}; the parity word of an orbit stretch writes 1 at
  odd values, 0 at even; for a finite word w of length N with b
  ones, D(w) = 2^N - 3^b and rho_c(w) = c sum over the positions
  k with w_k = 1 of 3^{(number of ones after k)} 2^k, so that a
  periodic orbit of T_c with word w has value
  x_0 = rho_c(w)/D(w), and w is an INTEGER CYCLE WORD iff
  D(w) divides rho_c(w) (integrality at one rotation forces it at
  all, since T_c preserves integrality). The lower Christoffel
  word of slope p/q (gcd(p,q) = 1) is the length-(p+q) word with
  w_i = floor((i+1)p/(p+q)) - floor(ip/(p+q)). CONJECTURE TP: for
  every Farey-adjacent pair u, v of lower Christoffel words
  (|p_1 q_2 - p_2 q_1| = 1) with D(u) and D(v) of the SAME SIGN
  and |D(u) D(v)| >= 2, and for ALL m, n >= 1 and both signs c:
  gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D(u^m v^n)|/2. Hence no
  rotation of any u^m v^n is an integer cycle word. ENGINE (split
  rigidity): gcd(rho_c(w), D(w)) divides the splitting form
  X(u, v) = rho_c(u) D(v) - rho_c(v) D(u) at EVERY factorization
  w = u v. [map: T_c, both signs, named in-statement]
status: open
depends_on:
  - L1
created: 2026-07-24T12:25:00Z
updated: 2026-10-07T20:45:47Z
---

# theory/g0_cycles/L411_theorem_tp_christoffel_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/_index|evidence/]]: Machine evidence for L411: the TP gcd bound
gcd(rho_c(u^m v^n), D) <= |D|/2 checked over the exhaustive
small-slope Farey grid (p <= 13, q <= 8, m, n <= 3 quick; p <= 21,
q <= 13, m, n <= 4 full), both signs, exact integers -- base-case
coverage of an open statement, not a proof; verify/ holds the graded
review as of 2026-09-18.

***

**Significance.** The cycle side of the corpus prices periodic
words: the cycle equation of
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] (stated
there for the 3x + 1 shortcut map as a necessary condition, with
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]] transferring cycles
to the charter map) gives a periodic word its value rho_c(w)/D(w), and
L411's statement calls w an integer cycle word iff D(w) | rho_c(w); the
divergence-side kill of
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] closes the
Sturmian stratum for divergent orbits. TP is the CYCLES analog one
level above the periodic stratum: if true, it excludes, in one
uniform statement, every two-block Christoffel concatenation u^m v^n
(all rotations, both signs) from integer cyclehood -- so any new
cycle word would have to be word-combinatorially FAR from the
balanced/Christoffel family, not a perturbation of it. TP is open:
no proof is recorded, and the review as of 2026-09-18 (Standing) could
neither prove nor disprove it beyond the pairs involving a trivial
word. The known cycles are outside the family by their words, not by
the |D| = 1 fence: every two-Christoffel-block factorization of the
words of {1, 2} and {5, 7, 10} pairs D = +1 with D = -1 (the
same-sign clause); the eleven-element T_{-1} cycle through 17 (word
11110111000, D = -139) has no such factorization at all, while its
mirror -17 sits inside the family's trapping interval (x_u, x_v) for
twelve pairs with p <= 120; and the fence clause |D(u) D(v)| >= 2
removes only the pairs (0, 01) and (1, 011), on which the bound
holds for all m, n anyway.

**Statement notes (fidelity).** The source row of record is the
unified-killer row of the earlier record's cross-face armada, which
carries an independent fresh-context adversarial verification THERE
(its Tier 1; the split-rigidity engine was rediscovered four times)
-- standing this tree records but cannot warrant; no frozen report
in this tree supports that verification sentence, and the Standing
below does not lean on it. The
complementary-coverage clause (UK-1/UK-2, support law, 54 classes, Pillai
certificates) is recorded as the earlier record's coverage
inventory; its certificates stay with the earlier record and are not
re-run here. Two caveats declared by the source row travel with
the adoption and bind consumption: (a) a literature pass is owed
before mint-grade consumption -- the Halbeisen-Hungerbuhler 1997
Lemma 9 / Knight neighborhood has not been searched against this
statement; (b) UK-2's Rhin import is unverified against the French
original (22x slack, declared by the source), so UK-2 is a
declared-unverified literature import, not coverage of record.
The companion beyond-pair flank of the same lane (author-recorded,
with repaired scope) is deliberately NOT adopted as a clause: U4-C
proves every single ADJACENT-TRANSPOSITION defect of s^N
integer-cycle-free -- not the entire area-1 shell -- plus the gap-2
alphabet program ({1,4} closed completely; per-alphabet exclusion a
terminating procedure) and the executed P13 overflow repair with its
exact 1,086-scale all-empty census; that flank has no claim here, so
extending TP beyond the pair family is open work outside this
claim's scope. Declared repair: the statement field differs from
the text reviewed on 2026-09-18 by the removal, at the filing that
day, of the refuted clause "-- the known cycles escape exactly
through the |D| = 1 Catalan fence," from the "Hence" sentence, and
by the corrections of 2026-10-07 recorded in the Standing. The
inventory and caveat paragraphs moved out of the field on
2026-10-07 read, verbatim: "COMPLEMENTARY COVERAGE, recorded not
warranted: UK-1 (all tree pairs including mixed-sign at every
distance >= 2), UK-2 (the complete a^m b^k classification; its Rhin
import is unverified against the French original, 22x slack
declared), the support law and all-alphabet theorems (54 classes,
every tree T_e), exact equality gcd = gcd(Psi_a, Psi_b) on rigid
pairs, and 88 replayable Pillai certificates. SOURCE-DECLARED
CAVEATS, binding on consumption: a literature pass is owed before
mint-grade consumption (Halbeisen-Hungerbuhler 1997 Lemma 9 / the
Knight neighborhood); UK-2's Rhin import is unverified against the
French original (22x slack, declared)."

**How to verify.** `evidence/main.py` regenerates the small-slope
grid deterministically: all lower Christoffel words with slopes
p/q, p <= 13, q <= 8; every Farey-adjacent same-sign pair with
|D(u) D(v)| >= 2; every m, n <= 3 (`--full`: p <= 21, q <= 13,
m, n <= 4); both signs c; and checks
gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D|/2 with exact integer
arithmetic (thousands of cases; exit 0 = green; seconds quick,
under a minute full). The statement quantifies over ALL pairs and
ALL m, n >= 1 -- the grid is base-case coverage, not a proof, and no
proof is recorded; its 4176 quick cases are 856 distinct rotation
classes (the tested quantity is rotation- and sign-invariant), and
it omits the trivial words 0 and 1 (slopes 0/1 and 1/0), which the
statement's formula admits. The review's legs under
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
check the bound by two routes disjoint from `main.py`'s rho
summation, far beyond the grid and with the trivial words included
(route A: 467,840 concatenations with p <= 60, q <= 40, m, n <= 8
plus the unbalanced exponents (1, n), (m, 1) to 40 and (2, n),
(m, 2) to 24; route B: all m, n >= 1 at once for 11,733 pairs with
p <= 120, q <= 80), with rerun lines and exit codes on the record
page.

**Standing.** Open (conjecture): proof absent, statement unresolved,
not disproved. As of 2026-09-18 the statement was
**refuted-as-stated** by an independent fresh-context
refutation-charge whole-claim review (reviewer: fresh-context
session, Claude Fable 5.1; `report.md`), graded **PASS** with no
tier asserted by a separately spawned fresh-context grader (Claude
Fable 5.1; `grade.md`); the record is retained under
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]].
The verdict's exact defect, in the report's words: "the frozen
statement field asserts 'THEOREM TP' over an infinite family with no
proof anywhere in the subject and only base-case finite coverage
(finding 1, a demotion-on-sight checklist failure), and its
consequence sentence 'the known cycles escape exactly through the
|D| = 1 Catalan fence' is false by the exact witness of the
eleven-element T_{-1} cycle through 17 (finding 2)." The claim
folder as of 2026-09-18 held no proof page and no proof-material
page; the only evidence was the finite grid (p <= 21, q <= 13,
m, n <= 4), while the statement quantifies over infinitely many
pairs and all m, n >= 1. Of the inequality TP itself the record
says, in the law's words, "proof absent; statement unresolved": TP
is not disproved -- no counterexample exists in the grid, in the
reviewer's 467,840 + 12,240 exact concatenation checks beyond it, or
for all exponents on 11,733 pairs; it is implied by the
finiteness-of-cycles conjecture on Z; and the reviewer proved it for
every pair involving a trivial word, (0, 0^q 1) with q >= 2 and
(1, 01^p) with p >= 3, by elementary monotonicity of the odd
elements around a candidate cycle. The reviewer's own proof attempt
located the difficulty: under the same-sign hypothesis
x(u^m v^n) = (x_u Q + x_v P)/(P + Q) with P = 2^{m|u|} D(v^n) and
Q = 3^{n b_v} D(u^m) of one sign, so a counterexample is a
T-periodic integer strictly between x_u and x_v whose word is a
rotation of u^m v^n; those intervals already contain the known
cycles for many pairs and grow without bound along the Stern-Brocot
path to the critical slope 1/(log_2 3 - 1), so the uniform step is a
case of the cycle conjecture on Z. The escape sentence is false
because the 17-cycle has |D| = 139 and is outside the family only by
its word (no rotation of any power of it factors into two powers of
lower Christoffel words), while the fence clause removes exactly
(0, 01) and (1, 011), on which the bound holds anyway; the grader
confirmed the witness by its own affine fixed-point primitive. The
grader reran the author evidence and the reviewer's legs, ran its
own counterexample search (744 pairs, 18,600 concatenations, none
integral) and ruled: "The report meets the full contract, its
independence is intact (one exposure, ruled immaterial above), and
its verdict is warranted by what I checked". Tier asserted: "No tier
asserted. The verdict is refuted-as-stated, so this PASS is not a
tier-1 acceptance." The grade's condition 1 was applied at the
filing on 2026-09-18: the `status` field moved from `proved` to `open`, the
`tier` line is absent as the claim law requires while a claim is
open, this card is author-recorded with no tier, the grid is
described as base-case coverage, and the refuted clause is removed
from the statement field -- the one statement edit (Statement
notes), which makes the current statement a new frozen text this
record does not warrant at any tier. The grade's other repair items
stood on the Roadmap with the reviewed text in place until
2026-10-07. On 2026-10-07 the statement field was corrected against
the grade's condition 1 and the report's findings 1, 3, 6, 7 and 8
(`evidence/verify/refutation_review/report.md`, Findings): the label
from "THEOREM TP" to "CONJECTURE TP"; the "Hence" sentence from
"..., and the exclusion is floor-free (no value bound enters)" to
the non-integrality consequence alone (no argument supports the
clause); the ENGINE sentence's undefined "X(u, v)" to
"X(u, v) = rho_c(u) D(v) - rho_c(v) D(u)", the reviewer's candidate,
proved by the report's attack 10 to satisfy the divisibility at
every factorization, which does not by itself give TP; the
COMPLEMENTARY COVERAGE and SOURCE-DECLARED CAVEATS paragraphs from
the field to the Statement notes, verbatim; and the word length
from n to N, so that n is the exponent alone. The reviewer
disclosed one exposure -- while confirming the frozen subject its
`git show ... | grep` printed the card's front-matter lines
`status: proved` and `tier: 0` and L411's row of the frozen `wiki/standing.md`, after
every attack had run and every finding was drafted -- and the grader
ruled it immaterial by the content test (the exposed lines carry no
mathematics, no proof material and no author advocacy; nothing in
the report could only have come from them; neither the direction of
any attack nor the strength of the charge followed them). The
premise L1 (declared, consumed by no clause: the statement is
self-contained on T_c) read proved, tier 1, no stale mark, as of
2026-09-18, in the frozen and the live ledger alike. No claim declares
L411 in `depends_on`; the chapter index row (generated from this
card's `desc`, changed at that filing), `theory/wall/_index.md`
and the Halbeisen-Hungerbuhler 1997, Knight 2026 and Rhin 1987
library cards mention TP and consume nothing from it (the grade's
condition 4 on their wording was met on 2026-09-18, the day this
record was filed: `theory/wall/_index.md` and the
Halbeisen-Hungerbuhler 1997 card describe TP as an open claim with
no proof recorded, and the Roadmap item is checked); the grade also
finds the statement notes' sentence about the source row's external
verification unsupported by any frozen report in this tree, and this
standing does not lean on it. Recorded by the filing author; never
promoted by its own filer.

**Literature.** The owed pass's two legs are shelf-held, awaiting
execution rather than consumed:
the cycles shelf holds [[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen-Hungerbuhler 1997 (the Lemma 9 neighborhood)]] and [[../library/knight_2026_high_cycles/_index|Knight 2026]] -- the declared prior art this claim's binding literature pass must search before any mint-grade consumption; the hook is
prospective until that pass runs.
[[../library/rhin_1987_pade_effective_measures/_index|The Rhin 1987 card (claims checked on L328's direct read; proof not verified) documents the source chain behind UK-2's declared-unverified Rhin import (22x slack)]] -- a recorded
import, not coverage of record.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the exclusion front: the conjectured uniform statement that
would push cycle exclusion a level above the periodic stratum, onto
the two-block Christoffel concatenations]].

## Roadmap

- [x] The TP gcd bound checked in-tree on the exhaustive small-slope
  Farey grid, both signs, exact integers, zero violations --
  base-case coverage of an open statement, not a proof.
- [x] Fidelity fences drawn: the beyond-pair flank deliberately not
  adopted; UK-1/UK-2 and the coverage inventory recorded, not
  warranted.
- [x] Independent refutation-charge whole-claim review as of
  2026-09-18 filed under `evidence/verify/refutation_review/`:
  verdict refuted-as-stated (the escape sentence false by the T_{-1}
  17-cycle, |D| = 139; THEOREM TP without a proof, the grid
  base-case coverage), TP itself proof absent, statement unresolved,
  not disproved; grade PASS with no tier asserted; the reviewer's
  legs and run log and the grader's spot-check retained; status
  moved to open and the refuted clause removed from the statement
  field at that filing.
- [ ] A proof of TP for the pairs of non-trivial words, or a
  counterexample -- the load-bearing gap. The reviewer's interval
  lemma reduces TP for one pair to a finite orbit check on the
  integers strictly between x_u and x_v, but the intervals grow
  without bound along the Stern-Brocot path to the critical slope
  and already contain the known cycles, so a proof must use the word
  structure of the trapped periodic points; the trivial-word pairs
  are proved in the report.
- [x] The grade's statement repair items, applied on 2026-10-07
  (Standing): X(u, v) defined as the reviewer's candidate, the
  inventory and caveat paragraphs moved to the Statement notes, the
  "floor-free" clause removed, one letter each for the word length
  and the exponent, and the label CONJECTURE on the open statement.
- [ ] The grade's evidence repair item: extend `evidence/main.py` to
  the trivial words 0 and 1 and describe the grid as base-case
  coverage in its docstring.
- [x] The grade's condition 4 on the consumer pages:
  `theory/wall/_index.md` and the Halbeisen-Hungerbuhler 1997
  library card describe TP as open, not as a theorem or a result
  with a disposition; the chapter index row follows this card's
  `desc`, and the Knight 2026 and Rhin 1987 cards name L411 for its
  owed literature pass and its UK-2 import, not for its standing.
- [ ] The owed literature pass (Halbeisen-Hungerbuhler 1997 Lemma 9
  / the Knight neighborhood) -- binding before any mint-grade
  consumption.
- [ ] Verify UK-2's Rhin import against the French original (22x
  slack declared) if UK-2 is ever to become coverage of record.
- [ ] A fresh whole-statement refutation-charge review of the
  repaired statement under the verification contract, with a
  distinct grader, once a proof is recorded; the record as of
  2026-09-18 covers the reviewed text and asserts no tier.

**Next:**

1. A proof of TP for the non-trivial pairs, or a counterexample --
   the only item that changes the status; the reviewer's route B
   (`route_b_interval.py`) is the per-pair reduction to start from.
2. The literature pass -- it gates every mint-grade consumer and is
   the cheapest of the open items.
3. The evidence repair above, then the fresh review.
4. Any extension of TP beyond the pair family starts from the
   beyond-pair flank described in the statement notes, which has no
   claim here.
