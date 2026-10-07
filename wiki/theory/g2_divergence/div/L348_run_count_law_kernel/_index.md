---
name: theory/g2_divergence/div/L348_run_count_law_kernel
desc: |
  L348 (run-count law, kernel form): on every window [P, 2P) with
  P >= 4, the dwell >= L stratum of odd Syracuse points is covered
  by <= L(floor(2P/3^{L-1}) + 1) points, with exactly-linear cap
  <= L once 3^{L-1} > 2P (dyadic threshold ~0.6309 j, suppression
  ratio 3). The itinerary complexity bound p(m) <= m+1 is proved by
  a discrete Sturmian argument in integers only -- eliminating the
  circle-pinning machinery L335(b) from the law. Proved; map:
  Syracuse odd points.
tags: []
sources: []
id: L348
statement: |
  Map and vocabulary. Syracuse odd-point convention: for odd x,
  S(x) = (3x+1)/2^{v} with v = v_2(3x+1) the letter of the step.
  Window W = [P, 2P) for an integer P >= 4 (the dyadic block B_j of
  L329/L335 is the case P = 2^j); the cut c := floor((4P-2)/3) + 1;
  dwell_W(x) for odd x in W is the number of consecutive odd
  Syracuse points x = x_1, x_2, ... lying in W; an in-window word
  of length m is the letter tuple (v_1, ..., v_m) of an x whose
  points x_1, ..., x_{m+1} all lie in W, with letter sum
  E = v_1 + ... + v_m; p_W(m) is the number of in-window words of
  length m.
  (a) LETTER DICHOTOMY AND STEP ZONES at the general-window cut:
  every in-window step has letter v in {1, 2}, with v = 1 exactly
  for odd x < c and v = 2 exactly for odd x >= c; the two letters
  land in separated zones -- letter-1 images y satisfy
  2y >= 3P + 1, letter-2 images 2y <= 3P - 1 (an integer image gap
  reading the exact +1 of 3x+1).
  (b) PINNING AND PER-WORD COVER (Lemma T): any two odd points
  sharing the same letter word of length m and letter sum E are
  congruent mod 2^E (choice-free, all maps); every in-window word
  obeys the balance 3^m < 2^{E+1}; hence the realizers in W of one
  word of length m number at most floor(2P/3^m) + 1 (arithmetic-
  progression counting in a length-P window).
  (c) DISCRETE STURMIAN COMPLEXITY, in integers only (no rationals,
  no circle map, no seam gluing): realizer sets of distinct
  in-window words of one length lie in pairwise disjoint integer
  intervals (word_convex); by the image gap of (a), at most one
  word per length is left-special (extendable by both
  letters on the left); therefore p_W(m) <= m + 1 for all m >= 1.
  This removes the circle-pinning cut-chain count L335(b) from the
  law's proof.
  (d) RUN-COUNT LAW WITH EXACTLY-LINEAR CAP: for every L >= 1,
  #{odd x in W : dwell_W(x) >= L} <= L (floor(2P/3^{L-1}) + 1),
  the cover being an explicit list of <= L arithmetic progressions
  restricted to W. Once 3^{L-1} > 2P the cap is exactly linear:
  #{odd x in W : dwell_W(x) >= L} <= L. In dyadic blocks (P = 2^j)
  the balanced threshold is L3(j) := min{L : 3^{L-1} > 2^{j+1}}
  ~ 0.6309 j, and each unit increase of L divides the exponential
  term by 3 (suppression ratio 3). SUPERSESSION SCOPE (constants
  only, by improvement): from L = L3(j) on this cap supersedes the
  block-law constants of L335(c)/(d)/(e); below L3(j) the L338(b)
  E_dyn form remains smaller (2^{j-E_dyn(L)} < 2^{j+1}/3^{L-1}),
  while the L335(c) form is not smaller at every j (at j = 122,
  L = 78 it gives 206 against this cover's 156) -- consumers cite
  the minimum. The L335(b) dependence is eliminated
  from the LAW by (c); the sweep instrument's candidate enumeration
  still consumes L335(b) (law vs instrument).
status: proved
tier: 0
depends_on:
  - L335
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T20:10:35Z
---

# theory/g2_divergence/div/L348_run_count_law_kernel

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L348_run_count_law_kernel/_proof|_proof]]: Proof of L348: letter dichotomy and step zones by exact integer
bracketing at the general-window cut c; Lemma T pinning mod 2^E
by one induction on the word; the balance 3^m < 2^{E+1} from the
window pinch; per-word cover by AP counting; the discrete
Sturmian chain (interval realizer sets, image gap, unique
left-special word, p_W(m) <= m+1) in integers only; the law and
its exactly-linear cap assembled, with the dyadic threshold
L3 = L** and the precise supersession scope vs L335/L338.

[[theory/g2_divergence/div/L348_run_count_law_kernel/evidence/_index|evidence/]]: Machine evidence for L348: letter dichotomy + step zones
exhaustively on every window P = 4..1000, Lemma T pinning /
balance / per-word cover / interval convexity / left-special
uniqueness / complexity per window and word length, the
run-count law and its exactly-linear cap brute-forced on every
window P = 4..2000 (non-dyadic included), the dyadic threshold
table with L3 = L** exact, the supersession grid, and the b134
witness re-verified exactly. Exit 0 = green.

***

The claim is the run-count law of
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
(the supplier of the law being improved, and of the sweep
instrument's enumeration methodology that remains conditional on its
part (b)) rebuilt on two upgrades at once: it holds on EVERY window
[P, 2P), not only dyadic blocks, and its complexity input p(m) <=
m+1 is proved by a purely integer Sturmian argument -- realizer
intervals, an exact image gap at the cut, uniqueness of the
left-special word -- with no circle map anywhere in the proof. The
letter dichotomy of part (a) generalizes the block dichotomy of
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]](a)
(the dyadic special case P = 2^j) to arbitrary windows. Beyond the
balanced threshold 3^{L-1} > 2P the cover degenerates to <= L
points total -- an exactly-linear cap on dwell strata, which in
dyadic blocks activates at L3(j) ~ 0.6309 j. That threshold is the
same inequality as the unique-rep threshold L**(j) of
[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_index|L338]](b)
(3^{L-1} >= 2^{j+1}, with equality vacuous): the scale at which
same-word repetition dies is exactly the scale at which the whole
stratum turns linear.

**Prospective consumer (bounded-depth occupancy).** Lemma T's
choice-free pinning with its per-word cover floor(2P/3^m) + 1 and
the letter dichotomy at the cut are the two assembly halves of the
in-tree reconstruction that
[[theory/g2_divergence/L542_bounded_depth_occupancy_split/_index|L542]]
ranks first on its roadmap: summing the per-word covers over the
no-run-1^{B+1} word language -- counted by exactly the (B+1)-bonacci
F_B that L542 quotes at author-recorded standing -- would reproduce its
bounded-depth occupancy cap on every window [P, 2P) rather than only
dyadic blocks. The hook is prospective; L542 upgrades nothing until
that assembly is written and audited.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L348 as the kernel form of its floor lane's run-count law: the
all-windows rebuild whose purely integer Sturmian argument retires the
circle machinery from the law's proof]].

## Standing

Proved:
[[theory/g2_divergence/div/L348_run_count_law_kernel/_proof|_proof]]
re-derives all four parts self-contained -- the dichotomy and zones
by exact integer bracketing at the cut c, Lemma T by one induction
on the word (each step contributes its letter's worth of 2-adic
agreement), the balance from the two-sided window pinch, the
complexity bound by the interval/gap/left-special chain, and the
law by assembling per-word covers over at most p(L-1) <= L words.
On 2026-10-07 the statement's part (c) clause was corrected from
"realizer sets of in-window words are integer intervals" to
"realizer sets of distinct in-window words of one length lie in
pairwise disjoint integer intervals", since realization also imposes a
congruence (at P = 64 the word (1) is realized by 67, 71, 75, 79, 83
only, not by 69 or 73), and _proof.md section 3's word_convex step
was repaired to match; the left-special argument needs only the
disjoint intervals.

**Kernel provenance (caveat).** The source records this claim as
fully kernel-checked Lean 4 (core-only; axioms within {propext,
Classical.choice, Quot.sound}, several declarations axiom-free;
theorem names run_count / run_count_card / run_count_linear /
run_count_dyadic_linear, word_convex / step_zone / special_unique /
complexity, pinning / chain_pow3_lt / class_cover / word_cover,
with the dwell predicate bridged in-file to the honest T-orbit
odd-successor dwell), verified in the earlier record by independent
source-only rebuilds on two toolchains with independent axiom
audits. That artifact lives in a workspace never ported into this
repository's lean/ tree or its audit gate; no lean field is filed
here, and the claim filed in this corpus is the paper theorem of
_proof.md, standing on this tree's verification alone. Porting the
artifact is the kernel_port door.

**Law vs instrument (recorded precisely).** What part (c)
eliminates is the L335(b) arc/cut-chain machinery from the PROOF of
the law. The exhaustive dwell censuses and hover fences of this
lane enumerate their candidates by L335's arc partition, so those
instruments -- including the fence quoted below -- remain
conditional on L335(b) for enumeration completeness where brute
force has not certified them. The two statements are independent
and both filed on their own terms.

**Supersession precision.** The relation to L335 is by improvement,
never by replacement: L335(c)/(d)/(e) remain true as stated. At and
beyond L3(j), the cap <= L here is at least as small as the
L335(c) value 2^{j-E_min(L)} + L and the L338(b) value
2^{j-E_dyn(L)} + L. Below L3(j) the exponential term here carries
the prefactor L, and the L338(b) form is never larger than this
cover there (2^{j-E_dyn(L)} < 2^{j+1}/3^{L-1}); the L335(c) form is
at most this cover for every dyadic j <= 121 but not at every j --
the first exception is j = 122, L = 78, where this cover gives
78 (1 + 1) = 156 and L335(c) gives 2^7 + 78 = 206. On 2026-10-07
the statement's supersession clause was corrected from "below L3(j)
the L335(c) form (and its L338(b) E_dyn sharpening) remains smaller"
to "below L3(j) the L338(b) E_dyn form remains smaller, while the
L335(c) form is not smaller at every j", by exact comparison at
this exception against L335(c) and L338(b), and _proof.md section 4
was repaired to match; the law itself is unaffected.
Three forms of one law stand -- L335(c), L338(b), and this cap --
and consumers cite the pointwise minimum.

**Recorded computation records (earlier record; page-only, no rows;
quoted with provenance).** Three records accompany the source
filing. (1) Deepest kernel-certified block dwell: x =
24407703478087961260991988420616973068155 (~2.44e40) has 51
consecutive odd Syracuse points in [2^134, 2^135) with sharp stop
at 51 -- re-verified exactly by this claim's evidence suite; the
previous record was dwell 38 near 9.7e16 (j = 56). (2) Hover fence:
an exact arc sweep over j = 21..4096 recorded zero hovers at L*(j)
and zero new in-arc events (the known j = 56 near-hover
reproduced); unconditional by brute force for j <= 25, conditional
on L335(b) for enumeration completeness beyond. (3) A cut-point
congruence claimed exact at every truncation was REFUTED at its
seam in the earlier record; the corrected law of record and its
formalization target are the cutpoint_congruence_weld door. These
are finite records, never caps.

## Doors

[[research/g2_divergence/div/run_count_law_kernel_l348/doors/_index|doors/]]
carries the live frontier recorded at the source: the kernel port
(lean lane), the corrected cut-point congruence weld, the
cross-block extension of the discrete Sturmian argument (the route
toward a global corridor-complexity bound), and the dormant
coupling-calibration census.

## Evidence

[[theory/g2_divergence/div/L348_run_count_law_kernel/evidence/_index|evidence/]]
brute-forces the law fresh: parts (a)-(d) exhaustively on every
window P = 4..N (dichotomy, zones, pinning, balance, per-word
cover, interval convexity, left-special uniqueness, complexity,
the cap and its linear regime), the dyadic threshold table with
L3(j) = L**(j) checked exactly, the supersession comparison at
grid points, and the b134 witness re-verified exactly. The Lean
artifact is provenance, not evidence, and is not consumed here.

**Standing addendum (verification pass).** Author-recorded
(tier 0): this card describes a fresh-context refutation review --
the statement verified against the row of record; every step
re-derived (the c-1 threshold algebra with the parity exclusion, the
v >= 3 exit, the Lemma T induction, the balance pinch, the integer
rounding of the count bound, the word-convexity closure making the
threshold set the realizer set, the left-special uniqueness, the
p_W recursion, and the L3 = L** identification), with no gaps;
both evidence modes green (the law brute-forced on every window
P = 4..2000 including non-dyadic) with three mutation probes
convicting red and fast; the kernel provenance handled per the
L338 discipline (Lean stack as provenance prose, standing to rest
on the filed _proof.md and evidence alone), the refuted cut-point
congruence honestly recorded, and the hover fence's conditionality
stated; and an original attack brute-forcing every clause on six
random non-dyadic windows to P < 60000, the adversarial
P = 3^10, degenerate windows covering all cut classes, and
near-threshold windows bracketing the linear-cap activation --
zero witnesses everywhere the dyadic evidence never went -- that
failed to refute the claim, with zero precision findings. No report
of that review (subject revision, paths, scope, verdict,
independence section) and no grade by a distinct grader is
retained, so the description confers no tier. The review's harness
is retained verbatim under
[[theory/g2_divergence/div/L348_run_count_law_kernel/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, not a report; the standing rests on the proof
and evidence named here and on that leg.

## Roadmap

- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, scope,
  verdict, independence section, parts (a)-(e)) and a distinct grader's grade
  retained under `evidence/verify/`; the retained reviewer harness there is a
  leg, not a report.
- [ ]
  [[research/g2_divergence/div/run_count_law_kernel_l348/doors/kernel_port/_index|kernel_port]]
  -- the recorded RunCount.lean stack is provenance prose until it lands in this
  repository's lean/ tree and audit gate.
- [ ]
  [[research/g2_divergence/div/run_count_law_kernel_l348/doors/cross_block_complexity/_index|cross_block_complexity]]
  -- the cross-block Sturmian extension toward a global corridor-complexity
  bound.
- [ ]
  [[research/g2_divergence/div/run_count_law_kernel_l348/doors/cutpoint_congruence_weld/_index|cutpoint_congruence_weld]]
  -- formalize the corrected congruence (exact below the seam,
  >= at the seam).
- [ ]
  [[research/g2_divergence/div/run_count_law_kernel_l348/doors/coupling_calibration_census/_index|coupling_calibration_census]]
  (dormant) -- a second-representative census design, only if the coupling
  channel must be measured past ~2 sigma.

**Next:**

1. cross_block_complexity -- the one door whose payoff grew: the
   in-window machinery is already window-uniform, so the exit/entry
   letter calculus is the only genuinely new content.
2. kernel_port -- relocation, toolchain re-pin, audit-gate
   registration; retires the kernel-provenance caveat.
3. cutpoint_congruence_weld -- only the corrected form is a
   formalization target.

## Research

Approaches and exploratory work concerning L348 are collected in
[[research/g2_divergence/div/run_count_law_kernel_l348/_index|its research collection]].
