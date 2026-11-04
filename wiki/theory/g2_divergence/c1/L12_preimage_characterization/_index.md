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
tier: 2
lean: Collatz.L12.claim
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-11-04T23:07:08Z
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

**Standing.** Proved, holding at tier 2: the declaration named in the
`lean:` field, `Collatz.L12.claim`, is kernel-proved, has type
`Collatz.L12.statement`, and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide; the card
records no `assumes: compiler`); it states the preimage set equality,
the branching classification (A) and the mod-18 residue transition (B)
as the parts of one statement. The independent whole-statement fidelity
audit of that declaration is retained under
[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/_index|evidence/verify/statement_fidelity/]]:
on the subject frozen at 2026-11-04T22:23:03Z (the `statement:` field
above with its `[map: C]` convention,
`lean/Collatz/G2Divergence/L12_PreimageCharacterization/Statement.lean`,
the `claim` declaration of its `Proof.lean`, the Core modules, the L12
row of `lean/Manifest.json` and the toolchain files), the reviewer
(fresh-context reviewer, Claude Opus 5.5;
`wiki/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/report.md`,
examined 2026-11-04) returned **refutation-failed** -- "The Lean
statement is logically equivalent to the whole statement field", with
"branching in the backward C-tree" read as two preimages, the reading
the rendering notes of `Statement.lean` disclose -- and the grader
(separately spawned fresh-context grader, Claude Opus 5.5, distinct from
author and reviewer; `grade.md` beside the report, graded 2026-11-04)
graded the report **PASS** and asserted tier 2 for L12 as of
2026-11-04T22:23:03Z; the reviewer's assignment is filed beside them.
The audit covered declaration types only; proof bodies rest on the
kernel and the axiom audit. The report discloses two displays of
subject material, the proof term printed by `#print Collatz.L12.claim`
and the first tactic lines of some proof bodies shown through a grep
context window; the grader ruled them immaterial by the content test,
and the record's filing page states the ruling. The warrant is bound to
the non-author clean gate of 2026-11-04, filed under L786 (receipt
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/clean_gate.json`,
with the captured log `clean_gate_log.txt` beside it), run from
2026-11-04T22:30:17Z to 22:58:21Z over a fresh archive of the whole
`lean/` tree of the commit of 2026-11-04T22:23:03Z, the reviewed tree,
exit 0, which built the claim's modules, reported `AUDIT PASS` with 0
compiler axioms over 139 claims and matched the committed self-test
stamp. The warrant is keyed to the build inputs under `lean/`. Under the
carry-forward rule (`docs/verification.md` "Exact subjects and durable
evidence"), which overrides the grade's own wording about later changes
to them, the warrant carries forward over every later change to the
build inputs while (a) the ordinary gate passes and (b) the claim's
statement is unchanged in meaning: its declaration
`Collatz.L12.statement`, every definition it reaches, `Collatz.collatzC`
included, its manifest row over every field both rows carry except
`module`, and the `statement:` field above, which the grade binds
against any rewording of "branching in the backward C-tree" toward a
tree-rooted reading. A later change under `lean/` does not lower this
card; only a change that ends coverage is listed here, with what it
touched, until the claim is re-graded, and none is listed. The
carry-forward check last ran on 2026-11-04, from the bound tree to that
day's tree, and found the statement unchanged in meaning. The tier rests
on the kernel proof and the fidelity audit; the self-contained argument
in [_proof.md](_proof.md) carries the tier-1 acceptance below, whose
record stays filed. The whole statement survived an independent
fresh-context refutation-charge review as of 2026-09-18
(reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**), graded **PASS** by a separately spawned
fresh-context grader (Claude Fable 5.1), distinct from author and
reviewer; the record is retained under
[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer
and the grader by role and model, and the dependency row read. The
review re-derived by hand the odd branch (an odd preimage exists iff
m == 4 (mod 6), with the m == 1 (mod 6) trap, where (m-1)/3 is an
integer but even and not a preimage), exactness and distinctness, and
Corollary B; recomputed the preimage sets by backward inversion of the
branch equations for every m <= 2*10^5 and by a brute filter for every
m <= 3000, both equal to the closed form; closed the odd branch for
every m by a residue-class certificate over all six residues mod 6,
symbolic in t; recomputed the mod-18 table symbolically over every
residue congruent to 4 mod 6 as the bijection {4, 10, 16} -> {1, 3, 5},
with the modulus shown non-vacuous; attacked consequences (A) and (B)
as their own surfaces on the inverted relation; checked the edge cases
m = 1, 4, 7, the 3-adic Remark exactly for j = 1..5 and the cousin
mirror; reran the author evidence verbatim in both modes and planted
six one-line defects on it, each caught (exit 1). The grader
re-derived the odd branch and Corollary B, ran a third route (brute
enumeration over [1, 2m] for m <= 20000) and reran every leg and every
plant. Five findings, none a defect of the statement or its proof:
three of the four evidence legs are computed from the closed form and
the constants rather than from the scanned relation, and the first
clause of the branching leg has no failing input, so a corrupted
relation is caught by the set-equality leg alone (minor, evidence
hygiene; the harness stays sound because that leg binds the closed
form to the recomputed relation for every m first); "backward C-tree"
is undefined in the statement and the preimage graph of C contains the
cycle 1 -> 4 -> 2 -> 1, the content being fixed by the surrounding
sentence and Corollary A (informational); the odd-branch paragraph's
parenthetical reads awkwardly while the argument is complete
(cosmetic); the L14 link in the proof's Remark is mention-only, so
`depends_on: []` is correct; the proof-page extras hold. The reviewer
disclosed existence checks on the L12 and L14 card paths,
identical/different comparisons of the subject files against the
frozen commit, and a heading list of `docs/anatomy.md`; the grader
ruled the exposures immaterial by the content test (no bit of
mathematical content, none about L12 in the headings, and nothing in
the report could only have come from excluded material), and the
record's filing page states the ruling. The grade's PASS is the
tier-1 acceptance: this card cites the grade
(`wiki/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review/grade.md`)
and the report (`report.md` beside it) and asserts no tier of its
own. It applies to the statement field, [_proof.md](_proof.md),
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18, which are the current text: since that date this folder has
changed only in this card's tier and `lean:` lines, `updated:` stamp and body,
the `verify/` row and `updated:` stamp in `evidence/_index.md` and the
added `evidence/verify/` records. The evidence tightening the review
suggests is an open Roadmap item, an edit to a reviewed byte disclosed
here and in `evidence/_index.md` when made; the acceptance stays in
force while the statement and proof are unchanged. Dependency reading:
`depends_on` is empty and the proof consumes no claim; the L14 link in
the Remark points forward to later bookkeeping.

## Roadmap

- [x] Kernel formalization: `Collatz.L12.claim` states the preimage
  set equality, the branching classification and the residue
  transition, and passes the axiom audit.
- [x] Tier 2: the independent whole-statement fidelity audit of
  `Collatz.L12.claim` as of 2026-11-04T22:23:03Z -- the reviewer's
  report (refutation-failed), the separate grader's grade (PASS, tier 2
  asserted) and their assignments -- is filed under
  `evidence/verify/statement_fidelity/`, with the non-author clean gate
  of 2026-11-04 filed under L786's `evidence/verify/clean_gate/`.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject date and paths, the fresh-context reviewer's report
  with its restatement, attacks and verdict refutation-failed, the
  reviewer's legs and six planted controls, the grader's check and
  recorded leg output, and the grade PASS by a grader distinct from
  author and reviewer.
- [ ] The review's non-blocking evidence repair, an edit to a reviewed
  byte to be disclosed on the standing line and in `evidence/_index.md`
  when made: the branching leg of `evidence/main.py` could test the
  scanned relation (`scanned[m]`) rather than the closed form, removing
  the clause with no failing input (Finding 1). Not required for the
  tier; the statement and proof are unchanged either way.
