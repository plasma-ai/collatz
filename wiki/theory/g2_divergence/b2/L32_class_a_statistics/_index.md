---
name: theory/g2_divergence/b2/L32_class_a_statistics
desc: |
  L32 (class-A statistics): the class A of abstract (2,3) parity
  systems -- Ax1 integer-like counting, Ax2 two-branch geometry, Ax3
  itinerary equidistribution with N^(1/2) slack -- and, derived from
  the axioms alone, Terras-type density-1 finite stopping time at
  rate exp(-k/200) and Korec-type almost-everywhere dip below
  s^0.97. Proved; map: abstract (shortcut normalization).
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L32
statement: |
  A (2,3) parity system is a tuple S = (X, T, s, pi) -- X a countably
  infinite set, T : X -> X, s : X -> Z_{>=1}, pi : X -> {0,1} --
  together with constants C0, C1, C2 >= 1 such that, writing
  count(N) := #{x in X : s(x) <= N}, V_k(x) := (pi(x), pi(Tx), ...,
  pi(T^{k-1}x)) in {0,1}^k, and count(w, N) := #{x : s(x) <= N,
  V_k(x) = w}: (Ax1) |count(N) - N| <= C0 N^(1/2) for all N >= 1;
  (Ax2) |s(Tx) - s(x)/2| <= C1 when pi(x) = 0, and
  |s(Tx) - 3 s(x)/2| <= C1 when pi(x) = 1; (Ax3) for all N >= 4, all
  1 <= k <= (1/2) log2(N), and every w in {0,1}^k,
  |count(w, N) - N 2^(-k)| <= C2 N^(1/2). Class A is the class of
  (2,3) parity systems. Let S be any member. Define
  sigma(x) := min{k >= 1 : s(T^k x) < s(x)} (min of the empty set =
  infinity), and upper density dbar along the size filtration
  {s <= N}. Then, from Ax1-Ax3 alone: (i) (Terras-type) for every
  fixed k >= 1, dbar({x : sigma(x) > k}) <= exp(-k/200);
  consequently {x : sigma(x) < infinity} has natural density 1.
  (ii) (Korec-type) with theta = 0.97, the set E := {x : s(T^k x) >=
  s(x)^theta for all k >= 1} has natural density 0. [map: abstract
  class-A systems in shortcut normalization, modeled on
  T(n) = n/2 (n even), (3n+1)/2 (n odd); nothing here asserts
  anything about the charter map C]
status: proved
tier: 1
lean: Collatz.L32.claim
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/b2/L32_class_a_statistics

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L32_class_a_statistics/_proof|_proof]]: Proof of L32 (class-A statistics): three non-rational inputs
(3^200 < 2^317, e > 2, e^4 < 64), an elementary
exponential-moment bound on heavy itinerary words, iterated
branch geometry, and two counting passes -- fixed depth for the
Terras-type rate exp(-k/200), depth k* ~ 0.35 log2 N for the
Korec-type dip below s^0.97, with explicit thresholds N1 = 2^73
and N2(C1).

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/_index|evidence/]]: Machine evidence for L32: exact-integer certification of every
load-bearing inequality -- the 3^200 < 2^317 certificate,
contraction-rate arithmetic, rational e-bounds, the heavy-word
count bound for depths k <= 400, the N1/N2 thresholds with a
failing-boundary control, and genuine-T membership spot checks
including the Terras-bijection cross-check.

***

**Significance.** This claim is the engine half of the area's central
no-go: Terras-grade and Korec-grade orbit statistics are consequences of
three soft axioms -- counting (Ax1), two-branch drift geometry (Ax2), and
itinerary equidistribution at square-root slack (Ax3) -- and therefore
hold uniformly across every member of class A. The witness half (L33's
3n-1 membership with three disjoint cycles, L34's ghost-ray member with a
divergent ray, L49's two-track member with bad-set lower density >= 1/5)
exhibits members whose exceptional sets are as fat as the slack allows.
Together they prove that statistics of this grade can never decide the
bad set B: any mechanism whose inputs are Ax1-Ax3-expressible is
insufficient by construction. That is the first leg of the area's
constraint atlas -- statistics-only routes to "B is empty" are killed
here.

**Design note (why exactly these axioms).** Ax1-Ax3 are precisely the
inputs consumed by the Terras/Everett counting mechanism: the ability to
count points by size, a two-branch multiplier structure with additive
error, and equidistribution of itinerary words at depth up to
(1/2) log2 N. The N^(1/2) slacks are deliberately generous so that sparse
modifications of a genuine system (one planted ray, one relabeled track)
remain members; genuine arithmetic members satisfy far tighter constants.
Tightening the Ax3 slack to O(1) defines a strictly smaller class whose
divergence question is open -- that boundary question lives as a door on
L49 (two-track witness), the claim whose witness family measures the
slack's price.

**Genuine membership.** The shortcut Collatz map T(n) = n/2 (n even),
(3n+1)/2 (n odd) on X = Z_{>=1} with s = id and pi = parity is a member
with (C0, C1, C2) = (1, 1, 3): Ax1 is exact, Ax2 has error 1/2 on odd
steps, and Ax3 follows from the residue-class structure of itineraries
(each depth-k word is realized by exactly one residue class mod 2^k --
the Terras bijection, proved in class generality as Lemma M on L33, whose
j = 1, b = +1 case covers this). Membership is a remark here, not an input:
no step of the proof consumes it.

**Honesty: density statements only.** Both conclusions are density
statements. Nothing here says anything about every x; the exceptional
sets are exactly where the area's witnesses live, and no
"almost all" to "all" upgrade is made or implied. For genuine T the
classical theorems are stronger (Terras 1976 / Everett 1977: density-1
finite stopping time; Korec 1994,
[[../library/korec_1994_density_estimate/theorem_1|Theorem 1]]: for each fixed real
theta > log 3 / log 4, a natural-density-one set of positive n has
T^k(n) < n^theta for some k >= 0, with the endpoint excluded
(claims checked; proof not verified)); the content of this claim is the
axiomatic sufficiency, not the constants, and the classical results are
cited only as comparison, never consumed
(the stochastic-models shelf's held [[../library/terras_1976_stopping_time_problem/_index|Terras 1976]] and carded [[../library/korec_1994_density_estimate/_index|Korec 1994]] cards ground the comparison -- consistency-only, not proof dependencies).

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: three non-rational inputs (3^200 < 2^317, e > 2,
e^4 < 64), a fully elementary exponential-moment bound on heavy
itinerary words (no literature input), iterated branch geometry, and the
two counting passes. `evidence/main.py` certifies every load-bearing
inequality by exact integer arithmetic: the log2(3) certificate, the
contraction-rate arithmetic, rational e-bounds by factorial-tail
sandwich, the heavy-word count bound against a certified rational bound
on e^(-1/200) for a sweep of depths, the strictness threshold
N1 = 2^73, an exact N2 threshold instance, and genuine-T membership spot
checks (Ax1 exact, Ax2 error 1/2, Ax3 within 1 by direct orbit
computation).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L32 as the engine half of its statistics no-go program: the class-A
axioms every witness in the b2 lane poisons]].

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md). The strongest recorded attack -- allocating Ax3's
full C2 N^(1/2) slack to every heavy word to inflate the heavy-itinerary
mass -- fails structurally and is preserved as a walled door with the
proof's depth choice k* = ceil((7/20) log2 N) as the brick. The whole statement
survived an independent fresh-context refutation-charge review as of
2026-09-18 (reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**), graded **PASS** by a separately spawned
fresh-context grader (Claude Fable 5.1), distinct from author and reviewer;
the record is retained under
[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency row read. The review
re-derived the heavy-word count bound as an exact combinatorial inequality
valid for every k and confirmed it by a Pascal-row recursion against a
rational lower bound on e^(-1/200) to k = 1200 and by brute force to
k = 20, re-derived the covering claim of part (i) with its boundary case and
the part (ii) exponents and thresholds (N1 = 2^73 the least power of two;
N2(C1) located for four values of C1), checked both uses of Ax3 inside its
depth range and the constants 1/200 and 0.97 independent of (C0, C1, C2),
ran the slack-allocation attack behind the walled door and a thin-margin
attack on 1/200 and found both fail, reran the author evidence in both
modes, planted six controls on it, and probed the genuine shortcut map to
N = 2^20; the grader re-derived the same steps by hand and by its own exact
arithmetic, reran the evidence, the reviewer's checks and the planted
controls, and ran the content test for independence. Three findings, none
a defect in the statement or in a load-bearing step: the k <= 400
heavy-count sweep of the evidence cannot separate the rate 1/200 from
1/190 or 1/150, and its `--quick` range misses even 1/100, while the proof
does not rely on the sweep (Finding 1); the statement leaves dbar's
denominator (N or count(N)) implicit, which Ax1 makes immaterial
(Finding 2); the genuine-T membership leg checks non-vacuity of class A,
not the claim (Finding 3). The grade's PASS is the tier-1 acceptance: this
card cites the grade (`grade.md`) and the report (`report.md`) and asserts
no tier of its own. It applies to the statement field,
[_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py` as they
stood on 2026-09-18, which are the current text apart from a separator
line added to `_proof.md`: since that date this folder has changed only in
this card's tier line, `updated:` stamp and body, that separator line, the
`verify/` row and `updated:` stamp in `evidence/_index.md` and the added
`evidence/verify/` record; the evidence-index sentence Finding 1
suggests is an open Roadmap item, an edit to a reviewed byte disclosed here
when made. `depends_on` is empty and the proof cites no claim, so no
premise's standing can make this acceptance stale. An earlier review
described on this card through 2026-09-18 left no retained record and
conferred no tier; the on-page discharge of the exponential-moment bound it
described is part of the text this record reviewed. The declaration named in the `lean:` field,
`Collatz.L32.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states
class A as a structure and both parts for every member, and proves them by
the steps of [_proof.md](_proof.md). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the tier
stays as recorded.

## Roadmap

The delivered axiomatics, the filed review, and the walling of the
strongest recorded attack
([[research/g2_divergence/b2/class_a_statistics_l32/doors/c2_slack_allocation/_index|c2_slack_allocation]])
are folded into the standing prose.

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject's date and paths, the fresh-context reviewer's report with
  its restatement, attacks and verdict refutation-failed, the reviewer's
  programs and six planted controls with outputs captured at filing, and
  the grade PASS by a grader distinct from author and reviewer.
- [ ] The review's one non-blocking suggestion, an edit to a reviewed byte
  to be disclosed on the standing line when made: a sentence on
  `evidence/_index.md` saying the k <= 400 heavy-count sweep is not the
  warrant for the rate 1/200, which Fact 2 proves for every k (Finding 1).

Dormant:

- [ ] Sharpen the shipped constants (rate toward D(11/20 || 1/2), dip exponent
  toward ~0.896 under Ax3's depth cap, short of log 3 / log 4, tighter
  thresholds) --
  [[research/g2_divergence/b2/class_a_statistics_l32/doors/sharper_constants/_index|sharper_constants]]
  (dormant; no consumer needs it).

**Next:**

1. If a consumer ever needs sharper class-A constants, work the
   sharper_constants program: optimize the exponential-moment
   parameter t, map the gamma tradeoff curve toward the ~0.896 that
   Ax3's depth cap allows (short of the Korec exponent), and tighten
   the N1/N2 thresholds.

## Research

Approaches and exploratory work concerning L32 are collected in
[[research/g2_divergence/b2/class_a_statistics_l32/_index|its research collection]].
