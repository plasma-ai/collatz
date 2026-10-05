---
name: theory/g2_divergence/b1/L54_residue_cutoff_route_nogo
desc: |
  L54 (route no-go): no residue-classes + scaled-cutoffs UPPER
  system (mod-3^h class state + size floors, any cutoff schedule)
  certifies the predecessor-tree closing inequality
  Memb_m(x) <= h(m) x. Channels: excursion escape (~0.40 of
  membership escapes any cutoff tree, sign-blind), scale
  non-propagation (honest systems degenerate to trivial bounds --
  load-bearing), blind-boundary inflation (~3^h/2), sign-blind
  calibration on real 3n-1 alien trees. Proved as modeled.
tags: []
sources: []
id: L54
statement: |
  Map convention: charter map C on Z_{>=1} (C(n) = n/2 for even n,
  3n + 1 for odd n); its sign mirror (the 3n - 1 map) is named
  wherever used. For odd m with 3 not dividing m and real x >= 1
  let Memb_m(x) = #{odd n <= x : the C-orbit of n passes through
  m} (excursions above x included) and Within_m(x) = #{odd n <= x :
  n reachable from m by reversed odd steps with EVERY intermediate
  odd node <= x} (the node set any within-cutoff tree recursion
  recurses over). The closing inequality of the predecessor-tree
  upper route to "B empty": Memb_m(x) <= h(m) x for all x >= x_0,
  with x_0 uniform over candidate roots and h summable with total
  below 1 over every admissible candidate root set. CLAIM (route
  no-go, negative space): no residue-classes + scaled-cutoffs UPPER
  system -- state = residue class mod 3^h plus a per-class size
  floor, any cutoff schedule, any h >= 1; the upper-relaxed
  Krasikov-Lagarias shape -- certifies that closing inequality, at
  four channels. (a) S3 excursion escape: Within_m(x) is in general
  a PROPER subset of Memb_m(x); the escaped mass is measured at
  ~0.40 of membership at x = 10^6 (0.39-0.44 across C roots
  {5, 7, 25, 29}, roughly flat in x after a small-x transient,
  near-equal for the 3n - 1 mirror: sign-blind); unique-chain
  witness n = 27 at (m, x) = (5, 3000), odd chain max 3077;
  substantial (a ~1.7x factor), not dominant. (b) S1 scale
  non-propagation (mechanism = L36(IV), cited): honest
  floor-propagating systems degenerate to trivial bounds (certified
  N_up/x >> 1 -- up to 1.8e9 -- by depth 12, all h <= 3, both
  signs; BFS-independent; the verdict's load-bearing channel).
  (c) S2 blind boundary placement: ~3^h/2 constant-factor inflation
  even under the unimplementable exact-total steelman (C-only
  depth-matched ranges: 1.63-1.69 at h = 1, 4.31-4.66 at h = 2,
  12.9-14.0 at h = 3). (d) Sign-blind calibration (measurement
  grade): the 3n - 1 mirror's REAL alien trees carry order-one
  membership proportions (0.324/0.349 of odd n at x = 10^6),
  refuting any sign-blind smallness certificate with threshold
  <= 10^6; the literal for-all-large-x target is
  measured-implausible, not disproved. Surviving reformulation: a
  within-window bound PLUS an excursion-control invariant (an upper
  bound on #{n <= x in the predecessor tree of m : the odd chain
  from n to m exceeds x}; ~0.40 of membership to tame; the drift
  language of L10 is the natural in-corpus formulation). All
  figures are the corrected measurements of the correction record
  in the standing prose; scope is the class-system model as stated.
status: proved
tier: 0
depends_on:
  - L36
created: 2026-07-23T21:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L54_residue_cutoff_route_nogo

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/_proof|_proof]]: Proof of L54 (route no-go): the class-system model, then four
channels -- S3 excursion escape (exact witness 27 at (5, 3000),
escape ~0.40 of membership, sign-blind), S1 scale non-propagation
(L36(IV) mechanism, degeneracy to trivial bounds certified
exactly -- the fatal channel), S2 blind-boundary steelman
inflation ~3^h/2, and the sign-blind calibration on the 3n-1
mirror's real alien trees. Verdict, scope, correction record.

[[theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/_index|evidence/]]: Machine evidence for L54: child-count primitives vs brute force
(both signs), the exact 27-witness and 515/1411 anchors at
(5, 3000), escape-fraction brackets at 10^4 and 10^6, the S1
floor-system degeneracy run (N_up > x, depth 12, h <= 3, both
signs), S2 steelman inflation brackets, and the exact sign-blind
calibration counts 162122/174392 at 10^6. Exact integers only.

***

**What this claim fences off.** The natural upper route to "B is
empty" runs through predecessor trees: show every candidate bad root
m has a predecessor tree carrying a summably small fraction h(m) of
[1, x], and the bad set cannot exist (the closing inequality in the
statement). The tempting machinery for such upper bounds is the
Krasikov-Lagarias class-system shape run UPPER
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|the analytic shelf's held
Krasikov-Lagarias 2003 card grounds the class-system shape this no-go
models -- the method fenced, not a proof dependency]]): track residue
classes mod 3^h with per-class size floors and a cutoff schedule,
and certify per-generation child-count ceilings. This claim proves
that route CLOSED as modeled -- not by one failure but by four
channels, of which one (S1) is outright fatal to the honest
implementation, and the deepest (S3) shows the whole class bounds
the wrong counting function.

**The four channels, briefly.**

- **(a) S3, excursion escape -- the structural channel.** Every
  within-cutoff recursion counts Within_m(x): nodes reachable with
  all intermediates <= x. Membership counts orbits that excurse
  ABOVE x and return. The witness is elementary and exact: the odd
  chain from 27 to 5 (unique -- forward orbits are deterministic, so
  it is the odd subsequence of 27's C-orbit) passes through
  3077 > 3000, so 27 is in Memb_5(3000) but no cutoff-3000 recursion
  ever sees it (Within_5(3000) = 515 < 1411 = Memb_5(3000)). At
  x = 10^6 the escaped mass measures ~0.40 of membership, roughly
  flat in x, and near-identical on the 3n - 1 mirror -- the constant
  is sign-blind.
- **(b) S1, scale non-propagation -- the load-bearing channel.**
  Residue-class state cannot carry exact per-node windows
  ([[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]](IV):
  no finite residue modulus computes child counts, and adjoining the
  exact scale fails one generation down -- the consumed mechanism).
  The honest system propagates per-class size floors, which decay by
  a factor ~2/3 per generation while blind boundary granting
  re-seeds every class from the global minimum; the certified totals
  explode. Certified exactly in [evidence](evidence/main.py): the
  certified bound N_up EXCEEDS x (the bound h(m) >= 1 is trivial) at
  depth 12 for every h <= 3, every tested root, both signs.
- **(c) S2, blind boundary -- the steelman cap.** Even granting the
  system every node's EXACT child total free (unimplementable by
  (b)), blindness to the boundary class forces the worst-case grant
  q + 1 to every class whenever the remainder r > 0: a measured
  constant-factor inflation ~3^h/2. Survivable alone, unreachable in
  implementation.
- **(d) Sign-blind calibration -- the retyping channel.** Every
  ingredient above is sign-blind. On the 3n - 1 map's REAL alien
  trees (the five-cycle tree of {5, 7} and the 17-cycle tree),
  membership proportions at x = 10^6 are 0.324 and 0.349 of odd
  integers -- order ONE. Any sign-blind certificate of
  pincer-relevant smallness valid from a threshold <= 10^6 is
  thereby refuted outright; a true closing theorem for C must
  consume +1-specific input or push its threshold past every
  measured scale.

**The surviving reformulation.** What a successful upper route must now certify
is a within-window bound PLUS an excursion-control invariant: an upper bound on
the [1, x]-mass entering the tree through chains that exceed the cutoff schedule
-- measured ~0.40 of membership, flat, sign-blind. The drift identity of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]] (an excursion IS a
positive-drift segment above scale) is the natural in-corpus language for
pricing it; the
[[research/g2_divergence/b1/residue_cutoff_route_nogo_l54/doors/excursion_control_reformulation/_index|excursion_control_reformulation
door]] records this re-aimed route. This is one of three recorded convergences
onto the same wall -- with the covariance fence of
[[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53]] (counting floors
transfer to relabeled fakes) and the two-track fence of
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] (counting statistics force
no density ceiling) -- three faces of a plausibly single missing +1-specific
invariant; the equivalence is open.
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] is the lower-bound
complement: what alien trees MUST carry, where this claim bounds what upper
machinery can certify about them.

**Honesty: grades per channel, and the correction record.** Channel
(a)'s witness and the (5, 3000) anchor counts are exact theorems;
its ~0.40 escape fraction is finite-x measurement (no asymptotic
claim -- the flatness over 10^4..10^6 is data, not a theorem).
Channel (b) is theorem-grade mechanism
([[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]](IV))
plus exact degeneracy certification. Channel (c) is exact
measurement of a modeled steelman. Channel (d) is measurement-grade
by design (a refutation at measured scales, hedged in-statement).
Correction record: an earlier rendition of this claim quoted S3
escape fractions of 0.87-0.98 "rising with x" and called the channel
dominant; those figures were withdrawn -- they were computed on a
depth-12-capped within-tree although the definition has no depth
cap, and the mirror counts double-counted cycle-wrapped nodes. The
corrected picture (escape ~0.40, flat, sign-blind) weakens the S3
magnitude to "substantial, not dominant" and STRENGTHENS the
sign-blindness thesis; the no-go verdict load-bears on the S1
degeneracy channel and stands unchanged under the correction. The
figures in the statement are the corrected ones.

**Scope (as modeled).** The claim closes the
residue-classes+scaled-cutoffs class as modeled: state = residue
class mod 3^h plus per-class size floor, any cutoff schedule, any
h >= 1. This is the upper-relaxed K-L shape; the model's fidelity to
"all K-L-shape upper systems" is an explicit modeling choice, argued
in [_proof.md](_proof.md), and no claim is made about upper systems
carrying state outside that class.

**How to verify.** [_proof.md](_proof.md) is the complete argument.
[evidence/main.py](evidence/main.py) re-derives every finitely
checkable ingredient fresh: child-count primitives against brute
force, the 27-witness and the exact 515/1411 anchors, escape
brackets at 10^4 and 10^6, the S1 degeneracy run, the S2 steelman
inflation brackets, and the exact calibration counts
162122/174392 -- all in exact integer arithmetic.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L54 as the ladder's upper-route no-go: the residue-cutoff wall that
re-aims the closing inequality at excursion control]].

**Standing.** Proved (as modeled) by the self-contained argument in
[_proof.md](_proof.md). Dependency L36 is filed in this corpus and
load-bears for channels (b)-(c); channels (a) and (d) are
self-contained. Recorded by its author (tier 0). This card describes a
fresh-context refutation review that matched the filed statement
clause-for-clause to the row of record including every corrected
figure and the AUDIT-CORRECTED history (the withdrawn depth-cap
artifact figures and the double-counted mirror nodes recorded exactly
as the old record demands); read the model hostilely and found the
as-modeled scope honestly fenced with channel grades separated (exact
theorem vs finite-x measurement); confirmed the evidence green both
modes with three mutation probes convicting red and fast; and
recomputed every exact anchor with fresh code -- the 27-witness odd
chain (max exactly 3077), Memb_5(3000) = 1411 and Within_5(3000) = 515
by independent sweeps, the 3n-1 calibration counts reproduced exactly
by an independent 500k-orbit classification, and the S1 degeneracy
channel reimplemented from _proof.md's prose alone (the fatal channel
reproduces from the text, N_up/x up to ~1.6e11) -- all failing to
refute the claim. No precision findings; the review's harness is
retained verbatim under
[[theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.
No record of that review (revision, scope, verdict, grade) is
retained.

## Roadmap

The four delivered channels, the correction record, and the described
scrutiny are folded into the standing prose. The verification record
and the surviving route:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject revision, paths and verdict, graded by a separate grader,
  with the dependency L36 reading tier at least 1 at filing (it reads
  tier 0 in the live ledger). The review described in Standing has
  none; the retained attack harness is a leg, not a report.

- [ ]
  [[research/g2_divergence/b1/residue_cutoff_route_nogo_l54/doors/excursion_control_reformulation/_index|excursion_control_reformulation]]
  open: the surviving upper route -- a within-window bound PLUS an
  excursion-control invariant, necessarily +1-specific and relabeling-aware.

**Next:**

1. State the excursion-control invariant in L10's drift language (an
   excursion IS a positive-drift segment above scale) -- the door's
   named formulation for the ~0.40 escaped mass.
2. Attack the open separation question: whether any NON-conjugate
   fake can tune the escape constant (conjugate witnesses cannot, by
   conjugacy rigidity).
3. Test whether the three recorded fences -- excursion control here,
   L53's covariance, L49's two-track -- are faces of one missing
   +1-specific invariant; the equivalence is open on the record.

## Research

Approaches and exploratory work concerning L54 are collected in
[[research/g2_divergence/b1/residue_cutoff_route_nogo_l54/_index|its research collection]].
