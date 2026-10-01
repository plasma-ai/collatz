---
name: theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review_3b0c8dd0/report
title: L577 refutation-charge review report at 3b0c8dd0
desc: |
  The reviewer's report on the five-row batch pinned at 3b0c8dd0
  (L577 first, then L578, L579, L580, L428), copied from git history and
  reduced on filing: the L577 parts (a)-(e) and verdict refutation-failed
  ("asserts no tier"), the verdict words of the four rows that followed
  (each refuted-as-stated), the independence record and the batch
  ordering. Node names replaced by roles.
tags: []
sources: []
created: 2026-09-18T00:36:14Z
updated: 2026-09-18T00:36:14Z
---

# L577 refutation-charge review report at 3b0c8dd0

***

**Provenance.** Copied from
`c26b4d87c:.fractal/<the reviewer's node>/REPORT.md` (1525 lines; an
identical copy sat at `report/verdict_report.md` on the same node; both were
deleted from the tree at c38df5acb with the other runtime records). What the
file is: the reviewer's report on the five-row dependency-ordered batch frozen
at subject revision `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` (the pin resolves
on main), whose L577 sections (a)-(e) end in the verdict **refutation-failed**,
"asserts no tier". The other four rows' sections are part of the same document
and are reduced here to their headings and verdict words; their verdicts
(refuted-as-stated) concern the rows as they stood at the pin, and each of
those cards carries its own standing. Names of nodes are replaced by roles in
angle brackets: `<the reviewer's node>` stands for the node whose committed
surface is the `.fractal/` estate at `c26b4d87c` (bracketed in the source path
above as well), and `<the author's node>` for the branch the report calls the
author branch. Reduced on filing per wiki/verification.md: bookkeeping, message
identifiers, launch commands and run logs removed; the reviewed subject,
attacks, findings, verdict and independence facts are unchanged. The L577 leg
is filed beside this page as `l577_disjoint.py`. At the pin the corpus lived
under `math/`; the card the report read is today
`collatz/theory/g1_tower/L577_anchor_clearance_reduction/`.

***

# Frozen spine-pass verification report

## Header

- **Verify vehicle:** `<the reviewer's node>`.
- **Author branch judged:** `<the author's node>`.
- **Pinned commit:** `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`.
- **Frozen-byte extraction:** a `git archive` of the pinned commit, extracted
  into the reviewer's own scratch directory and read from there.
- **Rooted frozen paths:**
  - `math/g1_tower/L577_anchor_clearance_reduction/`:
    `_index.md`, `_proof.md`, `evidence/`, and the linked card tree.
  - `math/g1_tower/L578_clearance_financing_cap/`:
    `_index.md`, `_proof.md`, and `evidence/`.
  - `math/g1_tower/L579_bounded_recycling_exclusion/`:
    `_index.md`, `_proof.md` where present, and `evidence/`.
  - `math/g1_tower/L580_bounded_bank_sunit_exclusion/`:
    `_index.md`, `_proof.md` where present, `evidence/`, and
    `leads/cycle_lineage_prior_pass/`.
  - `math/g1_tower/L428_shared_break_ledger/`:
    `_index.md`, `_proof.md` where present, and `evidence/`.
  - Context: the cited rows of `math/lemmas.md`; L527's statement and
    auxiliary Lean modules; and cited card/proof pages needed to classify
    dependencies.
- **Pinned verifier law:** `wiki/nodes/verify.md`, read at the pin (its report
  contract and audit checklist).
- **Independent harness:** one structurally disjoint leg per row, at the
  source commit; the L577 leg is filed beside this report as
  `l577_disjoint.py`. All claim-bearing calculations use exact Python
  integers (and, where later needed, `fractions.Fraction`), never floating
  point.

## Independence

- `git status --short --branch` showed the project committed surface clean;
  the reviewer's own authorized seed was the sole untracked surface.
  `git rev-parse -q --verify MERGE_HEAD` was empty at the start of the
  review, and `git log --merges <the author's node>..HEAD` printed nothing.
  No merge, pull, or upstream integration was performed.
- `git merge-base HEAD <the author's node>` printed
  `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`, identical to the isolation
  baseline recorded at the start of the review and to `HEAD`.
- `git cat-file -t 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` printed
  `commit`; the pin resolves.
- The artifact was read from the `git archive` extraction named in the Header,
  never from any claim working tree. The printed extraction inventory
  confirmed all five rooted claim trees, `wiki/nodes/verify.md`,
  `math/lemmas.md`, and `tools/`.
- The message feed had no subscriptions. None existed, none was added, and
  no feed was read.
- Inbox bodies remained sealed. The metadata-only listing showed one
  message, the commission from `<the author's node>` (subject: the
  commissioned batch L577-L580, L428 at pin 3b0c8dd0). It is not a
  KILL/STOP directive and was not opened. The closing metadata listing
  still contained only that message, and the closing subscription table
  was still empty.
- The closing isolation check reprinted no `MERGE_HEAD`, no merge in
  `<the author's node>..HEAD`, merge-base and HEAD both equal to the pin,
  pin type `commit`, and all five frozen claim roots.
- The reviewer then committed on its node alone; that commit's single parent
  is the pin and its changed paths are all under the reviewer's own node
  scope. A later check printed "nothing to commit, working tree clean," no
  `MERGE_HEAD`, no merge commit, and the same merge-base. No parent content
  entered this blind review.
- The final post-verdict isolation check printed the author's node's branch
  at `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`, the unchanged merge-base
  equal to the pin, no merge, pin type `commit`, all five frozen roots, an
  empty subscription table, and only the one sealed commission message. Its
  status rows were exclusively the reviewer's authorized node-local report,
  harness, memory, and plan surfaces; no project claim, wiki, or helm path
  was modified.

## L577 (a) Restatement

Fix a positive orbit \(x_k=T^k(n)\) of the shortcut map
\[
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even},\end{cases}
\]
and put \(a_k=v_2(x_k+1)\), \(B_k=3a_k-2k\). L527's D3 definition and
attainment result give
\[
D3(x_k)=2k+\max_{j\ge k}B_j,
\qquad
k\text{ is pd}\iff B_k=\max_{j\ge k}B_j.
\]
At an odd point the identity \(T(x)+1=3(x+1)/2\) makes \(a_k\)
decrease by exactly one per odd step. An anchor is therefore the first time
\(r\) of a maximal odd run; if its depth is \(d=a_r\), that run occupies
\(r,\ldots,r+d-1\), and its first even exit is \(e(r)=r+d\). Positive
orbits have infinitely many anchors, whose run-plus-even-gap blocks tile all
times after the first anchor.

The full pinned assertion is:

- **(A)** Every future score relevant to D3 or pd is represented either by the
  present time or by a later anchor:
  \[
  pd(k)\iff B_k\ge B_\rho\quad\text{for every anchor }\rho>k,
  \]
  and
  \[
  D3(x_k)=\max\!\left(3a_k,\max_{\rho>k\ {\rm anchor}}
    (3a_\rho-2(\rho-k))\right).
  \]
  Thus the anchor record, together with the run law that reconstructs its
  intervening depths, determines D3, pd, H1, and H2.
- **(B)** At an anchor \(r\), with \(e=e(r)\), the clearance
  \(Q_r=D3(x_e)\) has the closed form
  \[
  Q_r=\max\!\left(0,\max_{\rho>e\ {\rm anchor}}
       (3a_\rho-2(\rho-e))\right).
  \]
  On the anchor subsequence,
  \(\rho_i\) is pd exactly when
  \(3a_{\rho_j}-3a_{\rho_i}\le2(\rho_j-\rho_i)\) for every later
  anchor \(\rho_j\).
- **(C)** If \(r'\) is the next anchor, \(d'=a_{r'}\), and
  \(g=r'-e(r)\ge1\), then the inclusive recursion is
  \[
  Q_r=\max\{0,\ 3d'-2g,\ Q_{r'}-2(d'+g)\}.
  \]
  A strict carry has
  \(Q_{r'}=Q_r+2(d'+g)\); reset and carry may tie. In particular, at
  seed 27 and source anchor \(r=18\), both equal \(Q_r=1\), so no
  exclusivity is asserted and a case split gives reset tie priority.
- **(D)** Writing \(x_r+1=2^d m_r\) with \(m_r\) odd,
  \[
  x_{e(r)}=3^d m_r-1,\qquad
  g=v_2(3^d m_r-1),
  \]
  and the next anchor data obey the exact hop
  \[
  m_{r'}2^{d'+g}=3^d m_r+(2^g-1).
  \]
  The source pair \((d,m_r)\) fixes \(g,d',m_{r'}\), and \(d'\ge1\).
  This is the per-hop instance of L379's THEOREM U, not a cycle or
  divergence consequence of that row.
- **(E)** A point in \(r\)'s odd run having current depth \(a\) is pd
  exactly when \(5a\ge Q_r\). In a block whose anchor is pd, the least
  pd depth is \(0\) if \(Q_r=0\), and \(\lceil Q_r/5\rceil\) otherwise.
  Consequently the tending horn H1—every fixed depth bound is eventually
  exceeded by every pd time—is equivalent to
  \(Q_r\to\infty\) along pd anchors. Equivalently, for every bound \(V\),
  every sufficiently late pd anchor \(r\) has a later anchor \(\rho\) with
  \(3a_\rho-2(\rho-e(r))>V\). This is eventually-always tending, not
  merely an unbounded subsequence.
- **(F)** For every time index \(k\), a pd anchor \(\rho\ge k\) exists.
  This uses positivity but neither divergence nor H1; it upgrades the
  kernel-held recurrence of pd times to the anchor selection consumers need.

The initial even segment before the first anchor is expressly outside the
block tiling and may contain depth-zero pd times. All eventual quantifiers are
read after that finite segment. The claim is an equivalence/reformulation and
supplies no bound or Collatz kill. It does not claim mantissa freshness; the
examples \(3\mapsto1\) and \(23\mapsto5\) preserve the odd mantissa, while the
cofactor consequence \(\gcd(m_r,m_{r'})\mid 2^g-1\) follows directly from
the hop identity.

## L577 (b) Checklist

- **"almost all" quietly upgraded to "all"; — not found.** The proof is
  pointwise for every positive orbit. Its finite computations are explicitly
  described as finite checks and never used to make the universal step.
- **induction that presupposes termination; — not found.** No mathematical
  induction on stopping time occurs. The finite programs stop at 1 only for
  their stated census; the proof of (F) and the equivalence in (E) cover a
  hypothetical nonterminating orbit directly.
- **probabilistic or averaging heuristics presented as proofs; — not
  applicable.** Every proof step is an order or valuation identity.
- **circular use of a statement equivalent to Collatz; — not found.** The open
  L527 kill is not assumed. Only its definitions and the separately
  kernel-proved D3-attainment/pd-time facts are used; (F) supplies pd-anchor
  recurrence without H1 or divergence.
- **exceptional sets dropped from density arguments; — not applicable.** No
  density argument appears. The exceptional opening even segment and the
  \(Q=0\) gap case are both stated and handled.
- **2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers; — not found.** The valuation identity is evaluated on
  positive integer orbit values; no shift-conjugacy transfer is used.
- **finite verification (~2^71) cited as more than base-case coverage; — not
  found.** Both the card and evidence pages disclaim asymptotic force. The
  universal claim rides on the proof.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit. — not applicable.** The only convergence assertion is an exact
  quantifier equivalence on the actual pd/anchor stream.
- **Model-class transport instead of entailment — not applicable.** No
  axiom-system or certificate-class extension is classified.
- **Uniformity over an infinite family asserted from finitely many instances —
  not found.** Constants \(2,3,5\) in (A)–(E) are derived identically for every
  orbit. The programs state their seed/hop/threshold bounds and do not promote
  them to uniform evidence.
- **Consequence sentences are claim surfaces — survived separate attack.**
  “No non-anchor time carries information” follows because in-run scores fall
  by five per step and even scores are \(-2j\); “bounds nothing” is accurate;
  the no-freshness note has the two stated witnesses; and the cofactor law is
  an immediate divisor consequence of (D). No stronger forcing consequence
  was found.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  The inventory is the anchors of one fixed positive shortcut-T orbit, and the
  tending limit is restricted to its pd anchors. The first-anchor fence and
  eventual quantifiers are explicit.
- **Reproducibility notes are claims — reproduced.**
  `evidence/main.py` printed all fourteen checks/controls as passing and exactly
  the committed work counts; its fresh JSON matched the committed snapshot.
  `pd_anchor_recurrence.py --seed-max 20000 --cap 1000000` printed 1,245,989
  checks, maximum wait 19, and 20,000 control failures as advertised.
  `evidence/verify/main.py` printed the advertised 1,512/82,378/22,677 counts,
  twelve saturation rows and witnesses; its JSON also matched byte-for-byte.
- **Verdict words spelled in full — passed.** This report uses only
  `refutation-failed` or `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.** No capped
  numerical enclosure or periodic phase bracket bears on L577.
- **A harness leg with no failing input is decoration — passed.** The
  independent leg prints concrete failures for every mutation: seed 24/time 0
  for strict record comparison; abstract depths \((1,1,1,1)\), gaps
  \((1,1,1)\) for the wrong recursion coefficient; seed 27/anchor 18 for
  reset/carry exclusivity; \(2^{32}-1\) for the wrong Mersenne carry sign;
  seed 27/time 15 for replacing \(5a\ge Q\) by \(5a>Q\); and seed 1/time 0
  for restricting (F) to depth at least two.

## L577 (c) Weakest steps

1. **The max entries in (C) and the hop in (D).** Let \(e=r+d\),
   \(r'=e+g\), and \(e'=r'+d'\). In (B), the contribution of \(r'\) is
   \(3d'-2g\). Every still later anchor's contribution, when rebased from
   \(e'\) back to \(e\), loses exactly \(2(e'-e)=2(d'+g)\). If \(M'\) is
   the later-anchor maximum at \(e'\), then
   \[
   \max(0,M'-2(d'+g))
    =\max(0,Q_{r'}-2(d'+g)),
   \]
   because \(d'+g>0\). This gives precisely the three-entry inclusive max.
   Equality of reset and carry is therefore possible, not a third case.
   Separately, \(x_r+1=2^dm_r\) evolves through the \(d\) odd steps to
   \(x_e+1=3^dm_r\); extracting the exact \(2\)-valuation \(g\) of
   \(x_e=3^dm_r-1\) gives the next odd value \(x_{r'}\). Substituting
   \(x_{r'}+1=2^{d'}m_{r'}\) and clearing \(2^g\) yields
   \(m_{r'}2^{d'+g}=3^dm_r+(2^g-1)\). No omitted half-step or sign change
   remains.
2. **The tending equivalence in (E), especially depth-zero gap times.** At
   run depth \(a\), time is \(e-a\) and its score is \(5a-2e\); the best
   score at or after \(e\) is \(Q_r-2e\). Thus it is pd iff \(5a\ge Q_r\).
   If a gap time is pd while \(Q_r>0\), an anchor attaining the positive
   clearance would strictly beat that gap score, a contradiction. Hence every
   depth-zero pd time belongs to a \(Q_r=0\) block; conversely \(Q_r=0\)
   makes the first exit pd and its anchor pd. Every positive-depth pd time
   pulls back to a pd anchor. Therefore each pd-anchor block has least pd
   depth \(0\) or \(\lceil Q_r/5\rceil\), and finite blocks preserve
   eventuality in both directions. This proves “all sufficiently late” on
   both sides, not merely infinitely many.
3. **The unconditional anchor selection in (F).** For any \(k\), positivity
   gives infinitely many anchors: an even positive value cannot be halved
   forever. Their integer scores \(B_\rho\), \(\rho\ge k\), are bounded above
   by the attained all-time future maximum supplied by D3. A nonempty
   upper-bounded subset of \(\mathbb Z\) has a maximum. Choose the least anchor
   attaining it. Every later anchor has no larger score, so (A) makes the
   chosen anchor pd. This does not infer anchor recurrence merely from the
   kernel fact about pd times and does not consume H1.

## L577 (d) Strongest attack

The strongest attack targeted the two fleet-critical failure sites rather than
re-running the author's orbit loop. `l577_disjoint.py` (filed beside this
report) exhaustively enumerated 6,912 abstract four-anchor depth/gap ledgers
and compared each defining all-later-anchor envelope against (C), then
independently processed 512 actual seeds by algebraic anchor jumps and direct
quadratic D3 maxima. The actual set included every \(2^N-1,2^N-3,2^N-5\) for
\(N=32,64,128,256\). This route shares neither the author's step transition
primitive nor its reverse suffix recurrence.

The attack did break the *exclusive* pre-repair reading: seed 27 at anchor 18
has reset \(=1\) and carry \(=5-2(1+1)=1\). It did not break the pinned claim,
which states the inclusive max and the tie explicitly. The same leg tried the
wrong coefficient in the reset entry, the wrong sign in \(2^g-1\), a strict
record comparison, a strict \(5a>Q\) boundary, and a depth-at-least-two
restriction on (F); each mutation produced the registered concrete falsifier,
while the pinned forms had no disagreement. The pure quantifier attack
\(1,2,1,3,1,4,\ldots\) refutes a merely-unbounded replacement for TENDING, but
the pinned (E) uses the eventually-always form. Thus the attacks found the
known boundaries and no error in the repaired statement.

The neighboring evidence-discipline checks also passed: this is not an orbit
ensemble significance claim, so merged-orbit deduplication is inapplicable;
each finite identity has a mutation that turns its leg red, while (E)'s
asymptotic and (F)'s universal force are expressly proof-borne rather than sold
by the terminating census.

## L577 (e) Dependencies

At verdict filing I ran
`git show <the author's node>:math/lemmas.md` without merging. The author's
node's branch then resolved to `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`.

- The only load-bearing imported material is L527's *definitional/kernel
  module*, not its open kill proposition: the definitions of D3 and pd,
  `d3_isGreatest`, and recurrence of pd **times**
  (`exists_isPd_iterate_ge`). The live ledger records L527 as an open
  statement shell with no numeric tier cell, so treating the open kill itself
  as a premise would fail (e). Inspection of the pinned Lean modules and every
  proof use shows that proposition is never invoked. The definitions are
  well-defined independently of it, `d3_isGreatest` is proved in
  `Statement.lean`, and `exists_isPd_iterate_ge` is an auxiliary theorem in
  `Proof.lean`. This is the report contract's quoted-definitional-material
  case, not consumption of an unproved ledger assertion.
- L379 is cited to identify (D)'s re-derived hop as THEOREM U. Even if that
  identification is classified as premise consumption, its live row is
  `proved` with numeric ledger cell `1` and no stale marker. The proof does not
  consume L379's cycle or mantissa-return consequences.
- L378, L381, and open L428 occur only in the no-freshness/cofactor scope note.
  The two witnesses and cofactor divisor law were checked directly from (D);
  no assertion of those rows bears the proof. Their live rows respectively
  read `proved`/`1`, `proved`/`1`, and `open`/blank, with no stale marker.
- Open L528 and L529 are identification/context targets for the H2 warning and
  divergence shell; neither is a premise.

There is no batch-internal dependency for L577. Under the classifications
above, every actual claim premise satisfies (e); under the explicitly rejected
reading that imports L527's open kill or L428's open program as a theorem,
(e) would fail, but no line of the proof has that form.

## L577 Verdict

**refutation-failed.** The repaired full statement, proof, card notes, and
reproducibility claims survived the attacks recorded above. This verdict
asserts no tier.

## L578 (a) Restatement

Reduced on filing; not this row's subject.

## L578 (b) Checklist

Reduced on filing; not this row's subject.

## L578 (c) Weakest steps

Reduced on filing; not this row's subject.

## L578 (d) Strongest attack

Reduced on filing; not this row's subject.

## L578 (e) Dependencies

Reduced on filing; not this row's subject.

## L578 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## L579 (a) Restatement

Reduced on filing; not this row's subject.

## L579 (b) Checklist

Reduced on filing; not this row's subject.

## L579 (c) Weakest steps

Reduced on filing; not this row's subject.

## L579 (d) Strongest attack

Reduced on filing; not this row's subject.

## L579 (e) Dependencies

Reduced on filing; not this row's subject.

## L579 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## L580 (a) Restatement

Reduced on filing; not this row's subject.

## L580 (b) Checklist

Reduced on filing; not this row's subject.

## L580 (c) Weakest steps

Reduced on filing; not this row's subject.

## L580 (d) Strongest attack

Reduced on filing; not this row's subject.

## L580 (e) Dependencies

Reduced on filing; not this row's subject.

## L580 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## L428 (a) Restatement

Reduced on filing; not this row's subject.

## L428 (b) Checklist

Reduced on filing; not this row's subject.

## L428 (c) Weakest steps

Reduced on filing; not this row's subject.

## L428 (d) Strongest attack

Reduced on filing; not this row's subject.

## L428 (e) Dependencies

Reduced on filing; not this row's subject.

## L428 Verdict

**refuted-as-stated.** Reduced on filing; not this row's subject.

## Batch ordering

Binding order: L577, then L578, then L579, then L580, then L428. A
batch-internal citation is accepted only when the cited row has already
received `refutation-failed` in this report; no citation cycle is allowed.
The claims were audited in exactly that order.

- L577 received `refutation-failed`.
- L578 received `refuted-as-stated`.
- L579 received `refuted-as-stated`; its actual mathematical premises pass,
  but the commissioned conservative reading through L578 does not.
- L580 received `refuted-as-stated` on its carried card-note surface.  Its
  mathematical S-unit proof uses L577 and not L579; the conservative
  all-citations reading through L579 fails.
- L428 received `refuted-as-stated`.  It uses L577, which passed, and L579,
  which did not; that latter batch-internal dependency fails outright.

Surviving mathematical fragments were recorded explicitly but were never
substituted for passing pinned packages.  There are no citation cycles and no
undischarged rows of the commissioned batch.
