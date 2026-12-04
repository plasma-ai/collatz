---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion
desc: |
  L411 (TP, beyond-pair Christoffel exclusion; proved, reviewed tier
  1): for every same-sign Farey-adjacent pair of lower Christoffel
  words u, v with |D(u) D(v)| >= 2 and all m, n >= 1, gcd(rho(u^m
  v^n), D(u^m v^n)) <= |D|/2 -- no rotation of u^m v^n is an integer
  cycle word, both maps 3x +- 1. Accepted by an independent
  whole-statement review and grade of 2026-10-21; no literature
  comparison made. Map: T, both signs.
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
status: proved
tier: 1
depends_on:
  - L1
created: 2026-07-24T12:25:00Z
updated: 2026-12-04T02:58:42Z
---

# theory/g0_cycles/L411_theorem_tp_christoffel_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/_index|evidence/]]: Machine evidence for L411: the TP gcd bound gcd(rho_c(u^m v^n), D)
<= |D|/2 checked over the exhaustive small-slope Farey grid (p <=
21, q <= 13, m, n <= 4 by default; p <= 13, q <= 8, m, n <= 3 with
--quick), both signs, exact integers -- finite support for a
statement whose proof is reviewed, not the proof; verify/ holds the
tier-1 review and grade of 2026-10-21 and the earlier review of
2026-09-18.

***

**Significance.** The cycle side of the corpus prices periodic words:
the cycle equation of
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] (stated
there for the 3x + 1 shortcut map as a necessary condition, with
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]] transferring cycles
to the charter map) gives a periodic word its value rho_c(w)/D(w), and
L411's statement calls w an integer cycle word iff D(w) | rho_c(w);
the divergence-side kill of
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] closes
the Sturmian stratum for divergent orbits. TP is the CYCLES analog one
level above the periodic stratum: it excludes, in one uniform
statement, every concatenation u^m v^n of a same-sign Farey-adjacent
pair u, v of lower Christoffel words with |D(u) D(v)| >= 2 (all
m, n >= 1, all rotations, both signs of c) from integer cyclehood, so
no integer cycle word is a rotation of such a concatenation; words
over opposite-sign pairs and perturbations of the family are not
covered. TP is proved at reviewed tier 1 (Standing).
The known cycles are outside the family by their words, not by the |D|
= 1 fence: every two-Christoffel-block factorization of the words of
{1, 2} and {5, 7, 10} pairs D = +1 with D = -1 (the same-sign clause);
the eleven-element T_{-1} cycle through 17 (word 11110111000, D =
-139) has no such factorization at all, while its mirror -17 sits
inside the family's trapping interval (x_u, x_v) for twelve pairs with
p <= 120; and the fence clause |D(u) D(v)| >= 2 removes only the pairs
(0, 01) and (1, 011), on which the bound holds for all m, n anyway.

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
the text reviewed on 2026-09-18 in that the filing that day struck
the refuted clause "-- the known cycles escape exactly through
the |D| = 1 Catalan fence," from the "Hence" sentence, and in the
later corrections recorded in the Standing. The
inventory and caveat paragraphs moved out of the field read,
verbatim: "COMPLEMENTARY COVERAGE, recorded not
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

**How to verify.** Read the proof of record on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index|the
positive_block_cones route]], the one the review examined, and the
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/fixed_proof_review/_index|review
and grade of 2026-10-21]], whose retained package reruns the
reviewer's independent finite leg with the standard library alone.
`evidence/main.py` regenerates the small-slope grid deterministically:
all lower Christoffel words with slopes p/q, p <= 21, q <= 13; every
Farey-adjacent same-sign pair with |D(u) D(v)| >= 2; every m, n <= 4
(`--quick`: p <= 13, q <= 8, m, n <= 3, reported as reduced coverage);
both signs c; and checks gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D|/2 with
exact integer arithmetic (20480 cases, under a minute; exit 0 =
green). The grid is finite support, not the proof; it omits the
trivial words 0 and 1 (slopes 0/1 and 1/0), which the statement's
formula admits. The legs of
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review/_index|the
earlier review of 2026-09-18]] check the bound by two routes disjoint
from `main.py`'s rho summation, far beyond the grid and with the
trivial words included (route A: 467,840 concatenations with p <= 60,
q <= 40, m, n <= 8 plus the unbalanced exponents (1, n), (m, 1) to 40
and (2, n), (m, 2) to 24; route B: all m, n >= 1 at once for 11,733
pairs with p <= 120, q <= 80), with rerun lines and exit codes on the
record page.

**Standing.** Proved at reviewed tier 1. The
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/fixed_proof_review/_index|independent
whole-statement review of 2026-10-21]], under a refutation charge on
the complete statement field and its supplied fixed proof, gives
**refutation-failed**, and a separate grade passes the whole review
with that verdict accepted; under `docs/verification.md` that PASS is
the tier-1 acceptance, and this card asserts no tier of its own. The
reviewer and the grader were independent, each using gpt-6-astra
in a distinct fresh context. The proof of record is the one the review
examined, on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index|the
positive_block_cones route]], where it stands unchanged; the record
retains it with the statement and both programs as examined. The
statement still names itself CONJECTURE TP: the label is the
statement's name from before its proof, kept because any edit to the
statement field would make a new subject the record does not cover,
and the claim is proved at reviewed tier 1.

The acceptance covers every clause of the statement: the gcd bound for
every same-sign Farey-adjacent pair with |D(u) D(v)| >= 2, all m, n >=
1 and both signs, the consequence that no rotation of u^m v^n is an
integer cycle word, and ENGINE at every factorization. It covers
nothing the record leaves out: no comparison with
Halbeisen-Hungerbuhler 1997 (Lemma 9) or Knight was made, so the
record warrants no literature fidelity, equivalence or novelty and no
source fidelity, and it gives no unrestricted g0 cycle conclusion, no
extension beyond the pair family, no Lean result and no tier 2. The
review ran the claim's grid over the full 20,480 cases by passing
`--full`, because the program then defaulted to its reduced grid; the
program has since been changed to run the full grid by default, with
`--quick` for the reduced one, a later change to the examined text,
whose examined form the record retains.

The
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review/_index|earlier
review of 2026-09-18]] examined an earlier text, labelled THEOREM TP,
with no proof recorded and a consequence sentence saying the known
cycles escape exactly through the |D| = 1 Catalan fence. It found that
text **refuted-as-stated**: the escape sentence is false by the
eleven-element T_{-1} cycle through 17 (|D| = 139), and the theorem
had no proof. Its grade passed the review with no tier asserted, the
refuted clause was struck at its filing, and the status moved to open.
The statement was repaired since, against that grade's condition 1 and
the report's findings 1, 3, 6, 7 and 8
(`evidence/verify/refutation_review/report.md`): the label to
CONJECTURE TP; the "Hence" sentence to the non-integrality consequence
alone; ENGINE's X(u, v) defined as rho_c(u) D(v) - rho_c(v) D(u); the
COMPLEMENTARY COVERAGE and SOURCE-DECLARED CAVEATS paragraphs moved to
the Statement notes, verbatim; and the word length written N. The
later review examined the repaired text with its proof. The premise L1
(declared, consumed by no clause: the statement is self-contained on
T_c) read proved, tier 1, at the examination. L1's closing sentence was
repaired after that examination, and L1 reads proved, tier 1, on the
graded review of its repaired statement.

**Literature.** The owed pass's two legs are carded, awaiting
execution rather than consumed:
the cycles shelf lists [[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen-Hungerbuhler 1997 (the Lemma 9 neighborhood)]] and [[../library/knight_2026_high_cycles/_index|Knight 2026]] -- the declared prior art this claim's binding literature pass must search before any mint-grade consumption; the hook is
prospective until that pass runs.
[[../library/rhin_1987_pade_effective_measures/_index|The Rhin 1987 card (claims checked on L328's direct read; proof not verified) documents the source chain behind UK-2's declared-unverified Rhin import (22x slack)]] -- a recorded
import, not coverage of record.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the exclusion front: the uniform statement that
pushes cycle exclusion a level above the periodic stratum, onto
the two-block concatenations u^m v^n of same-sign Farey-adjacent
Christoffel pairs with |D(u) D(v)| >= 2]].

## Roadmap

- [x] The TP gcd bound checked in-tree on the exhaustive small-slope
  Farey grid, both signs, exact integers, zero violations -- finite
  support, not the proof.
- [x] Fidelity fences drawn: the beyond-pair flank deliberately not
  adopted; UK-1/UK-2 and the coverage inventory recorded, not
  warranted.
- [x] Independent refutation-charge whole-claim review as of
  2026-09-18 filed under `evidence/verify/refutation_review/`: verdict
  refuted-as-stated on that earlier text (the escape sentence false by
  the T_{-1} 17-cycle, |D| = 139; THEOREM TP without a proof); grade
  PASS with no tier asserted; status moved to open and the refuted
  clause removed from the statement field at that filing.
- [x] The grade's statement repair items, applied since that review
  (Standing): X(u, v) defined as the reviewer's candidate, the
  inventory and caveat paragraphs moved to the Statement notes, the
  "floor-free" clause removed, one letter each for the word length and
  the exponent, and the label CONJECTURE on the then-open statement.
- [x] A proof of TP for every pair, supplied on the
  positive_block_cones route, and a fresh whole-statement
  refutation-charge review of the repaired statement with it, with a
  distinct grader: refutation-failed, grade PASS, the tier-1
  acceptance, filed under `evidence/verify/fixed_proof_review/` on the
  record of 2026-10-21.
- [x] The full grid as `evidence/main.py`'s default, with `--quick`
  for the reduced grid, the packaging debt the grade of 2026-10-21
  records.
- [ ] The earlier grade's evidence repair item: extend
  `evidence/main.py` to the trivial words 0 and 1.
- [x] The consumer pages state TP's standing as proved at reviewed
  tier 1 with the acceptance's limits: `theory/wall/_index.md` and the
  Halbeisen-Hungerbuhler 1997 library card; the chapter index row
  follows this card's `desc`, and the Knight 2026 and Rhin 1987 cards
  name L411 for its owed literature pass and its UK-2 import, not for
  its standing.
- [ ] The owed literature pass (Halbeisen-Hungerbuhler 1997 Lemma 9 /
  the Knight neighborhood) -- binding before any mint-grade
  consumption; the tier-1 record makes no comparison.
- [ ] Verify UK-2's Rhin import against the French original (22x slack
  declared) if UK-2 is ever to become coverage of record.
- [ ] `depends_on` declares L1, and no clause consumes L1: the statement is
  self-contained on T_c, as Standing says, and this claim has no Lean proof.
  The edge records context. Dropping it, and keeping the citation of L1 in
  Significance, would close this.

**Next:**

1. The literature pass -- it gates every mint-grade consumer and is
   the cheapest of the open items.
2. The evidence repair above (the trivial words in `main.py`).
3. Any extension of TP beyond the pair family starts from the
   beyond-pair flank described in the statement notes, which has no
   claim here.
