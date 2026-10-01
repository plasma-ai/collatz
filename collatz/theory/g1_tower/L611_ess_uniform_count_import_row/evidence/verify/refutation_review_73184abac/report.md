---
name: theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/report
title: L611 post-repair refutation-charge review report at 73184abac
desc: |
  The reviewer's report on the five-row post-repair batch pinned at
  73184abac (L591, L610, L611, L612, L613; L611 third), copied from git
  history and reduced on filing: the Header and Independence sections, the
  L611 parts (a)-(e) and verdict refutation-failed, the verdict words of the
  four other rows (each refuted-as-stated) and the batch ordering. Node and
  branch names replaced by roles.
tags: []
sources: []
created: 2026-09-18T04:20:00Z
updated: 2026-09-18T04:20:00Z
---

# L611 post-repair refutation-charge review report at 73184abac

***

**Provenance.** Copied from
`c5073f17c:.fractal/<the reviewer's node>/REPORT.md` (1052 lines; deleted
from the tree at c38df5acb with the other runtime records). What the file
is: the reviewer's report on the five-row dependency-ordered post-repair
batch frozen at subject revision `73184abac139bc17170eb233fae1fc499986b086`
(the pin resolves on main), whose L611 sections (a)-(e) end in the verdict
**refutation-failed**. The other four rows' sections are part of the same
document and are reduced here to their headings and verdict words; their
verdicts (each refuted-as-stated) concern the rows as they stood at the pin,
and each of those cards carries its own standing. Names of nodes and
branches are replaced by roles in angle brackets: `<the reviewer's node>`
stands for the node whose committed surface is the `.fractal/` estate at
`c5073f17c` (bracketed in the source path above as well); `<the author's
branch>` for the branch the report calls the frozen branch, on which L611
was authored and which commissioned the review; `<the pre-repair reviewer's
node>` for the node whose report refuted the pre-repair card at freeze pin
837cce4d; and `<the preceding batch reviewer's node>` for the node whose
report the L591 repair answered. Reduced on filing per wiki/verification.md:
bookkeeping, subscription and signal identifiers, runtime folder names, the
spare-row hand-up and the digest of a temporary ledger snapshot removed,
with any fact they carried kept in a plain sentence; the reviewed subject,
attacks, findings, verdict and independence facts are unchanged. The L611
leg is filed beside this page as `verify_l611_repair.py` with its run sheet
`harness_readme.md`. At the pin the corpus lived under `math/`; the card the
report read is today
`collatz/theory/g1_tower/L611_ess_uniform_count_import_row/`.

***

# Commissioned-batch verification report

## Header

- **Verify vehicle:** `<the reviewer's node>`
- **Frozen branch:** `<the author's branch>`
- **Pinned commit:** `73184abac139bc17170eb233fae1fc499986b086`
- **Read discipline:** the corpus subjects below were extracted with
  `git archive 73184abac139bc17170eb233fae1fc499986b086` into the
  reviewer's own scratch directory; no subject was read from a working-tree
  copy.
- **L591 subject:** `math/g1_tower/L591_linear_forms_import_row/_index.md`
  and the complete
  `math/g1_tower/L591_linear_forms_import_row/evidence/` tree.  The
  frozen row has no `_proof.md`.
- **L610 subject:** `math/g1_tower/L610_two_run_hop_ceiling/_index.md`
  and the complete
  `math/g1_tower/L610_two_run_hop_ceiling/evidence/` tree, including
  `evidence/verify/`.  The frozen row has no `_proof.md`.
- **L611 subject:**
  `math/g1_tower/L611_ess_uniform_count_import_row/_index.md` and the
  complete `math/g1_tower/L611_ess_uniform_count_import_row/evidence/`
  tree, including `evidence/verify/`.  The frozen row has no
  `_proof.md`.
- **L612 subject:** `math/g1_tower/L612_low_low_hop_census/_index.md`,
  `math/g1_tower/L612_low_low_hop_census/_proof.md`, and the complete
  `math/g1_tower/L612_low_low_hop_census/evidence/` tree, including
  `evidence/verify/`.
- **L613 subject:**
  `math/g1_tower/L613_pair_uniform_census_rate/_index.md`,
  `math/g1_tower/L613_pair_uniform_census_rate/_proof.md`, and the
  complete `math/g1_tower/L613_pair_uniform_census_rate/evidence/` tree,
  including `evidence/verify/`.
- **Repair records read:**
  `.fractal/<the pre-repair reviewer's node>/REPORT.md` and
  `.fractal/<the preceding batch reviewer's node>/REPORT.md`.
- **Ledger context:** the pinned `math/lemmas.md`; at verdict filing, the
  single sanctioned live read was
  `git show <the author's branch>:math/lemmas.md`.
- **Published carriers checked:** Ddamulira--Luca--Rakotomalala,
  arXiv `1707.07229v1`, PDF p. 2; de Weger, *Algorithms for
  Diophantine Equations*, CWI Tract 65, printed pp. 31--32; and
  Bugeaud--Laurent, *Journal of Number Theory* 61 (1996), Theorem 3.
  The first two retrieved files had exactly the card's SHA-256 values.
  The currently served Bugeaud--Laurent author PDF was used only for
  semantic fidelity because its bytes do not equal the card's historical
  pin.
- **L611 published carriers checked:** Evertse--Schlickewei--Schmidt,
  *Annals of Mathematics* 155 (2002), Theorem 1.1;
  Evertse--Győry, *Compositio Mathematica* 66 (1988), Theorem 1; and
  Evertse, arXiv `math/0312235v1`, pp. 1--3.  Freshly obtained bytes of
  all three had exactly the card's SHA-256 values.
- **Independent harness:** the L611 leg and the harness run sheet are
  filed beside this report as `verify_l611_repair.py` and
  `harness_readme.md`; the other legs are at the source commit under the
  reviewer's node's `harness/` directory.

## Independence

- At the start of the review, command output showed a committed-clean
  worktree, no `MERGE_HEAD`, no conflicts, and no merge commit in
  `<the author's branch>..HEAD`.
- The first merge-base output was the pin
  `73184abac139bc17170eb233fae1fc499986b086`.  By the review work it had
  moved outward to `feb09986867711b084c04919f66299d232593df0`, the
  reviewer's node's unchanged sole post-pin seed commit.  Its sole parent
  is the pin, its diff adds only the reviewer's own node directory as its
  seed, and the parent branch had incorporated that seed.  No parent
  commit entered this worktree.  This is the standing pre-adjudicated
  outward-integration case, not an upstream merge.
- `git cat-file` printed that the pin still resolves as a commit.
- `git archive` printed success and the extraction contained 65 regular
  files.  All subject reads named in the Header came from that extraction.
- The first subscription check found two late auto-wired subscriptions,
  both to the author's branch.  Both were removed before any feed read.
  The post-removal and final pre-verdict subscription commands printed
  `[]`.
- Inbox metadata printed zero unread and zero total at both the opening
  and final pre-verdict checks.  No inbox arrival occurred.  No inbox
  body or feed was opened.
- The finding signal of the first wave was outbound only and did not
  alter the sealed-inbox facts.
- At the L611 filing check, the merge-base remained
  `feb09986867711b084c04919f66299d232593df0`, the pin still resolved as
  a commit, a fresh archive extraction of all three remaining rows and
  both repair reports compared byte-identically with the extraction, the
  subscription command printed `[]`, and inbox metadata again printed
  zero total.
- The L612 finding signal was outbound only.  Immediately before the
  L612 verdict, inbox metadata still printed zero total and the
  subscription command still printed `[]`.
- The L613 finding signal was outbound only.  Immediately before the
  L613 verdict, the merge-base was still
  `feb09986867711b084c04919f66299d232593df0`, the pin still resolved as
  a commit, no merge was present above the parent branch, inbox metadata
  printed zero total, and the subscription command printed `[]`.
- The report-ready signal was sent to the commissioning parent only
  after all five verdicts and the explicit spare hand-up were filed.  It
  was outbound only.

## L591 (a) Restatement

Reduced on filing; not this row's subject.

## L591 (b) Checklist

Reduced on filing; not this row's subject.

## L591 (c) Weakest steps

Reduced on filing; not this row's subject.

## L591 (d) Strongest attack

Reduced on filing; not this row's subject.

## L591 (e) Dependencies

Reduced on filing; not this row's subject.

## L591 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## L610 (a) Restatement

Reduced on filing; not this row's subject.

## L610 (b) Checklist

Reduced on filing; not this row's subject.

## L610 (c) Weakest steps

Reduced on filing; not this row's subject.

## L610 (d) Strongest attack

Reduced on filing; not this row's subject.

## L610 (e) Dependencies

Reduced on filing; not this row's subject.

## L610 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## L611 (a) Restatement

For an algebraically closed characteristic-zero field \(K\), an integer
\(n\geq1\), a rank-\(r\) subgroup
\(\Gamma\leq(K^\times)^n\), and nonzero coefficients \(a_i\), L611 imports
the Evertse--Schlickewei--Schmidt estimate
\[
 \#\left\{x\in\Gamma:\sum_{i=1}^n a_i x_i=1,\ 
   \sum_{i\in I}a_i x_i\ne0\ 
   (\varnothing\ne I\subseteq\{1,\ldots,n\})\right\}
 \leq \exp\!\left((6n)^{3n}(r+1)\right).
\]
The estimate is uniform in the coefficient tuple, not in \(n\) or \(r\).

Separately, for a finitely generated extension \(F/\mathbb Q\) and a
finitely generated subgroup \(G\leq F^\times\), the row imports the
Evertse--Győry coefficient-uniform qualitative bound \(C_1(n,G)\) for
nondegenerate weighted unit-equation solutions in \(G^n\), expressly
recording that the general \(n>2\) bound is not explicit.

For an endpoint-only \(W\)-hop consumer it supplies only the substitution
\[
 n=r=2W+1,\qquad
 B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right),
\]
so \(B_1=\exp(4\cdot18^9)\).  The consumer still owes a fixed group of
rank at most \(2W+1\), exact ESS nondegeneracy, and word injection.  Neither
import bounds heights, positions, a last solution, or an onset index.

The accompanying card notes additionally assert that:

- the three source pins identify the Annals primary, the 1988 precursor,
  and the 2004 self-citation carrier;
- the Annals primary uses \(\{1,\ldots,n\}\), while the carrier literally
  prints \(\{1,\ldots,r\}\) in equation (1.3); the repaired card discloses
  that typo and takes its convention only from the primary;
- passing to an algebraic closure does not lose a solution or enlarge the
  required rank bound;
- the default evidence authenticates the shelved ESS bytes and reports the
  two optional files skipped, while `--frozen` authenticates all three;
- finite evidence checks identity, algebraic specialization, and controls,
  not the published proofs;
- L591 is only a provenance-discipline comparison, not a premise;
- the cited lower bounds retain rank dependence, the named Rémond
  improvement is not imported, no novelty is claimed, and no cycle-side
  emptiness or location conclusion is drawn.

## L611 (b) Checklist

1. **"almost all" quietly upgraded to "all";** — **passes.**  ESS
   Theorem 1.1 is universal in the nonzero coefficients at fixed
   \((n,r)\).  The carrier's separate outside-finitely-many-classes result
   is described but never substituted for ESS.
2. **induction that presupposes termination;** — **not applicable.**
   There is no orbit-termination induction.
3. **probabilistic or averaging heuristics presented as proofs;** —
   **not applicable.**  The bounds are cited deterministic theorems and
   the specialization is exact algebra.
4. **circular use of a statement equivalent to Collatz;** — **not
   applicable.**  The row is a Diophantine count interface.
5. **exceptional sets dropped from density arguments;** — **not
   applicable.**  No density claim appears, and the row explicitly
   refuses to locate counted solutions.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   — **not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage;**
   — **passes.**  The card says the finite batteries do not prove the
   imported theorems.
8. **convergence of a relaxed or averaged system standing in for the actual orbit.**
   — **not applicable.**
9. **Model-class transport instead of entailment** — **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances**
    — **passes.**  Coefficient-uniformity is source-literal; dependence on
    \(n,r\), or \(G\) is retained.  The \(W\)-formula is symbolic, not an
    extrapolation from four computed values.
11. **Consequence sentences are claim surfaces** — **passes.**  The
    pre-repair false “same convention” sentence is gone.  The repaired
    consequence names both index sets, calls the difference a carrier
    typo, and makes the Annals primary alone authoritative.
12. **Sequence quantifiers carry inventory bounds in the claim text** —
    **passes.**  The consumer obligations and every dependence on
    \(n,r,G,W\) are explicit.
13. **Reproducibility notes are claims** — **passes.**  The documented
    default run printed nine `PASS` lines, a literal optional-source
    `SKIPPED`, 3,106 hops, and
    \(\log B_1=793437161472\).  The complete frozen run printed ten
    `PASS` lines, including all-source authentication.  The adopted
    verifier printed `checks: 9/9` and all three documented mutations
    printed `RESULT FAIL`.
14. **Verdict words spelled in full** — **passes in this report.**
15. **Certified-bracket functions fail loudly** — **not applicable.**
    The row uses exact integers and rationals, with no capped bracket
    routine.
16. **A harness leg with no failing input is decoration** — **passes.**
    The new independent leg fails when the seam disclosure is removed,
    when \(r+1=4\) is mutated to \(3\), and when the carry sign is
    reversed; the last mutation first fails on \(2^{64}-1\).

Under the two pointed-to home disciplines, merged-orbit deduplication is not
applicable to this import row.  The evidence-tests-its-own-clauses discipline
is met for the repair surface by
`harness/verify_l611_repair.py`: changing the disclosed seam makes that leg
red, while digest checks bind its semantic read to all three cited files.

## L611 (c) Weakest steps

1. **Source transcription and repaired seam.**  The authenticated Annals
   text defines nondegeneracy using every nonempty
   \(I\subseteq\{1,\ldots,n\}\), then states
   \(A(n,r)=\exp((6n)^{3n}(r+1))\) and says the bound depends only on
   \(n,r\).  The authenticated 2004 carrier instead literally prints
   \(\{1,\ldots,r\}\).  Since an \(n\)-term sum cannot be indexed beyond
   \(n\), this is a carrier typo; the repaired card now says exactly that
   and does not use the carrier as its convention.  The 1988 primary
   separately gives \(C_1(n,G)\), coefficient independence, and the
   stated nonexplicit \(n>2\) qualification.
2. **Specialization.**  Substituting \(n=r=2W+1\) into the ESS exponent
   gives the displayed \(B_W\).  At \(W=1\),
   \(4\cdot18^9=793437161472\).  A rank at most \(2W+1\) suffices because
   the displayed bound is increasing in the rank parameter; the card
   correctly leaves rank, group membership, nondegeneracy, and injection
   to its consumer.
3. **Count-only scope.**  A finite number of solutions supplies neither
   their heights nor their ordinal locations.  The lower-bound examples
   cited on the card are compatible with fixed-\((n,r)\)
   coefficient-uniformity, and the Rémond sentence is explicitly a named
   possible substitute rather than a consumed theorem.

## L611 (d) Strongest attack

The strongest attack was to replay the exact pre-repair source-fidelity
refutation against the repaired bytes.  All three source files were obtained
independently and matched their manifest digests.  Independent text extraction
found \(\{1,\ldots,n\}\) in the Annals primary and the literal
\(\{1,\ldots,r\}\) in carrier equation (1.3).  Unlike the earlier card, the
frozen repaired card prominently states both facts, explains why the latter
is a typo, and takes the convention from the former alone.  The old
refutation therefore does not reproduce.

I also attacked the default evidence's “source identity” scope sentence as a
possible hidden all-source claim.  It does not survive as a refutation:
the card, evidence index, JSON details, and terminal output all distinguish
the always-checked ESS source from the two optional files and print
`SKIPPED` when those files are absent.  Supplying the complete authenticated
directory makes the extra check pass.

The structurally disjoint leg is
`harness/verify_l611_repair.py`.  The author's route uses a direct power and
walks shortcut orbits forward; this leg authenticates and semantically reads
the sources, uses repeated multiplication for \(B_1\), and generates twelve
boundary hops by closed-form anchor jumps.  It printed `checks: 9/9`,
`RESULT PASS`.  The three named mutations each exited 1, so the leg is not
decoration.

## L611 (e) Dependencies

At filing time the live ledger was read as
`git show <the author's branch>:math/lemmas.md`.
L611's `depends_on` field is empty.  ESS, Evertse--Győry, and the 2004
carrier are published sources, not ledger rows; their statements and
hypotheses were checked directly.

L591 is expressly a discipline comparison only, while L580 and L5 occur only
in contextual source/wall notes.  No assertion from any of them bears the
imported count.  Thus there is no external or batch-internal premise to fail
part (e).

## L611 Verdict

**refutation-failed.**

The repaired carrier-seam disclosure matches the authenticated sources, the
ESS and Evertse--Győry transcriptions and specialization survived, all
reproducibility notes reran as stated, and no load-bearing dependency was
found.

## L612 (a) Restatement

Reduced on filing; not this row's subject.

## L612 (b) Checklist

Reduced on filing; not this row's subject.

## L612 (c) Weakest steps

Reduced on filing; not this row's subject.

## L612 (d) Strongest attack

Reduced on filing; not this row's subject.

## L612 (e) Dependencies

Reduced on filing; not this row's subject.

## L612 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## L613 (a) Restatement

Reduced on filing; not this row's subject.

## L613 (b) Checklist

Reduced on filing; not this row's subject.

## L613 (c) Weakest steps

Reduced on filing; not this row's subject.

## L613 (d) Strongest attack

Reduced on filing; not this row's subject.

## L613 (e) Dependencies

Reduced on filing; not this row's subject.

## L613 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## Batch ordering

The binding order used here is **L591 first, L610 second, L611 third,
L612 fourth, L613 fifth**.  There is no citation cycle.  L610's same-batch
L591 edge was adjudicated only after L591's full verdict was filed.  L611
has no batch-internal premise; L612's L611 edge was adjudicated only after
L611's verdict; L613's L611/L612 edges were adjudicated only after both
earlier verdicts.

All five rows of the commissioned batch are discharged.  The ordered spare
rows the batch did not reach were handed up by name; they are bookkeeping
and are not reproduced here.
