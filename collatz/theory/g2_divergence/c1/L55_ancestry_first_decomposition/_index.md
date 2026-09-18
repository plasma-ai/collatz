---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition
desc: |
  L55 (ancestry first decomposition): membership in Anc(1) is
  odd-part-determined -- Anc(1) is a disjoint union of full dyadic
  rays over its odd members; all backward branching lives on units
  (3 not dividing); exact ray-sum counting identity for the class
  0 mod 3; orbits of 3-multiples exit 0 mod 3 at exactly step
  v_2(n) + 1 and never return; Anc(1) = Z+ iff Units subset-of
  Anc(1). Zero-loss, sign-blind reduction frame. Proved; map: C,
  3n-1 mirror in-statement.
tags: []
sources: []
id: L55
statement: |
  Let C be the charter map on Z+ (C(n) = n/2 for even n, 3n + 1 for
  odd n), Anc(1) = {n in Z+ : C^k(n) = 1 for some k >= 0},
  oddpart(n) the largest odd divisor of n, v_2 the 2-adic valuation,
  R(m) = {2^k m : k >= 0} the dyadic ray over m, and
  Units = {n in Z+ : 3 does not divide n}. Then:
  (a) ODD-PART DETERMINATION: n in Anc(1) iff oddpart(n) in Anc(1);
  consequently Anc(1) is the disjoint union of the full rays R(m)
  over its odd members m.
  (b) BRANCHING LOCALIZATION: a node has an odd C-preimage exactly
  when it is == 4 (mod 6), hence == 1 (mod 3): every
  backward-branching node is a unit, and above any m with 3 | m the
  backward tree is exactly the ray R(m).
  (c) EXACT COUNTING IDENTITY for the class 0 mod 3: for every
  integer x >= 1, #{n <= x : 3 | n, n in Anc(1)} = SUM over
  {m <= x : m odd, 3 | m, m in Anc(1)} of
  (floor(log_2(floor(x/m))) + 1) -- an identity (both sides count
  the same disjoint rays), not an inequality.
  (d) EXIT LEMMA: let 3 | n and a = v_2(n); then C^i(n) == 0 (mod 3)
  for 0 <= i <= a, C^{a+1}(n) = 3 oddpart(n) + 1 == 1 (mod 3), and
  C^i(n) is a unit for EVERY i >= a + 1 (units are closed under C):
  the orbit leaves the class 0 (mod 3) at exactly step a + 1 and
  never returns.
  (e) UNIT REDUCTION AND EQUIVALENCE: for every n with 3 | n,
  n in Anc(1) iff the unit 3 oddpart(n) + 1 is in Anc(1); hence
  Anc(1) = Z+ iff Units subset-of Anc(1), and the residual set
  Z+ \ Anc(1), if nonempty, is a disjoint union of FULL rays R(m)
  over the odd m not in Anc(1), whose 3-multiple part is determined
  by its unit part. No mass is discarded anywhere: every clause is
  an identity or an equivalence. All five clauses hold verbatim for
  the 3n - 1 cousin map Cm with the unit landing class
  3 oddpart(n) - 1 == 2 (mod 3) (odd Cm-preimages require == 2
  (mod 6); units are Cm-closed). [map: C; 3n-1 mirror in-statement]
status: proved
tier: 0
depends_on: [L12, L13]
created: 2026-07-23T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_proof|_proof]]: Proof of L55 (ancestry first decomposition): (a) by odd-part
reduction and the ray partition of Z+, (b) by the preimage
criterion re-derived inline, (c) by exact ray counting at integer
arguments, (d) by unit closure under C, (e) by assembling (a) and
the one-step equivalence; the 3n-1 mirror by the same computations
with the landing class 2 mod 3.

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index|evidence/]]: Machine evidence for L55: the branching criterion, odd-part
determination, the exact ray-sum identity at multiple x, the exit
lemma with unit closure, and the unit reduction -- each run on
BOTH the charter map and the 3n-1 cousin, where membership is
genuinely mixed (the 5- and 17-cycle basins are exhibited). Exact
integer arithmetic; membership by orbit iteration with cycle
detection, never silent classification.

***

**Significance.** The exact first decomposition of the cover problem: the
conjecture Anc(1) = Z+ is reduced, at zero cost, to covering the units.
Clause (a) splits Anc(1) into full dyadic rays over its odd members; (b)
localizes all backward branching on the units, so above every 3-multiple
the backward tree is a bare ray; (c) turns that ray structure into an exact
counting identity for the class 0 mod 3 -- ancestor counting splits into
unit counting plus an exact ray sum driven by unit membership; (d) shows
orbits of 3-multiples leave the class 0 mod 3 at a computable step and
never return; and (e) assembles these into the equivalence Anc(1) = Z+ iff
Units subset-of Anc(1). The exactness is the point: nothing here is an
estimate, and no mass is discarded at any step -- in deliberate contrast to
difference-inequality bookkeeping, which is lossy at every level. The
depth grading of the unit side is
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]], which grades the odd
ancestors of 1 by backward depth and prices each depth exactly.

**Conventions.** C is the charter map, named in-statement. Anc(1) is the
set of positive integers whose C-orbit reaches 1; the backward tree and
preimage structure it decomposes are those of the preimage
characterization (L12) and the ancestry graph structure (L13), filed in
this area's backward-tree cluster. R(m) for odd m partitions Z+ by
uniqueness of the odd part. floor(log_2 -) is the integer floor-log,
computed exactly via bit lengths.

**Honesty: what this claim does not say.** No clause asserts any density
statement: density-1 of Anc(1) is open and is distinct from stopping-time
density results. The ingredients (odd-part reduction, mod-3 orbit exit)
are elementary and folklore-level; the lemma-grade content is the
assembled exact statement, the identity (c) in checkable integer form, and
the equivalence (e) as the official zero-loss reduction of the cover
target. Nothing here is claimed as deep; it is claimed as EXACT.

**Sign discipline.** Every clause is sign-blind: the +1 of the map enters
none of (a)-(e), and the whole frame holds verbatim for the 3n-1 cousin Cm
(machine-checked with genuinely mixed membership -- Anc_Cm(1) provably
misses the cousin's 5- and 17-cycle basins, so the cousin has at least
three backward trees; never build on exactly-three). That is the frame's
point: it localizes where the sign MUST enter any completed cover --
membership of unit anchors in Anc(1), i.e. per-map orbit facts
(value-pinned anchoring) -- and nowhere else. A cover argument built on
this decomposition consumes the +1 only through anchor orbit facts.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: elementary manipulations of the map and of 2-adic
valuations, with the preimage facts re-derived inline. `evidence/main.py`
checks the decomposition, the branching criterion, the exit lemma, the
unit reduction, and the counting identity on both maps -- the cousin leg
exercises the identity with genuinely mixed membership -- in exact integer
arithmetic.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L55 as the cover problem's zero-loss first decomposition: the ray
partition that reduces Anc(1) = Z+ to covering the units, at the price
of value-pinned anchor facts]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
The dependency edges
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] and
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]]
follow the proof's actual citations and deliberately diverge from the
old registry row's dependency note, which named L14's window machinery:
the counting identity here is elementary ray arithmetic and consumes no
L14 content. Recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the filed clauses (a)-(e) diffed
against both the row of record and the author's full statement
(faithful, the residual-rays clause carried, the mirror clause verbatim
with the 2 (mod 6) landing), all five clauses plus the mirror re-derived
by hand (the == 4 / == 2 (mod 6) preimage criteria with y-oddness
forced, unit closure under both maps, the exit-step arithmetic, the
ray-count identity's integer-floor step, the odd-m one-step equivalence
with the m = 1 edges, and the cousin 5-cycle arithmetic), both evidence
modes green with all five mutation probes convicting fast, and an
original attack (an exhaustive (c)-identity sweep at every x in [1,
5000] on both maps where the shipped evidence samples five x-values,
ray-boundary probes x = 2^k m -+ 1 for all odd 3-multiple anchors m <=
99, the cousin cross-check extended to 5 * 10^5 with 335,807 nonmembers
confirming genuine mixedness, unit closure exhaustive to 10^6, and the
(b) criterion re-derived by forward inversion with odd-preimage
uniqueness) -- that failed to refute the claim with zero discrepancies.
The review's robustness note is folded in: the evidence's two remaining
unbounded walk loops now carry the same raise-on-exhaustion step bound
as the membership table. The review's second-route harness is retained
verbatim under
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

Nothing mathematical is open; a zero-loss reduction frame of identities
and equivalences, with the review's one robustness note folded in. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the reviewer harness retained there is
  a leg, not a report.
