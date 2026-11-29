---
name: theory/g2_divergence/kl/L100_kl_count_interlock
desc: |
  L100 (KL-Count interlock): the counting-floor schema
  KL-Count(theta, c) is defined; Lemma GT transfers the engine floor
  to any root with a nearby non-periodic unit witness (ratio 16,
  exact); S_W carries KL-Count(1/4, 1/4) at every unit root
  including hypothetical cycles, hence the L40 grade (9/40, 1/4).
  VERDICT: SATISFIABLE jointly with bad-set lower density >= 1/5 --
  counting at that grade cannot alone empty the exceptional set.
  Proved; map: shortcut-form class members.
tags: []
sources: []
id: L100
statement: |
  Class A, the backward package BX(eps, K), the engine floor, and
  the two-track witness S_W with its piecewise conjugacy labels are
  those of L32, L96, L97, L49, and L99; s~ = s + 2 C1. (I) SCHEMA.
  A class-A member S = (X, T, s, pi) carrying labels lambda (any BX
  level >= 1), with s >= 1, satisfies KL-Count(theta, c) if for
  EVERY root u with lambda_1(u) != 0 and EVERY real x >= s(u):
  #{v in Anc(u) : s(v) <= x} >= c (x/s(u))^theta -- every
  unit-label root, no exceptional roots, all x from the root's own
  size on, absolute constants. (II) LEMMA GT (grade transfer,
  exact): if S satisfies BX(eps, 2) with Ax2 constant C1 and
  s >= 1, and Anc(u) contains a non-periodic unit-label point w
  with s~(w) <= 16 s(u), then #{v in Anc(u) : s(v) <= x} >=
  (1/4) (x/s(u))^(1/4) for ALL real x >= s(u); the self-witness
  case w = u covers every non-periodic unit-label root whenever
  C1 <= 7. (III) THEOREM: S_W satisfies KL-Count(1/4, 1/4) at
  EVERY unit-label root -- hypothetical cycles included, via the
  odd-minimum witness w = (track image of) 3m + 1 with ratio
  certificates <= 16 in exact integers -- and hence, by pointwise
  subsumption ((x/s)^(1/4) >= (x/s)^(9/40) for x >= s), the grade
  KL-Count(9/40, 1/4). The pair (9/40, 1/4) is the L40 grade,
  referenced solely to fix the target constants; L40's truth is
  never consumed. (III') Genuine T and T_minus likewise satisfy
  KL-Count(1/4, 1/4) at every unit root, hypothetical cycles
  included (witness w = 2 T(m) = 3m + eps at the odd cycle minimum
  m). (IV) VERDICT: SATISFIABLE -- KL-Count at the L40 grade holds
  in class A JOINTLY with the full package BX(eps, K) at every
  level, Ax1-Ax3 with uniform O(1) itinerary discrepancy, and a
  model-internal bad set of lower density >= 1/5 (witness S_W,
  which carries the strictly stronger native grade
  KL-Count(1/4, 1/4)): counting floors at that grade, even
  root-uniform and even on top of the full backward package,
  cannot ALONE empty the exceptional set. [map: shortcut-form
  class members; the L40 grade is a charter-map calibration,
  deliberately not translated]
status: proved
tier: 0
lean: Collatz.L100.claim
depends_on: [L32, L33, L49, L96, L97, L99]
created: 2026-07-23T21:10:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g2_divergence/kl/L100_kl_count_interlock

[[theory/g2_divergence/kl/_index|..]]

[[theory/g2_divergence/kl/L100_kl_count_interlock/_proof|_proof]]: Proof of L100: Lemma GT by two exact windows over the engine
floor (16^(1/4) = 2 makes both constants exact); the S_W theorem
by the non-periodic/periodic case split with the odd-minimum
witness 3m + 1 and one integer ratio certificate per track;
Theorem' for genuine T and T_minus; the verdict by conjunction
with L99.

[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/_index|evidence/]]: Machine evidence for L100: exact-integer verification of the
Lemma-GT exactness facts and self-witness bound, the cycle-witness
ratio certificates on both tracks (exact and bracket forms), the
known-cycle witness facts, Theorem' both signs, and the
(1/4, 1/4) and (9/40, 1/4) floors against BFS ancestry counts of
S_W at roots 4, 20, 1, and 5.

***

**Significance.** This is the interlock verdict between the backward-counting
lane and the no-go atlas: it takes the root-uniform predecessor-pressure
grade of [[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
(theta = 9/40, c = 1/4, every admissible root, absolute constants -- used
here ONLY to fix the target constants, never as a premise) and asks whether
counting at that grade can exclude a second attractor. The answer is no:
the witness S_W of [[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]
(full BX at all levels, bad set of lower density >= 1/5) carries the grade
-- indeed the stronger native floor KL-Count(1/4, 1/4) at every unit-label
root, hypothetical cycles included. The meta-form is the usable output: any
proof that the exceptional set is empty or null -- for the genuine map or
any class member -- must consume at least one input outside Ax1-Ax3 + BX +
KL-Count(1/4, 1/4), for instance the 2-adic affine integrality that blocks
the two-track construction itself (recorded with the periodic-itinerary
rigidity of
[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]). Lemma GT
is the reusable tool: an exact, window-free grade transfer from the engine
floor of L97 to arbitrary roots with a nearby witness, at the price of one
ratio certificate.

**The cycle-uniformity point.** The theorem covers hypothetical cycles
without knowing which T0-cycles exist: a cycle minimum m is odd (an even
minimum would halve to something smaller), so 3m + 1 -- the even-type
preimage of the minimum's successor -- is an off-cycle unit-index point one
step above the cycle, and its Lemma-GT ratio against the smallest cycle
point is certified by one integer inequality per track (15m + 13 <= 80m on
the F-track; 105 <= 65m, m >= 2, on the G-track). No knowledge of genuine
cycles enters (kind-2 guard respected).

**Honesty: what is and is not claimed.**

- The L40 grade match is exact in quantifier structure (every admissible
  root, all x >= root size, same c, same theta), but the map convention
  differs: L40 is a charter-map (C) theorem, this page works in
  shortcut-form class conventions. The C-vs-shortcut predecessor-count
  translation is deliberately NOT performed -- a class-satisfiability
  verdict does not need it, and no translated constant is asserted.
- S_W(m) (bad-set density 1 - 1/m) is NOT claimed to carry the grade: its
  C1 = 11m breaks the self-witness bound C1 <= 7 and the small-root ratio
  certificates. Whether the grade is jointly satisfiable with bad-set density
  arbitrarily close to 1 is OPEN -- the
  [[research/g2_divergence/kl/kl_count_interlock_l100/doors/large_c1_grade/_index|large_c1_grade]]
  door records the question and the two known escape routes.
- Divergent S_W-orbits, if any, consist of non-periodic points and are
  covered by the self-witness case; whether such orbits exist is the
  T0-divergence question and is not claimed either way.
- KL-Count quantifies over roots INSIDE one member with fixed labels;
  c and theta are absolute constants.

**How to verify.** [_proof.md](_proof.md) carries the complete argument:
Lemma GT by two windows (both constants exact: 16^(1/4) = 2), the theorem
by the non-periodic/periodic case split with per-track witness
certificates, Theorem' for the two mission maps, and the verdict as a
conjunction. `evidence/main.py` checks every certificate in
cleared-denominator integer form (self-witness bound, both track families
over a large m-range, both signs of Theorem', the exactness facts) and
verifies the (1/4, 1/4) and (9/40, 1/4) floors directly against BFS
ancestry counts of S_W at the roots 4, 20, 1, and 5.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L100 as the interlock verdict of its KL lane: the exact grade-transfer
pipeline making KL-Count satisfiable at every unit root, hypothetical
cycles covered]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes. The declaration named in the `lean:` field,
`Collatz.L100.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states
every clause of the statement field, with L49's witnesses, L96's package, L97's
engine floor and L99's compliance taken from their Lean modules (the Lean proof
therefore uses L32, L33, L49, L96, L97 and L99). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, and
the tier stays as recorded. Author-recorded (tier 0): the retained verification
evidence is the reviewer harness under `evidence/verify/`, a leg without a
report or grade. This card describes a fresh-context refutation review -- the
filed statement matched to the registry row of record with the schema
quantifiers exact (every unit-label root, all real x >= s(u), absolute
constants), every step re-derived by hand (Lemma GT's two windows with the
16^(1/4) = 2 split and the window-2 constant 1/4; the self-witness
reduction 2 C1 <= 15 s with C1 <= 7 confirmed conservative; the cycle case
via the odd-minimum witness 3m + 1 -- off-cycle since the unique on-cycle
preimage of u* is m -- with both certificates cleared to integer form,
F-cert 13 <= 65m and G-cert 105 <= 65m with the m = 1 corner explicit; the
Theorem' witness 3m + eps cross-checked against L97(iii)'s T_minus roots;
the dependency chain confirmed acyclic and terminating at rows that then read
tier 1), both evidence modes green with three mutation probes convicting red and
fast, and three original attacks (a root-universal floor sweep at every
unit-label root u <= 400 of S_W, every integer x in [u, 10^5], attacking the
no-exceptional-roots clause; backward-tree floor sweeps of genuine T and T_minus
at every unit root u <= 200 including all three T_minus attractors; exact
certificate probes at ten times the evidence range) -- that failed to refute the
claim, as had two earlier refutation passes; no report, grade or verdict of any
of these passes naming its subject revision is retained in this repository. The
review's two evidence-precision findings (endpoint-only floors; Theorem'
never floor-tested against actual backward trees) are closed by the
review's own harness, retained verbatim under
[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. Lemma
GT, the witness construction, and every certificate were re-derived for
this page, and the computations re-implemented fresh. Consumes
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] (package),
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] (engine
floor), and L99 (S_W compliance and labels), each of which reads
author-recorded at tier 0 on its own card; references
L40 for grade calibration only. The proof also consumes
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]'s Ax1-Ax3
compliance and bad-set lower density >= 1/5 in the verdict and its
two-track displacement bound |4 g(n) - 5n| <= 4 in the G-track
certificate (_proof.md sections 3 and 5); L49 reads author-recorded at
tier 0.

## Roadmap

- [ ]
  [[research/g2_divergence/kl/kl_count_interlock_l100/doors/large_c1_grade/_index|large_c1_grade]]
  -- is the L40-grade floor jointly satisfiable with bad-set density arbitrarily
  close to 1? S_W(m)'s C1 = 11m breaks the C1 <= 7 self-witness bound, so the
  m-variants carry BX only.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report; the passes described in
  Standing left none.

**Next:**

1. large_c1_grade, by either recorded route: a large-C1 grade transfer
   (weakening Lemma GT's self-witness bound) or a different witness
   family whose constants stay small as the bad set fattens.

## Research

Approaches and exploratory work concerning L100 are collected in
[[research/g2_divergence/kl/kl_count_interlock_l100/_index|its research collection]].
