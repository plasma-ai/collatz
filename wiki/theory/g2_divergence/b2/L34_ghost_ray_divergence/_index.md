---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence
desc: |
  L34 (ghost-ray divergence): the witness S* -- genuine shortcut T
  plus one abstract ghost ray with sizes d_{i+1} = ceil(3 d_i / 2) --
  is a class-A member with (C0, C1, C2) = (10, 1, 12) whose ghost
  orbits diverge with constant itinerary 1^k. So Ax1-Ax3 and all
  their consequences are consistent with a nonempty divergent set.
  Robustness (d) holds with u-DEPENDENT constants only (uniformity
  refuted; counterexample u = 0^7 1^12). Proved; map: shortcut T on
  the N-part, abstract ghost ray.
tags: []
sources: []
id: L34
statement: |
  Let A be the class of (2,3) parity systems S = (X, T, s, pi) with
  constants (C0, C1, C2) satisfying Ax1 (counting), Ax2 (branch
  geometry), and Ax3 (itinerary equidistribution with N^(1/2) slack),
  as defined on L32. Let d_0 := 4 and d_{i+1} := ceil(3 d_i / 2), and
  define the ghost-ray system S* = (X, T, s, pi): X := Z_{>=1}
  disjoint-union G, where G = {g_0, g_1, g_2, ...} is a set of fresh
  abstract points; on Z_{>=1}, T is the genuine shortcut Collatz map
  T(n) = n/2 (n even), (3n+1)/2 (n odd), s = id, and pi = parity; on
  G, T(g_i) := g_{i+1}, s(g_i) := d_i, and pi(g_i) := 1. Then:
  (a) S* is a member of A with (C0, C1, C2) = (10, 1, 12).
  (b) Every ghost orbit diverges strictly monotonically:
  s(T^m g_0) = d_m with d_{m+1} > d_m and d_m >= 4 (5/4)^m ->
  infinity, and the ghost itinerary is constant: V_k(g_i) = 1^k for
  all i, k. (c) Consequently Ax1-Ax3 -- and every statement derivable
  from them, including L32's density-1 finite stopping time and
  almost-everywhere dip, both of which hold in S* -- are consistent
  with a nonempty divergent set; no argument valid across all of A
  proves "no divergent orbits" for the genuine map, so any
  no-divergence proof must consume input that genuine T has and S*
  lacks. (d) (Robustness; constants u-DEPENDENT.) For every finite
  word u in {0,1}^p with a ones and 3^a > 2^p, the ghost ray with
  sizes e_0 := 4, e_{t+1} := ceil(m_t e_t) (m_t = 3/2 on ones, 1/2 on
  zeros, following u cyclically) is divergent, has at most O_u(log N)
  points of size <= N with constant of order p / log(3^a 2^(-p)) --
  unbounded as 3^a 2^(-p) -> 1+, so no constants uniform in u are
  possible -- and adjoining it to the genuine map yields a member of
  A with u-dependent constants; the instance u = (1, 1, 0) is a
  member with explicit constants (C0, C1, C2) = (60, 1, 60). [map:
  the N-part is the genuine shortcut map T(n) = n/2 (n even),
  (3n+1)/2 (n odd); the ghost part is abstract, not arithmetic]
status: proved
tier: 1
lean: Collatz.L34.claim
depends_on:
  - L32
  - L33
created: 2026-07-23T20:35:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/b2/L34_ghost_ray_divergence

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_proof|_proof]]: Proof of L34 (ghost-ray divergence): monotone divergence of the
ceil(3d/2) ray, class-A membership at (10, 1, 12) -- Ax2 by branch
arithmetic, Ax1 by log-sparsity of the ray with the (5/4)^9 >= e^2
certificate, Ax3 by Lemma M's tight j = 1 form plus the ghost count
-- the no-go via truth-in-every-member, and the repaired
u-dependent robustness clause with the (1,1,0) instance at
(60, 1, 60) and the preserved u = 0^7 1^12 refutation of the
original uniform form.

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/_index|evidence/]]: Machine evidence for L34: exact-integer certification of the
rational-power inputs ((5/4)^9 >= e^2, (9/8)^17 >= e^2,
3^12 > 2^19), the main ray's growth and Ax1/Ax2/Ax3 budgets for
(10, 1, 12) over sweeps of N, the u = (1, 1, 0) instance's
(60, 1, 60) budgets end-to-end, and the u = 0^7 1^12 negative
control -- exactly 3,689 ray points below 10^4, breaching the
uniform budget and forcing the u-dependent repaired form of
part (d).

***

**Significance.** This is the divergence half of the area's central
no-go. [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] proves that
Terras-grade and Korec-grade orbit statistics are theorems of the three
soft axioms Ax1-Ax3; this claim exhibits a member of the same class
with an explicitly divergent orbit -- indeed an infinite divergent ray
on which the statistics' exceptional sets sit. The two together close
the route: no consequence of Ax1-Ax3, however cleverly combined, can
prove the genuine map has no divergent orbits, because every such
consequence also holds in S*. The companion witness on
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]] (the 3n-1
system with three disjoint cycles) does the same for the cycle
component of the bad set; jointly, no consequence of Ax1-Ax3 excludes
either component.

**The witness in one paragraph.** S* is the genuine shortcut Collatz
system with one abstract ray adjoined: fresh points g_0, g_1, ... whose
"sizes" grow by the odd-branch rule d_{i+1} = ceil(3 d_i / 2) from
d_0 = 4 and which all carry odd parity. The ray is invisible to the
axioms because it is logarithmically sparse -- only O(log N) ghosts
have size below N, well inside the N^(1/2) slack that Ax1 and Ax3
grant -- and it is divergent by construction, with constant itinerary
1^infinity. The N^(1/2) slacks of class A were chosen exactly generous
enough to admit such sparse modifications; S* is the proof that this
generosity has consequences.

**The repaired robustness clause (d) -- read this before citing.** An earlier
form of part (d) claimed the construction is robust with constants UNIFORM over
the driving word u: that claim was FALSE and is refuted by explicit
counterexample, preserved in [_proof.md](_proof.md) and re-run in
`evidence/main.py`. For u = 0^7 1^12 (ratio
3^12 / 2^19 = 531441/524288 ~ 1.0136), the ghost ray has 3,689 points of
size <= 10^4, far beyond the C0 N^(1/2) = 1000 budget of the (10, 1, 12)
constants from part (a). The corrected statement -- the only form this page
asserts -- makes the constants u-dependent, with the counting constant of order
p / log(3^a 2^(-p)), provably unbounded as the expansion ratio 3^a 2^(-p)
approaches 1 from above. The refuted uniform form and why every repair inside
Ax1-Ax3 fails is the walled door
[[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/uniform_robustness/_index|uniform_robustness]].

**What the ghost survives, and what kills it.** The ghost shape -- divergence
along an abstract ray with eventually periodic itinerary -- is killed by
arithmetic: [[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]
proves that in Level-M systems (integer systems with 2-adic affine branches,
including genuine T) an eventually periodic refined itinerary forces an
eventually periodic orbit, so no Level-M member has a divergent orbit of
constant itinerary. The pair (this claim, L35) is the point of the
axiomatization: Ax1-Ax3 do not see the 2-adic affine integrality that kills the
shape. Beyond this area's claims, the recorded extension program locates the
boundary more finely: the ghost survives the full Tao-grade axiom extension
verbatim, while the ghost SHAPE dies class-wide at the backward-tree (BX) grade
-- the ladder is recorded as a dormant door
([[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/ghost_under_stronger_axioms/_index|ghost_under_stronger_axioms]])
with plain-text pointers to the carrying claims.

**Constraint-atlas entry.** What any winning no-divergence mechanism
must NOT be: expressible in Ax1-Ax3 (size counting, two-branch drift
geometry, itinerary equidistribution at square-root slack). Positively:
it must consume an input genuine T has and S* lacks -- the known such
input at this grade is 2-adic affine integrality (L35's rigidity),
which is exactly what the ghost ray's fiat sizes refuse to carry.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained modulo the two named inputs: the class definition with
its derived statistics
([[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]], consumed in part
(c)) and Lemma M's tight j = 1 equidistribution form
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]],
load-bearing in the N-part of the Ax3 budget). `evidence/main.py`
re-runs every load-bearing computation in exact integer arithmetic:
the two rational-power certificates ((5/4)^9 >= e^2 and
(9/8)^17 >= e^2 against a rational upper bound on e), the ghost-count
budgets for parts (a) and (d) over sweeps of N, per-step Ax2 errors,
the u = (1, 1, 0) instance end-to-end, the u = 0^7 1^12
counterexample as a negative control (exact count 3,689 > 1,000), and
the dip-recurrence and drift bounds behind part (d)'s non-uniformity
argument, exact on the counterexample word.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L34 as the divergence-face witness of its statistics no-go: the
ghost-ray member whose sparse divergent ray the class-A axioms cannot
see]].

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md). Part (d) is asserted only in the repaired,
u-dependent form; the original uniform form is refuted (walled door,
counterexample preserved). The no-go of part (c) is scoped honestly: it
kills proofs from Terras/Korec-grade statistics, not proofs consuming
Tao-grade or backward-tree inputs -- that boundary lives on the dormant
door. The whole statement survived an independent fresh-context
refutation-charge review as of 2026-09-18 (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed**), graded **PASS**
by a separately spawned fresh-context grader (Claude Fable 5.1), distinct
from author and reviewer; the record is retained under
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, the grade's three conditions, and the
dependency rows as read and as live. The review ran eleven attacks: the
part-(a) budgets re-derived by the certificate route ((5/4)^9 >= e^2
against a different rational bound on e) and checked at every jump point
of the ghost count to 10^40 (the supremum of count^2/N is 25/21 at
N = 21); Ax3 split into the ghost part and the integer part, the latter
confirmed without Lemma M by the Terras bijection to k = 12 and
brute-forced from the integer orbits for every N <= 16,384 and every
admissible word (worst deviation 1.200 sqrt N against 12); Ax2 exactly
along the ray; the class definition's side conditions; parts (b) and (c)
as written; part (d)'s divergence, Theta_u(log N) count and
non-uniformity chain re-derived, the dip recurrence and drift checked
exactly on five zeros-first words, and explicit breaches computed at the
proof's own N on two words this card never used (0^31 1^53: 5,378 ghost
points at N = 2,615 against 60 sqrt N ~ 3,068; 0^389 1^665: at least
26,764 at N = 124,549 against 10 sqrt N ~ 3,529); the (1, 1, 0) instance
at every jump point to 10^30 (count <= 5.72 sqrt N against 60); the
0^7 1^12 recount by a fixed-horizon route (exactly 3,689, every cyclic
phase breaching 1,000); the evidence program rerun in both modes with
eight planted controls; and the premise fit against L32's and L33's
statement fields. The grader re-derived the part-(a) budgets at every
integer N <= 10^7 and the non-uniformity argument on a word neither
author nor reviewer used (0^4 1^7), computed the exact 0^31 1^53 count at
the proof's N (5,378, the reviewer's prefix bound being the full count),
reproduced 3,689 by a third route, reran the evidence and the reviewer's
leg, verified the eight planted-control diffs against the frozen
`main.py` and reran P5, and found every contract part present and the
independence record clean. Five findings, none load-bearing and none a
defect in any clause of the statement or in the proof, recorded on the
record page and not applied: the statement's connective "so no constants
uniform in u are possible" in part (d) attaches a true, proved conclusion
to the blow-up of an upper-bound constant, which does not by itself imply
it -- the proof's lower-bound and breach argument does (Finding 1); the
proof's intermediate block count in part (d) is negative when
2^(p-a) N < 4, where the true count is 0, while the displayed final bound
is correct for every N >= 1 (Finding 2); leg 3 of `evidence/main.py`
checks the part-(a) ghost budget on a sweep that skips the supremum at
N = 21, so a planted control lowering the budget from 9 sqrt N to
1 sqrt N still passes, the constant 10 being carried by the analytic
proof and by the reviewer's and grader's jump-point and all-N checks
(Finding 3); the statement leaves the ghost parity assignment and the
phase of u implicit, with proof, evidence and recount agreeing and no
clause depending on it (Finding 4); the evidence index's runtime figures
are optimistic on current hosts (Finding 5). The grade's PASS is the
tier-1 acceptance: this card cites the grade (`grade.md`) and the report
(`report.md`) and asserts no tier of its own. It applies to the statement
field, [_proof.md](_proof.md), `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18, and the current text is
the reviewed text apart from a separator line added to `_proof.md`: since
that date this folder has changed only in this card's `tier:` line,
`updated:` stamp, Standing and Roadmap, that separator line, the `verify/`
row and `updated:` stamp in `evidence/_index.md`, and the added
`evidence/verify/` record. Any repair from the findings is
an edit to a reviewed byte, disclosed here when made or reviewed on its
own. The grade's first condition: the two premises L32 (the class
definition and its derived statistics, consumed in part (c)) and L33
(Lemma M's j = 1 form, load-bearing in the Ax3 budgets) were accepted at
their own records (`evidence/verify/refutation_review/` on L32,
`evidence/verify/refutation_review/` on L33) before this
acceptance, and stood at tier 1 with no stale mark in the live ledger at
this filing; if either later falls to tier 0 for want of a retained
record rather than by refutation, this acceptance stays in force and this
card discloses the premise's live standing. L35 is cited only in the
proof's Honesty notes, is not a dependency and carries no step of
(a)-(d). An earlier review described on this card through 2026-09-18 (the
statement audited clause for clause against the row of record, every
load-bearing constant re-derived by hand, the depends_on edges checked
for circularity, the negative control confirmed on the exact 3,689-point
count, four original attacks -- a recount of the counterexample ray by
direct iteration, a boundary probe at u = 0^31 1^53, the (1, 1, 0)
instance pushed to N = 10^8, and the non-expanding word (1, 0) shown
bounded -- and two precision findings folded into the proof and evidence,
with a mutation pass that made the enumeration loops fail fast on a
non-increasing block start) left no retained record and conferred no
tier; the text it described is part of what this record reviewed. The
declaration named in the `lean:` field, `Collatz.L34.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide); it states and proves every part (a)-(d), taking the
integer part of the Ax3 budget from Lemma M of L33 and part (c)'s statistics
from the Lean proof of L32, which is why both are in `depends_on`. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded.

## Roadmap

Nothing mathematical is open on this claim itself: the repaired no-go, the
filed review, and both run-to-answer doors
([[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/uniform_robustness/_index|uniform_robustness]]
walled by exact counterexample;
[[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/ghost_under_stronger_axioms/_index|ghost_under_stronger_axioms]]
dormant, resolved off-page in both directions) are folded into the standing
prose.

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report
  with its restatement, eleven attacks and verdict refutation-failed,
  the reviewer's program and eight planted controls with their outputs,
  the grader's spot check, and the grade PASS by a grader distinct from
  author and reviewer, its three conditions met at filing.
- [ ] The review's recommendations, each an edit to a reviewed byte to be
  disclosed on the standing line when made or reviewed on its own:
  replace the "so" connective in statement (d) with wording that names
  the mechanism, for example "and, by the dips of zeros-first words, no
  constants uniform in u are possible" (Finding 1; a statement edit moves
  the bytes off the reviewed subject); guard the intermediate block-count
  sentence of the proof's part (d) for 2^(p-a) N < 4 (Finding 2); check
  the part-(a) budgets in leg 3 of `evidence/main.py` at every ghost size
  d_i rather than on a sweep (Finding 3); refresh the runtime figures in
  `evidence/_index.md` (Finding 5). None affects the verdict.

## Research

Approaches and exploratory work concerning L34 are collected in
[[research/g2_divergence/b2/ghost_ray_divergence_l34/_index|its research collection]].
