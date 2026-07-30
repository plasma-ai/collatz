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

PENDING — next iteration.

## L579 (b) Checklist

PENDING — next iteration.

## L579 (c) Weakest steps

PENDING — next iteration.

## L579 (d) Strongest attack

PENDING — next iteration.

## L579 (e) Dependencies

PENDING — next iteration.

## L579 Verdict

PENDING — next iteration.

## L580 (a) Restatement

PENDING — next iteration.

## L580 (b) Checklist

PENDING — next iteration.

## L580 (c) Weakest steps

PENDING — next iteration.

## L580 (d) Strongest attack

PENDING — next iteration.

## L580 (e) Dependencies

PENDING — next iteration.

## L580 Verdict

PENDING — next iteration.

## L428 (a) Restatement

PENDING — next iteration.

## L428 (b) Checklist

PENDING — next iteration.

## L428 (c) Weakest steps

PENDING — next iteration.

## L428 (d) Strongest attack

PENDING — next iteration.

## L428 (e) Dependencies

PENDING — next iteration.

## L428 Verdict

PENDING — next iteration.

## Batch ordering

Binding order: L577, then L578, then L579, then L580, then L428. A
batch-internal citation is accepted only when the cited row has already
received `refutation-failed` in this report; no citation cycle is allowed.
This first lot verified L577 before L578. L577 received
`refutation-failed`; L578 received `refuted-as-stated`. Because L579 cites
L578, the next iteration must file the resulting batch-internal dependency
failure unless the commissioning chain supplies a separately adjudicated
repair; the mathematical subclauses that survived here are not silently
substituted for a passing pinned package. L579, L580, and L428 remain outside
this iteration's plan.
