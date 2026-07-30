# Pooled G0 fresh-context verification report

**Pre-adjudication L575 verdict: refuted-as-stated.** The repaired mathematical
fence in the canonical statement survived the attacks below, but the pinned
claim artifact still contains an audited statement-strength sentence asserting
the sufficient staircase value (150) as a necessary threshold. Exact arithmetic
gives the necessary lower threshold (139), and the (J=2) case attains the G2
inequality there. No tier motion is asserted here.

## Vehicle and frozen artifact

- Verify vehicle: `main.collatz.g0.verify_corner_pool3`.
- Verifier branch: `main.collatz.g0.verify_corner_pool3`.
- Author branch at freeze: `main.collatz.g0`.
- Pinned commit: `cc80536bce517002b68f5ef7319a0ccdbaa940da`.
- Frozen paths read, all from `git archive` at that pin:
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_index.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_proof.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_refutation.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/_index.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/util/gap_bound.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/util/independent_caps.py`
  - `math/lemmas.md`
  - `wiki/anatomy.md`
  - `wiki/approach_vetting.md`
  - `wiki/nodes/verify.md`
- Preserved verifier code: `harness/L575/main.py` and
  `harness/L575/statement_strength_attack.py`.

## Independence

The following are command outputs read, not inferred.

1. **Committed-clean/no-merge state before mission writes.**
   `git status --short --branch` printed

   ```text
   ## main.collatz.g0.verify_corner_pool3
   ?? .fractal/main.collatz.g0.verify_corner_pool3/
   ```

   Thus there was no tracked residue; the sole untracked path was this vehicle's
   own seed scaffold. There was no `MERGE_HEAD`.
   `git log --merges main.collatz.g0..HEAD` printed no rows. After mission
   writes, `git status` named only the permitted seed/report and `harness/`
   surfaces.

2. **Invariant base.** Both `git rev-parse HEAD` and
   `git merge-base HEAD main.collatz.g0` printed
   `cc80536bce517002b68f5ef7319a0ccdbaa940da`. This equals the first-iteration
   base recorded in the vehicle's isolation ledger.

3. **Resolving pin.** `git cat-file -t cc80536bce517002b68f5ef7319a0ccdbaa940da`
   printed `commit`. The deployed PREPARE profile also contained an older
   literal pin `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`; it resolves but
   predates the repaired L573/L574/L575 bytes. The discrepancy was disclosed
   outward before verification. The mission's pin above equals `HEAD` and the
   invariant merge-base, and it alone was judged.

4. **Committed-byte extraction.** The command

   ```sh
   git archive cc80536bce517002b68f5ef7319a0ccdbaa940da \
     math/g0_cycles/L575_corner_deviation_gap_fence \
     wiki/approach_vetting.md wiki/anatomy.md wiki/nodes/verify.md \
     math/lemmas.md | tar -x -C tmp/verify_pool3/frozen
   ```

   printed an inventory containing exactly the seven L575 files listed above
   plus the four named rule/ledger files. The extracted L575 SHA-256 digests
   began `5011c8c0` (`_index.md`), `b4dc318c` (`_proof.md`), `3d3bb92b`
   (`_refutation.md`), `12454025` (`evidence/_index.md`), `b09bf5f0`
   (`main.py`), `65605d91` (`gap_bound.py`), and `9c41af25`
   (`independent_caps.py`). No author working tree was read.

5. **Subscriptions and inbox.** `fractal radio subs` printed only its header, so
   the subscription table was empty. PREPARE had found two automatically wired
   parent subscriptions and removed them before any feed message was consumed.
   `fractal radio messages --json` printed
   `0 unread (0 total; --all shows everything)` followed by `[]`. No inbox UUID
   arrived and no inbox body was opened.

## L575 (a) Restatement

For a positive odd Syracuse orbit \[ x\_{i+1}=\\frac{3x_i+1}{2^{a_i}}, \\qquad
a_i=v_2(3x_i+1), \] let (s_1\<s_2\<\\cdots) be the positions with (a_i\\ge2).
The claim has three parts.

First, for every such odd orbit, (a_i=1) exactly at (x_i\\equiv3\\pmod4). If
(v_2(x+1)=k), then (k-1) one-letters occur before the next deviation.
Consequently [ s_1=v_2(n+1),\\qquad s\_{m+1}-s_m=v_2(x\_{s_m+1}+1). ] The carry
before the first deviation is (3^t-2^t), and after (m) deviations the orbit
element satisfies \[ x\_{s_m+1} < \\frac{3^{s_m}(n+2^m)}{2^{s_m+m}}, \\qquad
2^{s\_{m+1}-s_m}\\le x\_{s_m+1}+1. \]

Second, the distinct cell identity is conditional. For (\\Delta=2^A-3^K) and
positive odd (n), it asserts [ v_2(n\\Delta-3^K)=v_2(n+1) ] only under
(v_2(n+1)\<A). The size condition (n+1\<2^A) is advertised only as sufficient
for that fence, not equivalent to it.

Third, at the stated corner cell and under the L229 window (n\\le
X^*=17233559145553948757361) with (n+1\<2^{74}\<2^A), the claim obtains \[
s_1\\le74\\quad(\\text{in fact }73),\\qquad s_1\\le26\\Longrightarrow
s_2\\le114,\\qquad s_2\\le190, \] and (s_2\\ge150\\Longrightarrow s_1\\ge49).
The sparse-comb specialization then has (r\\le114), (h\\le138), and at most
(2397\\cdot137=328389) candidate-relevant parameter triples. More generally, a
proposed corner family is candidate-vacuous whenever it violates \[
2^{s\_{m+1}+m} \<3^{s_m}(X^*+2^m)+2^{s_m+m}. \] This is a candidate-word fence,
not a cycle exclusion by itself. The L574 depth-1 family is described as
candidate-vacuous using the exact (s_2\\ge139) threshold; the depth-2 corollary
is expressly not claimed fence-vacuous.

## L575 (b) Audit checklist

- **“Almost all” upgraded to “all”: survived.** The universal orbit and cell
  quantifiers have algebraic proofs. The finite sweeps are reported only at
  their executed scopes and are not used to promote sampled coverage to all.
- **Induction presupposing termination: not applicable.** The (v_2(x+1))
  induction decreases the finite integer (k) by one; it makes no assumption
  about eventual orbit termination.
- **Probabilistic or averaging heuristic presented as proof: not applicable.**
  The proof and harness use exact identities and integer comparisons.
- **Circular use of a Collatz-equivalent statement: not applicable.** No
  all-orbits-home or no-cycle conclusion is assumed.
- **Exceptional sets dropped from a density argument: survived.** There is no
  density argument. The cell sweep classifies both sides of the valuation fence;
  downstream L573 exception classes are not premises of the L575 fence.
- **2-adic conjugacy misuse: survived.** The only 2-adic step is a direct
  valuation calculation on integers. Twin-map prose is explicitly sign-blind
  context and is not used to exclude an integer orbit.
- **Finite verification cited beyond base-case coverage: survived for the
  mathematical theorem.** The universal statements are derived symbolically. The
  independent finite scopes are stated exactly below.
- **Relaxed or averaged convergence substituted for the orbit: not applicable.**
  Every simulated transition is the exact odd Syracuse map.
- **Model-class transport instead of entailment: not applicable.** No
  axiom-system or certificate-class extension is classified.
- **Infinite-family uniformity inferred from finitely many instances:
  survived.** Uniformity comes from the displayed valuation and carry
  inequalities; constants depend explicitly on (m,s_m,n), and the corner caps
  substitute the stated fixed ceiling (X^\*).
- **Consequence sentences are claim surfaces: refuted.** The canonical Markdown
  correctly distinguishes the exact threshold (139) from the uniform sufficient
  staircase (150), but the pinned reproducibility documentation at
  `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/util/gap_bound.py:24`
  still says Theorem G “needs” (s_2\\ge150). Exact arithmetic refutes that
  necessity sentence; part (d) gives the witness.
- **Sequence quantifiers carry inventory bounds: survived.** The orbit law is
  genuinely per-orbit; candidate consequences state the L229 window, and the
  depth-2 discussion retains its finite outer-box and candidate-relevance
  qualifications.
- **Reproducibility notes are claims: refuted.** The stale threshold sentence
  above is false. Separately, `evidence/util/independent_caps.py:167` checks the
  displayed strict element bound only after adding a whole denominator to its
  right side, so its printed “never fails” predicate is weaker than the sentence
  it purports to test. The frozen entry point nevertheless reproduced exactly 27
  `PASS` rows (15 in the first author leg and 12 in the second).
- **Verdict words spelled in full: survived in this report.** The verdict is
  `refuted-as-stated`, not an abbreviation.
- **Certified-bracket functions fail loudly: not applicable to a capped bracket
  routine.** No iterative bracket finder is used here. The relevant (139)
  boundary was checked directly at both certified endpoints with exact integers.
- **A harness leg with no failing input: survived for the verifier harness.**
  `python3 harness/L575/main.py --controls --repo-root .` printed five
  `CONTROL FLIPPED` lines: the false element bound at ((n,m,s,x)=(3,8,9,1)), the
  relaxed cell fence at ((1,3,7)), a corrupted window ceiling changing all cap
  outputs, the false tail threshold (144), and an invalid frozen pin. The
  originally proposed (X^\*+1) mutation changed no cap and was rejected as
  decorative rather than counted. `statement_strength_attack.py --controls`
  additionally shows that correcting (150) to (139) removes the successful
  attack.

## L575 (c) Weakest steps re-derived

1. **The repaired cell fence is exact.** Put (t=v_2(n+1)). In \[
   n\\Delta-3^K=n2^A-(n+1)3^K \] the two terms have valuations (A) and (t). If
   (t\<A), unequal valuations force the difference to have valuation (t). If
   (t>A), the difference instead has valuation (A); if (t=A), the two odd
   residuals cancel modulo (2), raising the valuation above (A). Thus the
   displayed identity holds exactly when (t\<A). The predecessor witness
   ((K,A,n)=(1,3,7)) has (\\Delta=5), (v_2(7\\Delta-3)=v_2(32)=5), and
   (v_2(8)=3=A), so the repaired strict fence excludes it.

2. **The run, carry, and element laws do not assume a cycle.** If (x=2^ku-1)
   with (u) odd and (k\\ge2), then ((3x+1)/2=3\\cdot2^{k-1}u-1), so the next
   letter is (1) and the valuation of successor-plus-one is (k-1). At (k=1), the
   current letter is at least (2). Summing the first (t) affine carries gives
   (3^t-2^t). At a cut (s=s_m), write the accumulated excess as (d\\ge m) and
   its prefixes as (d_j\\le d). Then \[ \\rho_s=\\sum\_{j\<s}3^{s-1-j}2^{j+d_j}
   \\le2^d(3^s-2^s), \] which yields \[ x\_{s+1}
   \\le\\frac{3^sn}{2^{s+d}}+\\frac{3^s-2^s}{2^s} \<\\frac{3^s(n+2^m)}{2^{s+m}}.
   \] Direct simulation checked 4,180 deterministic starts, 92,576 transitions,
   and the first eight deviation cuts without replacing this derivation.

3. **The numerical caps are integer floors.** The largest possible (s_2) for a
   fixed (t) is the largest integer satisfying \[ 2^{s_2+1}\\le3^t(X^\*+1)+2^t.
   \] Bit-length evaluation gives (114) at (t=26), (190) at (t=74), cap (148) at
   (t=48), and cap (150) at (t=49). For the (m=2) comb cut, the strict
   comparison is maximized at (r=114), changing from (h=137) at (r=113) to
   (h=138) at (r=114). The admissible ((t,r)) count is (2397), and
   (h=2,\\ldots,138) gives 137 choices. The tail inequality (1800,2^{74+r}\<3^r)
   has negative margin at (r=144) and positive margin at (r=145); after that its
   right/left ratio grows by (3/2).

## L575 (d) Strongest attack attempted

The attack on the repaired mathematical identity failed: its old witness lies
exactly on the excluded boundary (v_2(n+1)=A), and the proof above covers the
entire strict side. The independent implementation then exhaustively tested
491,520 triples with (1\\le K\\le12), (1\\le A\\le20), and odd (n\<4096):
442,380 were inside the fence and all satisfied the identity; 49,140 were
outside and all failed it. This sweep included negative (\\Delta) and zero
translated values, unlike the positive-cell-only author sweep.

The strongest statement-strength attack **succeeded**. The pinned source
sentence at `evidence/util/gap_bound.py:24` says that Theorem G needs
(s_2\\ge150). Let [ T_0=11235001691093021257301=\\lfloor T\\rfloor. ] The exact
first-term condition is (200T,2^s\<3^s). At (s=138), even the lower endpoint
fails: \[ 3^{138}-200T_0,2^{138}
=-86766734675758543140970492632954058928464630185289246245817978711. \] At
(s=139), even the upper endpoint succeeds: \[ 3^{139}-200(T_0+1),2^{139}
=522665139779368511413055656670148880438068857702513596900018115067. \] For
(J=2), this is the entire G2 sum, so (s_2=139) satisfies G2 while (s_2=138)
cannot. Therefore the exact necessary lower threshold is (139); (150) is only
the first value in the stronger uniform staircase. The attack is runnable as
`python3 harness/L575/statement_strength_attack.py --repo-root .`, and its
corrected-text control is
`python3 harness/L575/statement_strength_attack.py --controls --repo-root .`.
Because this mission expressly audits every “requires/needs” sentence under the
statement-strength rule, this false frozen sentence gives the
`refuted-as-stated` verdict even though the canonical frontmatter proposition
survived.

There is a second, non-counterexample evidence defect. The author predicate in
`independent_caps.py:167` rejects only [ x2^{s+m}\\ge3^s(n+2^m)+2^{s+m}, ]
whereas violation of the displayed strict bound begins already at
(x2^{s+m}\\ge3^s(n+2^m)). For the synthetic injected values
((n,s,m,x)=(3,3,1,9)), the exact sides are (144) and (135), but the author guard
compares (144) with (151) and does not fire. This does not refute the bound—the
analytic proof and the verifier's sharper predicate support it—but it refutes
the claimed coverage of that printed author check. The node-authoring
clause-evidence discipline therefore bites at this exact line. The
approach-vetting deduplication discipline is not triggered because no ensemble
statistic is used.

Disjointness is structural. The first author leg brute-forces small positive
cells and uses `Fraction`; the second uses fixed-length forward sweeps and
incremental loops for floors. The verifier instead uses local valuation
recursion on deterministic 80-bit orbit samples, classifies both sides of the
cell fence (including nonpositive (\\Delta)), computes caps by integer
bit-length, and proves tail persistence from its ratio. No author function,
module, or output is imported into the independent legs. The author entry point
is run only in the separately labeled reproducibility leg.

## L575 (e) Dependency check

The sanctioned live read was `git show main.collatz.g0:math/lemmas.md`, at
parent commit `60088d0498436095d52b8cc1d1f74a6635444441`. The bytes read had
SHA-256 `54497dcbf8a3a1ab11e4c1004d61146e45d61530891d9369ad312280330340c9`.

| Row  | Use in L575                                                             | Live tier | `standing: stale` |
| ---- | ----------------------------------------------------------------------- | --------: | ----------------- |
| L2   | Cycle/minimum-word framework; declared dependency                       |         2 | absent            |
| L45  | Drop identity underlying the run law                                    |         1 | absent            |
| L229 | Corner cell and window ceiling (X^\*), with its hypotheses retained     |         1 | absent            |
| L119 | Conservative direct reading of L229's forwarded C8 condition            |         1 | absent            |
| L183 | Conservative direct reading of L229's forwarded Theorem (21') condition |         1 | absent            |

Thus every external premise on which the repaired mathematical proposition rides
passes part (e). L369 is explanatory bridge context only and was live at tier 1.
L5 and the open L526 door are motivation/target context, not premises. L573 and
L574 were live at tier 0 and occur only as identification targets for the
fence's downstream consequences; they were used at candidate standing and did
not support the proof. Conversely, those later docket rows propose to consume
L575. This report's `refuted-as-stated` finding therefore informs their later
audits but cannot support them; the commissioner decides the repair and batch
grading order.
