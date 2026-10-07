---
name: theory/g2_divergence/b2/L437_tao_grade_boundary
desc: |
  L437 (Tao-grade boundary, cluster capstone): S* satisfies the full
  Ax1-Ax5 set AND the Tao conclusion TaoCC itself, so Tao-grade
  inputs -- axioms plus conclusion -- cannot exclude ghost-ray
  divergence (general ray-absorption lemma); S_W and every S_W(m)
  reach the same full grade, so no density bound on the model bad
  set is forced. Kill: Tight(h, K) counting with h = o(log N)
  excludes periodic-itinerary divergence -- finer input than
  Tao's argument consumes. Proved; map: model members.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562
id: L437
statement: |
  Setting: class A and its statistics per L32; the Tao-grade axioms
  Ax4/Ax5, class A+, and derived lemmas per L433; the target TaoCC(S)
  ("for every f : Z_{>=1} -> R_{>0} with f(n) -> infinity, the set
  {x : inf_t s(T^t x) >= f(s(x))} has log density 0") per L434 (T3);
  compliance verdicts per L435; the ghost-ray witness S* per L34; the
  two-track witness S_W and its variants S_W(m) per L49. (alpha:
  Tao-grade inputs do not exclude the ghost mechanism) (alpha-1) S*
  satisfies the full extended axiom set Ax1-Ax5, with C4 = 13 and no
  range restriction (L435 (e)), while carrying an infinite, provably
  divergent, constant-itinerary family (L34 (b)). (alpha-2, ray
  absorption) Let S be any A+ member with constants
  (C0, C1, C2, C4, beta) and let R = {y_i : i >= 0} be fresh points
  with T(y_i) := y_{i+1}, arbitrary itinerary values pi(y_i), and
  sizes s(y_i) in Z_{>=1} obeying Ax2's geometry, such that
  h(N) := #{i : s(y_i) <= N} <= H (1 + ln N) for all N >= 1. Then the
  disjoint union of S and R is again in A+ with constants
  (C0 + 3H, C1, C2 + 3H, C4 + 3H, beta). If moreover
  s(y_i) >= A rho^i for some A > 0, rho > 1, then R has finite total
  log measure and log density 0. (alpha-3, conclusion as axiom) S*
  satisfies TaoCC verbatim. Consequently no argument whose entire
  interface with the member is [consequences of Ax1-Ax5 at their
  stated slacks] union [TaoCC itself] can prove "the divergent set is
  empty": S* models all of it with a nonempty divergent set. This
  extends L34 (c)'s no-go from Ax1-Ax3-grade inputs to Tao-grade
  inputs, INCLUDING the full strength of the theorem's conclusion,
  not merely its mechanism. (alpha-4, no density bound at full grade)
  S_W and every m-variant S_W(m) (m >= 3) satisfy the full Tao-grade
  set as THEOREMS with constants uniform in m -- Ax4 with theta = the
  index conjugacy and beta = 1; Ax5 in tight form with error <= 7 for
  all k, m', N, range-free -- AND satisfy TaoCC verbatim. Hence no
  statement derivable from Ax1-Ax5, nor even TaoCC itself, forces any
  nontrivial density bound on the model bad set: for each epsilon > 0
  a full-Tao-grade member has bad-set lower density >= 1 - epsilon
  (quantifier order per L49: one member per epsilon; no single member
  with density-1 bad set is claimed). (beta: what strictly finer
  counting excludes) For a slack function h, say S satisfies
  Tight(h, K) if |count(w, N) - N 2^(-k)| <= h(N) for all
  1 <= k <= K(N) and all w in {0,1}^k (itinerary-only boxes; K(N) =
  the depth range). (beta-1, intrinsic kill at full depth) If S
  satisfies Ax2 and Tight(h, full) (K unrestricted) with
  h(N) = o(log N), then S has NO divergent orbit with eventually
  periodic itinerary. (beta-2, adjunction kill at bounded depth) If
  S = S0 disjoint-union R with S0 satisfying Tight(h0, K) with
  h0 = O(1) and R an expanding eventually periodic ray (the L34 (d)
  family), then S violates Tight(h, K) for every h = o(log N),
  already at any fixed depth k in K's range. In particular S* itself
  violates Tight(h, K) for every h = o(log N): its box 1^k carries a
  forced deviation >= (17/10) log2 N - 9. (beta-3, scope) The
  Tao-consumed interface (bounded depth, N^(1/2)-grade slack, per
  L434's consumption map) does NOT imply Tight(o(log N), *) in either
  form: by (alpha-2), N^(1/2)-slack axioms absorb every expanding
  ray. So the statistical input that kills the ghost mechanism is not
  any input the Tao argument consumes, but strictly finer per-box
  counting; arithmetic members satisfy the killer form with h = O(1)
  (L435 (a)). Tight(h, K) is a variant axiom introduced for this
  boundary statement only; it is NOT part of A+. [map: class/model
  statements about abstract members in shortcut normalization per
  L32/L433; the genuine shortcut map T enters only inside the
  witnesses S* and S_W and through the externally cited Tao theorem
  (arXiv 1909.03562) consumed in (alpha-3)/(alpha-4); nothing here
  asserts anything about the charter map C]
status: proved
tier: 0
depends_on:
  - L433
  - L434
  - L435
  - L34
  - L35
  - L49
  - L32
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T20:09:34Z
---

# theory/g2_divergence/b2/L437_tao_grade_boundary

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L437_tao_grade_boundary/_proof|_proof]]: Proof of L437 (Tao-grade boundary): the ray-absorption lemma with
explicit constants; TaoCC for S*, S_W, and every S_W(m) via the
externally cited Tao theorem and an explicit convention bridge;
the full-grade Ax4/Ax5 theorems for the m-variants, uniform in m;
and the two kill lemmas -- o(log N)-tight counting excludes
eventually-periodic-itinerary divergence at full depth
intrinsically and at bounded depth for S*-type adjunctions.

[[theory/g2_divergence/b2/L437_tao_grade_boundary/evidence/_index|evidence/]]: Machine evidence for L437: exact log-nullity inputs (ghost-ray
growth and partial sums), convention-bridge spot checks (C/T/Syr
minima, odd-part containment), the S_W(m) full-grade facts at
m in {3, 5} (partition, conjugacy, planted cycle, joint box error
<= 7 uniform in m, F-track avoidance, density), the S* single-box
deviation floor, and the periodic-ray phase engine for the block
word (1, 1, 0).

***

**Significance.** This claim is the boundary of the Tao-grade layer,
answered in both directions at once, stated over the class-A setting
and statistics of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the consumed
setting; the Tao-grade axioms extend it conservatively). Downward
(alpha): the ghost-ray witness S* of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] survives not
just the axioms Ax4/Ax5 of
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] (the compliance
theorem [[theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435]] (e))
but the Tao conclusion TaoCC itself, as defined on
[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434]] (T3) -- so no
argument mediated entirely by Ax1-Ax5 plus TaoCC can empty the
divergent set, a strictly stronger no-go than L34 (c)'s Ax1-Ax3
version. The two-track witness of
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] and all its
m-variants pass the same full-grade test, so Tao-grade inputs force no
density bound on the model bad set either. Upward (beta): per-box
itinerary counting with slack o(log N) -- strictly finer than the
N^(1/2)-grade slack Tao's argument consumes per L434's map -- kills
every divergent orbit with eventually periodic itinerary, intrinsically
at full depth and at bounded depth for every S*-type adjunction.
Periodic-itinerary divergence is thereby killed twice over, by
independent mechanisms: 2-adic affine integrality in arithmetic members
([[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]] (iii))
and o(log N)-tight counting in the statistical hierarchy (this claim)
-- while surviving every Tao-grade input (alpha). The Tao layer sits
strictly below both kills.

**Design notes.** The absorption lemma (alpha-2) is the structural
heart of the alpha side: every input in L434's consumption map is
either an aggregate count with N^(1/2)-grade slack (Ax1, Ax3, Ax5),
which tolerates a log-sized ray, or a pointwise rule an abstract ray
can obey by fiat (Ax2, Ax4), or system-independent (the character-sum
import). The Ax4 extension in the proof succeeds by the same forced-tree
logic that
[[theory/g2_divergence/b2/L436_forced_phase_procedure/_index|L436]] turns into
a refutation engine on arithmetic members: phases are forced point by
point along the dynamics, and on a fresh ray -- no cycles to pin theta,
no merges to create conflicts -- the forced recursion is a consistent
total extension, so Ax4 is satisfiable by fiat exactly where L436's
contradiction criterion is vacuous. The kill side works at the single
scale the absorption argument cannot reach: a periodic divergent ray
places log-many points below N into at most p itinerary words (one
word, at full depth), and any per-box slack of o(log N) is too small to
hide them. The Level-M tight CRT of L435 (a) supplies the O(1)-tight
base members that make the bounded-depth kill (beta-2) non-vacuous.

**Honesty and scope.** (alpha-3), and (alpha-4) through Step 3 of
(alpha-3), lean on the classical Tao theorem
([[../library/tao_2019_almost_all_orbits/theorem_1_3|Theorem 1.3]],
held arXiv:1909.03562v7, printed/file page 3) as their SOLE
statement-grade external input. Its Col map uses 3N+1 on odd N
and N/2 on even N, with time zero included in the minimum, and its
f is any real-valued function tending to infinity, with no positivity
or monotonicity required. The canonical page pins the real-valued
function domain, strict
inequality and logarithmic-density definition. These source clauses
are author claims checked, with proofs unverified. The convention
and model transfers in this proof retain their own warrants; the
library reading does not audit them. The logarithmic-density
conclusion consumed here has a natural-density, uniform-clock
strengthening carded at
[[../library/mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
(claims checked; proof not verified; no corpus claim adapts it); (alpha-3)
needs only the logarithmic-density form and does not consume the stronger
one. Everything else on this page
is self-contained or cited in-lineage. "Tao-grade inputs" means (a)
the axioms of L433 and (b) the cited conclusion itself; it does NOT
mean every conceivable consequence of Tao's proof technique beyond
that interface -- a finer axiomatization could in principle consume
more, and (beta) exhibits one finer input that does kill. Tight(h, K)
is a variant axiom introduced here for the boundary statement; it is
not part of A+, and no arithmetic-member claim beyond L435 (a)'s tight
CRT is made about it. The kill lemmas concern eventually periodic
itineraries only; whether the O(1)-slack tight class admits ANY
divergent member remains open, with two distinct faces recorded in the
door (see doors/): aperiodic spreading, and non-split periodic
divergence at Ax5-supplied depth -- (beta-1) consumes full depth
k = ceil(log2 N), beyond Ax5's k <= (1/2) log2 N supply, and (beta-2)
needs the split S = S0 + R with S0 separately tight.

**How to verify.** [_proof.md](_proof.md) is self-contained given the
cited claims: the absorption lemma with explicit constants, the TaoCC
transfers for S*, S_W, and S_W(m) (via the external theorem and the
convention bridge), the full-grade Ax4/Ax5 theorems for S_W(m) with
constants uniform in m, and both kill lemmas. `evidence/main.py`
machine-checks the load-bearing computations: log-nullity inputs,
convention-bridge spot checks, the S_W(m) full-grade facts at
m in {3, 5}, the S* deviation floor, and the periodic-ray phase engine
for the block word (1, 1, 0).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L437 as the capstone of its Tao-grade layer: absorption and the
Tao-grade counting statement at full grade, with tight-counting kills
at o(log N)]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The residual
question -- whether the O(1)-slack tight class admits any divergent
member at all -- lives as the open door in doors/, stated exactly with
both faces and with what each kill lemma fails to cover.
Author-recorded (tier 0): no report, grade or verification record of
an independent review of this claim is retained in this repository,
so no tier is warranted; every declared premise but L32 and L34 (L433,
L434, L435, L35, L49) is author-recorded as well, L32 and L34 read
tier 1 on the refutation reviews filed under their `evidence/verify/`,
and the external Tao theorem consumed statement-grade in (alpha-3)/(alpha-4)
is held as claims checked with proofs unverified, per the honesty
section above. Described scrutiny, none of it with a retained record
(revision, scope, verdict, grade): an independent fresh-context
refutation review checked the row-less mint against its declared
provenance clause by clause (all alpha and beta clauses, the
Tight(h, K) definition, every constant including the absorption
constants and the (17/10) log2 N - 9 floor), re-derived every
load-bearing step by hand (the envelope, Ax4 forward-recursion
well-definedness on rays, the monotone-f reduction, all three
convention-bridge cases, the F/G-track transfers with positivity
caps, the m-variant closed forms, the epsilon-corollary quantifier
arithmetic, and all three beta legs including the level-index
strict-increase argument and the budget clash) with both historical
audit repairs confirmed folded in, ran both evidence modes green with
four construction-corruption mutants convicting fast (the
near-tautological index-conjugacy check confirmed backstopped by the
bridge/CRT/kill checks), and mounted an original attack (an
independent enumeration-route construction of S_W(m) at the untested
m in {4, 7, 12} -- the first even m ever exercised -- against the
closed forms; the S* deviation floor at FULL depth
k = ceil(log2 N) = 20 at N = 10^6 where the filed evidence caps at
k = 9; the beta-2 kill for the nontrivial word (1,1,0) with the
proof's explicit constants; and the convention bridge exhaustive to
n <= 20000, ten times the evidence's horizon) that failed to refute
the claim. One finding of that review was folded in: `depends_on`
records consumption, not motivation -- L32 added (the statement's
setting; the sibling pages all list it), L33 and L436 removed
(respectively never consumed, and consumed only as the design-note
analogy the prose above still names in place); the edit has no
retained ruling record and stands author-recorded with the rest of
the card. The filed evidence carries no in-file negative controls;
the review's four external mutants proved its teeth, and its harness
is retained (with a three-line quick gate added on filing) under
[[theory/g2_divergence/b2/L437_tao_grade_boundary/evidence/verify/_index|evidence/verify/]]
as a reviewer leg without a report or grade; it confers no tier.
On 2026-10-07 the proof's (beta-1) preliminary was corrected from
"multiplies the factors to 3^a/2^p <= the running product's bound" to
"multiplies the factors to 3^a/2^p", the per-period bound unchanged;
and on 2026-10-07 the proof's (beta-2) S* floor was corrected from
citing L435 (e)'s count_G(N) >= (17/10) log2 N - 6 without its range
to citing it for N >= 4 with N <= 3 trivial (negative right side),
so the statement's (17/10) log2 N - 9 floor holds for all N >= 1.

## Roadmap

The delivered two-direction boundary and the described scrutiny are
folded into the standing prose. The record still owed, then the door:

- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the
  subject revision and paths, an independent fresh-context reviewer's
  report with its restatement, attacks and verdict, and a grade by a
  grader distinct from author and reviewer; the review this card
  recounts as history left only its harness there, a leg, not a
  report.
- [ ] Does the O(1)-slack tight class admit ANY divergent member? Two faces
  neither kill lemma covers --
  [[research/g2_divergence/b2/tao_grade_boundary_l437/doors/tight_class_remainder/_index|tight_class_remainder]].

**Next:**

1. Attack the door's aperiodic-spreading face: a divergent family
   spreading its log-excess across many depth-k words has neither a
   construction nor an impossibility argument on record.
2. Attack the non-split face: periodic-itinerary divergence inside a
   non-split O(1)-tight member at Ax5-supplied depth
   (k <= (1/2) log2 N), where (beta-1)'s full-depth consumption and
   (beta-2)'s split hypothesis both fail to reach.

## Research

Approaches and exploratory work concerning L437 are collected in
[[research/g2_divergence/b2/tao_grade_boundary_l437/_index|its research collection]].
