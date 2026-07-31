# Adversarial verification of the compositions docket

The pinned docket is **refuted in part**.  The decisive mathematical error is
in C4: a tight cofinal ladder gives a non-singleton finite stopping
certificate, contradicting the card's assertion that singleton prefixes are
the exact decidable boundary.  C1, C3, and C8 also fail the report contract's
live-dependency test at the filing state; C2 and C5--C7 survived the attacks
below.

## Header block

- **Verify vehicle:** `main.collatz.port.verify_compositions`, a sealed blind
  verify-profile leaf.
- **Branch:** `main.collatz.port.verify_compositions`.
- **Frozen branch and commit:** `main.collatz.port`,
  `30cb19ae82bde6635850e2bb28df26d5979295f3`.
- **Frozen archive root:**
  `.fractal/main.collatz.port.verify_compositions/tmp/artifact`, populated only
  by `git archive` from the pinned commit.
- **Audit subjects, read whole:**
  `.fractal/main.collatz.port.verify_compositions/tmp/artifact/math/spine_potential/L315_reaching_one_iff_kills/leads/bare_spine_composition/_index.md`
  and its entire `evidence/` tree; and
  `.fractal/main.collatz.port.verify_compositions/tmp/artifact/math/g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/_index.md`
  and its entire `evidence/` tree.
- **Pinned supporting proof/code read:**
  `.fractal/main.collatz.port.verify_compositions/tmp/artifact/math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/_index.md`,
  its `evidence/main.py`, and the pinned pages
  `keyhole_shell_rendering/_index.md` and
  `keyhole_coordinate_intrinsics/_index.md` in the same leads tree.
- **Pinned definitional/cross-link pages read:**
  `.fractal/main.collatz.port.verify_compositions/tmp/artifact/math/g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/_index.md`,
  `anchor_lift_budget/_index.md`, and `endpoint_height_reach/_index.md`, plus
  `routes/full_class_inventory_no_go/_index.md` and
  `routes/imprimitive_telescope/_index.md` under the same L568 tree.
- **Charter and dependency surfaces:** `wiki/nodes/verify.md` was read for the
  contract/checklist.  The live ledger was read, without merge, by
  `git show main.collatz.port:math/lemmas.md`; the filing copy used by the
  audit is `.fractal/main.collatz.port.verify_compositions/tmp/ledger_live.md`
  (SHA-256
  `7edcc05ee975f1289db3836f8c0220820d327f09e6b876e618a325fc30c2f780`).
- **Author rerun substitution:** each L315 command was verbatim except that
  `--root` was set to the frozen archive root above, rather than to a working
  tree.  This is required by the sealed-artifact rule and changes no argument
  or parameter.  Author outputs are in the card-named scratch directories and
  the node's `tmp/author_logs/`; they have no evidentiary force unless rerun.
- **Verifier harness:**
  `.fractal/main.collatz.port.verify_compositions/report/harness/`.
  Its README gives exact reruns.  The committed result files are
  `l315_result.json`, `l568_result.json`, and `mutation_result.json`; all
  decisions use integers or `Fraction`.

## Independence

The first PREPARE printed and recorded the following four facts.

1. The branch was committed-clean after its own seed commit `604faf75`, with
   no `MERGE_HEAD`, no conflict markers, and no merge commit in
   `main.collatz.port..HEAD`.
2. `git merge-base HEAD main.collatz.port` printed
   `30cb19ae82bde6635850e2bb28df26d5979295f3`, the initial and frozen
   merge-base.
3. `git cat-file -e 30cb19ae82bde6635850e2bb28df26d5979295f3`
   resolved the pin.
4. The two card/evidence trees were extracted by scoped `git archive` from
   that pin into the archive root above, never read from a working-tree
   `math/` path.  The eight named cross-link pages were later extracted by the
   same mechanism.

The first subscription check found two auto-wired parent rows (outbox 395,
public 396); both were removed **before any feed read**.  PLAN rechecked an
empty table.  No subscription was added.  The sealed inbox metadata listing at
EXECUTE start printed `0 unread (0 total)` and `[]`; inbox-arrival UUIDs:
**none**.  No inbox body or feed was opened.

The filing recheck printed only the three expected node-owned untracked
surfaces (`RECORD.md`, the stamped plan, and `report/`) pending the authorized
COMMIT step, and no foreign path.  It printed no `MERGE_HEAD`, no merge commit
in `main.collatz.port..HEAD`, an empty scoped diff against the parent, the
unchanged merge-base `30cb19ae82bde6635850e2bb28df26d5979295f3`, successful
pin resolution, and all 17 files in the two audit-subject card/evidence trees
byte-identical to the pin.  It also printed an empty subscription table and
sealed-inbox metadata `0 unread (0 total)` / `[]`; the filing inbox-arrival
UUID census is therefore **none**.

Verification order is C1, C2, C3, C4, then C5, C6, C7, C8.  Batch-internal
dependencies are assessed in that order; there is no citation cycle.

## C1 (a) restatement

For a cofinal admissible power-of-two ladder satisfying the maximal (LC)
bound, a finite reading prefix determines exactly the top residues obtained by
enumerating all canonical lifts at the top and retaining precisely those whose
successive reductions realize the lower readings.  A valid infinite reading
is exactly one having a compatible 2-adic thread.  Reductions become
injective, the positive finite level sizes stabilize, and the infinite fiber
is an interval of consecutive ordinary translates of size at most the least
lift count.

## C1 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C1 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass.** The proof is universal under stated cofinal/admissible/(LC) hypotheses; finite runs are separately scoped. |
| induction that presupposes termination | **Not applicable.** The finite induction is on rung depth and uses no orbit termination. |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** No probability or average enters. |
| circular use of a statement equivalent to Collatz | **Not applicable.** This is coordinate algebra only. |
| exceptional sets dropped from density arguments | **Not applicable.** No density argument occurs. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Pass.** The inverse-limit conclusion stays in `Z_2`; ordinary translates arise from bounded integer lift differences, not from shift transport. |
| finite verification (~2^71) cited as more than base-case coverage | **Pass.** The A=19 census corroborates but is not used for the universal proof. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** No relaxed dynamics occurs. |
| Model-class transport instead of entailment | **Not applicable.** No axiom-system extension is classified. |
| Uniformity over an infinite family asserted from finitely many instances | **Pass on content; dependency failure is in (e).** Constants are explicitly `min_j ell_j` and hypotheses are per ladder. |
| Consequence sentences are claim surfaces | **Pass for C1.** Streaming exactness and failure to recognize the final plateau are separated; the stronger stopping sentence is audited under C4 (the exhibited refutation there was withdrawn on audit). |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** The inventory is the public cofinal rung schema, with validity `E_J != empty` at every depth and (LC) at every pair. |
| Reproducibility notes are claims | **Pass.** Author runs printed 524288 residues, 108157 groups, zero mismatches, PASS-26/PASS-38; the independent harness reproduced the same exact partition. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** C1 has no certified numeric bracket. |
| A harness leg with no failing input is decoration | **Pass.** Inverting compatibility is killed; additionally `(3,1)->(8,5)` gives an actual reduction collision once (LC) fails. |

## C1 (c) weakest steps

1. **Finite exactness.** At one rung, every numerator with residue `r` is
   `r+tD`, `0<=t<ell(r)`, and odd `D` is invertible modulo `2^A`.  At the next
   rung, reduction modulo the lower power of two realizes all earlier readings
   iff it lies in the already exact lower set.  This proves (RF) by finite
   induction.
2. **Validity.** Nonempty finite levels with their reduction edges form a
   finitely branching tree.  König's lemma gives a compatible branch; because
   the heights are cofinal, compatible residues define one element of `Z_2`.
3. **Injectivity/run bound.** Two upper lifts with the same lower reduction
   differ by an integer `delta` with `|delta|<=ell-1<=Q`; maximal (LC) gives
   `|delta|<2^{A_J}`, hence `delta=0`.  Independently intersecting the
   one-rung integer intervals gives the consecutive-translate run and the
   least-lift bound.

## C1 (d) strongest attack

I attacked (LC), rather than sampling it only where true.  The verifier found
the non-(LC) pair `(3,1)->(8,5)`: `Q_lower+Q_upper=20 >= 8`, and top seeds 0
and 8 have the same two readings and the same reduction modulo 8.  Thus the
injectivity proof really needs its hypothesis.  On four unrelated small (LC)
ladders and the full A=19 transport prefix, direct grouping, the lift filter,
and the translate interval agreed exactly; no counterexample survived within
the theorem's mathematical hypotheses.

The evidence-tests-its-own-clauses discipline is satisfied for RF,
injectivity, size, and run shape by executable comparisons and mutations.  The
orbit-ensemble dedupe discipline is not applicable: no statistical orbit
sample is used.

## C1 (e) dependency check

The pinned proof explicitly imports the translate-run conclusion from the
rigidity lead's Lemma 1/Theorem 2.  The live ledger row L690 is `proved | 0`,
with no stale mark.  It is load-bearing for C1(4), not merely terminology.
Under the report contract, that tier-0 premise fails (e).  My direct
re-derivation above supports the mathematics but does not retroactively remove
the pinned artifact's load-bearing citation or promote L690.  Therefore C1
fails the live dependency check.

## C2 (a) restatement

Every valid reading fiber is either wholly finite-support or wholly
infinite-support.  Integer translates preserve being an ordinary integer; a
finite-support split would force a consecutive integer fiber to contain both
`-1` and `0`, but every admissible rung separates them because `r(0)=0` and
`r(-1)=S!=0`.  Hence the exceptional-reading census is empty.

## C2 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C2 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass.** Separation holds at every admissible rung. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Pass.** The exceptional set is defined and proved empty rather than omitted. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Pass.** Finite binary support is correctly identified with nonnegative ordinary integers inside `Z_2`. |
| finite verification (~2^71) cited as more than base-case coverage | **Pass.** The signed windows are corroboration only. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Pass on content.** The `S!=0` proof is uniform in every admissible rung. |
| Consequence sentences are claim surfaces | **Pass.** The no-consecutiveness remark was checked separately and yields the same separation. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** Valid fibers and the cofinal admissible (LC) spine are explicit. |
| Reproducibility notes are claims | **Pass.** Author wide census `[-64,64)` and independent exact support rows printed no mixed fiber. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** |
| A harness leg with no failing input is decoration | **Pass.** Forcing `r(-1)=0` or changing the lift boundary makes the checks fail. |

## C2 (c) weakest steps

1. A `Z_2` element has finite binary support iff it is a nonnegative integer;
   adding an ordinary integer preserves membership in `Z`.
2. If a consecutive integer run meets negative and nonnegative integers, it
   contains `-1,0`.
3. With `M=QD+S`, odd `D>1` gives `0<S<D`; directly,
   `Xhat(-1)=M-D` and hence `r(-1)=S`, while `r(0)=0`.

## C2 (d) strongest attack

I searched the entire A=19 finite partition, the author window `[-64,64)`,
and every rung row for a mixed-support fiber.  None appeared, and the algebraic
`-1/0` separator rules one out universally.  The attack on the neighboring
claim instead found the C4 stopping-boundary error; it does not affect this
support proof.

The evidence-tests-its-own-clauses rule is met for the separator and census.
There is no orbit-ensemble significance test to deduplicate.

## C2 (e) dependency check

Although the first proof invokes C1's translate run, the card immediately
supplies a second proof expressly requiring no consecutiveness: for fixed
integers `x<0<=y`, a sufficiently deep one-rung lift congruence has its unique
bounded representative `delta=y-x`, hence `y,-x<=Q`; direct canonical
numerators then give `r(y)=0` and `r(x)=S!=0`.  This uses only the one-rung
enumeration re-proved on the card, so C1/L690 is not a premise on which C2's
validity rides.  No other corpus claim is load-bearing.  C2 passes (e).

## C3 (a) restatement

Conditional on the named tape-fidelity rows and rigidity, the total reading
map partitions `Z_2`; replacing a seed quantifier by a valid-reading plus
all-fiber-members quantifier and replacing seed support by the fiber-constant
support predicate turns the four tape iff-components into `G0_L`, `DIV_L`,
`G1_L`, and `G2P_L`.  The tape bridge then yields the two displayed Collatz
equivalences.  Separately, exact band inequalities and irrational rotation
produce a cofinal all-scale lossy `Q=6` spine satisfying (LC) and spread, so no
unverified spine-existence hypothesis remains.  The `-6/-5` fiber proves that
the member quantifier cannot be collapsed to a representative.

## C3 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C3 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass on the conditional derivation.** The reading partition is total and the L(6) existence proof is cofinal. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** Irrational rotation/Dirichlet is a theorem, not a heuristic. |
| circular use of a statement equivalent to Collatz | **Pass.** The result is explicitly an equivalence/reindexing and claims no proof of any factor. |
| exceptional sets dropped from density arguments | **Pass.** C2's census is explicit, though its dependency standing fails. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Pass on logic.** The parity-vector bijection is used only to substitute quantified predicates, with positivity separately imposed. |
| finite verification (~2^71) cited as more than base-case coverage | **Pass.** L(6) infinitude is proved by exact band selection plus Dirichlet; finite scans are labeled. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Pass on shape.** Equations (9)--(10) establish literal entailment/substitution rather than syntactic analogy. |
| Uniformity over an infinite family asserted from finitely many instances | **Pass on content.** Q-spectrum constants depend on `Q0`, and finitely many small rungs are explicitly discarded for (LC). |
| Consequence sentences are claim surfaces | **Pass on the L(6)/Q-spectrum consequences.** The theorem's conditional status is stated repeatedly; the dependency failure is not hidden. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** Every `rho` is fenced by validity and every member is quantified; the `-6/-5` split makes this load-bearing. |
| Reproducibility notes are claims | **Pass.** All L315 author certificates and independent exact fibers/orbits reproduced. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable to the proof.** The verifier's rational-series enclosure asserts its width before use. |
| A harness leg with no failing input is decoration | **Pass.** Member-quantifier deletion is falsified by `-6/-5`; band endpoint, H1, and filter mutations fail. |

## C3 (c) weakest steps

1. Equation (9) is just quantification over the fibers of a total map; equation
   (10) needs C2.  Applying them to each tape formula preserves every binder,
   especially positivity in G0 and the absence of DIV* in G1.
2. For banded `K`, substituting `D=3^K-2^A` into `Q0 D<=2^A<(Q0+1)D`
   gives exactly (B), so `Q=Q0`.  Irrational rotation visits the nonempty band
   infinitely often; thinning by an A-gap gives cofinality, (LC), and spread.
3. Direct `T` iteration gives period words `1` for `-6` and `110` for `-5`;
   both satisfy DIV*, only the former H1.  Neither decision is pd-free-vacuous.

## C3 (d) strongest attack

I recomputed every orbit of `-6..-1`, both infinite fibers on twelve L(6)
rungs, the first L(6) rungs, the Q-spectrum witnesses, and the band logic.  The
six truth vector was exactly `(T,T),(F,T),(T,T),(T,T),(T,T),(T,T)`.  Removing
the member quantifier is therefore genuinely false.  I found no algebraic
counterexample to the conditional substitution or L(6) construction.

**Structurally disjoint L315 reproduction.**  The author used a greedy band
scan and shift-and-square/floating-collar screen.  I bracketed `ln 2` and
`ln(4/3)` by positive rational series (width below `2^-400`), propagated exact
rational log endpoints into a 300-bit interval scan, and confirmed every H hit
by a big-integer power comparison.  It found 89,243 band hits through
`K=3,000,000`, the same first twelve rungs, and exactly the four H hits.  These
routes cannot share a shift-and-square digit or floating-collar omission bug.

The evidence-tests-its-own-clauses rule is met for the member binder and spine
construction.  No ensemble statistic is used.

## C3 (e) dependency check

Live rows L601, L684--L689, and L690 are all `proved | 0`, with no stale mark.
They are explicitly load-bearing; C1 also fails earlier in this batch (C2's
independent separator passes).  Thus the current filing fails (e).

**Dual L601 reading required by the seed.**  Under the current adjudication,
L601 has one material whole-statement fidelity defect: the pd-free WordH1
vacuity convention is undisclosed on its card, while the equivalence is
semantically unbroken.  Hence no counterexample to the `-6/-5` witness or the
substitution follows, but current fidelity standing is insufficient.  Under
the post-repair reading, disclosure is repaired and the semantic derivation
above is unchanged; nevertheless L684--L690 must also be promoted or co-graded
before (e) can pass.  This report makes no tier assertion; the commissioning
chain classifies the post-repair batch state.

## C4 (a) restatement

At a spread junction, any prefix fiber of size `3<=k<=Q_next` has both a
continuation preserving `k` and one reducing it; at maximal size `Q_next+1`, a
keeper exists exactly when the least grid representative
`c=D_next z0 mod 2^{A_J}` lies below `S_next`.  The card then claims that
singletons are the exact finite stopping boundary.  On greedy L(6), the
shortcut `S_next>=2^{A_J}` fails cofinally; the first four failures through
three million have the stated indices.

## C4 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C4 |
|---|---|
| "almost all" quietly upgraded to "all" | **Coverage gap noted, not a demonstrated failure (audit-corrected).** Theorem 6 covers `k>=3` and R1 covers `k=Q'+1`; the lossy `k=2` dropper case of the consequence sentence is unproved on the card. The exhibited tight-ladder instance is R1's covered boundary case, and the claimed `k=2` counterexample was refuted on audit (see (d)). |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Not applicable.** |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Pass for the grid argument.** Lift variation is an exact congruence permutation. |
| finite verification (~2^71) cited as more than base-case coverage | **Pass for cofinal S-failure; fail is elsewhere.** Density/Dirichlet proves infinitude and the 3e6 claim is explicitly finite. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Pass for the H-window; the lossy `k=2` case of the stopping consequence is unproved on the card (coverage note; the exhibited counterexample was refuted on audit).** |
| Consequence sentences are claim surfaces | **Attacked separately; the attack failed on audit.** “the only finite stopping certificate is ... `|E_J|=1`” survives the exhibited counterexample (dropping extensions exist at every depth — see (d)); its proof coverage at lossy `k=2` is incomplete on the card. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass for Theorem 6's `3<=k<=Q`; the consequence drops that inventory fence.** |
| Reproducibility notes are claims | **Pass.** Author and disjoint screens reproduce the exact four first violations and boundary witness. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Pass after independent closure.** The verifier enclosure asserts exact rational width; no capped uncertified bracket is returned. |
| A harness leg with no failing input is decoration | **Fail on the verifier's own leg (audit finding).** The `nonsingleton_stopping_counterexample` leg checks plateau-permanence along the all-zeros reading only and passes whether or not the card's sentence holds; it is decoration for the certificate claim and needs replacement at re-pose. |

## C4 (c) weakest steps

1. For a left-endpoint translate interval `[0,k-1]`, upper lift index `i`
   changes the size to `min(k-1,ell'-1-i)+1`.  Spread makes every full block
   `i=0,...,Q'-1` meet the congruence grid; `i=0` keeps and `i=Q'-1` drops when
   `k>=3`.
2. At `k=Q'+1`, keeping forces `i=0` and `ell'=Q'+1`.  Grid values are
   `c+n2^{A_J}`, so the least is exactly `c`; intersection with `[0,S')` is
   nonempty iff `c<S'`.
3. In window (H), exact Fraction arithmetic puts `K-12` in the 6-band,
   excludes the eleven intermediates, proves the A-gap 19 without rescaling,
   and converts H directly to `0<S_K<2^{A(K-12)}`.

## C4 (d) strongest attack

**Attempted decisive counterexample — WITHDRAWN ON AUDIT.**  Take the
cofinal tight ladder

`(3,1), (4,3), (A,1) for every A>=5`.

Every rung is admissible and tight (`Q=1`), so maximal (LC) reads `2<2^A`.
At `J=1`, `D(3,1)=5`, `M=8`, and the zero-reading lift set is exactly
`E_1(0)={0,1}`.  The next conductor is `D(4,3)=11>=8`, so the junction also
satisfies the spread hypothesis.  At every admissible rung `r(0)=r(1)=0`;
therefore both residues survive forever.  Injectivity/cap 2 prevents a third
survivor, so every later zero-reading prefix and the infinite fiber are exactly
`{0,1}`.

**AUDIT correction.**  The permanence facts above are true — and are
recorded corpus content: the ladder is exactly the live ledger L691(iv)
optimum ladder `L*`, whose `{0,1}` whole-family collision the pinned card
itself cites (Question 3(i)/(iv)) — but they do not exhibit a finite
stopping certificate.  A certificate firing at a finite prefix must be
sound over EVERY valid extension of that prefix, and dropping extensions
exist at every depth: seed `2^{A_J}` extends the all-zero prefix through
rung `J` and gives `|E_{J+1}| = 1` (at `J=1`, seed 8 has readings `(0,8)`
and `E_2(0,8) = {8}`, confirmed by the card's (RF) filter and by brute
enumeration in the audit rerun).  No finite prefix certifies the plateau,
and the card's sentence — which itself separates plateau existence from
finite recognizability ("does not claim a finite observer can recognize
the final plateau") — survives this attack.  The harness leg
`nonsingleton_stopping_counterexample` (result pinned in
`harness/l315_result.json`) verifies plateau-permanence along the
all-zeros reading only and passes whether or not the card's sentence
holds; its recorded "conclusion" string is unsupported and the leg needs
replacement at re-pose.  What remains of the finding: Theorem 6's proof
covers `3<=k<=Q'` and lemma R1 covers `k=Q'+1`; the lossy `k=2<Q'+1`
dropper case is not spelled out on the card (on this tight ladder `k=2`
IS the R1 boundary case, covered).  The re-pose of this component's
strongest attack is the next iteration's.

The boundary keeper and S-dominance addendum themselves survived: the verifier
found `c=80338388389<S'`, the exact 38-digit keeper, and the four violation
indices.  On the evidence-tests-its-own-clauses discipline, the pinned card
carries no leg that exercises the lossy `k=2` case of the stopping
consequence (a coverage note for the owners); the verifier leg that claimed
to make it red was itself refuted on audit.  No orbit-ensemble statistic
occurs.

## C4 (e) dependency check

C4 uses the translate-run theorem (live L690, tier 0) and C1, which fails
the live-standing dependency check earlier in this batch.  The direct
counterexample this section previously cited was refuted on audit (see (d));
no refutation of C4's mathematics stands in this filing.  L601/H1 is not
consumed here, so no L601 dual reading is needed.

## C5 (a) restatement

For coprime consecutive conductors `D_p,D`, the Euclidean carriage equations
give a bijection between every integer `u` coprime to `D` and triples
`(y,r,lambda)` with `y` a unit modulo `D`, `0<=r<D_p`, and arbitrary integer
`lambda`; the inverse is `u=D_p y-D r-lambda D D_p`.  For licensed anchors,
oddness of `q3^beta` recovers `t=v_2(u)` and `sigma=sign(u)`.  In contrast,
the four-field record `(y,t,lambda,sigma)` forgets which label produced `u`:
at `(8,5)` the labels `(1,0)` and `(1,3)` collide on each sign sheet but
separate at `(19,12)`, at relative offsets 0 and 431.

## C5 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C5 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass.** The bijection proof covers every `u` with `gcd(u,D)=1`; the collision is stated at one exact junction. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Not applicable.** |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not applicable.** This is finite modular/Euclidean arithmetic. |
| finite verification (~2^71) cited as more than base-case coverage | **Pass.** Finite tests corroborate an algebraic universal inverse; no ladder-wide conclusion is inferred from the witness. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Pass.** The universal coordinate theorem states the coprimality hypotheses; the four-field failure is local. |
| Consequence sentences are claim surfaces | **Pass.** The “transport is a bijection” consequence is the identity on `u` with both unit filters and the budget filter explicit. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** Licensed labels, beta range, sign, offset, unit conditions, and budget are explicit. |
| Reproducibility notes are claims | **Pass.** Author 19360 cells and independent signed/256-bit round trips reproduced; both collision sheets matched. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** |
| A harness leg with no failing input is decoration | **Pass.** A sign error in the inverse and replacement of label 27 are planted and killed. |

## C5 (c) weakest steps

1. Given a triple, substituting `s=r+lambda D_p` gives the inverse formula.
   Conversely Euclidean `divmod(s,D_p)` is unique even for negative `s`, so
   the formulas round-trip on both sign sheets.
2. Modulo `D`, `u=D_p y`; coprimality of `D_p,D` identifies the unit domains.
   Injectivity then fixes `y`, and a difference of two canonical remainders of
   magnitude below `D_p` fixes `r,lambda`.
3. At `D=13,D_p=5`, `3^3=1 mod 13` gives source records
   `(8,0,0,+1)` and `(5,0,0,-1)`.  Direct inverses at `7153` give targets
   `2201/2203` and `4952/4950`; exact order certificates prove
   `ord_7153(2)=1705` and uniqueness of offset 431.

## C5 (d) strongest attack

Negative `u` is the dangerous case because Python/Euclidean floor conventions
could change `r` or `lambda`.  I round-tripped 4,636 independent cells,
including signed 256-bit values, and exhaustively inverted a finite codomain
box.  All signs and remainders recovered.  I then derived the collision only
from modular inverses and order divisors, without a coset walk or dlog table.
No counterexample was found.

The evidence-tests-its-own-clauses rule is met by inverse-sign and collision
mutations.  No orbit statistics occur.

## C5 (e) dependency check

The `zone_ii_statement` page supplies the displayed label-lattice definition;
I checked that definition is complete enough to reconstruct `Q_k` and every
field without using an unproved assertion.  L568 is only the identification
target/context, not a premise.  The bijection and witness are proved from the
card's formulas.  No live tier-0 claim is load-bearing for C5, so (e) passes.

## C6 (a) restatement

Any four-field collision forces two unsigned labels `w_1,w_2` to be congruent
modulo `D`; equality of the source `lambda` floors then forces
`2^t |w_1-w_2|<D D_p`.  Thus only finitely many offsets need inspection.  The
complete label census on the six recorded rungs has four congruent label pairs
and two sign-sheet obstructions at `(8,5)`, and no congruent pair or
obstruction from `(19,12)` through `(84,53)`.

## C6 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C6 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass.** Completeness is per recorded rung and per the proved offset bound. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Not applicable.** |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not applicable.** |
| finite verification (~2^71) cited as more than base-case coverage | **Pass.** “recorded ladder” is explicitly bounded at `(84,53)`; nothing beyond it is claimed. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Pass.** The decidability bound is universal; zero-obstruction claims are finite-rung only. |
| Consequence sentences are claim surfaces | **Pass.** “sufficient above base” is restricted to the recorded label inventory, and head-restriction follows because there are no deeper obstructions. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** `q in Q_k`, `0<=beta<K_k`, signs, offsets, and recorded rung range are explicit. |
| Reproducibility notes are claims | **Pass.** Both routes printed label counts `10/48/68/174/287/424`, congruent counts `4/0/...`, and collisions `2/0/...`. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** |
| A harness leg with no failing input is decoration | **Pass.** The exact base collision is a positive boundary input; the finite inequality stops the enumeration and corrupted labels fail. |

## C6 (c) weakest steps

1. Same `y` gives `u_1=u_2 mod D`; factoring the common sign and offset leaves
   `w_1=w_2 mod D`.
2. Since `s_1-s_2=(u_2-u_1)/D`, equal Euclidean floors modulo `D_p` imply
   `|s_1-s_2|<D_p`, hence the strict offset bound.  This makes enumeration
   complete rather than a scan cap.
3. The small-order criterion is genuinely sufficient: for
   `o=ord_D(3)<K`, the labels beta 0 and `o` share `y`; the displayed size
   inequality keeps both `s` values in the same first `D_p` floor block.

## C6 (d) strongest attack

I rebuilt `Q_k` from the pinned definition, grouped the labels directly by
`w mod D`, and enumerated only offsets licensed by the proved strict bound.
This label-side route found exactly four congruent pairs and two base
obstructions.  At every deeper rung it found no congruent pair at all, a
stronger separator than merely observing no target mismatch.  The claim
survived.

The author mutation set does not cover L568, but the independent collision
label mutation fails closed.  There is no statistical ensemble.

## C6 (e) dependency check

Only the quoted finite label-lattice definition is imported, and it was
reconstructed directly.  The inequality and census do not consume an external
corpus theorem.  No stale or sub-tier premise is load-bearing; (e) passes.

## C7 (a) restatement

If “offset” means the label exponent `t`, the four-field record is decidable
and, above the base rung of the recorded ladder, sufficient.  If it instead
means a canonical offset determined by `y`, the record reduces to
`(y,lambda,sigma)` and collisions recur: below the disclosed `2^40` anchor cap
there are 19, 16, and 114 obstructions at the first three decided rungs.  The
zero outputs at later rungs are explicitly vacuous because their conductors
exceed the cap.

## C7 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C7 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass.** The capped and vacuous scopes are stated. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Not applicable.** |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not applicable.** |
| finite verification (~2^71) cited as more than base-case coverage | **Pass.** `(46,29)` and above are called vacuous, not zero evidence. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Pass.** No general noncollision statement is made for the canonical reading. |
| Consequence sentences are claim surfaces | **Pass with scope note.** “undecidable on admitted ground” is a route-ground statement, not a theorem of absolute undecidability; the finite failure claim has exact witnesses. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** The `2^40` cap and three vacuous rungs are explicit. |
| Reproducibility notes are claims | **Pass.** Counts `19/16/114` and the named depth witness reproduced independently. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** |
| A harness leg with no failing input is decoration | **Pass.** Removing either anchor of the named `(5105,1,-1)` witness destroys the collision. |

## C7 (c) weakest steps

1. Under the label reading, common `t` cancels from the congruence and enables
   C6's finite bound; under the canonical reading, differing `t_1,t_2` remain
   inside `|w_1 2^{t_1}-w_2 2^{t_2}|`.
2. At `(19,12)`, direct CRT gives the shared source record
   `(5105,1,-1)` for `-3^5*139` and `-2^11*13`, but target residues
   `4740381,4740382`.
3. If `D>2^40`, every admitted nonzero anchor has magnitude below `D`; the
   particular capped collision mechanism cannot identify two residues, so the
   later census is vacuous rather than dispositive.

## C7 (d) strongest attack

I reran the capped census from direct `(y,lambda,sigma)` buckets and tried to
turn the three later zero rows into a claimed separator.  The conductor/cap
comparison blocks that inference exactly as the card says.  The named depth
collision and all three nonvacuous counts reproduced, so the dichotomy survived.

The evidence leg goes red on a changed count or target; no ensemble statistic
is involved.

## C7 (e) dependency check

The claim uses only the explicit coordinate and finite label definition, both
reconstructed in C5--C6.  Its statement about unavailable effective ground is
not used as a mathematical premise for the collision.  C5 and C6 pass earlier
in the batch, so (e) passes.

## C8 (a) restatement

For each signed licensed label, a lift budget bounds the number of forward
dyadic exponents that can be reached.  Union bounding the per-label exponent
interval gives at most
`|Lambda|(rho+ceil(log2(B+1))+1)` distinct offsets, with a one-sided forward
collar.  At `(19,12)` exact reach is
`176/211/386/962/1582/1705` for the six budgets, against cyclic Zone I 957 and
forward collar 549.  Combined with the external growing-lift witness, this is
the card's budget pincer; it then prices and distinguishes four proposed
hatches.

## C8 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C8 |
|---|---|
| "almost all" quietly upgraded to "all" | **Pass for the reach lemma; dependency failure below.** The union bound is worst-case per label. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** The reach counts and bound are exact. |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Not applicable.** |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not applicable.** |
| finite verification (~2^71) cited as more than base-case coverage | **Pass for measured rows.** Every period/rung measurement is named; scaling uses the recorded finite ladder only. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Pass for the symbolic lemma.** Dependence on `k`, `P_k`, `rho_k`, and `|Lambda|` is explicit. |
| Consequence sentences are claim surfaces | **Fail under (e).** The pincer and fourth-hatch pricing consume unverified external lead assertions; they are part of this docket component. |
| Sequence quantifiers carry inventory bounds in the claim text | **Pass.** The licensed label inventory and the one-sided `m>=0` collar are explicit. |
| Reproducibility notes are claims | **Pass.** All six reach counts, zone fences, lift bits, med/max, and scaling constants reproduced. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** `ceil(log2 n)` is exact bit length. |
| A harness leg with no failing input is decoration | **Pass.** Corrupting the B=0 count fails; direct residues occur on both sides of every budget boundary. |

## C8 (c) weakest steps

1. For positive anchor magnitude `w`, Euclidean carriage gives
   `|lambda|<=B` only while `w2^m` stays below a linear threshold of size
   `(B+1)DD_p`; the negative sheet has the analogous absolute-magnitude
   inequality.  In either case
   `m<=rho+log2(B+1)`, and counting nonnegative integers contributes `+1`.
2. A union over labels may collide, so multiplying by `|Lambda|` is an upper
   bound, never an equality.  Therefore constant-fraction coverage forces an
   exponential budget lower bound with the claimed parameter dependence.
3. The pincer needs a separate premise that lawful anchors escape every fixed
   lift budget; the reach lemma alone proves collar confinement, not existence
   of the escaping orbit-relevant family.

## C8 (d) strongest attack

**Structurally disjoint L568 reproduction.**  The author walks each coset and
uses table discrete logs.  I used CRT inverse equations, direct label-residue
buckets, and forward exponentiation from each label into residue sets; no dlog
table was built.  This independently reproduced 176/1705 at B=0, all five
other reaches, Zone I 957, collar 549, median/max lift bits 28/78, witness bits
21/29/53/22, and every recorded order by complete integer factorization plus
maximal-proper-divisor power checks.  An offset-table indexing bug cannot be
shared by these routes.

I also attacked the sign convention: the displayed exact threshold must read
`w` as the positive magnitude `q3^beta`; if read as a signed anchor it is
false for large negative `u`.  With the card's earlier explicit convention
`w=q3^beta` and separate `sigma`, the reach lemma survives.  The stronger
pincer, however, does not survive the dependency audit below.

The reach evidence tests its own clauses and mutations fail closed.  The
cross-link pincer does not have independent evidence in this docket.  No orbit
ensemble statistic is used.

## C8 (e) dependency check

The standalone reach lemma is self-contained.  The **docket component as
filed**, however, expressly includes the pincer, four hatches, and cross-links.
Its “unbudgeted is false” half consumes `anchor_lift_budget`, whose page in
turn consumes live L337 at `proved | 0` and says its adversarial pass is owed.
The fourth-hatch pricing points to `endpoint_height_reach`, which explicitly
uses the `orbit_selection_functional` local iff/phase lemma at tier 0.
`full_class_inventory_no_go` is also status open and imports the same growing
lift premise.  These are assertions, not merely definitions, and they are
load-bearing for the pincer/hatch consequences.  Thus C8 fails (e).  No L601
predicate is used.

## Verdicts

- **C1 — refutation-failed on the mathematics; the (e) dependency check
  fails at the live standing.** Mathematical reconstruction survived every
  attack.  The pinned proof consumes L690 at live tier 0 (load-bearing,
  disclosed on the card); recorded at (e) for the commissioning chain to
  classify — no promotion can be warranted at the live standing.  [Verdict
  wording corrected on audit: the pinned statement did not fall, so
  refuted-as-stated was the wrong word.]
- **C2 — refutation-failed.** The empty-census argument survived, including
  the card's independent no-consecutiveness proof, so C1/L690 is not
  load-bearing for this component.
- **C3 — refutation-failed on the mathematics; the (e) dependency check
  fails at the live standing.** The conditional substitution and L(6)
  construction survived, including under the post-repair semantic reading of
  L601; live L601, L684--L690 remain tier-0 load-bearing premises, carried
  in-statement on the pinned card.  Dual reading filed at (e); the
  commissioning chain classifies the live and post-repair/co-graded states.
  [Verdict wording corrected on audit: the pinned statement did not fall.]
- **C4 — verdict withdrawn on audit; re-pose pending.** The tight-ladder
  `E_1(0)={0,1}` exhibit shows a permanent plateau (recorded corpus content,
  live L691(iv)), not a finite stopping certificate: valid dropping
  extensions exist at every depth (audit correction in C4 (d)), so the
  claimed refutation does not stand.  The keeper criterion and the
  S-dominance addendum survived attack; the remaining open finding is the
  card's unproved lossy `k=2` coverage of the stopping consequence.  This
  component's verdict is not fileable until the re-posed attack lands.
- **C5 — refutation-failed.** The three-field bijection and four-field
  collision survived CRT, negative-floor, order, and mutation attacks.
- **C6 — refutation-failed.** The decidability bound and complete recorded
  label census survived independent label-side enumeration.
- **C7 — refutation-failed.** The reading dichotomy, capped counts, named
  depth collision, and explicit vacuity fences survived.
- **C8 — refutation-failed on the mathematics; the (e) dependency check
  fails at the live standing.** The reach lemma/counts survived; the
  docket's pincer and hatch cross-link consequences consume tier-0/open
  premises (named at (e)), recorded for the commissioning chain to
  classify.  [Verdict wording corrected on audit: the pinned statement did
  not fall.]
