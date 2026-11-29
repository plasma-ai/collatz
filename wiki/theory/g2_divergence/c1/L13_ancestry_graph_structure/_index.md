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
tier: 1
lean: Collatz.L13.claim
depends_on: [L12]
created: 2026-07-23T20:20:00Z
updated: 2026-11-24T18:27:42Z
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
whose Significance absorbs ray subtrees by (c), though no step of its
proof consumes this claim) and the child-count identity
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
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] for
every preimage computation. The declaration named in the `lean:` field, `Collatz.L13.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its Lean proof does not import the
Lean modules of L12 and proves the few preimage facts it needs directly. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded. Tier 1 on a filed record: the whole statement,
proof and evidence as of 2026-09-18 survived an independent
fresh-context refutation-charge review (reviewer: fresh-context session,
Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** with
tier 1 asserted by a separately spawned fresh-context grader (Claude Fable
5.1), distinct from author and reviewer; the record -- report, grade, the
reviewer's leg and five planted controls with their recorded outputs, and
the grader's third route with its output -- is retained under
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency row read; this card
records the tier citing that grade (`grade.md`) and the report
(`report.md`) and asserts none of its own. The review re-derived (a) from
the definition of Anc(1), (b)'s tree decomposition in the infinite
functional graph (supplying the lemma that an undirected cycle in an
out-degree-1 graph is directed) with the attachment analysis at 1, 2, 4,
(c)'s residue argument as an induction on the finite backward depth of an
ancestor with the count identity at its boundaries, and (d); checked by
machine that the only cycle reached from n <= 10^5 is {1, 2, 4} and that
every such n outside it enters the cycle through 8 at 4; recomputed the
ancestors of every 3-multiple m <= 300 among n <= 20000 by running the
forward map, never the L12 closed form -- a route that cannot share a bug
with the evidence's backward BFS -- and found the doubling ray and the
count identity at every probe; re-derived L12's first sentence by hand and
by brute force to m <= 30000; reran the author evidence in both modes and
planted five controls on it, four caught (exit 1) and the fifth hanging;
the grader re-derived the load-bearing steps, ran a third route (backward
BFS on the preimage relation rebuilt by scanning the map itself to 2*10^5,
exact-rational count probes, entry analysis to 2*10^5) and reran every leg
and every plant. Six findings, none a defect of the statement or the
proof, recorded on the record page, none applied: the (d) leg of
`evidence/main.py` iterates without a cap, so a false (d) would hang the
harness rather than fail it (low; the cap is an open Roadmap item); the
four (c) legs derive preimages from the L12 closed form and never apply
the map, the reviewer's forward-orbit leg covering the gap
(informational); the count leg counts the constructed ray, sound jointly
with the ray leg, and the ceiling-cut BFS certifies the finite instance of
the proof's key lemma (informational); the stated "~2 s" full runtime is
an over-estimate (trivial); "C-ancestor" and "passes through" must be read
reflexively, as the statement's Anc(1) definition and the "+1" in the
count fix (clarity); and "disjoint trees" is plural for one nontrivial
tree and two trivial ones (clarity). The reviewer disclosed a name listing
of `tools/`, `git rev-parse HEAD` and `git status` outside the extraction;
the grader ruled them immaterial by the content test, and ruled that the
overlap in kind between the reviewer's attack routes and those of the
earlier, unretained review this paragraph described as of 2026-09-18
indicates no exposure (natural attacks, different ranges, no shared
phrase); the record's filing page states both rulings. The acceptance
applies to the statement field, [_proof.md](_proof.md),
`evidence/_index.md` and `evidence/main.py` as they stood on 2026-09-18,
which are the current text: since that date this folder has changed only
in this card's tier line, `updated:` stamp and body, the `verify/` row and
`updated:` stamp in `evidence/_index.md` and the added `evidence/verify/`
record. Dependency reading: L12 proved, tier 1, no `standing: stale` mark
in the live ledger as of 2026-09-18 and at this filing, the reading the
grade's second condition requires; L12 consumes nothing, so there is no
cycle.

## Roadmap

Nothing mathematical is open; the next rungs of the exact-subsystem
template are already their own claims
([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]] and
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]]). Open:

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report
  with its restatement, attacks and verdict refutation-failed, the
  reviewer's leg and five planted controls with their recorded outputs,
  the grader's third route with its output, and the grade PASS by a
  grader distinct from author and reviewer.
- [ ] The review's non-blocking evidence repair, an edit to a reviewed
  byte to be disclosed on the standing line and in `evidence/_index.md`
  when made: cap the (d) loop of `evidence/main.py`
  (`check_membership_of_three`) via `orbit_until` with exhaustion counted
  as failure, as the sweep leg already does, so that a false (d) fails
  instead of hanging (Finding 1). Not required for the tier; the
  statement and proof are unchanged either way.
