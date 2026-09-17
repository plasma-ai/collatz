---
name: theory/g2_divergence/c1/L12_preimage_characterization
desc: |
  L12 (preimage characterization): exact C-preimages -- {2m}, plus
  (m-1)/3 exactly when m == 4 (mod 6); backward-tree branching
  exactly at 4 mod 6; odd-preimage residue mod 6 determined by
  m mod 18. The root of the backward-tree structure theory, and
  sign-blind: the 3n-1 cousin obeys the mirrored law. Proved; map: C.
tags: []
sources: []
id: L12
statement: |
  Let C be the charter map on Z_{>=1}: C(n) = n/2 for even n, 3n+1
  for odd n. For every m in Z_{>=1}, the set of C-preimages of m in
  Z_{>=1} is {2m} if m != 4 (mod 6), and {2m, (m-1)/3} if
  m == 4 (mod 6); in the latter case (m-1)/3 is an odd positive
  integer distinct from 2m. Consequently: (A) every m has exactly
  one or exactly two preimages, and branching in the backward C-tree
  occurs exactly at nodes m == 4 (mod 6) -- such nodes are even and
  == 1 (mod 3); odd nodes and multiples of 3 never branch. (B) For
  m == 4 (mod 6) with odd preimage n = (m-1)/3, the residue n mod 6
  is determined by m mod 18: m == 4, 10, 16 (mod 18) give
  n == 1, 3, 5 (mod 6) respectively. [map: C]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L12_preimage_characterization

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L12_preimage_characterization/_proof|_proof]]: Proof of L12 (preimage characterization): parity case split for
the exact preimage sets, the branching classification mod 6, and
the odd-preimage residue transition mod 18, with the cousin-map
mirror derived alongside.

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/_index|evidence/]]: Machine evidence for L12: exhaustive preimage-set equality against
the closed form, branching-at-4-mod-6 classification, the mod-18
odd-preimage transition table, and the mirrored 3n-1 cousin blocks
(m <= 10^4 quick, 10^6 full; exact integers).

***

**Significance.** This is the root fact of the backward-tree structure
theory: every question about ancestors of a node under C reduces, one step
at a time, to this preimage law. The three faces of the statement are used
constantly downstream: the exact preimage set drives backward search and
enumeration; the branching classification (A) localizes all tree branching
on the residue class 4 mod 6 -- in particular multiples of 3 are branchless,
which is what collapses their backward trees to pure rays in
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]] (ray equality
above 3-multiples); and the mod-18 transition (B) is the self-similarity
seed -- one backward odd step consumes exactly one 3-adic level (n mod 3^j
is an affine function of m mod 3^{j+1}, while an even step 2m mod 3^j needs
only m mod 3^j). That level bookkeeping is made global and exact in
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]] (the odd-children
rotation and its 3-adic tower), and the tower's refusal to close at any
finite level is the closure obstruction quantified in
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]].

**Sign-blindness (falsifier discipline).** The predecessor structure is
locally sign-blind. For the cousin map Cm(n) = n/2 for even n, 3n-1 for
odd n, the identical derivation gives: preimages of m are {2m}, plus
(m+1)/3 exactly when m == 2 (mod 6); branching exactly at 2 mod 6; and the
mirrored transition m == 2, 8, 14 (mod 18) gives n == 1, 3, 5 (mod 6).
Nothing in this claim distinguishes 3n+1 from 3n-1. Any exact-cover or
divergence argument built on backward-tree structure must therefore consume
the +1 through global root-reachability (which integers the cycles through
small numbers capture -- see L13's cousin contrast), never through local
branching; a mechanism relying on local structure alone is auto-falsified
by the 3n-1 test. The evidence runs the cousin blocks alongside for exactly
this reason.

**How to verify.** [_proof.md](_proof.md) is the complete elementary
argument (parity case split; a two-line computation for each corollary).
`evidence/main.py` rebuilds the preimage relation of C by forward scan and
checks it against the closed-form preimage sets exhaustively, verifies the
branching classification and the mod-18 transition table, and runs the
mirrored cousin blocks; `--quick` covers m <= 10^4, the default run
m <= 10^6 (both exact integer arithmetic).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L12 as the root fact of its backward-tree lane: the exact preimage law
whose branching classification every ancestry, rotation, and
child-count claim above it consumes]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). A kernel formalization is intended under the
declaration `Collatz.L12` (with the preimage set equality, the
branching biconditional, and the odd-preimage residue facts as
companion declarations); no such declaration exists in this tree yet,
so the `lean:` field stays empty until it lands, and no tier is
asserted on its account. Recorded by its author (tier 0). This card
describes a fresh-context refutation review -- the statement audited
against the row of record including the sign-blindness prose re-derived
by hand, the elementary proof re-derived completely with both
corollaries, the evidence mutation-tested for teeth, and original
attacks pressed far beyond the filed scans (random-m census at the
10^9/10^12/10^15 scales via the parity split; boundary handwork through
the trivial-cycle edge; the mod-18 transition exhaustive to 10^7; the
3-adic self-similarity seed checked to depth 4) -- that failed to refute
the claim. No record of that review (revision, scope, verdict, grade) is
retained under `evidence/verify/`, so it confers no tier.

## Roadmap

- [ ] Kernel formalization under the intended declaration
  `Collatz.L12` (the preimage set equality, the branching
  biconditional, and the residue facts as companions); the `lean:`
  field stays empty until it lands.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

**Next:**

1. Land `Collatz.L12` in the Lean corpus -- an elementary parity case
   split, and the root fact the backward-tree structure theory
   consumes everywhere.
