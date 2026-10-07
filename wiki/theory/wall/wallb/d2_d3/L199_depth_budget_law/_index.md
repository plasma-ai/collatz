---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law
desc: |
  L199 (depth-budget law):
  for every k, d >= 0, x mod 2^(k+d) |-> (k-window parity word,
  T^k(x) mod 2^d) is a bijection, so every class mod 2^(k+d) meets
  every block iff k + d <= n - 1. At the c = 1 horizon no class of
  modulus <= 2^(n-1) forces endpoint depth >= 1, while single classes
  past the boundary force depth growing with the scale; horizon
  deep-enders of every depth exist. Whether L167's P7 fails at c = 1
  is open. Map: T, q = 3.
tags: []
sources: []
id: L199
statement: |
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build): MARF
  potential over template (m, U_PRIMARY); a growing-window
  certificate for a schedule k(.) is (R, delta > 0, n0) with
  R(T^{k(x)}(x)) - R(x) <= -delta for every x >= n0. LEMMA
  (bijection): for every k, d >= 0 the map
  x mod 2^(k+d) |-> (parity word of the k-window from x,
  T^k(x) mod 2^d) is a bijection Z/2^(k+d) -> {0,1}^k x Z/2^d
  (induction on k; each T-branch is an affine bijection on the
  relevant classes; exhaustive machine instances at (k, d) in
  {(6, 4), (10, 6), (12, 4)}). CONSEQUENCE (budget): a residue class
  of starts guaranteeing a fixed length-k parity word AND an endpoint
  congruence mod 2^d is exactly one class mod 2^(k+d);
  k + d <= n - 1 is what GUARANTEED membership at every scale
  requires — every class mod 2^(k+d) meets [2^(n-1), 2^n) iff
  k + d <= n - 1 — and a class with k + d > n - 1 has at most ONE
  member per scale, present exactly when its least residue lies in
  the block, so the class alone decides it. The boundary is sharp in
  exactly this form: the anchor class
  C_n = {x == 2^n - 1 mod 2^n} class-guarantees word 1^(n-1) plus an
  odd endpoint (k + d = n > n - 1) with exactly one member (2^n - 1)
  at every scale, and the mod 2^(n+e) variant makes the excess
  (k + d) - (n - 1) = e + 1 unbounded while still holding its one
  member — so "no members beyond the boundary" would be false, and
  would even forbid the anchor family that the horizon alpha-forcing
  rows (L301) are built on. COROLLARY (the horizon): under s1 with
  c = 1 the window is k0 = n - 1 at scale n, so every-class families
  have ZERO depth budget: no residue class of modulus 2^M with
  M <= n - 1 forces horizon endpoint depth nu2(T^{k0}(x) + 1) >= 1
  on all its members at scale n (its 2^(n-M) subclasses mod 2^n
  carry distinct (word, endpoint parity) pairs by the LEMMA at
  (k, d) = (n - 1, 1), while at most 2^(n-1-M) words occur, so both
  endpoint parities occur). Past the boundary a single class does
  force growing depth: if x_n in [2^(n-1), 2^n) has horizon endpoint
  depth d_n, its class K_n mod 2^((n-1)+d_n) class-guarantees the
  (n-1)-letter word of x_n and an endpoint == -1 mod 2^(d_n), and
  x_n is its only block member (the anchor C_n is the case
  d_n = 1). For c < 1 the budget is ~n(1-c) > 0 (why L196's jump
  families exist). DEEP-ENDERS: for every D >= 1 and every residue
  a mod 2^D there is a start x0 with T^j(x0) == a mod 2^D, where
  j = floor(log2 x0) is its c = 1 window (a = -1 gives endpoint
  depth >= D; a = 0 gives the x read nu2(T^j(x0)) >= D); doubling a
  start keeps its horizon endpoint, so the maximum horizon endpoint
  depth over [2^(n-1), 2^n) is nondecreasing in n and at least
  floor(log2 3 * floor((n-1)/4)) - 3, and with x_n of maximum depth
  the family {K_n} realizes endpoint nu2-depth growing with the
  scale. CENSUS: exhaustive at n in {16, 18, 20}: the n = 18
  endpoint-depth histogram leads 65359, 33018, 16395, consistent with
  the heuristic of about 2^(n-2-d) members of exact depth d
  (2^(n-1-d) of depth >= d) — heuristic, not exact — with one member
  reaching depth 15 = k0 - 2. OPEN (not proved in this tree): whether
  the realization hypothesis of L167's recession reduction (P7 of its
  proof) fails at the horizon schedule; for even x_n every member of
  K_n has the JUMP_X1 read D_{x+1} >= d_n, and whether {K_n} or other
  deep-ender families meet P7's remaining requirements, and so re-arm
  L167's JUMP_X1 / JUMP_X recession directions (+e_{x+1}, +e_x)
  against c = 1, is not settled here. NOT claimed: nothing at c > 1
  (L200's vacuity), and the census is exhaustive at three scales only
  [map: T, q = 3]
status: proved
tier: 0
depends_on: [L195]
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T22:08:35Z
---

# theory/wall/wallb/d2_d3/L199_depth_budget_law

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof|_proof]]: Proof of L199: the window bijection by induction on k, the budget
consequence in its guaranteed-membership form with the sharp
boundary illustrated by the anchor class, the zero-budget horizon
corollary for every-class families with the single-class family
{K_n} past the boundary, and the deep-ender theorem with the
committed census.

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/_index|evidence/]]: Machine evidence for L199: exhaustive bijection instances at three
(k, d) pairs, the budget boundary swept across k + d in
{n-2, ..., n+2} at n in {10, 12}, the anchor-class boundary case
with its unbounded-excess mod 2^(n+e) variant, the exact c = 1
horizon window, and the full sporadic census at n in {16, 18, 20}
with the n = 18 histogram pinned. Exact arithmetic; full 0.8 s,
--quick 0.3 s (drops n = 20).

***

**Significance.** Door 2's central structure theorem: it prices, in
bits, what a residue-class family can force about its own scheduled
window. A class mod 2^(k+d) buys exactly a length-k parity word plus
an endpoint congruence mod 2^d — no more — and staying present at
every dyadic scale costs k + d <= n - 1. The corollary is the door's
hinge: at the horizon schedule s1 with c = 1 the window k0 = n - 1
consumes the entire budget of every class that meets every block, so
no such family can force endpoint depth even 1, while a single class
past the boundary, with one member per scale, does force endpoint
depth growing with scale; whether that re-arms the jump recession
directions that close L167's fixed-K kill cone is open. The budget
splits the door's verdicts: at c < 1 the surplus
~n(1-c) is exactly what L196's jump families spend, and at c > 1 even
the window's own word exceeds the budget
([[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]]). The bijection
lemma also serves outside this door: it is the theorem-grade form of
the 2-adic mixing that
[[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity/_index|L203's
general_km_connectivity door]] names as the route past its committed
pure-gamma (K, m) grid — instantiated at (k, d) = (K, m) it would make
the K-window transition digraph on Z/2^m complete for K >= m, every
edge realized by a full residue class mod 2^(K+m), with composed
windows covering K < m. It serves the divergence area the same way:
[[theory/g2_divergence/L543_depth_mantissa_factorization/_index|L543's
clauses (d)/(e) (tier 0, author-recorded) state the same
congruence-realization law in Syracuse-word parametrization —
realizers of a word with budget E and arrival class mod 2^l occupy
one class mod 2^(E+l), which is (k, d) = (E, l) here under the word
dictionary 1 0^(v_1-1) ... 1 0^(v_r-1), S^r = T^E]]. That law was the
2-adic witness the superseded statements of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (its DEEP
branch) and
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] (its
witness (i)) used; both were refuted as stated and re-scoped, and neither
re-scoped claim consumes L543(d)/(e). A re-basing of L543(d)/(e) on this
bijection would put this row in the realizer-supply chain that a
DEEP inventory for L566's re-scoped template would draw on, and hand a
DEEP consumer this law's every-class-versus-single-class fence for
pricing realizers past the boundary.

**Conventions.** Window data and reads as on
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]]. The
parity word of the k-window from x is the sequence of parities of
x, T(x), ..., T^{k-1}(x); endpoint depth at the horizon means
nu2(T^{k0}(x) + 1). "Class-guaranteed" means forced by the residue
class of the start alone, uniformly over all its members at all
scales. An "every-class family" at scale n is a family of residue
classes of modulus at most 2^(n-1), the moduli at which every class
meets the block [2^(n-1), 2^n); the corollary's zero budget is stated
for these families only.

**Scope.** The budget boundary is stated as a guaranteed-membership
criterion, and that form is load-bearing: classes beyond the boundary
are not empty — each holds at most one member per scale block, decided
by the class alone — and the anchor class C_n sits exactly on that
line with exactly one member at every scale (the mod 2^(n+e) variant
pushes the excess arbitrarily high while keeping its one member). An
earlier boundary sentence claiming membership itself forces
k + d <= n - 1 was false at this boundary and is corrected here. The
horizon corollary's zero budget holds for every-class families only;
single classes past the boundary, the family {K_n}, force endpoint
depth growing with the scale. At c = 1 the window length is tied to
the scale, so no fixed increment vector is realized at arbitrarily
large starts at all. Deep-ending horizon windows exist at every depth
(DEEP-ENDERS); what they and {K_n} give L167's recession reduction is
the open face (see the door below).

**Area frame.** [[theory/wall/wallb/d2_d3/_index|The door-2 stratum index
cites the depth-budget law for why the fixed-template cone cannot close
through class families at c = 1, and for locating the chain ledger's
killing chains strictly beyond every start's pinnable range, where no
residue-class family argument sees them]].

**Standing.** Tier 0, author-recorded. On 2026-10-07 a tier-1
refutation review of the statement as frozen that day returned
**refuted-as-stated**: the reviewer, a fresh-context reviewer
(Opus 5.5), wrote
[report.md](evidence/verify/refutation_review/report.md), and a
fresh-context grader (Opus 5.5), distinct from author and reviewer,
graded it PASS, upheld the verdict and asserted no tier
([grade.md](evidence/verify/refutation_review/grade.md)). The record
is filed at
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/_index|evidence/verify/refutation_review]].
The defect: the corollary sentence "class-guaranteed families have
ZERO depth budget: no residue-class family realizes endpoint nu2-depth
growing with the scale" is false under the Conventions definition of
class-guaranteed and under the statement's own use of that word for
the anchor C_n. The witness is the family {K_n}, one class
mod 2^((n-1)+d_n) per scale around a block start of maximum horizon
depth d_n, checked exactly at n = 2..120 with d_n rising from 1 to 80
by `leg_c_deep_enders.py`. The consequence "L167's JUMP_X1 / JUMP_X
recession directions are class-unrealizable at c = 1" falls with it
under the same reading. The fence's "existence at unbounded scale is
OPEN" and the NOT-claimed "open both ways" are false as well: the
deep-ender theorem (the report's weakest step 3, re-derived in the
grade) proves horizon deep-enders of every depth, with maximum depth
over block n at least floor(log2 3 * floor((n-1)/4)) - 3. The
corollary's proof also applied the every-class membership criterion to
a single class (finding 3). The lemma, the every-class membership
boundary, the anchor and its mod 2^(n+e) variant, the c < 1 remark and
the census figures survived attack. The reviewer disclosed two
exposures: the asset metadata of `evidence/assets/`, which name an
earlier review of a 2026-07-27 subject and its rerun of the author
program, and one listing of `evidence/verify/` that showed file names
only; the grader ruled both immaterial. The reviewer returned the
report as text during the blind cycle and the commissioner filed it
verbatim before the grade, a route the grader ruled meets the
contract. The grader ruled L195 definitional (it supplies the MARF
potential, the certificate, the window data and the s1 schedule, and
no step uses its asserted results); L195 stands proved at tier 0 in
the live ledger.

On 2026-10-07 the statement was corrected as the review names: the
CONSEQUENCE says the class alone decides its one member past the
boundary, in place of "(sporadic, not class-forced)"; the COROLLARY's
zero budget is restricted to every-class families (modulus at most
2^(n-1)), with the pigeonhole proof of the report's weakest step 2,
and states the family {K_n}; the fence's open question is replaced by
the DEEP-ENDERS theorem; the L167 consequence moves to the OPEN part,
because whether P7's remaining requirements are met lies outside what
the review examined; the Conventions define every-class families, the
Scope drops "open in both directions", and `_proof.md` carries the
corrected corollary and the deep-ender proof. The corrected statement
is a new frozen subject and holds no tier; it takes a tier only from
its own blind review.

Open findings of the review, left for a later change. Finding 4
(PLAUSIBLE): the Scope sentence "no fixed increment vector is realized
at arbitrarily large starts at all" fails if "increment vector" means
L195's window data without the window length, since
x0 = (2^(j+2) - 2)/3 for odd j >= 3 realizes one fixed datum at every
scale (`leg_d_fixed_vector.py`); the term is not defined here. Finding
5 (minor): checks 2 and 4 of `evidence/main.py` carry labels
("(sporadic, not class-forced)", "zero depth budget for
class-guaranteed families") that claim more than the checks test, and
still name "the 2^(n-1-d) heuristic".

The evidence checks the bijection lemma exhaustively at three (k, d)
pairs, the budget boundary exhaustively at n in {10, 12} across
k + d in {n-2, ..., n+2}, the anchor-class boundary case with its
unbounded-excess variant, the horizon window k0 = n - 1 via the
exact schedule, and the full sporadic census at n in {16, 18, 20}
(full 0.8 s; --quick 0.3 s drops n = 20); the review's legs A to D
check the restricted corollary, the census, the deep-enders and the
family {K_n}.

Earlier record. The boundary restatement is a recorded correction
confirmed by an independent fresh-context adversarial verification
(the batch report of record, shared with L195/L196/L197): lemma,
corollary-as-fenced, and census all verified, the anchor
counterexample machine-confirmed, and a skeptic re-check ran green on
the restated form. The cross-row note of that verification calls this
row otherwise self-contained. The statement field was reworded on
2026-09-17: the realization hypothesis that the horizon corollary says
fails is named by its source, L167's recession reduction (P7 of its
proof), in place of the bare identifier that the graded report's
finding F2 found undefined; the rest of the field is unchanged in
words. Under the frozen-statement rule (`docs/verification.md`,
Grading and claim standing) the reworded statement was a new frozen
subject, author-recorded at tier 0, until a blind fresh-context
comparison of the reviewed statement (preserved under
`evidence/assets/frozen_subject/`) with the reworded one, made on
2026-10-02 and charged to find any difference in meaning, found the
two identical in meaning (the bare label and the named hypothesis
denote the same lemma, L167's P7, whose text is unchanged) and a
grader distinct from the comparer graded the comparison PASS the same
day; the record is filed at
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/statement_comparison/_index|evidence/verify/statement_comparison]],
and with it the acceptance of 2026-07-27 warranted the statement as it
stood from 2026-09-17 until 2026-10-07, and the card was at tier 1
from 2026-10-02 until the refutation of 2026-10-07. Earlier on
2026-10-07 the Significance was corrected to stop describing
L543(d)/(e) as the input to L566's DEEP branch and L567's witness (i),
which belong to those claims' superseded statements, and the Area
frame was repointed to the door-2 stratum index, which frames this
row; those two corrections left the statement field unchanged. Also
earlier on 2026-10-07 the statement's FENCE heuristic was corrected
from "the 2^(n-1-d) heuristic" to "about 2^(n-2-d) members of exact
depth d (2^(n-1-d) of depth >= d)": the histogram's leads 65359,
33018, 16395 are exact-depth counts (`evidence/main.py` check 5), near
2^16, 2^15, 2^14 at n = 18, while the depth >= d counts 2^17, 65713,
32695 are the ones near 2^(n-1-d); the census figures are unchanged.

**The acceptance of 2026-07-27.** The commissioning grader graded the
contract-complete report of an isolated fresh-context reviewer
(working on its own branch) against the statement at the pin frozen for
the review of 2026-07-27. The verifier was
charged to refute the whole displayed row; it restated every clause,
attacked the horizon quantifier by exhaustive depth-forcing search
over every modulus coarser than the scale at four scales, reproduced
every pinned census number by a structurally disjoint word-side DFS
(no orbit iteration on the counting path), re-derived the bijection by
explicit inverse construction, re-ran the frozen author evidence from
committed bytes, and filed a clean dependency check — the only
consumed premise, L167, stood at tier 1 at verdict filing (L167 reads
tier 0 in the live ledger since it was lowered on 2026-09-17); the
SETTING import is definitional with the definition displayed inline.
The commissioner's verdict is refutation-failed / contract met. The
adopted keeper legs and the graded report live at
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/_index|evidence/verify]].
The acceptance is read at its filing and covers the statement as frozen
there; the graded statement comparison of 2026-10-02 (see Standing)
carried it to the field as reworded on 2026-09-17. Inspected on
2026-10-07 against the refutation's witness: the refuted sentences
("ZERO depth budget: no residue-class family realizes ...", "existence
at unbounded scale is OPEN" and "open both ways") stand verbatim in the
copy it examined (`evidence/assets/frozen_subject/_index.md.txt`), with
the same Conventions definition of class-guaranteed and the same anchor
clause, so the family {K_n} and the deep-ender theorem refute that
statement too. Its attack searched only moduli coarser than the scale,
the every-class case, and missed the single classes past the boundary.
It warrants no tier for any version of the statement.

## Roadmap

- [x] Contract-complete verification outcome booked: refutation
  failed at the pin frozen for the review of 2026-07-27;
  tier 1 asserted by the commissioning grader for the statement as
  frozen there (record in Standing; keeper legs and graded report
  under `evidence/verify/`). The same sentences were refuted on
  2026-10-07, so it warrants no tier.
- [x] Proved: the window bijection, the guaranteed-membership budget
  k + d <= n - 1 with its sharp boundary (the anchor class holds
  exactly one member per scale), the every-class zero-budget horizon
  corollary, the single-class family {K_n} with depth growing with
  the scale, and the deep-ender theorem (the corrected statement of
  2026-10-07, tier 0).
- [x] Evidence green: exhaustive bijection and boundary sweeps, the
  anchor-class boundary case with its unbounded-excess variant, the
  sporadic census at n in {16, 18, 20}; full 0.8 s.
- [x] Survived the batch independent fresh-context adversarial
  verification (the boundary restatement is a recorded correction it
  confirmed); it was the warrant for the card's tier 1, carried over
  the rewording of the statement field on 2026-09-17 by the graded
  statement comparison of 2026-10-02, until the refutation of
  2026-10-07.
- [ ]
  [[research/wall/wallb/d2_d3/depth_budget_law_l199/doors/sporadic_deep_enders/_index|sporadic_deep_enders]]
  — deep-ending horizon windows exist at every depth (DEEP-ENDERS);
  open: whether they or the family {K_n} meet the remaining
  requirements of L167's P7 and so re-arm the jump directions against
  c = 1.
- [x] A blind fresh-context comparison of the reviewed statement
  (`evidence/assets/frozen_subject/_index.md.txt`) with the
  statement field as reworded on 2026-09-17, graded PASS by a grader
  distinct from the comparer on 2026-10-02, restored tier 1 until
  2026-10-07.
- [x] Tier-1 refutation review of the statement as frozen on
  2026-10-07: refuted-as-stated, grade PASS, no tier; the statement
  was corrected the same day (record at
  `evidence/verify/refutation_review/`).
- [ ] A blind fresh-context review of the corrected statement of
  2026-10-07; until it passes the card stays at tier 0.
- [ ] Open findings 4 (the undefined "increment vector" in the Scope
  sentence) and 5 (the overclaiming labels of checks 2 and 4 in
  `evidence/main.py`) of the 2026-10-07 review.
- [ ] Tier 2: a Lean proof passing the axiom audit and an independent
  whole-statement fidelity audit of it; no Lean declaration exists.

**Next:**

1. Commission a blind fresh-context review of the corrected statement.
2. Settle whether the family {K_n} or other deep-ender families meet
   the remaining requirements of L167's P7 at c = 1.

## Research

Approaches and exploratory work concerning L199 are collected in
[[research/wall/wallb/d2_d3/depth_budget_law_l199/_index|its research collection]].
