# Frozen spine-pass verification report

## Header

- **Verify vehicle:** `main.collatz.g1.verify_spine_pass`.
- **Author branch judged:** `main.collatz.g1`.
- **Pinned commit:** `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`.
- **Frozen-byte extraction:** from the worktree root,
  `mkdir -p .fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0 &&
  git archive 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6 | tar -x -C
  .fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0`.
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
- **Pinned verifier law:** `wiki/nodes/verify.md`. Verbatim extracts are
  preserved at `tmp/pinned_verify_report_contract.md` and
  `tmp/pinned_verify_audit_checklist.md`.
- **Independent harness:** `harness/`, with exact rerun commands and printed
  run artifacts under `harness/runs/`. All claim-bearing calculations use
  exact Python integers (and, where later needed, `fractions.Fraction`), never
  floating point.

## Independence

- `git status --short --branch` printed only
  `?? .fractal/main.collatz.g1.verify_spine_pass/`: the project committed
  surface was clean and the node's own authorized seed was the sole untracked
  surface. `git rev-parse -q --verify MERGE_HEAD` was empty at PREPARE, and
  `git log --merges main.collatz.g1..HEAD` printed nothing. No merge, pull, or
  upstream integration was performed.
- `git merge-base HEAD main.collatz.g1` printed
  `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`, identical to the
  first-iteration isolation baseline and to `HEAD`.
- `git cat-file -t 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` printed
  `commit`; the pin resolves.
- The artifact was read from the `git archive` extraction named in the Header,
  never from any claim working tree. The printed extraction inventory
  confirmed all five rooted claim trees, `wiki/nodes/verify.md`,
  `math/lemmas.md`, and `tools/`.
- `fractal radio subs --json` printed `[]`. No subscription existed, none was
  added, and no feed was read.
- Inbox bodies remained sealed. Metadata-only listing showed UUID `B2ADA3C7`,
  sender `main.collatz.g1`, priority 7, subject
  `Commission: spine-pass docket #4 (L577-L580, L428), pin 3b0c8dd0`.
  It is not a KILL/STOP directive and was not opened. Any later arrival is
  listed by UUID at final filing. The closing metadata listing still contained
  only `B2ADA3C7`, and the closing subscription table was still `[]`.
- The complete closing command output is preserved at
  `tmp/final_isolation_44.1.txt`, SHA-256
  `9404c75d01fc1bda09a7f59b635e3ad29e33d73701094c5619fe766a1fc5a2fc`;
  it reprinted no `MERGE_HEAD`, no merge in `main.collatz.g1..HEAD`,
  merge-base and HEAD both equal to the pin, pin type `commit`, and all five
  frozen claim roots.
- Iteration 44.1 was then committed on this node alone as
  `581b496d694aefc0418e339c80c6b51c149f3375`, whose single parent is the
  pin and whose changed paths are all under this node's `.fractal/` scope.
  The 44.2 PREPARE check printed “nothing to commit, working tree clean,”
  no `MERGE_HEAD`, no merge commit, and the same merge-base.  No parent
  content entered this blind.
- The final post-verdict 44.2 output is
  `tmp/final_isolation_44.2.txt`, SHA-256
  `d93c7b14c5ef38c11fdee3d8cf2f4b98adc7456f82bd9b6e51c89a84ed5de8d4`.
  It prints HEAD `581b496d694aefc0418e339c80c6b51c149f3375`,
  parent `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`, the unchanged merge-base
  equal to the pin, no merge, pin type `commit`, all five frozen roots,
  subscription table `[]`, and only the sealed inbox UUID `B2ADA3C7`.
  Its status rows are exclusively this iteration's authorized node-local
  report, harness, memory, and plan surfaces; no project claim, wiki, or helm
  path is modified.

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
re-running the author's orbit loop. `harness/l577_disjoint.py` exhaustively
enumerated 6,912 abstract four-anchor depth/gap ledgers and compared each
defining all-later-anchor envelope against (C), then independently processed
512 actual seeds by algebraic anchor jumps and direct quadratic D3 maxima. The
actual set included every \(2^N-1,2^N-3,2^N-5\) for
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
`git show main.collatz.g1:math/lemmas.md` without merging. The parent ref then
resolved to `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`; the preserved ledger
snapshot is `tmp/live_ledger_L577_filing.md`, SHA-256
`9931272d8c4af3577a7313679fa3eb99a2b5f1023f03e1981856a6e8590979f4`.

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

Use L577's shortcut-\(T\) anchor vocabulary. For an anchor \(r\) of depth
\(d=v_2(x_r+1)\), let \(e=r+d\) be its even exit and
\(Q_r=D3(x_e)\). Put \(L_3=\log_2 3\),
\[
c=5-3L_3>0,\qquad
c_6=5-3\log_2(19/6)>0,
\]
and for a window let
\(\widetilde\eta=\sum_{j\ {\rm odd}}\log_2(1+1/(3x_j))\).
The full pinned assertion and its card notes say:

- **(a)** At every pd anchor,
  \(Q_r\le5d\le5\log_2(x_r+1)\). The pd hypothesis is necessary:
  seed 9's initial anchor has \(d=1,Q=7\).
- **(b)** If \(Q_r>0\), choose the earliest later anchor attaining L577(B)'s
  maximum. With its depth \(D\), its distance
  \(\tau=r_{j^*}-e\), and the window's \(O\) odd and \(E\) even steps,
  \[
  Q_r=3D-2\tau,\qquad E+O=\tau,\qquad E\ge g\ge1,
  \]
  and
  \[
  Q_r\le3(\log_2x_e+1)+3\widetilde\eta-5E-cO.
  \]
  Equivalently at the exact-integer level,
  \[
  2^{Q_r+5\tau}\prod_{\rm odd}(3x_j)^3
  \le
  8x_e^3\,3^{3O}\prod_{\rm odd}(3x_j+1)^3.
  \]
  Replacing the \(E/O\) charge by \(-c\tau\) is weaker; the even-to-odd
  charge ratio \(5/c\) is above \(20\).
- **(c)** On a divergent orbit, eventually every odd window value is at least
  \(6\), so
  \(\widetilde\eta\le O\log_2(19/18)\) and
  \[
  5E+c_6O<3(\log_2x_e+1).
  \]
  Hence \(E<(3/5)(\log_2x_e+1)\),
  \(32^E<8x_e^3\), and the same bound holds for \(g\le E\). This improves
  the corresponding \(\tau\)-bound by a factor above \(409\) on the
  even-step count.
- **(d)** On a divergent window with the expressly stated \(O\ge1\),
  L134(iii)'s distinct-odd packing gives
  \[
  \widetilde\eta\le {1\over2\ln2}+{1\over6}\log_2O.
  \]
  Together with \(\log_2N\le N/3+1\) and
  \(\kappa=c-1/6>1/30\), this gives, for
  \(X=\log_2x_e+1\),
  \[
  \tau<90X+{45\over\ln2}+15
  \]
  and
  \[
  Q_r\le3\log_2x_e+3+{3\over2\ln2}
   +{1\over2}\log_2\!\left(90X+{45\over\ln2}+15\right).
  \]
  The \(O=0\) boundary is not put into \(\log_2O\): it is admitted and
  instead uses the stronger direct form
  \(Q_r\le3(\log_2x_e+1)-5E\), so
  \(\tau=E<(3/5)(\log_2x_e+1)\).
- **(e)** Under H1 in L577(E)'s eventually-always **TENDING** sense,
  \(Q_r\to\infty\) along pd anchors. Therefore every sufficiently late pd
  anchor—not merely infinitely many—has
  \[
  d\ge Q_r/5\to\infty,\quad
  D=(Q_r+2\tau)/3>(2/3)\tau,\quad
  \log_2x_e\ge Q_r/3-1-\widetilde\eta+(c/3)\tau.
  \]
  The earliest attaining anchor is canonically the next pd anchor. These
  windows are pairwise disjoint, and with
  \(S_n=3\delta_n-2p_n\),
  \[
  S_n-S_{n+1}=5\delta_n-Q_n\ge0,
  \qquad
  \sum_{n=a}^{b-1}(5\delta_n-Q_n)=S_a-S_b.
  \]
- **(f)** These are financing prices, not a bound on the moving start
  \(x_e\), a contradiction, or a Collatz kill. Eventual statements are
  fenced past the first anchor and never weakened to an unbounded or
  infinitely-often reading.

The card additionally claims that `evidence/main.py` re-derives this claim's
S2/S7 legs and neighboring finite content with mutation controls, and that the
independent keeper reproduces the exact identities, caps, canonical witness,
and \(O=0\) boundary. Those coverage statements are claim surfaces under the
verifier law.

## L578 (b) Checklist

- **"almost all" quietly upgraded to "all"; — not found.** Clauses (a) and
  (b) are pointwise. Clauses (c) and (d) explicitly begin on a divergent
  tail, and (e) says “eventually always at every pd anchor.”
- **induction that presupposes termination; — not found.** The only induction
  proves \(\log_2N\le N/3+1\) for ordinary integers \(N\ge1\); it has four
  finite base cases and the certificate \(5^3<2\cdot4^3\). No stopping-time
  induction occurs.
- **probabilistic or averaging heuristics presented as proofs; — not
  applicable.** All charges come from exact products, valuations, or
  deterministic packing.
- **circular use of a statement equivalent to Collatz; — not found in the
  mathematical clauses.** The divergent and H1 portions are conditional and
  do not assert that such an orbit exists. L577's reduction, not L527's open
  kill, supplies the demand equivalence.
- **exceptional sets dropped from density arguments; — not applicable.** No
  density theorem is used. The finite divergent-tail cutoff and \(O=0\)
  boundary are both named.
- **2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers; — not found.** The only valuations and products are
  on positive integer orbit values.
- **finite verification (~2^71) cited as more than base-case coverage; — not
  found in the proof.** The universal and asymptotic steps are proof-borne.
  The card describes the seed batteries as checks, not as their proof.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit. — not applicable.** TENDING is imposed on the actual pd-anchor
  stream.
- **Model-class transport instead of entailment — not applicable.** No
  axiom-system or certificate class is being classified.
- **Uniformity over an infinite family asserted from finitely many instances —
  not found.** The constants are proved algebraically:
  \(3^3<2^5\), \(3^{12}>2^{19}\),
  \(19^3<32\cdot6^3\),
  \(6912^{409}<32\cdot6859^{409}\), and \(3^5<2^8\).
  The finite orbit checks do not supply uniformity.
- **Consequence sentences are claim surfaces — one evidence consequence
  failed; the mathematical consequences survived.** The ratios above \(20\)
  and \(409\), the \(O=0\) direct branch, the gap bound \(g\le E\), and the
  “financing, not kill” fence all re-derived. However, the card says the
  author's S2 evidence checks its named finite content. In
  `math/g1_tower/L578_clearance_financing_cap/evidence/main.py:166-173`,
  the named `eq21_pinch` result is forced true by `or True`; without the
  bypass its exact predicate is false at seed 145.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  The inventory is one orbit's pd anchors and their consecutive canonical
  windows; divergence, the tail cutoff, \(O\ge1\), the first-anchor fence,
  and TENDING are all stated where needed.
- **Reproducibility notes are claims — refuted in part.** Both advertised
  commands reran: the author program printed 3,004 orbits, 196,743 times,
  62,817 anchors, 47,523 A2 windows and “ALL INDEPENDENT CHECKS PASS”; the
  keeper printed 3,013 seeds, 49,898 anchors, 34,004 positive-\(Q\) windows,
  31,360 \(O=0\) windows, and a byte-identical JSON. But matching output
  exposes rather than cures the disabled check: `eq21_pinch` prints `true`
  only because the code ORs its comparison with `True`. The claimed S2
  coverage is therefore not reproduced as a genuine check.
- **Verdict words spelled in full — passed.** This report spells
  `refutation-failed` and `refuted-as-stated` in full.
- **Certified-bracket functions fail loudly — not applicable.** No capped
  numerical bracket or phase-sensitive periodic enclosure is used.
- **A harness leg with no failing input is decoration — failed on the pinned
  author evidence.** `eq21_pinch` cannot go red on any input because of
  `or True`. Its unmasked predicate does have a failing input: seed 145,
  \(r=0,e=1,j^*=7,Q=3,\tau=6,x_e=218\), window
  \((218,109,164,82,41,62)\). It tests
  \[
  2^Q19^{3\tau}\le8x_e^3 6^{3\tau},
  \]
  but the two exact sides are respectively
  \(833018802383289932262728\) and
  \(8417477703957894660096\). The node-local leg also names genuine
  falsifiers for every mutation it uses, including every saturation
  skeleton on the factor-\(8\)-to-\(4\) mutation.

## L578 (c) Weakest steps

1. **The exact \((E,O)\) certificate.** The endpoint telescope over the
   witness window is
   \[
   x_{r_{j^*}}\,2^\tau B=x_e\,3^O A,\qquad
   A=\prod_{\rm odd}(3x_j+1),\quad B=\prod_{\rm odd}(3x_j).
   \]
   This gives a route independent of L521's displayed ceiling. Cubing and
   substituting into the proposed certificate reduces it exactly to
   \[
   2^{Q_r+2\tau}\le8x_{r_{j^*}}^3.
   \]
   Since \(Q_r+2\tau=3D\), this is
   \(2^{3D}\le(2x_{r_{j^*}})^3\), which follows from the LOCK
   \(2^D\mid x_{r_{j^*}}+1\) and
   \(x_{r_{j^*}}+1\le2x_{r_{j^*}}\). This checks every exponent,
   the \(3^{3O}\) placement, and the factor \(8\) through a different
   primitive.
2. **The divergent-tail and \(O=0\) split.** Archimedean divergence
   \(x_k\to\infty\) puts each fixed small odd value before a finite cutoff;
   repeated \(T\)-values would make the deterministic orbit eventually
   periodic, so the distinctness needed by L134 holds. For odd \(x\ge6\),
   \((3x+1)/(3x)\le19/18\), whence
   \[
   Q_r\le3X-5E-c_6O,\qquad X=\log_2x_e+1.
   \]
   As \(Q_r>0\) and \(c_6>0\), the even budget is strict. For \(O\ge1\),
   L134's packing and
   \(\log_2O\le O/3+1\le\tau/3+1\) give
   \[
   (c-1/6)\tau<3X+3/(2\ln2)+1/2.
   \]
   The certificate \(3^5<2^8\) gives \(c-1/6>1/30\), producing exactly
   the displayed constants. For \(O=0\), no logarithm is taken:
   \(A=B=1,\eta=0,\tau=E\), and the direct certificate is
   \(2^{Q_r+5E}\le8x_e^3\), strictly stronger than the even budget because
   \(Q_r>0\).
3. **TENDING and the canonical next-pd witness.** L577(E) gives
   \(Q_r\to\infty\), not merely an unbounded subsequence, so (a) and the
   accounting identity apply eventually at every pd anchor. The earliest
   anchor attaining L577(B)'s maximum beats every intervening anchor and
   dominates every later anchor, hence is pd; any earlier pd anchor would
   contradict earliest attainment. It is therefore the next pd anchor.
   Writing its absolute score in the two ways
   \(Q_n=S_{n+1}+2(p_n+\delta_n)\) and
   \(S_n=3\delta_n-2p_n\) gives
   \(S_n-S_{n+1}=5\delta_n-Q_n\), and summation telescopes without overlap.

## L578 (d) Strongest attack

The strongest attack succeeded against a pinned evidence-coverage claim.
The source labels `eq21_pinch` a check of the record-margin form and includes
it in the Boolean tree that culminates in “ALL INDEPENDENT CHECKS PASS,” but
the comparison is followed by `or True`. Removing only that bypass—no
mathematical mutation—makes the advertised run fail. The first exact witness
found is seed 145, detailed in (b). The source has reversed the relevant
\(c_6\) factor: the actual clause-(c) consequence is
\[
2^{Q+5\tau}6^{3O}\le8x_e^3 19^{3O}
\]
(and, in the source's stronger all-step-floor specialization,
\(O\) may be weakened to \(\tau\) on the appropriate factors), whereas the
disabled predicate tests \(2^Q(19/6)^{3\tau}\le8x_e^3\).
Thus this finding does **not** refute the mathematical financing inequality;
it refutes the claim that this named S2 harness leg checks it or a valid
consequence.

The independent attack leg
`harness/l578_disjoint.py` then tried to break the mathematical clauses by a
structurally disjoint route: closed anchor-batch jumps, direct all-later score
maxima, and the endpoint-telescope/LOCK certificate reduction above. Exact
rerun:

```text
/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/harness/l578_disjoint.py \
--seed-limit 3000 --hop-cap 20000 --output \
.fractal/main.collatz.g1.verify_spine_pass/harness/runs/disjoint/L578/results.json
```

It printed 3,013 seeds, 49,898 anchors, 34,004 positive-clearance windows,
31,360 \(O=0\) windows, 2,644 distinct-odd packing windows, all twelve
\(2^N-1,2^N-3,2^N-5\) skeletons for
\(N=32,64,128,256\), and no mathematical mismatch. It caught the
\(5\to4\), \(5\tau\to6\tau\), factor \(8\to4\), \(O/E\)-swap,
\(32\to64\), funding-to-one, next-anchor, and factor-\(451\) mutations, and
reproduced the seed-1 \(O=0\) boundary. The mathematical clauses therefore
survived, but the full pinned package did not survive the banned harness move.

The neighboring disciplines were also applied. Orbit-ensemble significance
is absent, so deduplication is inapplicable. The node-local evidence has a
red-producing leg for each finite clause it samples and expressly leaves the
divergent/TENDING quantifiers proof-borne; the pinned author's
`eq21_pinch` leg violates the evidence-tests-its-own-clauses discipline for
the reason above.

## L578 (e) Dependencies

At verdict filing I ran `git show main.collatz.g1:math/lemmas.md` without a
merge. The parent ref remained
`4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`; the snapshot
`tmp/live_ledger_L578_filing.md` has SHA-256
`9931272d8c4af3577a7313679fa3eb99a2b5f1023f03e1981856a6e8590979f4`.
A first stale-marker loop accidentally assigned zsh's special `path` variable
and thereby removed `git`/`rg` from that subshell's PATH; its output was
discarded. The corrected absolute-command scan printed `no-stale-mark` for
each consumed card.

- **L577** supplies the anchor form, pd cap criterion, and TENDING
  equivalence. It is batch-internal and was verified first with the
  `refutation-failed` verdict above, so its citation satisfies the batch
  ordering rule.
- **L521** supplies the LOCK/window ceiling. The live ledger records it as
  `proved` with numeric cell `1`, and its card has no stale marker. The
  endpoint-telescope derivation in (c) also independently recovers the exact
  certificate.
- **L134(iii)** supplies the span-local value-floor and distinct-odd packing
  estimates. Its live row is `proved` with numeric cell `1` and no stale
  marker.
- **L29(i)** supplies divergence-to-TENDING/distinctness on the charter
  \(C\)-orbit. Its live row is `proved` with numeric cell `1` and no stale
  marker. The map bridge is elementary and was checked: a shortcut-\(T\)
  orbit is the \(C\)-orbit with each odd branch's intermediate even value
  omitted; alternatively, repeat plus determinism directly gives eventual
  periodicity. Thus no unproved transport is hidden.
- **L63(ii)** is named only as the prefix-form ancestor of the actually used
  L134 span result; it is not consumed. Its live row in any event reads
  `proved` with numeric cell `1`.
- Open L527/L529 appear only as the H1/divergence target shells and
  well-defined terminology. Neither open conclusion is assumed.

Every mathematical premise therefore satisfies (e). The overall failure below
comes from the pinned evidence/card claim itself, not from a deficient imported
premise.

## L578 Verdict

**refuted-as-stated.** Clauses (a)–(f) survived independent re-derivation and
attack, but the full verification subject includes the card's auditable
evidence-coverage note. Its named S2 `eq21_pinch` leg is forced true by
`or True`, and the unmasked exact predicate is false at seed 145. This is the
canonical banned decorative-leg move and makes the full pinned package false
as stated. This verdict asserts no tier.

## L579 (a) Restatement

For a positive shortcut-\(T\) orbit, write each anchor as
\(x_{r_n}+1=2^{d_n}m_n\), with \(m_n\) odd, and let \(g_n\ge1\) be the
even gap following its maximal odd run.  Consecutive anchors satisfy
\[
 m_{n+1}2^{d_{n+1}+g_n}
 =3^{d_n}m_n+(2^{g_n}-1),
\]
and a hop type is \((m_{n+1},m_n,2^{g_n}-1)\).  The full pinned claim says:

- **(i)** For fixed positive \(\mu,\mu',c\), two distinct positive solutions
  of \(2^a\mu=3^b\mu'+c\) differ in both exponents, in the same direction,
  and obey
  \[
  |a_2-a_1|\,3^{v_3(\mu)+1}\ge
  2\,3^{\min(b_1,b_2)}.
  \]
  The valuation argument is unchanged when the carry sign is reversed.
- **(ii)** Every anchor hop has
  \(2^{d'+g}m'\ge3^d+1\); if \(2^g\le3^d\), it also has
  \(2^{d'+g}m'<3^d(m+1)\).  Hence a hop with
  \(g\le G\) and \(m,m'\le M\) lies between the two displayed
  \(L_3=\log_2 3\) depth bounds and strictly raises depth once
  \(d>(G+\log_2M)/(L_3-1)\).
- **(iii)** Put \(P=\lceil M/2\rceil^2G\) and
  \(D_0=(G+\log_2M)/(L_3-1)\).  A bounded-\((g,m)\) window of \(P+1\)
  hops starting above \(\max(D_0,G)\) must satisfy
  \[
  2\,3^{d_N-1}\le
  M\{L_3^{P+1}(d_N+2\log_2(M+1))+G\}.
  \]
  Its first violating depth \(d^*(G,M)\) is effective; the pinned upper
  certificates are \(17,28,261\) at \((1,9),(2,9),(3,27)\).
  With \(\alpha=\log_3(\log_2 3)\), only the fixed-\(M\) inventory has
  \(d^*=\alpha P+o(P)\).  The actual exclusion threshold is
  \(\max(D_0,G,d^*)\); no inventory-free asymptotic is claimed.
- **(iv)–(v)** A divergent orbit cannot have an infinite tail on which both
  gaps and mantissas stay bounded.  Equivalently, every infinite anchor
  tail has \(\limsup\max(g_n,m_n)=\infty\).  The card gives the precise
  bounded-window contrapositive and then an asymptotic first-depth/bank
  reading on inventories where \(d^*\) dominates.
- **(vi)** Over \(N\) hops,
  \[
  \log_2\frac{m_N}{m_0}
  =\sum_{n<N}(L_3d_n-d_{n+1}-g_n)+\sum_{n<N}\epsilon_n,
  \quad
  \epsilon_n=\log_2\!\left(1+
   \frac{2^{g_n}-1}{3^{d_n}m_n}\right).
  \]
  L379's strict upper bracket gives
  \(0<\epsilon_n<\log_2(1+1/x_{r_{n+1}})\); for distinct orbit values,
  \(\sum\epsilon_n<\log_2(N+1)\).  The claim expressly does **not**
  infer divergence of the accumulated deficit, does not exclude sparse
  bounded-type recurrences separated by excursions, and does not claim a
  tower kill.

The card additionally claims that its primary evidence checks the listed
finite legs with mutation controls and that its delivered independent keeper
reproduces a byte-identical JSON.  The FLOOR paragraph is only a gated roadmap
item: the pinned statement and proof retain the logarithmic error and import no
FLOOR consequence.  No deleted explicit-\(c\) asymptotic promise has
reappeared.

## L579 (b) Checklist

- **"almost all" quietly upgraded to "all"; — not found.** The universal
  window claim is proved per window; the tail claims are explicitly
  conditional on divergence.
- **induction that presupposes termination; — not found.** The induction in
  (iii) is a finite \(P+1\)-hop depth estimate.  Tail exclusion uses
  divergence-to-infinity, not a stopping-time induction.
- **probabilistic or averaging heuristics presented as proofs; — not
  applicable.** The proof is valuation, pigeonhole, and exact telescoping.
- **circular use of a statement equivalent to Collatz; — not found.** No
  nonexistence of divergent orbits is assumed.  L29(i) is used only after
  the claim expressly supposes a divergent orbit.
- **exceptional sets dropped from density arguments; — not applicable.** No
  density argument occurs.
- **2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers; — not found.** The valuation and order facts are
  applied to integer equations and actual anchor hops.
- **finite verification (~2^71) cited as more than base-case coverage; — not
  found in the mathematical proof.** The finite census is described as
  evidence; (i)–(vi)'s quantified content is proof-borne.  Separate
  reproducibility defects are recorded below.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit. — not applicable.** Parts (ii)–(vi) use consecutive hops of the
  actual anchor stream.
- **Model-class transport instead of entailment — not applicable.** No
  axiom-system extension or certificate class is classified.
- **Uniformity over an infinite family asserted from finitely many instances —
  failed in one consequence.** The main \(d^*\) asymptotic is correctly
  fenced to fixed \(M\), and the deleted inventory-free promise stays deleted.
  But (v) converts
  \(k=\lceil B/2\rceil\ge\sqrt{d/(\alpha G)}(1+o(1))\) into
  \(B\ge2\sqrt{d/(\alpha G)}(1+o(1))\) while expressly allowing fixed odd
  \(B\) and \(G\to\infty\).  Exactly \(B\ge2k-1\), not \(B\ge2k\); at fixed
  odd \(B\) the lost unit is not an \(o(1)\) relative error.  A variable-\(B\)
  rescue would require a uniform asymptotic not proved here.
- **Consequence sentences are claim surfaces — failed.** The constant-\(2\)
  inversion just described is not forced by the fixed-inventory asymptotic.
  Independently, the card's keeper-byte-match consequence is false.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  The window is consecutive, has \(P+1\) hops, and carries \(G,M,D_0\);
  the asymptotic says fixed \(M\), identifies when \(d^*\) dominates, gives
  the \(M=1\) counterinventory, and fences sparse recurrences out.
- **Reproducibility notes are claims — failed.** Both programs reran from the
  frozen bytes.  The primary printed 1,524 orbits and 28,343 hops, but also
  printed `N3_carry_plus_one: false` before `ALL CHECKS PASS`.  The delivered
  keeper printed its advertised 162 signed types, 26 recurrence pairs, 1,513
  seeds and 22,724 hops, but its fresh JSON was not byte-identical to the
  committed snapshot as promised: only `bounds.output` differed, because the
  committed file embeds another verifier-node path while the documented
  command records `/tmp/L579_verify_results.json`.
- **Verdict words spelled in full — passed.** The report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.** No
  phase-sensitive periodic bracket is used.  The independent threshold
  routines raise when their explicit search cap is exhausted.
- **A harness leg with no failing input is decoration — failed.** In the
  primary evidence, the alleged `N3_carry_plus_one` control is coded with
  the wrong polarity: it sets its flag when
  \(\gcd(m,m')\mid2^g+1\), rather than when that mutated divisibility fails.
  It therefore supplies no named red input and is not required before
  `ALL CHECKS PASS`.  The correct failing input is seed 23's first hop:
  \((m,m',g)=(3,3,4)\), so the gcd is \(3\), while
  \(2^g+1=17\equiv2\pmod3\).

## L579 (c) Weakest steps

1. **The same-type separation.**  Order the two solutions so
   \(a_2>a_1\), hence \(b_2>b_1\), and subtract:
   \[
   2^{a_1}\mu(2^{a_2-a_1}-1)
   =3^{b_1}\mu'(3^{b_2-b_1}-1).
   \]
   The last factor on the right is \(-1\bmod3\).  Thus
   \(v_3(\mu)+v_3(2^{\Delta a}-1)\ge b_1\).  If
   \(k=b_1-v_3(\mu)>0\), then
   \(\operatorname{ord}_{3^k}(2)=2\cdot3^{k-1}\) divides \(\Delta a\),
   giving exactly the claimed bound; if \(k\le0\), the bound follows from
   \(\Delta a\ge1\).  Subtraction removes \(c\), so its sign is irrelevant.
2. **The window collision.**  Above \(D_0\), (ii) makes all \(P+2\)
   window depths strictly increase.  There are \(P\) types but \(P+1\)
   hops, so two hops have the same \((m',m,2^g-1)\).  Applying (i) to
   \(a=d'+g,b=d\), using \(3^{v_3(m')}\le m'\le M\), and bounding the
   later landing depth by iterating
   \(d'<L_3d+\log_2(M+1)-1\), yields the displayed collision inequality.
   Once its exponential left side crosses the linear right side it stays
   crossed: tripling the left dominates one further linear increment.
   Taking base-3 logarithms gives
   \(d^*=\log_3(L_3)P+O(\log P)\) at fixed \(M\), hence the stated
   inventory-scoped main asymptotic.  This derivation does not supply
   uniformity in moving \(B\), nor does it erase the ceiling's \(-1\).
3. **The telescope bracket.**  Put
   \(y=3^dm\), \(c=2^g-1\), and
   \(x'=(y-1)/2^g\).  The hop identity is
   \(m'2^{d'+g}=ym^{-1}m(1+c/y)\), so logarithms telescope exactly.
   Moreover \(cx'<y\), giving
   \(1+c/y<1+1/x'\).  For \(N\) distinct positive next-anchor values,
   sorting gives \(x_{(k)}\ge k\), hence
   \[
   \prod_{n<N}(1+c_n/y_n)
   <\prod_{k=1}^{N}(1+1/k)=N+1.
   \]
   This proves the log-in-count bound and no stronger tail conclusion.

## L579 (d) Strongest attack

The strongest attack succeeded twice on the frozen reproducibility surface.
The exact primary rerun was:

```text
/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L579_bounded_recycling_exclusion/evidence/main.py \
.fractal/main.collatz.g1.verify_spine_pass/harness/runs/author_evidence/L579/results.json
```

Its output at `harness/runs/author_evidence/L579/stdout.txt` prints all
mathematical checks PASS and the advertised counts, but the JSON printed in
the same run contains `"N3_carry_plus_one": false`.  Frozen source lines
313–317 reveal the polarity error.  The disjoint leg below reconstructs the
genuine failing input at seed 23.

The delivered keeper was also rerun at its documented bounds.  It reproduced
all mathematical fields and printed finite PASS, but
`harness/runs/author_evidence/L579/keeper_cmp.txt` records
`CMP_COMMITTED_RESULTS=1`.  The sole exact diff is the output path described
in (b), so the promised byte identity is false even though the finite
mathematical data agree.

The node-local attack is `harness/l579_disjoint.py`.  Exact rerun:

```text
/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/harness/l579_disjoint.py \
--seed-limit 3000 --hop-cap 20000 --a-max 64 --b-max 40 \
--odd-max 33 --gap-max 6 --threshold-search-cap 1000 \
--output \
.fractal/main.collatz.g1.verify_spine_pass/harness/runs/disjoint/L579/results.json
```

The author advances \(T\) one step at a time, fixes \(b\) and recognizes a
power of two, and cross-multiplies the telescope.  This route jumps whole
anchor blocks, fixes \(a\) and recognizes a power of three, and multiplies
`Fraction`s, so the three relevant primitives are structurally disjoint.  It
printed 3,013 seeds, 46,885 hops, all twelve
\(2^N-1,2^N-3,2^N-5\) skeletons for
\(N=32,64,128,256\), the 17/28/261 certificates, and no finite-core
failure.  Every skeleton makes the reverse-carry mutation fail.  Other named
falsifiers include \(t=2\) for LTE-without-\(+1\), seed 1 for the hop and
telescope mutations, a signed type \((1,1,-1)\) for the stronger separation,
and seed 23 for the corrected N3 mutation.

The finite mathematical core therefore survived this route, but the full
pinned package did not: the evidence tree contains an inverted decorative
control and a false byte-match promise.  The ceiling-to-constant-\(2\)
inference is an additional unproved statement step.  Neither finding changes
L577(C)'s max entries or L577(D)'s hop form; the root tripwire did not fire.

## L579 (e) Dependencies

At verdict filing I ran `git show main.collatz.g1:math/lemmas.md` without a
merge.  The parent ref was
`4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`; the snapshot
`tmp/live_ledger_L579_filing.md` has SHA-256
`9931272d8c4af3577a7313679fa3eb99a2b5f1023f03e1981856a6e8590979f4`.

- **L379** supplies THEOREM U and its \(f\)-bracket.  Its live row is
  `proved` with numeric cell `1`, and its card has no `standing: stale`
  mark.
- **L29(i)** supplies divergence-to-infinity and pairwise distinctness.
  Its live row is `proved` with numeric cell `1`, and its card has no stale
  mark.  Passing from the charter-\(C\) orbit to the shortcut-\(T\) anchor
  subsequence only deletes the intermediate even value after each odd
  \(C\)-step, so both properties persist.
- **L578** is named only as the target of neighboring finite S7 instruments
  and as a member of the staged docket; no L578 conclusion is used to prove
  (i)–(vi), and it is absent from `depends_on`.  Under the report contract's
  premise-consumption reading, it is therefore not an (e) premise.  Under a
  conservative all-citations reading, its batch citation fails because L578
  received `refuted-as-stated` earlier in this report: the exact failure was
  its S2 `eq21_pinch` evidence leg, disabled by `or True`, with raw predicate
  false at seed 145 on window
  \([218,109,164,82,41,62]\).  L578's mathematical clauses (a)–(f), including
  the endpoint telescope/LOCK certificate that L579's S7 independently
  samples, survived; this does not silently substitute a passing L578 package.
- **L577** supplies shared vocabulary elsewhere in the docket and in a
  claim-local lead, but the pinned L579 statement and proof take the anchor
  identity directly from L379.  No L577(C)/(D) repair is implicated.
- The pinned FLOOR paragraph is a future roadmap condition, not a repair
  carried by the statement.  The live ledger now contains L683 as
  `proved`/`1`, but the frozen proof imports none of it and claims only the
  logarithmic error.  Open L427, L428, and L527 are scope or target labels,
  never premises.

Thus the actual mathematical premises satisfy (e).  The verdict below instead
falls on the pinned claim's own evidence and consequence surfaces; the dual
L578 reading is recorded because the batch rule was expressly commissioned.

## L579 Verdict

**refuted-as-stated.**  The finite core of (i)–(vi) survived the disjoint
attack, but the full pinned subject includes its evidence and reproducibility
notes.  Its N3 mutation control has the wrong polarity and supplies no failing
input, while the delivered keeper does not produce the promised byte-identical
JSON.  In addition, (v)'s fixed-odd-\(B\) constant-\(2\) inversion is not
entailed by the stated fixed-inventory asymptotic.  This verdict asserts no
tier.

## L580 (a) Restatement

On a divergent positive shortcut-\(T\) orbit, write consecutive anchors as
\[
x_r+1=2^dm,\qquad x_{r'}+1=2^{d'}m',
\]
with \(d,d'\ge1\), odd \(m,m'\), and intervening even gap
\(g=v_2(3^dm-1)\ge1\).  L379/L577(D) supply
\[
m'2^{d'+g}=3^dm+(2^g-1). \tag{U}
\]
The full pinned claim, conditional on the cited qualitative form of Evertse
1984, says:

- **(a) Bounded-endpoint hops.**  For every fixed \(M\), only finitely many
  consecutive-anchor hops have both mantissas at most \(M\).  For a fixed
  pair \((m,m')\), (U) is the four-term \(S\)-unit equation
  \[
  m3^d+2^g-m'2^{g+d'}-1=0
  \]
  with \(S=\{\infty,2,3\}\cup\{p:p\mid mm'\}\).  Every solution is
  nondegenerate, and the \(-1\) coordinate pins projective scale.  L29(i)
  then turns finitely many source states into finitely many orbit visits.
  Consequently, beyond a finite prefix low-bank anchors are isolated, high
  anchors have lower all-anchor density at least \(1/2\), no bounded-bank
  tail exists, and \(\limsup m_r=\infty\).
- **(b) Bounded-bank bridges.**  For fixed \(M,K\), only finitely many anchor
  pairs with endpoint mantissas at most \(M\) are separated by
  \(1\le W\le K\) hops.  With
  \[
  A_i=\sum_{j<i}(d_{j+1}+g_j),\qquad
  D_i=\sum_{j=i}^{W-1}d_j,
  \]
  iterating (U) gives
  \[
  m_W2^{A_W}
  =m_03^{D_0}+\sum_{i<W}(2^{g_i}-1)2^{A_i}3^{D_{i+1}}.
  \]
  Its expanded \(2W+2\)-term sum uses only endpoint mantissas.  Exactly two
  coordinates are odd; all remaining 2-adic valuations lie in one strict
  ladder, excluding every proper zero subsum.  Labeled projective ratios
  recover the full exponent word.  Hence recurrent visits to a fixed bank
  have consecutive return distance tending to infinity.
- **(c)–(d) Position and scope.**  L376 and L381 already treat named
  diagonal/off-fiber regions.  The new content is on-fiber and
  above-fence, but qualitative: there is no bound on the last exceptional
  visit or on its height, no scale-uniform cutoff, no \(m_r\to\infty\), no
  comparison with clearance, no all-anchor-to-pd transfer, and \(K\) stays
  fixed.  No H1 hypothesis is consumed.  An open ESS lead supplies a
  possible explicit *number* of exceptions but expressly does not locate
  them; it is not imported into this claim.
- **Citation and novelty notes.**  The Evertse import is by exact journal,
  pages, and Theorem 1/Corollary 1 locator; no frozen source copy is
  promised by the repaired card.  The novelty note claims only novelty of
  this assembly relative to its delivered sweep and expressly names the
  Rozier--Terracol conditional result, Kontorovich--Miller's measure-side
  Benford result, and Simons's cycle-side Baker application.

The card also says its finite evidence and delivered keeper reproduce
byte-identically.  Finally, because the mission makes every carried card
note part of the subject, it also carries two operational assertions: that
the primary-source lead page will arrive in a later merge and that L580 is
the pooled docket's fifth row.

## L580 (b) Checklist

- **"almost all" quietly upgraded to "all"; — not found.**  Both exclusions
  are proved for each hypothetical divergent orbit.  No generic-orbit
  statement is strengthened.
- **induction that presupposes termination; — not found.**  The only
  induction derives a fixed finite \(W\)-hop identity.  Orbit divergence is
  a stated hypothesis, not an inductive conclusion.
- **probabilistic or averaging heuristics presented as proofs; — not
  applicable.**  The density-\(1/2\) consequence is deterministic isolation
  on an index path.  Literature heuristics are not used.
- **circular use of a statement equivalent to Collatz; — not found.**
  Existence of a divergent orbit is assumed conditionally.  Nothing assumes
  that all orbits terminate or that divergent orbits do not exist.
- **exceptional sets dropped from density arguments; — not found.**  The
  finite prefix is retained and then harmlessly discarded in the lower
  asymptotic density.  The claim does not turn a finite count into an
  effective cutoff.
- **2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers; — not found.**  The parity and valuation ladder are
  applied to literal integer coordinates of actual anchor hops.
- **finite verification (~2^71) cited as more than base-case coverage; —
  not found.**  Evertse supplies the infinite finiteness step; computation
  checks only the algebraic assembly and its mutations.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit. — not applicable.**  All bridge words are consecutive actual
  anchor hops; no relaxed process supplies an orbit conclusion.
- **Model-class transport instead of entailment — not applicable.**  There
  is no axiom-extension classification.
- **Uniformity over an infinite family asserted from finitely many instances
  — not found.**  \(M,K\), the endpoint pair, place set, and coordinate count
  are fixed before Evertse is applied.  The statement loudly refuses a
  scale-uniform cutoff.  The open ESS count is coefficient-uniform but does
  not locate a finite prefix and is not a premise.
- **Consequence sentences are claim surfaces — failed on the carried
  card-note surface, not on the mathematical consequences.**  The isolation,
  density, no-tail, limsup, and return-distance consequences follow.  But
  the source note says the already-present
  `leads/evertse_primary_pass/_index.md` “arrives with the next scout
  merge”, and current standing calls L580 the docket's fifth row while the
  binding docket places it fourth.
- **Sequence quantifiers carry inventory bounds in the claim text —
  passed.**  The bank is bounded by fixed \(M\), bridges by fixed \(K\),
  endpoints are explicitly selected, and unbounded return distances remain
  untouched.
- **Reproducibility notes are claims — passed.**  The root author program
  reran with seven base checks and four mutation checks PASS over 2,069
  cases, 334,324 hops, 1,650,930 bridge windows, and 513 saturation members.
  Its fresh JSON is byte-identical to the frozen snapshot.  The documented
  keeper rerun against its specified pre-repair commit generated
  139/187/284 width-\(1/2/3\) chains and 610 projective tuples, reproduced
  its expected pre-repair source-carriage finding, and was also
  byte-identical.
- **Verdict words spelled in full — passed.**  This report writes
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.**  Neither
  proof nor evidence returns a numeric enclosure under an iteration cap.
  The orbit harvest raises if its explicit budget is exceeded.
- **A harness leg with no failing input is decoration — passed.**  The
  delivered and node-local legs name witnesses for reversed carry, omitted
  endpoint primes, dropped positive depth, a dropped ladder depth,
  permuted projective coordinates, and the \(x-1\) anchor mutation.
  For example, word \((1,1,1)\), mantissas \((1,1)\), has true equality
  \(4=3+1\) but fails the reversed-carry equality \(4=3-1\);
  \(2^{32}-1\) has \(v_2(x+1)=32\) but \(v_2(x-1)=1\).

## L580 (c) Weakest steps

1. **The external theorem and the four-term application.**  The fresh
   primary PDF confirms Evertse's Theorem 1: fixed number field, fixed finite
   \(S\) containing the infinite places, fixed positive coordinate count,
   and finitely many nondegenerate \((c,d,S)\)-admissible projective
   solutions for \(c>0,0\le d<1\).  An \(S\)-unit tuple is the
   \((1,0,S)\) case.  In the four-term equation every possible two-term zero
   subsum pairs opposite signs.  The cases are respectively excluded by
   odd/even parity, \(m3^d\ge3\),
   \(2^g=m'2^{g+d'}\Rightarrow1=m'2^{d'}\), and \(2^g>1\).
   A zero three-term subsum would force its complementary nonzero singleton
   to vanish.  Thus Evertse applies.  The last coordinate \(-1\) forces the
   projective multiplier to be \(1\), after which \(2^g\), \(m3^d\), and
   \(m'2^{g+d'}\) recover the exponent triple.
2. **Bridge nondegeneracy.**  Expanding the iterated identity gives positive
   coordinates \(P_i=2^{A_i}3^{D_{i+1}}\), negative coordinates
   \(-N_i=-2^{A_i+g_i}3^{D_{i+1}}\), the terminal coordinate, and the
   negative initial coordinate.  Only \(P_0\) and the initial coordinate
   are odd.  Every other coordinate has one of the distinct valuations
   \[
   g_0<A_1<A_1+g_1<\cdots<A_{W-1}+g_{W-1}<A_W,
   \]
   since \(A_{i+1}=A_i+g_i+d_{i+1}\) and \(d_{i+1}\ge1\).
   A subsum with one odd term is odd; one with none has a unique
   least-valuation term; one with both would have a nonempty zero
   complement with none.  This exhausts every proper subsum.
3. **Projective recovery and orbit counting.**  Coordinate labels matter,
   and their scale-free ratios give
   \[
   N_i/P_i=2^{g_i},\quad
   P_{i+1}/N_i=(2/3)^{d_{i+1}},
   \]
   while the two endpoint ratios give \(m_03^{d_0}\) and
   \(m_W2^{d_W}\).  Fixed endpoint mantissas therefore recover the entire
   word from the projective point.  A word and \(m_0\) fix
   \(2^{d_0}m_0-1\); L29(i)'s pairwise distinctness allows one visit.
   Finiteness for every fixed \(K\) then implies that consecutive low-bank
   return gaps tend to infinity: for each \(K\), only finitely many gaps
   are at most \(K\).

## L580 (d) Strongest attack

The strongest mathematical attack targeted the two places where an
incorrect S-unit proof usually hides: nondegeneracy and injectivity modulo
projective scaling.  It failed.  The official Evertse PDF was fetched
afresh from NUMDAM; `tmp/references/L580/fetch.txt` records 1,228,674 bytes
and SHA-256
`5b02e0e31c546f7f8c6c34071b2caa4d7137be24f16d11d483cdcc65377b2f6d`,
matching the pinned source lead.  The printed hypotheses and the proof's
place sets agree.  Exhaustive proper-subsum scans in both independent
computational routes found no degenerate tuple, and labeled-ratio recovery
found no collision.

The root author evidence was rerun exactly:

```text
/opt/homebrew/bin/timeout 900s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L580_bounded_bank_sunit_exclusion/evidence/main.py \
.fractal/main.collatz.g1.verify_spine_pass/harness/runs/author_evidence/L580/results.json
```

Printed output and the byte comparison are under
`harness/runs/author_evidence/L580/`.  The delivered independent keeper was
also rerun with all documented bounds against a fresh
`git archive a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`; its exact command is
`keeper_command.txt`.  Both comparisons printed
`CMP_COMMITTED_RESULTS=0`.

The node-local route is `harness/l580_disjoint.py`.  Exact rerun:

```text
/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/harness/l580_disjoint.py \
--source-m-max 127 --d-max 3 --g-max 3 --bridge-w-max 3 \
--saturation-hops 8 --output \
.fractal/main.collatz.g1.verify_spine_pass/harness/runs/disjoint/L580/results.json
```

The author harvests raw forward \(T\)-orbits; the delivered keeper chooses
an endpoint and solves backward.  This third route first exhausts bounded
exponent words and source mantissas, then solves (U) algebraically forward,
so its enumeration primitive is disjoint from both.  It uses direct full
subset scans and `Fraction` prime-power ratios rather than the author's
cross-products.  It printed 157,248 candidate source-word pairs, retained
351 integral odd chains, checked 649 hops, 1,000 proper-subsum instances,
1,000 place-support instances, and 351 labeled projective tuples with no
collision.  It also checked eight hops on every
\(2^N-1,2^N-3,2^N-5\) skeleton for
\(N=32,64,128,256\), with the \(x-1\) mutation failing at
\(2^{32}-1\).

The three novelty contacts were then fetched and probed independently;
hashes and exact excerpts are in
`harness/runs/attacks/L580/literature_contact_audit.txt`.  Their scopes
match the card: Rozier--Terracol's Rhin/Baker conclusion consumes
Conjecture 6.2, Simons uses Baker to bound fixed-cycle lengths, and
Kontorovich--Miller controls a Benford distributional quantity through the
irrationality type of \(\log_B2\).  This checks the named contacts against
the delivered sweep but does not independently prove that no fourth paper
exists.

The attack did succeed on the full card subject.  The frozen probe
`harness/runs/attacks/L580/card_surface_probe.txt` prints the source note
promising a future primary-pass lead and, immediately below it, the hash of
that lead already present in the same archive.  It also prints “fifth row”
beside the binding docket where L580 is row four.  Those are false,
non-timeless card notes.  The mathematical theorem, Evertse assembly,
ineffectivity fence, and named-contact scopes survived; the carried card
package did not.

## L580 (e) Dependencies

At verdict filing I ran `git show main.collatz.g1:math/lemmas.md` read-only.
The parent ref was
`4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`; the snapshot
`tmp/live_ledger_L580_filing.md` has SHA-256
`9931272d8c4af3577a7313679fa3eb99a2b5f1023f03e1981856a6e8590979f4`.

- **L379** supplies THEOREM U.  Its live row is `proved` with numeric cell
  `1` and no stale mark.
- **L577(D)** carries THEOREM U to the anchor stream.  Its live row still
  has numeric cell `0`, but L577 was verified first in this batch and
  received `refutation-failed`; no L577(C)-max or L577(D)-hop repair was
  found.
- **L29(i)** supplies divergence-to-infinity and pairwise distinctness.
  Its live row is `proved` with numeric cell `1` and no stale mark.
- **Evertse 1984** is a published imported theorem, not a ledger row.  Its
  exact locator and hypotheses were checked against the fresh official PDF;
  no proof of the publication was presumed from a corpus tier.
- **L376/L381** delimit already-covered regions in clause (c).  They are
  live `proved` rows with numeric cell `1`, but no conclusion from either is
  needed for (a) or (b).
- **L579** is a comparison target: L580(a) is said to strengthen L579(iv)
  by deleting its gap hypothesis.  It is absent from `depends_on`, and none
  of (i)–(vi) is used in the S-unit derivation.  Under the contract's
  actual-premise reading, L579 is not an (e) premise.  Under a conservative
  all-citations reading, the batch citation fails because L579 received
  `refuted-as-stated` earlier in this report.  Its mathematical bounded-tail
  fragment survived, but the full pinned package is not silently
  substituted.
- The open ESS-count lead is not consumed.  Even if later verified, a count
  of solutions would still not locate the last exceptional anchor, so it
  would not contradict clause (d)'s finite-prefix ineffectivity.

Thus the actual mathematical premises satisfy (e), while the commissioned
dual all-citations reading fails through L579.  The verdict below rests
instead on the false notes carried by L580's own frozen card.

## L580 Verdict

**refuted-as-stated.**  The mathematical bounded-hop and bounded-bridge
exclusions survived primary-source, proof, evidence, mutation, and
structurally disjoint attacks, and the card makes no effective finite-prefix
claim.  But the expressly audited full subject includes every carried card
note: one says an already-present lead will arrive in a later merge, and
another misidentifies this docket's fourth row as its fifth.  The frozen card
package is therefore false as stated.  This verdict asserts no tier.

## L428 (a) Restatement

Let \(x_r+1=2^{d_r}m_r\) at consecutive shortcut-\(T\) anchors, with
\(m_r\) odd, and let \(Q_r=D3(x_{e(r)})\) be the clearance at the first
even exit of the anchor's odd run.  The repaired claim says that H1 is
exactly
\[
  \forall V\ \exists R\ \forall\hbox{ pd anchors }r\ge R,\quad Q_r>V.
\]
This is clearance **tending** along pd anchors, not unbounded anchor depth
and not clearance along all anchors.  L577(E) supplies both directions.

The card separately records two schedule-model non-entailments.  For blocks
of depth \(i\) followed by a gap \(2i\), all anchor depths tend to infinity
and all anchors are pd, but \(Q_i=\max(0,3-i)\), so depth-zero pd exits recur
and H1 fails.  Conversely, alternating depth-\(i\) odd blocks with depth-1
even-indexed blocks, all with unit gaps, gives
\(Q_i=3i\) at deep anchors and \(Q_i=3i+1\) at shallow anchors.  Only the
deep anchors are eventually pd and their minimum pd depth is
\(\lceil3i/5\rceil\), so H1 holds while depth-1 all-anchors recur.  These
are abstract run/gap schedules only.  The card explicitly does not promote
them to positive integer \(T\)-orbits and leaves arithmetic realizability
open.

Per actual anchor hop, L379's identity is
\[
 m_{k+1}2^{d_{k+1}+v_k}
 =3^{d_k}m_k+(2^{v_k}-1). \tag{U}
\]
Because \(m_{k+1}\) is odd, taking \(v_2\) gives the displayed valuation
and coset condition on the card.  Reducing (U) modulo any common divisor
of \(m_k,m_{k+1}\) gives
\[
 \gcd(m_k,m_{k+1})\mid 2^{v_k}-1.
\]
Thus a frozen mantissa \(m\) requires \(2^{v_k}\ge m+1\), and \(v_k=1\)
forces consecutive mantissas to be coprime.  L378 is fenced to consecutive
deep points and is not misapplied to all anchors; L381's zero-carry-freedom
reading retains its explicit \(2E m_B\le X_f\) regime.

On cycles the shared ledger is the imported L379 identity
\(\sum v_i=W+X>(L_3-1)D\), with the all-deep consequence
\(\sum v_i>W+(L_3-\tfrac32)D\).  On a divergent orbit the named missing
object is still a rate law on the surviving face.  The only claimed
fragment is L579(iv): bounded gaps and a bounded mantissa bank cannot
persist on an infinite anchor tail; unbounded gaps, an unbounded bank, and
sparse nonconsecutive recurrence remain open.

The full pinned package also carries its card notes.  One note correctly
calls the pooled docket `(L577, L578, L579, L580, this row)`, while its
`Next` note calls the same pass `(L577, L578, L579, this row)`, omitting
L580.  It also lists and consumes L579 as the “FIRST FRAGMENT IN HAND.”

## L428 (b) Checklist

- **"almost all" quietly upgraded to "all"; — not found.**  The H1
  quantifier is eventually-every pd time, exactly as restated through
  L577(E).  The bounded-bank fragment is universal only under its stated
  bounded-tail hypotheses.
- **induction that presupposes termination; — not found.**  The schedule
  identities use explicit formulas, the hop and cofactor laws are local
  algebra, and the only tail step assumes divergence rather than deriving
  termination.
- **probabilistic or averaging heuristics presented as proofs; — not
  applicable.**  No probabilistic premise is used.  The large window census
  is evidence about the carry-price obstruction, not a proof of the open
  rate law.
- **circular use of a statement equivalent to Collatz; — not found.**  H1
  is reformulated conditionally on a positive orbit.  The card explicitly
  leaves the divergent-side rate law open and does not infer that divergent
  orbits do not exist.
- **exceptional sets dropped from density arguments; — not applicable.**
  There is no density proof on this row.
- **2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers; — not found.**  The coset and cofactor equations
  are literal integer consequences of (U).  The two schedules are loudly
  fenced away from integer-orbit realizability.
- **finite verification (~2^71) cited as more than base-case coverage; —
  not found.**  The infinite schedule formulas and algebraic identities
  have proofs; all finite runs are described as evidence or attacks.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit. — not found.**  The relaxed schedules prove only
  schedule-law non-entailment.  The card expressly refuses the actual-orbit
  inference, which remains open.
- **Model-class transport instead of entailment — passed.**  The two
  schedule models are used to show that the listed run/gap laws alone do
  not entail the discarded depth readings.  They are not used to classify
  or refute actual positive \(T\)-orbits, and the missing seed/mantissa
  data are stated.
- **Uniformity over an infinite family asserted from finitely many
  instances — not found.**  The schedule families are proved by the exact
  first-difference identities
  \(F(i,j+1)-F(i,j)=3-6j<0\) and
  \(S_{i+2}-S_i=-2i<0\), not extrapolated from 160 or 500 blocks.  The
  L579 fragment carries fixed \(G,M\) before its tail quantifier.
- **Consequence sentences are claim surfaces — failed.**  The mathematical
  equivalence, cofactor consequences, cycle inequalities, scope fences, and
  named missing object survived.  But the carried `Next` note contradicts
  Current standing by omitting L580 from the same pooled docket.
  Additionally, the “FIRST FRAGMENT IN HAND” is imported from a
  batch-internal package that received `refuted-as-stated`, so the pinned
  package fails its mandatory dependency check even though that particular
  mathematical fragment survived independent rederivation.
- **Sequence quantifiers carry inventory bounds in the claim text —
  passed.**  H1 uses the eventually-always quantifier on pd anchors; the
  schedule warnings name their model class; L579's fragment is only the
  fixed-\((G,M)\), consecutive-tail exclusion; the surviving sparse and
  unbounded inventories remain open.
- **Reproducibility notes are claims — passed for L428's own evidence.**
  Every docket-local `evidence/main.py` reran from frozen bytes.  The
  record-margin program printed all 17 checks PASS with 298 late
  zero-clearance blocks, 22,350 depth-zero pd times, and 150 recurring
  shallow forward anchors; its fresh JSON byte-matched.  The cofactor
  program printed all six checks true on 77,245 hops and both mutations
  firing.  The saturation run reproduced 100,001 family members and 18,650
  pd pairs, and byte-matched.  The large census reproduced 50,002 seeds,
  831,829 hops, 5,272,477 windows, 477,980 financed windows, and 25,073
  recurring-prime windows.  The root keeper also byte-matched.
- **Verdict words spelled in full — passed.**  This report writes
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.**  No
  phase-sensitive numeric enclosure proves a L428 statement.  Each bounded
  orbit program treats a hit on its explicit hop cap as failure rather than
  certified output.
- **A harness leg with no failing input is decoration — passed.**  Named
  falsifiers include block 3 for \(2i\mapsto2i-1\), block 3 at depth 2 for
  \(5a\mapsto4a\), block 2 for pd anchors \(\mapsto\) all anchors, the
  trivial-cycle word \((d,v,d',m,m')=(1,1,1,1,1)\) for reversing the carry
  sign, the \(23\mapsto5\) hop for replacing \(2^v-1\) by \(2^v+1\), the
  gap-two hop \((1,2,2,15,3)\) for extending gap-one coprimality, and
  \(2^{32}-1\) for \(v_2(x+1)\mapsto v_2(x-1)\).

The neighboring ensemble-deduplication and evidence-tests-own-clauses
disciplines were checked at their own homes; neither supplies an additional
checklist line or an unreported finding here.

## L428 (c) Weakest steps

1. **The equivalence-direction fences.**  L577(E), verified earlier in this
   batch, gives the exact equivalence between H1 and
   \(Q_r\to\infty\) along pd anchors.  Neither “anchor depths tend” nor
   “clearance tends along all anchors” can replace it.  For the backward
   schedule,
   \[
   r_i=\frac{3(i-1)i}{2},\qquad
   3(i+1)-2(r_{i+1}-e_i)=3-i,
   \]
   and each farther contribution is smaller by
   \(3-6j<0\); hence \(Q_i=\max(0,3-i)\).  For the alternating schedule,
   \[
   r_{2n-1}=n^2+n-2,\qquad r_{2n}=n^2+3n-2,
   \]
   giving \(Q_i=3i\) for odd \(i\), \(Q_i=3i+1\) for even \(i\), and
   consecutive deep scores differing by \(-2i\).  These are exact
   infinite-family derivations, but only in the abstract schedule model.
2. **Coset and freshness arithmetic.**  Since the left side of (U) has
   valuation \(d_{k+1}+v_k\), the valuation equation is exact; multiplying
   the resulting congruence by \(3^{-d_k}\) is legal because 3 is invertible
   modulo \(2^{d_{k+1}+v_k}\).  If
   \(s=\gcd(m_k,m_{k+1})\), reducing (U) modulo \(s\) yields
   \(s\mid2^{v_k}-1\).  If the mantissa freezes, then
   \(m\le2^{v_k}-1\); if \(v_k=1\), then \(s=1\).  No freshness statement
   survives outside these exact consequences, and L381's LOCK conclusion
   is used only under \(2E m_B\le X_f\).
3. **Cycle/divergence separation and the first fragment.**  On a cycle,
   L379 gives \(V:=\sum v_i=W+X>(L_3-1)D\).  If every depth is at least
   two, \(X>(L_3-\tfrac32)D\), whence
   \(V>W+(L_3-\tfrac32)D\).  Nothing transfers that closure to divergent
   orbits.  The surviving L579(iv) proof is narrower: if \(g_n\le G\) and
   \(m_n\le M\) on a divergent tail, then \(x_{r_n}\to\infty\) forces
   \(d_n\to\infty\); a sufficiently late \(P+1\)-hop window, with
   \(P=\lceil M/2\rceil^2G\), contradicts the independently checked finite
   window exclusion.  This establishes the bounded-corner fragment, not the
   named rate law.

## L428 (d) Strongest attack

The strongest mathematical attack tried to collapse the repaired equivalence
back to an anchor-depth statement or to promote the abstract schedules to
actual orbits.  It failed.  Direct symbolic derivation proves both schedule
envelopes, while the schedule records contain no seed, anchor values, or
mantissas and therefore cannot satisfy the arithmetic realizability
obligation by assertion.  The card carries exactly that fence.  A separate
bounded algebraic search solved (U) over
\[
1\le d,v,d'\le8,\qquad 1\le m\le511,\quad m\ {\rm odd},
\]
retaining 2,033 valid odd hops out of 131,072 candidates.  Every retained
hop had the claimed exact gap, next depth, coset, cofactor divisibility,
freezing price, and gap-one coprimality.

The frozen evidence was rerun locally.  Exact commands and printed output are
preserved under `harness/runs/author_evidence/L428/`; in particular:

```text
/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L428_shared_break_ledger/evidence/verify/main.py \
--blocks 160 --saturation-hops 8 --output /tmp/L428_verify_results.json

/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence/main.py

/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/evidence/main.py
```

The saturation and census commands, including every reconstructed bound, are
recorded verbatim in `saturation_command.txt` and
`window_census_command.txt` beside their printed output.  The root keeper,
record-margin, and saturation fresh JSON comparisons all printed
`CMP_COMMITTED_RESULTS=0`.

The node-local third route is `harness/l428_disjoint.py`.  Exact rerun:

```text
/opt/homebrew/bin/timeout 600s \
.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
.fractal/main.collatz.g1.verify_spine_pass/harness/l428_disjoint.py \
--blocks 500 --d-max 8 --g-max 8 --next-d-max 8 --m-max 511 \
--saturation-hops 8 --output \
.fractal/main.collatz.g1.verify_spine_pass/harness/runs/disjoint/L428/results.json
```

The author route expands schedules one time at a time and takes reverse
suffix maxima; the delivered keeper scans all later block triples.  This
third route uses closed anchor-time polynomials and exact first differences,
then generates hops by algebraically solving exponent/mantissa words rather
than harvesting raw orbits.  These primitives do not share either schedule
bug class.  It printed 499 backward blocks, 498 forward blocks, the 2,033
hops just described, all twelve standing
\(2^N-1,2^N-3,2^N-5\) skeletons for
\(N=32,64,128,256\), eight named failing inputs, and zero failures.

The attack nevertheless succeeded on the full pinned package.
`harness/runs/attacks/L428/card_surface_probe.txt` prints and hashes the
exact frozen lines.  First, L428 consumes L579, which received
`refuted-as-stated` earlier in the binding batch; the batch law forbids
substituting its surviving mathematical fragment for a passing package.
Second, the card's two pooled-docket notes disagree about whether L580 is in
the pass.  Neither defect weakens the separately rederived clearance
equivalence, cofactor law, schedule separation, cycle ledger, or bounded-tail
fragment, but each defeats the commissioned full-subject audit.

## L428 (e) Dependencies

At verdict filing I ran `git show main.collatz.g1:math/lemmas.md` read-only.
The parent ref was
`4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`; the snapshot
`tmp/live_ledger_L428_filing.md` has SHA-256
`9931272d8c4af3577a7313679fa3eb99a2b5f1023f03e1981856a6e8590979f4`.

- **L379** supplies THEOREM U and the cycle ledger.  Its live row is
  `proved` with numeric cell `1` and no stale mark.
- **L381** supplies the general cofactor statement and fenced LOCK reading.
  Its live row is `proved` with numeric cell `1` and no stale mark.
- **L378** supplies only the negative scope boundary that consecutive deep
  points cannot freeze a mantissa.  Its live row is `proved` with numeric
  cell `1` and no stale mark; the card does not extend it to anchors.
- **L577(E)** supplies the full clearance-along-pd-anchors equivalence.  Its
  live row has numeric cell `0`, but it was verified first in this batch and
  received `refutation-failed`; no L577(C)-max or L577(D)-hop finding
  occurred.
- **L579(iv)** is consumed as the “FIRST FRAGMENT IN HAND,” and L579 is
  listed in `depends_on`.  Its live row has numeric cell `0` and no stale
  mark, but L579 received `refuted-as-stated` earlier in this report.  Under
  the explicit batch rule, this dependency fails (e).  The bounded-tail
  mathematical fragment survived the L579 audit and was rederived again
  here, but the grading law says a dependent proved to read only a surviving
  fragment remains invalidated until the dependent whole is reverified; a
  fragment is not silently promoted into a passing pinned package.
- **L527** identifies H1 and the open horn.  L428 imports its definition and
  kernel-backed vocabulary through the already-verified L577 equivalence; it
  does not consume L527's open kill as a theorem.  L427 is likewise an open
  territory label, not a premise.

Thus L379/L381/L378 and the batch-internal L577 leg satisfy (e), but the
explicit batch-internal L579 citation does not.  This is an audit failure
independent of the contradictory docket note.

## L428 Verdict

**refuted-as-stated.**  The repaired mathematical spine survived:
equivalence means clearance tending along pd anchors, the abstract schedules
claim only schedule-law non-entailment, the cofactor/LOCK fences are correct,
the cycle/divergence split is honest, and the named rate law remains open.
The full pinned package nevertheless fails because its consumed
batch-internal L579 package did not pass and because two carried notes give
contradictory rosters for the pooled docket.  This verdict asserts no tier.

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
undischarged docket rows.
