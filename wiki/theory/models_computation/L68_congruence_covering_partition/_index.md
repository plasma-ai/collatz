---
name: theory/models_computation/L68_congruence_covering_partition
desc: |
  L68 (congruence-covering partition): residues mod 2^k partition exactly
  into first-dip classes at the Beatty levels plus the never-dipped set
  ND_k, machine-certified to k <= 22/12/12 on the rigs (3,+1), (3,-1),
  (5,+1), with lattice DP to k = 40; the sign of b enters the partition
  sets: full rays for b = +1; for (3,-1) ray covering fails on exactly 48
  finite pieces with a dipping member, j <= 12. Map: shortcut T_{m,b},
  LSB-first residue words.
tags: []
sources: []
id: L68
statement: |
  Fix the shortcut (T-form) map of odd step data (m, b), m odd,
  b odd: T_{m,b}(x) = x/2 for even x, (m x + b)/2 for odd x, and
  the three rigs (m, b) in {(3, +1), (3, -1), (5, +1)}. A residue
  class c mod 2^j has a well-defined odd-step count a_j (the
  parities of the first j T-steps agree across the class, by the
  affine identity T^j(c + t 2^j) = T^j(c) + t m^{a_j}); the class
  DIPS at level j iff 2^j > m^{a_j}, first-dips at j iff j is its
  least dip level, and is never-dipped through k iff it has no dip
  level j <= k. Encode classes c mod 2^k as words of EXACTLY k
  letters over {0, 1}, the LSB-first base-2 digits of c -- all 2^k
  words are in the domain (residues with leading zeros, NOT
  canonical integer encodings). THEN, per rig and per level k up to
  the horizon -- k <= 22 for (3, +1), k <= 12 for (3, -1) and
  (5, +1) -- the following are machine-certified: (P1) the residues
  mod 2^k partition exactly into the first-dip classes at levels
  j <= k and the never-dipped set ND_k, presented as fixed-length
  automata; (P2) the partition is exact by measure: the per-level
  class counts g(j) and the survivor count N(k) satisfy
  sum_{j <= k} g(j) 2^(k-j) + N(k) = 2^k as exact integers; (P3)
  the levels with g(j) > 0 are exactly the Beatty staircase
  {j : exists a >= 0 with 2^(j-1) <= m^a < 2^j} (finite-data, in
  range); (P4) N(k) and g(j) equal the output of an independent
  lattice DP over (level, odd-step count), which for m = 3 runs to
  k = 40 and reproduces the recorded survivor table -- including
  N3(19) = 14,990, N3(20) = 27,328, N3(21) = 46,611,
  N3(22) = 93,222 (enumeration-grade and automaton-grade
  CONFIRMATION of recorded values, not first computation) and
  N3(40) = 6,402,835,000 -- and the minimal ND_k automaton sizes
  are the exact sequence 3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40,
  74, 111, 112, 220, 322, 323, 582, 583, 1117, 1581, 1582
  (m = 3, k = 1..22). LAYER 2 (sign-consuming, member thresholds):
  writing T^j on a class as n -> (m^{a_j} n + rho_j)/2^j, for
  b = +1 every rho_j >= 0, so the members of a drift-dipped class
  that dip at its level form a full ray
  {n in the class : n >= threshold}; per FIRST-DIP class, evaluated
  at its first-dip level, the folded effective threshold satisfies
  lo(c) <= 1 with max exactly 1 (m = 3 to k <= 18, m = 5 to
  k <= 12; the max is attained exactly by the classes whose
  representative is a T^j fixed point). For (3, -1) ray covering
  FAILS on finite pieces: at a level j with d = 2^j - m^{a_j} < 0
  and rho_j < 0, among the POSITIVE members of the class exactly
  those with 1 <= n <= U dip, U = ceil(rho_j / d) - 1 (every
  negative member dips); a PIECE ENTRY is a (level, class) pair
  with d < 0, rho_j < 0 and a member of the class in [1, U]. The
  inventory is exactly 48 level-(j <= 12) piece entries, first
  witness at level 3, class 2 mod 8, U = 9; for comparison, 1,755
  pairs at j <= 12 have d < 0, rho_j < 0 and U >= 1 (a nonempty
  interval that need not meet the class) and 1,767 the bare sign
  conditions d < 0 and rho_j < 0. Layer 1 is identical
  for (3, +1) and (3, -1) per k <= 12 in its NUMERICS -- counts
  g(j) and N(k), staircase occupancy, and minimal automaton sizes
  -- but NOT as a set system: the partitions themselves differ from
  k = 2 on (the residue 1 first-dips at level 2 under (3, +1) and
  never dips through k = 12 under (3, -1); ND_2 already
  differs as a language, {'11'} vs {'10'}; the definitional
  classification disagrees on exactly 2 / 4 / 2048 residues at
  k = 2 / 3 / 12). The numeric invariance is a parity-word
  phenomenon -- the drift condition reads only a_j, and parity
  words biject with classes (L21) -- not a residue-level one; the
  sign of b enters the sets at layer 1 and the member thresholds
  at layer 2. [map: shortcut T_{m,b}; fixed-length LSB-first
  residue words, leading zeros included]
status: proved
tier: 1
depends_on: [L21]
created: 2026-07-23T17:30:00Z
updated: 2026-10-31T20:25:08Z
---

# theory/models_computation/L68_congruence_covering_partition

[[theory/models_computation/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/_proof|_proof]]: Proof of L68: well-definedness of the class data (affine step
identity), the exact partition of residues mod 2^k into first-dip
classes and ND_k, the staircase identity for nonempty first-dip
levels, the layer-2 ray/piece dichotomy from the sign of rho, and
the reduction of the per-k automaton and count content to the
machine checks the evidence re-establishes on every run.

[[theory/models_computation/L68_congruence_covering_partition/evidence/_index|evidence/]]: Machine evidence for L68: alive-class enumeration with exact
orbit data, survivor tables and exact |ND_k|min, staircase and
partition arithmetic, definitional oracle to k = 10, lattice DP
to k = 40, layer-2 dichotomy (first-dip lo sweep with its
attainers, coverage sweep, the 48 (3, -1) piece entries with the
1,755 / 1,767 comparison counts, member-side sweep to n < 2^16),
the set-system diff between the b signs (2/4/2048 at k = 2/3/12),
and mutation probes; quick ~0.1 s, full ~0.6 s.

***

**Significance.** This is the class-level presentation of the descent
frontier: it names, per modulus 2^k, exactly which congruence classes
are already forced to dip by class drift alone and which survive, and
it ships the survivor set as a minimal automaton with exact counts.
Two structural facts carry the weight. First, the partition layer's
NUMERICS are blind to the sign of b -- counts, staircase occupancy,
and minimal automaton sizes are identical for (3, +1) and (3, -1) --
so no coverage argument built from partition counts alone can
distinguish 3n+1 from 3n-1. The invariance is a parity-word fact,
not a residue fact: the drift condition reads only the odd-step
count a_j, and parity words biject with classes
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21, whose
Terras-bijection convention and survivor tables this page consumes]]),
but a_j itself depends on b through the orbit parities, and the partitions
differ as set systems from k = 2 on (1 mod 4 separates the signs;
the evidence pins the exact diff counts). An argument consuming the
partition SETS can therefore see the sign; one consuming only the
counts cannot, and must consume the layer-2 member thresholds
(rho_j >= 0 for b = +1 gives full rays; for b = -1 the rho_j < 0
instances whose class meets [1, U] are the finite-piece failures)
or it proves too much.
Second, the survivor counts
tie the automaton presentation to the independently derived
obstruction ledger: the counts here cross-validate the survivor data
of L21 (and the b = +1 threshold-slack datum re-derives
[[theory/models_computation/L20_dk_exactly_regular/_index|the M_c in
{0, 1} boundary fact of L20]]) through a DP that shares no code or
representation with either. The dip condition depends on a class
only through its odd-step count, so survivors are counted by a
pure lattice walk -- that collapse from residue enumeration to a
two-parameter DP is what makes the k = 40 cross-check cheap and
exact.

**Conventions.** ND_k and the first-dip families are languages of
words of exactly k letters over {0, 1}: the LSB-first base-2 digits
of the residue c mod 2^k, leading zeros included. These are RESIDUE
encodings -- all 2^k words are in the domain, and no canonicity
restriction applies (unlike the canonical integer encodings of L67).
Automaton sizes are states of the minimal complete DFA (dead sink
included). Class language: a class dips when its drift forces every
sufficiently large member below itself within k steps; ND_k says
nothing beyond level k, and individual members of a never-dipped
class may still dip at horizons > k. All statements here are per
fixed k; observations across k carry the finite-data label.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent frontier this claim presents class-wise:
the partition layer whose sign split the area's coverage arguments
must respect]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.1 s;
default = full ~0.6 s measured). It expands alive classes
level-by-level carrying exact orbit values (asserting the affine
sibling identity against direct T-orbit simulation on every instance
with representative <= 2^14), rebuilds ND_k and its minimal sizes by
suffix-language hash-consing (cross-checked against generic Moore
minimization and exact path counts at k = 6), checks the partition
arithmetic and the Beatty staircase at every level, compares
membership against a definitional per-class drift oracle on all 2^k
residues (k <= 10), runs the independent lattice DP (m = 3 to
k = 40), sweeps ALL classes with exact (a_j, rho_j) for the layer-2
ray/piece dichotomy -- for (3, -1) testing whether [1, U] meets the
class, so pinning the 48 piece entries at j <= 12 with their
per-level split beside the 1,755 pairs with U >= 1 and the 1,767
with the bare sign conditions, and that none lies in a class
never-dipped through its level -- re-derives the 48 pairs member-side
by direct orbit simulation of every n < 2^16 and checks that each
such member is ray-covered at some drift-dip level <= 12, sweeps
every FIRST-DIP class at its first-dip level for the statement's
lo(c) <= 1 predicate (pinning the T^j-fixed-point attainers and
reconciling the sweep count with sum g(j)), diffs the
(3, +1)/(3, -1) partitions as set systems by a definitional
per-residue classifier (pinning the 2/4/2048 counts and the
residue-1 witness at k = 2 and k = 12), and runs two
mutation-falsifiability legs. The recorded N3/N5 survivor tables it
pins are the data of L21.

**Standing.** Tier 1 on a filed record: the whole statement field, the
Conventions paragraph, [_proof.md](_proof.md) and the author evidence as of
2026-09-19T01:16:09Z -- the text as repaired after the refutation of
2026-09-18, unchanged since -- survived an independent fresh-context
refutation-charge whole-claim review (reviewer: fresh-context session, Claude
Fable 5.1; `report.md`; thirteen attacks and ten planted controls; verdict
**refutation-failed**, written in full), graded **PASS** with tier 1 asserted
by a separately spawned fresh-context grader (Claude Fable 5.1; `grade.md`),
distinct from author and reviewer: "a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed is the tier-1
acceptance; the card records tier 1 citing this grade and asserts none of its
own." The record -- report, grade, the reviewer's leg `verify_L68.py` with
its transcript, the planted-controls runner with its transcript and the ten
controls as unified diffs beside the reviewer's recorded outcomes, the
author-evidence transcripts, and the grader's recount `grader_recount.py`
with its transcript and its rerun of the reviewer's leg -- is retained under
[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the grade's six conditions and how each is met, the
dependency rows as read and as live, the rerun line, interpreter and exit
code of each leg, the disclosed exposure with the grader's ruling, and the
filing edits; this card records the tier citing that grade and report and
asserts none of its own, and the filing supplies none. The review, as the
report reads: the affine identity and the class/parity-word bijection
re-derived on Z for all odd (m, b); P1 at the set level to k = 22 by direct
vectorized orbit simulation of every residue (the author's own set-level
check stops at k = 10); P2 with g and N from separate arrays; the P3
staircase by an independent set; the P4 counts by three routes (direct
classification, a backward memoized DP to k = 40 with N3(40) = 6,402,835,000
and the k = 40 identity, exhaustive parity-word enumeration to k = 24); the
minimal sizes by global Moore-style refinement and residual-set counting; Q1
(rho >= 0); Q2 (lo <= 1, max 1, the attainers exactly the fixed-point classes
(1, 0), (2, 1) for m = 3 and (1, 0), (5, 1), (7, 13), (7, 17) for m = 5, no
strict T^j(c) > c case) -- the strongest attack; Q3-Q6, the (3, -1) pieces by
member-side and class-side routes (48 / 1,755 / 1,767 / 12 with U = 0; the
per-level split 3:1, 4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5, 11:18, 12:8; the
first witness (3, 2 mod 8, U = 9) unique at level 3; the largest piece member
92, so the n < 2^16 sweep is complete; every member in [1, U] dips and the
first above U does not; negative members dip; none in a never-dipped class;
all ray-covered at some drift-dip level <= 12); R1-R3, the sign split
(T_{3,-1}(n) = -T_{3,+1}(-n) to |n| <= 10^5; the diff counts 2 / 4 / 2048;
ND_2 {'11'} vs {'10'}; the residue 1); proof-text probes; the evidence
harness with ten planted controls -- six caught (recorded N3(19) off by one,
the dead sink dropped, U off by one, lo with floor, the rho recurrence sign,
the diff constant 2047) and four passing as mathematically equivalent
rewrites (`>` to `>=` in `expand` and in the DP, `least = cc` without the
c = 0 substitution, representative 0 for c = 0 in `classify_residue`); and
the dependency reading; with the author evidence rerun (`--quick` exit 0, 42
checks; full exit 0, 43 checks) and the reviewer's leg (exit 0, 88 check
lines). The grader reran the author evidence and the reviewer's leg,
recounted every figure by its own pure-Python route (level-by-level growth
with every child classified by its own orbit, whole-modulus brute force at
k = 10, 14, 18 and 8, 12, residual-set minimal sizes, a forward parity-word
DP to k = 40, every layer-2 and sign-split figure), and re-derived by hand
the affine identity and bijection, the piece bound U with the completeness of
the inventory, the lo identity and the Finding 1 witness. Seven findings,
none load-bearing; Finding 7's L20 over-declaration is applied in
`depends_on` (the unused `STAIRCASE` constant it also names is unchanged), no
other finding is applied, and Findings 1 and 2 stand as reviewed: (1)
Minor, proof section 4's third bullet, "If d < 0 and rho_j >= 0, no member
dips at level j", is false for negative members on Z (witness (3, +1), class
3 mod 4 at level 2, whose member n = -5 has T^2(-5) = -10 < -5), true for
positive members, consumed by no statement clause; (2) Low, the
class/parity-word bijection is attributed to L21 (the statement's "(L21)",
the proof's "the L21 bijection"), whose statement states no bijection clause
and is scoped to (3, +1), while section 1 of the proof supplies it for every
odd (m, b) through an unwritten odd-t injectivity step; (3) Low, evidence
design, the two P2 identity legs hold by construction and cannot detect a
wrong drift decision, P2's content riding on the g/N cross-checks; (4) and
(5) informational (set-level P1 certification in the evidence stops at
k = 10, the reviewer's route confirming the sets to k = 22; `tools` pulls
in `typer` and `plasma-wiki`, undeclared on the evidence page); (6) an
observation, no defect (R1 is a theorem by the conjugacy
T_{3,-1}(n) = -T_{3,+1}(-n), so the finite-data label is conservative); (7)
informational (L20 was over-declared and `STAIRCASE` is unused). The grade adds
two inert observations: proof section 5's "the survivor tables being the
data of L21" covers the m = 5 table L21 does not supply, and the statement's
CONFIRMATION parenthetical for N3(19), N3(21), N3(22) points at no card
pinning N3(21) or N3(22), "a novelty disclaimer, not a mathematical clause".
The three proof-text repairs the grade names as optional (Finding 1: "no
positive member dips at level j"; Finding 2: the injectivity sentence stated
in section 1 and cited in place of L21; section 5: only the m = 3 table
attributed to L21) are recorded on the Roadmap, not applied; if made, this
paragraph will say the current proof text differs from the reviewed text at
those places. The reviewer disclosed one exposure and the grader ruled on
it, both recorded on the record page: after all attacks and before the
report was written, while confirming frozen bytes, three non-mathematical
items outside the extraction reached the reviewer -- (i) the cut `verify/`
paragraph of `evidence/_index.md`, naming an earlier harness "that confers no
tier" and a graded review of 2026-09-18 "with nine mutation probes and the
grader's recount"; (ii) the subject line of the repair commit of
2026-09-19T01:16:09Z, "Repair L68's (3, -1) piece-inventory clause as the
review's grade sketched"; (iii) L68's own `standing.md` row (proved, tier 0)
-- and the grader ruled: "**Materiality ruling: immaterial**, by the content
test. None of the three items carries mathematical content (no witness,
count, formula or finding). Nothing in the report could only have come from
them ... The attack directions did not follow the exposure ... The refutation
charge was applied in full (a false proof sentence found, ten planted
controls run). The reviewer's saved transcripts ... are consistent with the
stated order. No fresh reviewer is required." The current statement field,
Conventions paragraph, [_proof.md](_proof.md), `evidence/_index.md` (outside
its generated `verify/` row) and the three evidence files are the reviewed
text as of 2026-09-19T01:16:09Z: since that date this folder has changed only
in this card's `tier:` and `depends_on:` lines, `updated:` stamp, Standing
and Roadmap, the description and standing prose of
`evidence/verify/_index.md`, the earlier record page's description, stamp and
one pointer paragraph, the generated
`verify/` row and stamp of `evidence/_index.md`, and the added record; any
edit to the statement field is a new frozen subject under the
frozen-statement rule (`docs/verification.md`, Grading and claim standing)
needing its own review, while a correction confined to reviewed bytes outside
it, made as the grade specifies and disclosed here as the place where the
current text differs from the reviewed text, leaves the acceptance in force.
The premises: L21 is consumed for the anchors N3(20) = 27,328 and N3(40) =
6,402,835,000 in its statement field (both recomputed) and cited, inexactly,
for the bijection that section 1 proves (Finding 2); L20 is context only,
the Significance paragraph's comparison of this page's b = +1 threshold-slack
datum with L20's M_c in {0, 1} boundary fact, and `depends_on` does not
declare it (Finding 7). Both read proved, tier 1, no stale mark, as the record
read them as of 2026-09-19T01:16:09Z, as the grader read them in the live
ledger as of 2026-09-19T01:21:48Z, and in the live ledger at this landing
(`wiki/standing.md` as of 2026-09-19T02:44:11Z, the tip
this filing builds on, and as regenerated at this landing), their records
retained under
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/_index|L20's refutation_review/]]
and
[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review/_index|L21's refutation_review/]].
The acceptance rests on L21 at tier 1 with no stale mark, and the grade is
written conditional on the premise rows (its second condition); under
`docs/verification.md`, Grading and claim standing, if a load-bearing premise
later falls to tier 0 for want of a retained record rather than by
refutation, the acceptance stays in force and this card discloses the
premise's live standing, the grade being governed by its condition; a
refutation of L21 would make L68 stale; L20's standing bore on the acceptance
only through the grade's second condition, met at filing, and a refutation of
L20 would reach this page only through L21. No Lean declaration exists for
this claim; tier 2 is not in question.

As of 2026-09-18 the statement was **refuted-as-stated** on
its (3, -1) piece-inventory clause by an independent fresh-context
refutation-charge whole-claim review (`report.md`), graded **PASS** with no
tier asserted by a separately spawned fresh-context grader (`grade.md`); the
record is retained under
[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]].
The refuted clause read "For (3, -1) ray covering FAILS on finite pieces
(levels j with 2^j < m^{a_j} and rho_j < 0, where exactly the members
1 <= n <= U dip): the inventory is exactly 1,755 level-(j <= 12) piece
entries", and the proof sentence "Nonempty pieces (U >= 1) are exactly the
ray-covering failures" fell with it: 1,755 counts the (level, class) pairs
with d = 2^j - m^{a_j} < 0, rho_j < 0 and U = ceil(rho_j/d) - 1 >= 1, a
predicate the statement did not state; only 48 of them have a member of the
class in [1, U], so at the other 1,707 no member dips and ray covering does
not fail; under the literal parenthetical without the U qualifier the count
is 1,767. Exact witness: level 3, class 5 mod 8 (parity word 1, 1, 0,
a_3 = 2, d = -1, rho_3 = -5, U = 4), whose members 5, 13, 21, 29, ... have
T^3 = 5, 14, 23, 32, ..., none below itself. The grader reran the evidence
(exit 0 in both modes), recounted the three figures by direct orbit
simulation with its own script (`recount.py`, filed), confirmed the witness
and the first witness (level 3, class 2 mod 8, U = 9), and ruled the defect
"a disproof of the clause, not merely a defective proof of a true statement;
under the grading law that is refuted-as-stated". Every other clause survived
the review's twelve attacks -- the affine identity and rho recurrence on Z,
P1-P4 at every stated horizon (a per-residue direct-orbit reproduction to
k = 22 and a parity-word DP to k = 40, both disjoint from the evidence's
route), all 22 survivor counts and automaton sizes, N3(40), the staircases,
the b = +1 layer 2 (rho >= 0, rays, lo <= 1 with max 1 attained exactly by
the fixed-point classes), the first witness, the 401 / 1,755 counts under the
U >= 1 predicate, the DC1 numeric identity (in fact to k = 22 and, by
T_{3,-1}(n) = -T_{3,+1}(-n), for all k), the ND_2 languages and the
2 / 4 / 2048 diff counts (in fact 2^{k-1} for every k) -- and that survival
confers no tier on the frozen statement. After that refutation the clause was
repaired, exactly as the grade sketched and as the record's own recounts had
computed it, and the current text differs from the reviewed text as of
2026-09-18 in these places and, beyond the `updated:` stamps, no others. The
statement's piece clause now defines a piece entry as a (level, class) pair
with d < 0, rho_j < 0 and a member of the class in [1, U], reports 48 level-(j
<= 12) piece entries with the first witness unchanged, names 1,755 as the
count of pairs with U >= 1 and 1,767 as the count under the bare sign
conditions, and states the positive domain of the piece sentence (Finding 7);
the statement's 1 mod 4 parenthetical now names the residue 1 (Finding 3); no
other clause changed -- the horizons, P1-P4, the b = +1 layer 2, the layer-1
sign split and every number outside the piece clause read as they did on
2026-09-18. The proof's section 4 piece bullet argues the new definition,
records the class 5 mod 8 counterexample to the U >= 1 gloss, rewords the
first-witness sentence (the class 2 mod 8 is even and first-dips at level 1
inside 0 mod 2; at level 3 it is not drift-dipped while T^3(2) = 1 < 2;
Finding 2), and records two computed facts pinned by the evidence: none of the
48 lies in a class never-dipped through its level, and every dipping member of
a piece entry is ray-covered at some drift-dip level <= 12, verified for
members n < 2^16; the proof's sign paragraph names the residue 1 likewise.
`layer2_sweep` in `evidence/util/ndk.py`, which as of 2026-09-18 counted the U
>= 1 predicate and never asked whether [1, U] meets the class, now tests that
membership and returns the piece entries with the two comparison counts and
the never-dipped count; a new `piece_members` sweep there re-derives the
entries member-side by direct orbit simulation of every n < 2^16, with no
affine data, and tests ray covering; `evidence/main.py` pins 48 (22 at j <=
10) with its per-level split, 1,755 (401) and 1,767 (411), the never-dipped
fact, the member-side agreement and the covering fact in five checks, names
the residue 1 in its DC2 leg and pins it at k = 12 as well as k = 2, and
reports the new runtimes. This card's `desc` changed with the clause, as did
the `desc` and the `util/ndk.py` sentence of `evidence/_index.md` (its
`verify/` link row, a generated view, lay outside the reviewed text). The
repaired statement is a new frozen subject: the `refutation_review/` record
examined the reviewed text and warrants no tier for this one, and the
reviewer's closing assessment that a statement so repaired "would in my
assessment survive this review" is an opinion inside the record, not a review
of the repaired text. The fresh blind review of the repaired statement, filed
under `evidence/verify/` with its own report and grade, is the
`refutation_review_2/` record above, and its grader's PASS is
the tier-1 acceptance of the repaired statement.
The earlier retained harness under `evidence/verify/` still pins 1,755
under the U >= 1 predicate as a leg (the folder as of 2026-09-18 contains
neither 48 nor 1,767); the 48 was first computed inside the record
(`recount.py`, `pieces_members.py`, `pieces_bruteforce_members.py`), and the
evidence's re-establishing it on every run is author evidence, not a review.
One minor finding stands as reviewed on that record page: the attribution of
the (3, -1) class/parity-word bijection to L21, whose statement is scoped to
(3, +1) (section 1 of [_proof.md](_proof.md) supplies it for every odd (m, b)
via an unwritten two-line injectivity step), the same attribution the later
review records as its Finding 2. L20 and L21 read tier 1 with no stale mark
as that record read them as of 2026-09-18 and in the live ledger at that
landing; that record has L21 consumed for the bijection sentence and as the
source of the pinned survivor tables, L20 as context only. Its reviewer
disclosed no exposure and its grader's content test found none (nothing in
the report could only have come from excluded material).

The mathematical content is machine-certified structure at fixed finite
levels: what this page warrants is exactly what its evidence re-establishes
on every run -- the partition, the counts, the staircase, the minimal
automaton sizes, the DP agreement, and the layer-2 threshold data (the
b = +1 lo bound and the (3, -1) piece inventory of 48 with its comparison
counts, never-dipped fact and member-side covering fact for n < 2^16) -- at
the stated horizons. Beside the two records, the retained material under
[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/_index|evidence/verify/]]
is a reviewer harness -- the verifier's legs `l68.py` and `l68d.py`, its
automata toolkit `aut.py`, the gate wrapper `run.py`, its pinned
`expected_*.json` outputs and a provenance note -- kept verbatim as runnable
legs without a report, grade or subject revision, so it confers no tier.
This card describes the fresh-context verification pass that produced it:
the pass REFUTED an earlier wording of this statement on two clauses while
confirming the load-bearing P1-P4 mathematics under its own legs: the
layer-2 lo bound had been quantified over every drift-dipped class (false for
m = 5 -- the class 80 mod 128 has per-level lo = 2; its member 208 is a T^7
fixed point on the 5x+1 cycle), and layer 1 had been called IDENTICAL across
the b signs outright (false as a set system -- 1 mod 4 separates them). This
page carries the repairs -- the lo bound is per first-dip class, the layer-1
identity is stated at the numeric level with the set-system difference
pinned -- and the two legs that found the defects are now permanent evidence
legs. An earlier attack had found the mathematics sound while refuting an
ancillary novelty clause (the N3(19)/N3(21)/N3(22) values were confirmations
of an already-recorded table, not new computations -- this page states them
as such). Both attacks are described on the
[[research/models_computation/congruence_covering_partition_l68/doors/refute_the_partition/_index|refute_the_partition]]
door as research narrative, not as verification records. The repaired
statement is described as re-verdicted NOT REFUTED by the same pass -- its
frozen-machinery attainer sweep matched the pinned attainer sets exactly
({(1,0), (2,1)} for m = 3, k <= 22; {(1,0), (5,1), (7,17), (7,13)} for m = 5,
k <= 12, legitimized by the statement's canonical-residue encoding under
which T(0) = 0), the numerics-scoped layer-1 clause matched its witnesses
(the 1 mod 4 separator; ND_2 {'11'} vs {'10'}; set-system differences
2/4/2048 at k = 2/3/12), the refinement counterexample (class 80 mod 128,
member 208 on the 5x+1 cycle with 3*208 = rho_7 = 624) is recorded verbatim
on _proof.md, and no unqualified identity clause remains on any surface --
but no record of that pass or its re-verdict (subject revision, scope,
verdict, grade) is retained, and that pass did not test the piece clause's
gloss, which the graded review of 2026-09-18 refuted (above). That attainer
sweep is not among the retained legs: the layer-2 leg under
`evidence/verify/` is the all-class sweep whose pinned output records
lo_max = 2 for (5, +1), the result that refuted the earlier quantification;
the per-first-dip attainer check is author evidence, in `evidence/main.py`.
The ledger this card describes -- refuted at first landing, repaired, repair
not refuted -- is card and door prose, not a retained record; the graded
refutation of 2026-09-18 of that repaired wording's piece clause is the
retained record above, and the repair of the clause made after it is the
text the `refutation_review_2/` record reviewed and its grade accepted at
tier 1. The proof of the partition identity itself is elementary given the
affine step identity (see [_proof.md](_proof.md)); the per-k automaton and
threshold content is finite machine data, not a theorem quantified over
k. No closed form is known for the |ND_k|min growth (see the
[[research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law/_index|ndk_growth_law]]
door); the symbolic shelf lists the Ostrowski-automata line — [[../library/hieronymi_terry_2014_ostrowski_addition_automata/_index|the Hieronymi-Terry adder]] (carded) and [[../library/hieronymi_2021_decidability_sturmian_words/_index|the Sturmian decidability layer]] (held) — as inputs for that door, not grounding consumed by
this page. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Machine-certified at the stated horizons (k <= 22/12/12, lattice
  DP to k = 40): the exact partition P1-P4, the layer-2 ray/piece
  dichotomy (the (3, -1) inventory of 48 piece entries with a dipping
  member, beside the 1,755 and 1,767 comparison counts), and the
  numeric-vs-set-system sign split.
- [x] Author-recorded (tier 0) at its first landing, with a described
  adversarial ledger: refuted there on two statement wordings, repaired,
  repair described as re-verdicted NOT REFUTED; the two refuting legs are
  permanent evidence legs and the second route is preserved runnable
  (a leg, not a record).
- [x] Independent refutation-charge whole-claim review of 2026-09-18
  filed under `evidence/verify/refutation_review/`: verdict
  refuted-as-stated on the (3, -1) piece-inventory clause (exact
  witness level 3, class 5 mod 8, U = 4; 48 of the 1,755 entries have
  a dipping member), every other clause surviving; grade PASS with no
  tier asserted; the reviewer's legs and saved outputs, nine mutation
  probes as diffs and the grader's recount retained.
- [x] The refuted clause repaired as the grade sketched -- a new frozen
  statement, reviewed below: a piece entry is a (level, class) pair with
  d < 0, rho_j < 0 and a member of the class in [1, U]; the statement
  reports 48 (with 1,755 for U >= 1 and 1,767 for the bare sign
  conditions) and states the
  positive domain of the piece sentence (Finding 7); the proof rewords
  the first-witness sentence (Finding 2) and records that none of the 48
  lies in a class never-dipped through its level and that every dipping
  member is ray-covered at some drift-dip level <= 12 (verified for
  n < 2^16); the statement's 1 mod 4 parenthetical names the residue 1
  (Finding 3); `layer2_sweep` in `evidence/util/ndk.py` tests membership
  of [1, U] and `evidence/main.py` pins the repaired count, with a
  member-side sweep; this card's desc changed with it. The Standing
  paragraph lists every difference from the reviewed text.
- [x] Tier 1: a fresh blind refutation-charge review of the repaired
  statement under the verification contract, filed under
  `evidence/verify/refutation_review_2/`: the report (subject as of
  2026-09-19T01:16:09Z, paths, scope, thirteen attacks, independence
  section with one disclosed exposure, parts (a)-(e)) with verdict
  refutation-failed on every clause, and a distinct grader's grade PASS
  with tier 1 asserted, the exposure ruled immaterial by the content
  test; the reviewer's leg with its transcript, the ten planted controls
  as diffs beside the reviewer's recorded outcomes (six caught, four
  mathematically equivalent rewrites) and the grader's recount retained.
  The `refutation_review/` record covers the reviewed (refuted) text;
  the retained verifier legs and gate wrapper are a leg, not a report.
- [ ] Findings of the `refutation_review_2/` review, recorded and not
  applied, the reviewed bytes staying the current bytes: Finding 1, proof
  section 4's third bullet to "no positive member dips at level j";
  Finding 2, the odd-t injectivity sentence stated in proof section 1 and
  cited in place of L21 (the statement's "(L21)" parenthetical stays as
  reviewed, a statement edit being a new frozen subject); Finding 3, an
  evidence-page sentence that P2's content rides on the g/N cross-checks;
  and the grader's two inert observations, proof section 5 attributing
  only the m = 3 table to L21 and the CONFIRMATION parenthetical pointing
  at no card for N3(21) and N3(22). A proof-text repair made as the
  grade's fifth condition names (Finding 1's bullet, Finding 2's
  injectivity sentence, section 5's L21 attribution) is disclosed in
  Standing as the place where the current proof text differs from the
  reviewed text and leaves the acceptance in force; Finding 3's
  evidence-page sentence is the reviewer's suggestion, which the grade
  found correct and no condition governs; the grade's words cover no edit
  there.
- [x] The attack surface of both described attacks is cataloged and
  walled --
  [[research/models_computation/congruence_covering_partition_l68/doors/refute_the_partition/_index|refute_the_partition]]
  (research narrative, not a verification record).
- [ ] A growth law for the minimal ND_k automaton sizes --
  [[research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law/_index|ndk_growth_law]]
  (open; no closed form or asymptotic law is known).

**Next:**

1. Probe the near-stall law |ND_{k+1}|min = |ND_k|min + 1 at non-Beatty
   levels by an explicit state bijection-plus-one (the door's sketch
   (i)).
2. Transfer-matrix the alive trie quotient between Beatty levels, where
   the drift condition is frozen (sketch (ii)).

## Research

Approaches and exploratory work concerning L68 are collected in
[[research/models_computation/congruence_covering_partition_l68/_index|its research collection]].
