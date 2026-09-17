---
name: theory/g2_divergence/c1/L13_ancestry_graph_structure
desc: |
  L13 (ancestry graph structure): the functional graph of C on
  Anc(1) is the 3-cycle {1,2,4} with trees attached only at 4 (entry
  node 8); above any multiple of 3 the backward tree is exactly the
  doubling ray, with an exact ancestor count -- the first
  equality-grade subsystem, exact but density zero; and 3 in Anc(1).
  Proved; map: C.
tags: []
sources: []
id: L13
statement: |
  Let C be the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
  for odd n) and Anc(1) = { n in Z_{>=1} : C^k(n) = 1 for some
  k >= 0 }. (a) The unique C-periodic orbit meeting Anc(1) is
  1 -> 4 -> 2 -> 1, of exact period 3. (b) C maps Anc(1) onto
  Anc(1), and the functional graph of C restricted to Anc(1)
  consists of the 3-cycle {1, 2, 4} together with disjoint trees
  attached to it; the unique tree attachment point is 4, whose
  non-cycle preimage is 8, so Anc(1) = {1, 2, 4} u Tree(8) where
  Tree(8) = { n : the C-orbit of n passes through 8 }. (c) If
  m in Z_{>=1} with 3 | m, the complete backward tree above m is
  exactly the ray { 2^k m : k >= 0 }: every C-ancestor of m is 2^k m
  for some k >= 0, and #{ n <= x : n is a C-ancestor of m } =
  floor(log_2(x/m)) + 1 exactly for every x >= m (a counting
  equality; log_2 is the integer floor-log). (d) 3 in Anc(1).
  [map: C]
status: proved
tier: 0
depends_on: [L12]
created: 2026-07-23T20:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L13_ancestry_graph_structure

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_proof|_proof]]: Proof of L13 (ancestry graph structure): uniqueness of the {1,4,2}
cycle in Anc(1), the tree decomposition with unique attachment at
4 (entry 8), the exact ray equality above multiples of 3 with its
counting identity, and 3 in Anc(1) by direct orbit.

[[theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/_index|evidence/]]: Machine evidence for L13: the {1,4,2} cycle and unique tree entry
at 8 (with a convergent-orbit corroboration sweep), exact
ray-equality and ancestor-count checks above 3-multiples by
backward BFS, the orbit of 3, and the cousin blocks (verbatim ray
equality under 3n-1; the Cm-cycles through 1, 5, 17).

***

**Significance.** Anc(1) = Z_{>=1} is the Collatz conjecture in the form
the divergence program attacks, and this claim fixes the global shape of
the object: one cycle, one tree entry, and -- clause (c) -- the first
**equality-grade exact subsystem** of the backward tree. Above any multiple
of 3 the backward recursion closes with equality: the subtree is a pure
doubling ray, its counting function exactly floor(log_2(x/m)) + 1. The
mechanism is [[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]]'s
branching classification: odd preimages require the node to be 1 mod 3, and
a 3-multiple's ray never leaves 0 mod 3. Clause (d) guards against a
tempting misreading: 3-multiples are barren *upward* (no odd ancestors),
not absent from Anc(1) -- 3 itself converges.

**Exact but thin.** Each ray has counting function ~ log_2 x: density
zero. The value of (c) is as the first template of the target shape -- an
explicit congruence-defined family whose backward recursion closes with
equality. The exact-cover program hunts positive-density analogs; the
rotation structure ([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]],
which consumes (c) to absorb ray subtrees) and the child-count identity
([[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]], whose composition
census absorbs rays by (c)) are the next rungs. Root convention used
downstream: "the ancestor tree of 1" means Tree(8) rooted at 8, per (b);
{1, 2, 4} is the cycle.

**Sign-blindness (falsifier discipline).** For the cousin map
Cm(n) = n/2 for even n, 3n-1 for odd n: odd preimages require
m == 2 (mod 6), hence m == 2 (mod 3), so the ray equality (c) holds
**verbatim** above multiples of 3 (the evidence checks it). Clauses (a),
(b), (d) are where the sign lives: Cm has at least the cycles through 1
(1 -> 2 -> 1), through 5 (5 -> 14 -> 7 -> 20 -> 10 -> 5), and through 17,
so the Cm-analog of Anc(1) provably misses the other cycles' basins. The
+1 enters this claim only through (a) + (d) -- which cycle exists and what
reaches it -- never through the ray structure (c). Any proposed cover
mechanism relying solely on (c)-type local closure is therefore sign-blind
and auto-falsified by the 3n-1 test.

**How to verify.** [_proof.md](_proof.md) is the complete argument; the only
non-computation is (b), where the finite path to the cycle comes from
Anc(1)'s definition (the folklore "cycles plus trees" decomposition is
false for general infinite functional graphs -- the proof routes validity
through Anc(1) membership deliberately). `evidence/main.py` verifies the
cycle and attachment structure from L12's preimage formula, checks the ray
equality and the exact count above 3-multiples by backward breadth-first
search, and runs the cousin blocks: verbatim ray equality under Cm plus the
explicit Cm-cycles through 1, 5, and 17 that break the (a)/(d) analogs.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L13 as the backward-tree lane's global shape: one cycle, one tree entry,
and the first equality-grade exact subsystem -- the density-zero
template the exact-cover program hunts positive-density analogs of]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), consuming
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] for every
preimage computation. Recorded by its author (tier 0). This card
describes a fresh-context refutation review -- the statement audited
against the row of record including the cycles-plus-trees repair carried
inline, the proof re-derived hostilely (attachment analysis at the
cycle, the ray residue argument, the exact count identity including the
silent floor-of-log integer identity the evidence relies on), the
evidence mutation-tested for teeth, and original attacks pressed
independently of the filed methods (entry-through-8 exhaustive to 10^6;
ray equality re-derived by forward orbit scan, a method independent of
the backward BFS, with branching negative controls confirming the
method's sensitivity; count boundaries at exact powers; an independent
recount of the cousin 17-cycle) -- that failed to refute the claim. No
record of that review (revision, scope, verdict, grade) is retained
under `evidence/verify/`, so it confers no tier.

## Roadmap

Nothing mathematical is open; the next rungs of the exact-subsystem
template are already their own claims
([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]] and
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]]). Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
