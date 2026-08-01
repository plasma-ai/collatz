# Sealed verification report: six-lot frozen docket

- **Vehicle:** `main.collatz.g2p.verify_g2p_pool8` (isolated verify steward).
- **Commissioning branch:** `main.collatz.g2p`.
- **Frozen commit:** `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc`.
- **Committed-byte extraction:**
  `.fractal/main.collatz.g2p.verify_g2p_pool8/tmp/frozen_a2bc488a/`.
- **Lot 1 page read:**
  `math/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index.md`.
- **Lot 1 code tree read:**
  `math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/`
  (`_index.md`, `main.py`, `plateau_all_rungs.py`,
  `ceiling_exact_points.py`, `intercept_uniform.py`,
  `defect_tolerant.py`, and `output/_index.md`).
- **Lot 2 pages read:**
  `math/g2_divergence/L565_ks_mass_closing_composite/_index.md` and
  `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/_index.md`.
- **Lot 2 code tree read:**
  `math/g2_divergence/L565_ks_mass_closing_composite/evidence/` and
  `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/`
  (for this lot, `main.py`, `probe.py`, `replay_witness.py`,
  `FORMULATION.md`, `verdict.json`, `table.txt`, and
  `first_failure_replay.txt`).
- **Later frozen docket root not yet read or adjudicated:**
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/`.

All mathematical language below is tier-0 verifier language. This node makes no
ledger or tier change.

## Independence

- `git status --porcelain` at PREPARE printed only this verifier's own untracked
  seed directory; no project edit, `MERGE_HEAD`, conflict, or merge commit on
  `main.collatz.g2p..HEAD` was present.
- `git merge-base HEAD main.collatz.g2p` printed
  `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc`, identical to the first recorded
  merge-base and to the pin.
- `git cat-file -e a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc` resolved the pin.
- `git archive a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc` supplied the frozen
  extraction (64 files across the docket); no lot content came from a working
  tree.
- Two automatically wired subscriptions (the parent's `public` and `outbox`)
  were found and removed during PREPARE before any feed body was consumed.
  The first PLAN and this EXECUTE both printed an empty subscription table
  (`[]`). No subscription has been added.
- Inbox UUID log: no arrivals (0 unread, 0 total), hence no UUID and no
  KILL/STOP directive. The inbox remained sealed.
- Searches and listings were path-scoped. No unfiltered process listing was
  used.
- At the next PREPARE boundary, after lot 1 had been committed,
  `git status --porcelain` again printed nothing, `MERGE_HEAD` was absent, and
  `git log --merges main.collatz.g2p..HEAD` printed nothing. The merge-base was
  again the literal pin, the pin again resolved, subscriptions were empty, and
  the inbox contained no UUID. Lot 2 was read from the same archived pin; its
  author evidence was independently re-extracted with a path-limited
  `git archive` before rerun.

## Lot 1 (a) — restatement

Write \(\alpha=\log_2 3\), \(\beta=1/\alpha\), and let \(h/q<\alpha\) be
every supercritical continued-fraction convergent, with successive numerator
data \(h',h''\). The page makes the following quantified assertions.

1. The characteristic word \(W(n)=\lfloor(n+1)\beta\rfloor-
   \lfloor n\beta\rfloor\) and the periodic mid-cell word \(C\) disagree at
   0, agree at every index \(1\le n\le h+h'-2\), and disagree again at
   \(h+h'-1\), for every such rung. Only the extra minima over all phases are
   finite claims: they are asserted at exactly seven swept rungs.
2. With \(D=3^q-2^h\), the two-sided bound
   \((\log 2/2)2^h/q'<D<2^h/q'\) holds at every rung.
3. For \(N=h+h'-2\), \(M=q'(2^{h'-2}-2q)\), and
   \(B_{\rm safe}=\lfloor\log_2(M-1)\rfloor\), every rung with \(h'\ge8\)
   excludes the plateau word from a positive integral Collatz window at every
   value scale \(2^B\), \(0\le B\le B_{\rm safe}\). This is the claimed
   values-form dissolution of residual (R-a).
4. Put \(\Lambda=N+h''+h'-1\). Every length-\(\Lambda\) Collatz window whose
   whole value inventory is at most \(2^B\), \(B\le B_{\rm safe}\), is
   excluded if its parity word is a factor of any intercept word
   \(W_\gamma\). A stated entering-value conversion, three exact computed
   ceilings 67/490/24737, and the dissolution of (R-b) accompany this claim.
5. If a length-\(L\) word differs in at most \(d\) positions from a mechanical
   factor, the same exclusion follows from \(L\ge(d+1)\Lambda\), subject to
   the same value bound. The later deviation-rate and band-narrow sentences
   are consequences with their stated measured/conditional fences.
6. The page additionally asserts reproducibility: four evidence legs run in
   order, any failed leg makes the aggregate nonzero, and the third leg checks
   the exact entering points 67/490/24737.

## Lot 1 (a) — checklist

### Canonical modes

1. **"Almost all" upgraded to "all": no instance found.** Universal
   occurrence is attributed to the Sturmian recurrence theorem, not inferred
   from the 18 sampled intercept/rung pairs. The driver explicitly limits its
   own coverage.
2. **Induction presupposing termination: not applicable.** The only recursive
   constructions are finite continued-fraction certificates and finite word
   constructions.
3. **Probabilistic/averaging heuristic as proof: no instance found.** The
   random-orbit band lengths and twelve defect placements are labeled measured
   or sampled and do not carry the universal pigeonhole proof.
4. **Circular Collatz-equivalent premise: no instance found.** The exclusion
   uses the local chained-defect floor L261 rather than an all-orbits-home
   assertion.
5. **Exceptional sets dropped from density arguments: not applicable.** No
   density-to-universal step appears.
6. **2-adic conjugacy misuse: no instance found.** The 2-adically constructed
   realizers test only the finite value inequality; the proof does not infer an
   integer orbit theorem from a 2-adic shift theorem.
7. **Finite verification overreach: repaired successfully for the phase
   minima, but one evidence overreach remains.** The all-phase endpoints are
   now scoped to seven rungs and the 18 occurrence samples are not sold as the
   universal recurrence theorem. By contrast, the third leg is sold as a gate
   for three exact numerical ceilings although those constants are not
   exit-determining; see the mutation attack.
8. **Relaxed/averaged convergence substituted for the orbit: not applicable.**

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No formal
   axiom-system classification is made.
2. **Finite instances asserted uniformly: no new universal extrapolation
   found.** The fixed-phase universal statement rests on an identified
   initial-power theorem/floor identity; the all-phase result remains finite.
3. **Consequence sentences:** (R-a), (R-b), the defect fence, and the scope
   sentences were attacked separately. Their algebraic implications survived,
   except that the band-narrow consequence consumes tier-0 L320(c), and the
   exact-point reproducibility consequence fails its gate.
4. **Sequence inventory bounds:** the rung inventory is explicitly every
   supercritical convergent; the all-phase exception explicitly lists its
   seven-rung inventory; window-value hypotheses are present in C/U/U'. No
   hidden generic-rung promotion was found.
5. **Reproducibility notes:** **finding.** The evidence index says
   `intercept_uniform.py` checks the end-to-end points 67/490/24737. In the
   pinned code, lines 159–166 compute `b_max` but gate only `fires and
   b_max >= hp - 4`; no comparison with any of the three filed constants
   occurs. The preserved mutation makes all three values one smaller and the
   leg still prints `ALL PASS` and exits zero.
6. **Verdict words:** the lot verdict below is written once and in full.
7. **Certified-bracket failure:** no cap-return defect found. The only
   inexact arithmetic is a 140-digit Decimal evaluation guarded by a
   \(10^{-60}\) distance test; all load-bearing independent checks are integer
   exact.
8. **Harness leg with no failing input:** **finding in the author leg.** For
   the exact entering-point clause, 66/489/24736 is a concrete false input that
   should fail but does not. The verifier's independent leg has explicit
   next-bit failures and literal expected-point comparisons.

The two pointed-elsewhere disciplines were also applied at their home rules.
Merged-orbit deduplication is not applicable. The evidence-tests-its-own-clauses
rule fails for the three exact entering points, exactly as the mutation shows.

Author battery rerun from frozen committed bytes:

```sh
cd .fractal/main.collatz.g2p.verify_g2p_pool8/tmp/frozen_a2bc488a
python3 math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/main.py
```

The run printed the claimed plateau/all-phase checks and the independent exact
ceiling tables as passing. Its final aggregate result is recorded in the
execute record; the gate mutation demonstrates why an aggregate pass does not
repair the missing exact-point assertion.

Per-leg printed results (all commands are relative to the frozen archive root):

- `python3 math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/plateau_all_rungs.py math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/output`
  printed `ALL CHECKS PASSED (92 checks, 46.2s)`; the dispatcher printed
  `[PASS] plateau_all_rungs.py` (subprocess return 0). The seven exact phase
  minima and the C/D+ boundaries agreed.
- `python3 math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/ceiling_exact_points.py`
  printed matching third/fourth tables, including 37633/125758 and
  62888/302010; the dispatcher printed `[PASS] ceiling_exact_points.py`
  (subprocess return 0).
- `python3 math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/intercept_uniform.py`
  printed all occurrence/value rows, 67/490/24737, and `ALL PASS`; the
  dispatcher printed `[PASS] intercept_uniform.py` (subprocess return 0). The
  mutation audit refutes the claimed exact-point gate despite this agreement.
- `python3 math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/defect_tolerant.py`
  printed every sampled placement row passing and `ALL PASS`; the dispatcher
  printed `[PASS] defect_tolerant.py` (subprocess return 0). Its finite sampling
  agrees with, but does not purport to prove, the prose pigeonhole argument.
- The aggregate finally printed `all L583 legs passed` and returned 0.

## Lot 1 (a) — weakest steps

1. **Theorem C's uniform inequality.** Put
   \(\epsilon=\alpha-h/q\). Then
   \(D=2^h(2^{q\epsilon}-1)<2^h/q'\). Together with
   \(c_{\max}<q2^{h+1}\), every integer \(x<M\) satisfies
   \[
   Dx+c_{\max}<2^h(x/q'+2q)<2^{h+h'-2}=2^N.
   \]
   Taking \(x=2^B\le M-1\) gives the cell fire. The estimate
   \(B_{\rm safe}\ge h'-2\) follows from \(q<q'<h'\) and the elementary
   exponential margin for \(h'\ge8\). Exact integer boundary tests in the
   verifier harness found no off-by-one.
2. **Theorem U's occurrence transfer.** The plateau factor has length
   \(N\), and \(h'\le N<h''\). The stated Sturmian recurrence function
   places that factor inside every factor of length
   \(N+h''+h'-1=\Lambda\). Restricting the orbit to that occurrence and
   retaining the whole-window value bound invokes Theorem C. This is
   load-bearing and is routed through L346; L346 is tier 0 in the live ledger,
   so the step cannot satisfy this verification contract even though the
   classical recurrence formula itself was not contradicted.
3. **Corollary U'.** Removing the actual defect positions gives at most
   \(d+1\) clean runs of total length at least \(L-d\). If
   \(L\ge(d+1)\Lambda\), then
   \((L-d)/(d+1)>\Lambda-1\), hence some integral run has length at least
   \(\Lambda\). The U hypothesis passes to that subwindow. This derivation
   survived boundary cases \(d=0\) and equality in the length hypothesis.

## Lot 1 (a) — strongest attack

The strongest exhibited attack is a mutation audit of the post-repair
exact-point gate. It inserts `b_max -= 1` immediately after the pinned loop
that computes each entering ceiling. The resulting outputs are
66/489/24736 instead of the filed 67/490/24737. Nevertheless, the original
predicate `fires and b_max >= hp - 4` remains true at all three rungs, the leg
prints `ALL PASS`, and it exits zero. This is not a hypothetical code review:
the preserved harness executed the mutant and observed all three altered
lines plus return code zero.

The attack falsifies the evidence index's claim that this leg gates the filed
end-to-end points and violates the content-level evidence contract. An
independent reverse-word/Stern--Brocot leg separately recomputed the mathematical
values as 67/490/24737, so the finding is deliberately narrow: the constants
appear true, but the repaired whole page's asserted evidence gate is false.

## Lot 1 (a) — dependency check

The live parent-branch ledger was read at verdict filing with
`git show main.collatz.g2p:math/lemmas.md`.

- L261: tier 2, load-bearing in Theorems C/U; admissible.
- L363: tier 1, load-bearing for the rotation-constant budget; admissible.
- L441 and L362: tier 1; used for residual/scope identification rather than a
  new unverified premise.
- **L346: tier 0.** Its occurrence/recurrence package is explicitly
  load-bearing in Theorem U and appears in `depends_on`; this fails part (e).
- **L320: tier 0.** Clause (c) is explicitly consumed by the band-narrow
  consequence and appears in `depends_on`; that asserted consequence fails
  part (e). The page candidly says the consequence inherits tier-0 standing,
  but disclosure does not satisfy the verification threshold.

There is no batch-internal citation and no citation cycle. L683 is not consumed
by this lot, so its possible tier movement creates no dual-reading branch here.

## Lot 1 (a) — verdict

**Lot verdict: refuted-as-stated.** Two independently sufficient defects were
exhibited: the post-repair exact entering-point evidence is non-exit-determining,
and the proof consumes load-bearing tier-0 L346 (with a second tier-0 dependency
at the L320(c) consequence).

Per-asserted-result disposition:

- Lemma P fixed phase: survived the finite exact attacks; the seven-rung
  all-phase clause also matched the exhaustive author output.
- Lemma D+: survived exact inequality and endpoint attacks.
- Theorem C and the values-form (R-a) conclusion: survived the independent
  exact boundary attack.
- Theorem U and (R-b): no mathematical counterexample found, but the result
  fails the required dependency audit through tier-0 L346.
- Entering-value constants 67/490/24737: independently recomputed correctly;
  their claimed evidence gate fell under mutation.
- Corollary U': the pigeonhole derivation survived.
- Band-narrow door consequence: dependency-failed through tier-0 L320(c).
- Scope/sign-site sentences: no transport, almost-all, or tail/window scope
  contradiction found.
- Four-leg reproducibility surface: fell because the third leg passes a
  concrete falsification of the exact-point content.

## Lot 2 (b) — restatement

Fix a distinct-values positive (T)-orbit, a level (j), and a pinned
corridor/window convention. For each non-dipping beyond-threshold returned
window (W), let (c(W)) be its integer number of chained run segments and set

\[
C_j=\left\lfloor\frac{66j+100}{100}\right\rfloor.
\]

The claim and route give a priority partition: first take the windows in the
as-yet source-verified Lemma-ST scope; among all remaining windows call those
with (c(W)\le C_j) LOW and those with (c(W)>C_j) HIGH. The partition itself
is presented as definitional. The mathematical content is conditional: ST has
(O(j)) charge and eventual (O(2^j/j^3)) count; LOW has at most
((2L^*(j)-1)c(W)=O(j^2)) charge and eventual (O(2^j/j^4)) count; HIGH has
per-run factor (O(j)) and eventual weighted count
(sum_{W\in\mathrm{HIGH}_j}c(W)=O(2^j/j^3)). After multiplying by (2^{-j}),
each class is asserted to contribute (O(j^{-2})). Hypotheses (1), (3)--(5)
then route the same windows, provide the all-level tail, and dominate
(sum_j jR_j2^{-j}), which is cashed through L343(c) and L330(a).

The route also asserts the finite evidence that led to this partition. Under
two registered rounded gap-threshold proxies, the pre-ST-removal LOW/HIGH
counts at (j=10,12,14) are respectively

- proxy A: (8/38,16/0,86/17);
- proxy B: (5/38,10/0,70/17),

and the HIGH chain-weighted sums are (578,0,217) for both. A first witness is
((j,x,y,g,E,c)=(10,1029,1079,29,46,18)). These are explicitly finite proxy
facts, not an asymptotic count theorem. The surrounding split text further
asserts a threshold sliver between the displayed slopes for
\(\Theta_\epsilon\) and (g^*), including the sentence that
(1/1.5056439-1/1.50658=0.00041267) is exact, and it records that both the LOW
count and HIGH weighted count remain uncarried hypotheses. Both the claim-page
composition and route composition are labeled tier-0 candidate/author-recorded.

## Lot 2 (b) — checklist

### Canonical modes

1. **"Almost all" upgraded to "all": no instance found in the core split.**
   The partition is set-theoretic for every window once the ST subset and
   integer (c(W)) are fixed. The census assertions are explicitly limited to
   three levels and two proxies.
2. **Induction presupposing termination: not applicable.** No inductive orbit
   argument carries the composition. The author's finite search raises on its
   step or wall-clock cap rather than treating a capped prefix as complete.
3. **Probabilistic/averaging heuristic as proof: no instance found.** The
   (O(j^{-2})) calculation is conditional deterministic arithmetic. Sampled
   rate language later on the route is fenced as measured and is outside this
   lot's proof.
4. **Circular use of a Collatz-equivalent statement: no instance found.** The
   conclusion is conditional on three explicit count/charge hypotheses and a
   domination hypothesis; no eventual-termination premise is inserted.
5. **Exceptional sets dropped from density arguments: no instance found.** ST
   receives priority and its literal complement is split by complementary
   integer inequalities. The actual ST scope is still an instantiation debt,
   but no residual set remains after a subset is fixed.
6. **2-adic conjugacy misuse: not applicable.** The finite evidence directly
   enumerates integer Syracuse windows; no shift-space theorem is transported
   to integer orbits.
7. **Finite verification overreach: no asymptotic overreach found.** The page
   repeatedly says that the (j=10,12,14) census neither proves nor refutes an
   eventual count hypothesis. Calling the data the event that "forced" the
   bookkeeping split does not make it evidence for the hypotheses.
8. **Relaxed/averaged convergence substituted for an actual orbit: no instance
   found.** The convergence statement is a fixed-orbit conditional implication,
   and hypothesis (5) explicitly supplies the bridge to actual run mass.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No formal
   axiom extension or model-class classification occurs.
2. **Finite instances asserted uniformly: no instance found in the stated
   count bounds.** All three asymptotic caps are hypotheses. Their constants may
   depend on the fixed orbit and convention; no uniformity over an unstated
   orbit inventory is claimed.
3. **Consequence sentences: finding.** The finite census consequences and HIGH
   set coincidence survived the disjoint reproduction. The sliver sentence at
   route lines 69--70 does not: exact rational evaluation gives

   \[
   \frac1{1.5056439}-\frac1{1.50658}
   =\frac{468050000}{1134186493431}
   \ne \frac{41267}{10^8}=0.00041267.
   \]
   The decimal is a truncation, not the asserted exact value. The later claim
   that the LOW count is uncarried is correct and prevents a separate hidden
   theorem inference.
4. **Sequence inventory bounds: no global drift found.** The theorem fixes one
   orbit and convention and says "eventual" or "all sufficiently large" where
   required. The source-verified ST inventory is not presently pinned; this
   prevents an unconditional instantiation, but the page states that debt and
   hypothesis (4) carries routing.
5. **Reproducibility notes: survived.** A fresh pinned-byte rerun printed the
   filed (578,0,217) figures and witness. The reverse-graph verifier leg,
   which never walks exits forward, reproduced every returned-window total,
   proxy count, HIGH weight, and the witness.
6. **Verdict spelling:** the formal lot verdict below is written once and in
   full.
7. **Certified-bracket functions: not applicable.** No numerical enclosure is
   used here. Both author search guards fail loudly; the exact claim arithmetic
   uses integers/Fractions.
8. **Harness leg with no failing input: no such verifier leg.** Changing the
   filed HIGH weight (578) to (577) is rejected by the reverse census, and
   changing HIGH's strict `>` to `>=` overlaps LOW at the equality input
   ((j,c)=(50,34)). The author claim driver candidly omits the HIGH interface
   rather than passing a tautological check for it.

The two pointed-elsewhere disciplines were applied at their home rules.
Merged-orbit deduplication is not applicable: the census is an orbit-free
finite enumeration keyed by distinct exits, and the reverse leg checks exit
uniqueness. Evidence tests the filed finite census clauses, but the sliver's
exact-equality clause has no valid evidence leg and is false. The claim driver
tests only conditional arithmetic and accurately discloses that it does not
instantiate the HIGH weighted hypothesis.

Pinned author-leg reruns printed:

```text
DISPLAY-FAILS-AT-j; first witness (10,1029,1079,29,46,18)
A LOW/HIGH = 8/38, 16/0, 86/17
B LOW/HIGH = 5/38, 10/0, 70/17
HIGH weights = 578, 0, 217 under both proxies
ALL CHECKS PASS (15 checks) [conditional claim arithmetic]
```

## Lot 2 (b) — weakest steps

1. **The exact boundary and exhaustiveness.** For integer (c), Euclidean
   division gives

   \[
   c\le\left\lfloor(66j+100)/100\right\rfloor
   \iff 100c\le66j+100.
   \]
   Its negation is exactly (100c>66j+100). Thus, after taking any fixed ST
   subset first, LOW and HIGH are disjoint and cover its complement. Equality
   belongs only to LOW. The exact harness attacked boundary neighborhoods for
   every (1\le j\le100000) and rejected a non-strict HIGH mutation.
2. **The charge/count multiplication.** On LOW,
   (c(W)\le C_j=O(j)), while L343's distinct-orbit dwell cap gives an
   (O(j)) bound for each chained run, hence (O(j^2)) charge. On HIGH, summing
   the same (O(j)) factor over windows gives
   (O(j)\sum_W c(W)). Therefore the three normalized powers are exactly
   (j^{1-3},j^{2-4},j^{1-3}), all (j^{-2}). Summability and hypothesis (5)
   close the stated conditional implication. This rederivation does not prove
   either missing count hypothesis.
3. **Proxy evidence versus the eventual ST class.** The finite figures classify
   all qualifying proxy windows before ST removal. Removing any eventual ST
   subset can only delete members from LOW/HIGH; it cannot add a window or prove
   an asymptotic cap. The page says precisely this. The reverse enumeration
   confirms the pre-removal counts, including equality of the two HIGH sets.
   What remains weak is instantiation, not trichotomy: the source-level ST scope
   and exact (Theta_\epsilon) convention are still unpinned.

## Lot 2 (b) — strongest attack

The strongest direct falsification is the exact-slope attack on the audited
sliver consequence. `boundary_audit.py` treats both displayed finite decimals
as exact rationals, as the word "exact" requires. It prints

```text
exact_slope_gap=468050000/1134186493431
filed_decimal=41267/100000000
nonzero_error=525975582923/113418649343100000000
FILED EXACT-EQUALITY SENTENCE REFUTED
```

Thus the route's own asserted equality is false. This is small in magnitude but
not semantic: the text contrasts exact arithmetic with proxy/asymptotic
language, and consequence sentences are independently auditable claim surfaces.

The more load-bearing attack rebuilt the finite census in the opposite
direction. The pinned author code walks each odd exit forward. The verifier
instead builds a reverse adjacency graph on all relevant odd integers, begins
at each possible return in (B_j), and traverses predecessors until it reaches
an exit. The two methods share only the defining Syracuse map and cannot share
an omitted-exit or forward-stopping bug. It printed

```text
j=10 returned=103 A=(46, 8, 38, 578) B=(43, 5, 38, 578)
j=12 returned=251 A=(16, 16, 0, 0) B=(10, 10, 0, 0)
j=14 returned=1088 A=(103, 86, 17, 217) B=(87, 70, 17, 217)
witness(j=10)=(1029, 1079, 29, 46, 18)
INDEPENDENT REVERSE CENSUS PASS
```

That attack failed to break the split boundary, census, witness, proxy
agreement, or conditional (j^{-2}) arithmetic. It instead isolates the
failure to the sliver exactness assertion and to the dependency standing of
several surrounding route assertions.

Per-asserted-result dispositions:

- ST/LOW/HIGH set partition: survived exact boundary and exhaustiveness attack
  as an abstract priority partition.
- ST, LOW, and HIGH conditional (O(j^{-2})) contributions: survived the
  power-balance derivation; their count hypotheses remain assumptions.
- Cashing through L343(c)+L330(a): survived at the conditional strength stated.
- (j=10,12,14) proxy census, HIGH-set agreement, and first witness: survived
  both forward and reverse enumerations.
- Any asymptotic inference from that census: none is asserted.
- Source-pinned ST-class instantiation: remains an explicitly named debt, not a
  delivered theorem.
- Threshold-sliver exact decimal equality: fell to the rational countercheck.
- Sliver/source-composition assertions: fail the dependency test below.
- Correction that LOW and HIGH counts are both uncarried: survived and agrees
  with the live ledger.

## Lot 2 (b) — dependency check

The live parent ledger was read at filing time with
`git show main.collatz.g2p:math/lemmas.md`.

- L325, L330, and L343 are proved at tier 1 with no stale mark. L325 supplies
  the fixed-orbit setting, L343 supplies the distinct-orbit (O(j)) per-run cap
  and clause (c), and L330(a) supplies the run-mass cashing. These dependencies
  are admissible for the conditional claim-page composition.
- **L341 is tier 0.** The route substantively reads its window census,
  (Theta_\epsilon) threshold, capacity-crossing, and analytic source clauses.
- **L535 is tier 0.** The route reads its sharing object and D3 weld in the
  split rationale and posed-subproblem correction.
- **L536 is tier 0.** The sliver and defect analysis read its (h_\infty),
  wedge ceiling, and Lemma-ST source package.
- **L538 is tier 0.** The sliver reads its far-band threshold. These four
  source reads are load-bearing for the surrounding route assertions, so those
  asserted results fail contract part (e), notwithstanding their candid
  tier-0 labels. They are not needed for the abstract three-set tautology or
  for multiplication of the count/charge hypotheses once assumed.
- **L683 dual reading:** it stood at tier 1 at the freeze and stands at tier 2
  in the live ledger. The word FLOOR on this material is a target/terminology
  use; L683's universal theorem is not consumed to prove the conditional split.
  Under either ledger reading it is admissible and creates no failure.

There is no batch-internal citation and no citation cycle. The failure is from
external tier-0 route premises, not from lots (c) or (d), which remain
unadjudicated.

## Lot 2 (b) — verdict

**Lot verdict: refuted-as-stated.** The core conditional trichotomy and its
finite census survived strong independent attacks, but the lot includes a
false asserted exact slope equality and surrounding route results that consume
load-bearing tier-0 rows. The narrow mathematical repair is to replace the
decimal equality by an approximation (or the exact fraction above); promotion
of the source-composition assertions additionally waits on their dependencies.

## Lot 3 (c) — restatement

PENDING — not yet adjudicated.

## Lot 3 (c) — checklist

PENDING — not yet adjudicated.

## Lot 3 (c) — weakest steps

PENDING — not yet adjudicated.

## Lot 3 (c) — strongest attack

PENDING — not yet adjudicated.

## Lot 3 (c) — dependency check

PENDING — not yet adjudicated.

## Lot 3 (c) — verdict

PENDING — not yet adjudicated.

## Lot 4 (d) — restatement

PENDING — not yet adjudicated.

## Lot 4 (d) — checklist

PENDING — not yet adjudicated.

## Lot 4 (d) — weakest steps

PENDING — not yet adjudicated.

## Lot 4 (d) — strongest attack

PENDING — not yet adjudicated.

## Lot 4 (d) — dependency check

PENDING — not yet adjudicated.

## Lot 4 (d) — verdict

PENDING — not yet adjudicated.

## Lot 5 (e) — restatement

PENDING — not yet adjudicated.

## Lot 5 (e) — checklist

PENDING — not yet adjudicated.

## Lot 5 (e) — weakest steps

PENDING — not yet adjudicated.

## Lot 5 (e) — strongest attack

PENDING — not yet adjudicated.

## Lot 5 (e) — dependency check

PENDING — not yet adjudicated.

## Lot 5 (e) — verdict

PENDING — not yet adjudicated.

## Lot 6 (f) — restatement

PENDING — not yet adjudicated.

## Lot 6 (f) — checklist

PENDING — not yet adjudicated.

## Lot 6 (f) — weakest steps

PENDING — not yet adjudicated.

## Lot 6 (f) — strongest attack

PENDING — not yet adjudicated.

## Lot 6 (f) — dependency check

PENDING — not yet adjudicated.

## Lot 6 (f) — verdict

PENDING — not yet adjudicated.

## Harness index

- Structurally disjoint exact leg:
  `.fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_a/independent_exact.py`

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_a/independent_exact.py --max-h 2000000
  ```

- Exact-point mutation attack:
  `.fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_a/mutation_gate.py`

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_a/mutation_gate.py .fractal/main.collatz.g2p.verify_g2p_pool8/tmp/frozen_a2bc488a --timeout 120
  ```

The disjointness argument, exact-arithmetic discipline, and failing inputs are
recorded in `harness/lot_a/README.md`.

- Lot (b) structurally disjoint reverse-graph census:
  `.fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_b/independent_split_census.py`

  ```sh
  .fractal/main.collatz.g2p.verify_g2p_pool8/tmp/venv_stdlib/bin/python .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_b/independent_split_census.py
  ```

- Lot (b) exact boundary and consequence attack:
  `.fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_b/boundary_audit.py`

  ```sh
  .fractal/main.collatz.g2p.verify_g2p_pool8/tmp/venv_stdlib/bin/python .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_b/boundary_audit.py
  ```

Both lot-(b) legs use Python integers/Fractions only. Their disjointness,
negative controls, expected outputs, and commands are recorded in
`harness/lot_b/README.md`.
