---
name: spine_potential/L315_reaching_one_iff_kills/leads/bare_spine_composition/evidence/verify/report
title: "Verification report: the compositions docket"
desc: |
  The compositions steward's report of record, adopted whole: docket
  components C1-C8 over this lead (C1-C4) and
  anchor_transport_inventory (C5-C8) at the frozen pin -- C4
  refuted-as-stated (the unqualified singleton-boundary consequence;
  Theorem 6 proper, R1, and the S-dominance addendum survived; the
  card repair is adjudicated on the owning lane's record); C1-C3 and
  C5-C8 refutation-failed on the mathematics, with (e) dependency
  records on C1/C3/C8 classified in grading_record.md beside this
  report.  Component verdicts only; no tier assertion.
tags: []
sources: []
created: 2026-08-01T01:52:47Z
updated: 2026-08-01T02:07:15Z
---

# Verification report: the compositions docket

The pinned docket is **refuted in part**.  The decisive mathematical error is
the unqualified C4 stopping consequence: on a tight cofinal ladder the
nonsingleton prefix `r_1=1`, with `E_1={5,6}`, forces every next fiber to be a
singleton and therefore determines the final fiber size.  This contradicts
the card's assertion that singleton prefixes are the exact finite decidable
boundary.  Theorem 6 proper, R1, and the S-dominance addendum survive; R1's
own `c<S'` criterion supplies the counterexample.  C1, C3, and C8 also fail
the report contract's live-dependency test at the filing state; C2 and
C5--C7 survived the attacks below.

## Header block

- **Verify vehicle:** `main.collatz.port.verify_compositions`, a sealed blind
  verify-profile leaf.
- **Branch:** `main.collatz.port.verify_compositions`.
- **Frozen branch and commit:** `main.collatz.port`,
  `30cb19ae82bde6635850e2bb28df26d5979295f3`.
- **Frozen archive root:** a sealed artifact directory populated only by
  `git archive` from the pinned commit; every audited path below is
  repo-relative inside that archive.
- **Audit subjects, read whole:** the pinned
  `math/spine_potential/L315_reaching_one_iff_kills/leads/bare_spine_composition/_index.md` and
  its entire `evidence/` tree; and the pinned
  `math/g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/_index.md` and
  its entire `evidence/` tree.
- **Pinned supporting proof/code read:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/_index.md`,
  its `evidence/main.py`, and the pinned pages
  `keyhole_shell_rendering/_index.md` and
  `keyhole_coordinate_intrinsics/_index.md` in the same leads tree.
- **Pinned definitional/cross-link pages read:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/_index.md`,
  `anchor_lift_budget/_index.md`, and `endpoint_height_reach/_index.md`, plus
  `routes/full_class_inventory_no_go/_index.md` and
  `routes/imprimitive_telescope/_index.md` under the same L568 tree.
- **Charter and dependency surfaces:** `wiki/nodes/verify.md` was read for the
  contract/checklist.  The live ledger was read, without merge, at the frozen
  branch head; the filing copy used by the audit has SHA-256
  `717e1120743fbad990b87c6a2f34840c352610188b0e4035e9c5f7426b0cab73`.
- **Author rerun substitution:** each L315 command was verbatim except that
  `--root` was set to the frozen archive root above, rather than to a working
  tree.  This is required by the sealed-artifact rule and changes no argument
  or parameter.  Author outputs have no evidentiary force unless rerun.
- **Verifier harness:** committed beside the steward's report of origin.
  Its README gives exact reruns.  The committed result files are
  `l315_result.json`, `l568_result.json`, and `mutation_result.json`; all
  decisions use integers or `Fraction`.

## Independence

The initial isolated PREPARE printed and recorded the following four facts.

1. The branch was committed-clean after its own seed commit `604faf75`, with
   no `MERGE_HEAD`, no conflict markers, and no merge commit in
   `main.collatz.port..HEAD`.
2. `git merge-base HEAD main.collatz.port` initially printed
   `30cb19ae82bde6635850e2bb28df26d5979295f3`, exactly the frozen artifact
   pin.
3. `git cat-file -e 30cb19ae82bde6635850e2bb28df26d5979295f3`
   resolved the pin.
4. The two card/evidence trees were extracted by scoped `git archive` from
   those committed bytes, never from a working-tree `math/` path.  The eight
   named cross-link pages were later extracted by the same mechanism.

The first subscription check found only two auto-wired parent rows (outbox 395
and public 396).  Both were removed before any feed read, and the resulting
subscription table was empty.

The merge base subsequently moved from that baseline to
`5133e766932454059e913dd76004bdd92559e595`.  Own probes establish the cause:
`5133e766` is this node's own commit, is an ancestor of both `HEAD` and
`main.collatz.port`, and is therefore outward integration of this node's work
by the parent.  No upstream history entered this branch: there is no merge
commit in `main.collatz.port..HEAD`, there is no `MERGE_HEAD`, and the complete
`30cb19ae..HEAD` list consists of this node's seed, PREPARE, and two docket
commits (`604faf75`, `e363ac43`, `5133e766`, `e3a2dd73`) plus the operator's
pause-window seed deployment `f8f4777f`.  The standing pre-adjudication term
therefore applies: the cause was recorded, the current base was re-recorded as
`5133e766932454059e913dd76004bdd92559e595`, and the blind audit proceeded
without a hold.  The frozen artifact remains the immutable earlier commit
`30cb19ae82bde6635850e2bb28df26d5979295f3`.

At the filing recheck, `git status --porcelain` printed only this node's own
report, memory note, and stamped plan pending the authorized COMMIT step; it
printed no foreign path.  The same recheck printed `no MERGE_HEAD`, no merge
commit in `main.collatz.port..HEAD`, current merge base `5133e766...`, and
`PIN_RESOLVES` at the frozen hash.  A fresh scoped `git archive` extraction of
both audit-subject trees contained 17 files (11 in the L315 lead and 6 in the
L568 lead), had the same relative-path set as the audit copy, and printed
`byte_mismatches []`.

The filing subscription table was header-only and hence empty; no subscription
was added.  Sealed-inbox metadata printed `0 unread (0 total)` and `[]` both at
EXECUTE start and at the filing recheck.  The inbox-arrival UUID census is
therefore **none**, and no inbox body or feed was opened.  Finally, the live
ledger was reread at filing time: L337, L601, L684--L689, L690, and L691 remain
`proved | 0`, so every component's part (e) standing is unchanged.  The fresh
ledger copy has the SHA-256 recorded in the Header block.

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
| Consequence sentences are claim surfaces | **Pass for C1.** Streaming exactness and failure to recognize the final plateau are separated; C4's distinct global stopping-boundary sentence is refuted by a boundary witness without changing C1's reconstruction. |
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
singletons are the exact finite stopping boundary, without fencing that
consequence to the theorem's `k>=3` inventory.  On greedy L(6), the shortcut
`S_next>=2^{A_J}` fails cofinally; the first four failures through three
million have the stated indices.

## C4 (b) checklist verdicts

| Audit-checklist item (verbatim) | Verdict for C4 |
|---|---|
| "almost all" quietly upgraded to "all" | **Refuted at the consequence sentence.** Theorem 6 covers `3<=k<=Q'`; R1 covers `k=Q'+1` but permits no-keeper boundary prefixes.  At `(3,1)->(4,3)`, `r_1=1` has `k=2=Q'+1`, `c=7>=S'=5`, and every extension is singleton.  Thus the unqualified exact-boundary conclusion does not follow and is false. |
| induction that presupposes termination | **Not applicable.** |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** |
| circular use of a statement equivalent to Collatz | **Not applicable.** |
| exceptional sets dropped from density arguments | **Not applicable.** |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Pass for the grid argument.** Lift variation is an exact congruence permutation. |
| finite verification (~2^71) cited as more than base-case coverage | **Pass for cofinal S-failure; fail is elsewhere.** Density/Dirichlet proves infinitude and the 3e6 claim is explicitly finite. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** |
| Uniformity over an infinite family asserted from finitely many instances | **Refuted for the stopping consequence; pass for the H-window.** The all-prefix boundary claim suppresses the `3<=k<=Q'` inventory.  The exact `k=2,Q'=1` witness is outside it. |
| Consequence sentences are claim surfaces | **Refuted-as-stated.** “the only finite stopping certificate is the trivial one `|E_J|=1`” is false: `r_1=1` has `|E_1|=2` but forces final size 1 for every continuation.  The preceding Theorem 6 display remains true in its stated range. |
| Sequence quantifiers carry inventory bounds in the claim text | **Refuted for the consequence.** The theorem fences `3<=k<=Q'`; its “only” sentence drops that fence and the docket explicitly records singletons as the exact decidable boundary. |
| Reproducibility notes are claims | **Pass.** The replacement harness reproduces Theorem 6 at sizes 3--6, exhausts the boundary witness modulo 16 and a lossy cross-check modulo 64, and the disjoint rational screen reproduces the first four S-dominance violations. |
| Verdict words spelled in full | **Pass in this report.** |
| Certified-bracket functions fail loudly | **Pass after independent closure.** The verifier enclosure asserts exact rational width; no capped uncertified bracket is returned. |
| A harness leg with no failing input is decoration | **Pass after replacement.** `theorem6_both_continuations` goes red when block `Q'-1` is changed to `Q'-2`; `k2_dropper_census` goes red when the canonical-wrap threshold is shifted by one lower modulus.  The withdrawn all-zero plateau is no longer a leg. |

## C4 (c) weakest steps

1. **Two-point wrap classification.**  If the current fiber is
   `{z_0,z_0+1}`, lifts of its left endpoint have canonical numerators
   `X_n=c+n2^{A_J}`.  Adding one to the seed adds `D'` before canonical
   reduction.  The two members retain one reading exactly when
   `X_n<2^{A'}-D'`; at or above that threshold the wrap separates them into
   singleton readings.  Hence the keeper-reading count is the number of grid
   points below `2^{A'}-D'`, and the remaining compatible residues give
   singleton readings.
2. **The theorem range versus its consequence.**  Under spread, the drop
   interval `[2^{A'}-D',2^{A'})` has width `D'>=2^{A_J}`.  If `Q'>=2`, its
   complement also has width at least `D'`, so every size-2 fiber has both a
   keeper and a dropper.  If `Q'=1`, however, the complement is `[0,S')`;
   R1's test `c<S'` may fail, in which case every continuation is singleton.
3. **S-dominance window.**  In (H), exact rational arithmetic places `K-12`
   in the 6-band, excludes the eleven intermediate indices, proves the
   A-gap 19, and turns (H) into `0<S_K<2^{A(K-12)}`.  Dirichlet supplies
   cofinally many such windows without an effective irrationality bound.

## C4 (d) strongest attack

**The strongest attack lands, but not by the earlier all-zero plateau.**
First solve the size-2 extension problem without the card's lift filter.  Put
`m=2^{A_J}`, `M=2^{A'}`, and let `{z_0,z_0+1}` be the current fiber.  Since
`D'` is odd, the lifts of `z_0` map bijectively to the grid

`X_n = c+n m`, `0<=n<M/m`, where `c=D'z_0 mod m`.

The adjacent seed has canonical numerator `X_n+D'` unless this reaches `M`.
Thus its reading agrees with the left member iff `X_n<M-D'`.  A point below
the threshold gives one size-2 reading; a point above it and the corresponding
right-member residue give two singleton readings.  This also closes the
planned lossy `k=2` gap: under spread the wrap interval has width `D'>=m`, and
when `Q'>=2` the nonwrap interval `(Q'-1)D'+S'` also has width at least `m`.
So every such lossy size-2 prefix has both outcomes.  Exact exhaustive checks
at `(3,1)->(6,4)` give six keeper readings and four singleton readings for
each of the three size-2 fibers.  On the live greedy-L(6) size-2 fiber
`{321295702319,321295702320}` at depth 2, the symbolic counts are
`31539467176460636612` keeper readings and
`10708041941916933240` singleton readings, with one witness of each checked
by (RF).  No lossy counterexample remains.

At `Q'=1`, however, the nonwrap interval is only `[0,S')`; this is exactly
R1.  Use the cofinal ladder

`(3,1), (4,3), (A,1) for every A>=5`.

It is admissible and (LC): after the first two rungs `D=2^A-3`, `Q=1`, and
`S=3`, so it is cofinal and every consecutive `Q`-sum is 2.  At depth 1 the
reading `r_1=1` has

`E_1(1)={5,6}`.

The next rung has `(M',D',Q',S')=(16,11,1,5)`, spread `8<=11`, and left
endpoint `z_0=5`.  Therefore `c=11*5 mod 8=7>=5=S'`: by R1 there is no
keeper.  Exhausting all compatible residues modulo 16 gives the four next
reading fibers

`2:{6}`, `4:{13}`, `7:{5}`, and `10:{14}`.

Every extension is already a singleton, and singleton fibers remain
singletons.  Hence the nonsingleton finite prefix `r_1=1` determines the
final fiber size (it is 1 for every infinite continuation).  It is a finite
stopping certificate even though `|E_1|=2`.  This directly contradicts both
the pinned sentence “the only finite stopping certificate is the trivial one
`|E_J|=1`” and the docket's “singletons the exact decidable boundary.”  The
counterexample is supplied by the boundary lemma rather than contradicting
it; Theorem 6 proper remains valid in its stated `3<=k<=Q'` range.

For clarity, the earlier all-zero exhibit `E_1(0)={0,1}` is withdrawn as an
attack: there `c=0<S'`, so both a keeper and a dropper exist and the permanent
all-zero plateau is not finitely recognizable.  The replacement harness does
not contain that decoration leg.

The remaining subclaims survived.  The verifier reconstructed keep/drop
witnesses for every realized `k=3,4,5,6`; found the large boundary keeper
`c=80338388389<S'`; and the exact-rational, structurally disjoint screen found
precisely the four claimed S-dominance violations.  Mutating either the
Theorem-6 drop block or the size-2 wrap threshold makes the harness fail.  No
orbit-ensemble statistic occurs.

## C4 (e) dependency check

C4's universal development cites the translate-run theorem (live L690,
tier 0) and therefore cannot pass (e) at the filing standing.  Live L691 is
also tier 0, but it is only an identification of the tight ladder, not a
premise: the counterexample proves admissibility, (LC), cofinality, the fiber,
and all four next extensions directly from integers.  Consequently the
refutation is independent of either row's current or post-promotion standing:
under both readings the pinned consequence is false.  L601/H1 is not consumed,
so no L601 dual reading is needed.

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
- **C4 — refuted-as-stated.** The unqualified “only ... `|E_J|=1`” / exact
  singleton-boundary consequence is false.  On the admissible cofinal tight
  ladder, reading `r_1=1` has `E_1={5,6}` and R1 gives
  `c=7>=S'=5`; exhaustive residue grouping proves every next fiber is a
  singleton, so this nonsingleton prefix determines final size 1.  Theorem 6
  proper, R1, and the S-dominance addendum survived; the earlier all-zero
  plateau attack is explicitly withdrawn in (d) and is not this refutation.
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
