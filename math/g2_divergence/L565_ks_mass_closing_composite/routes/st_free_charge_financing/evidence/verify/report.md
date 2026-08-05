---
name: g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/report
title: Sealed verification report — six-lot frozen docket
desc: |
  The pool8 verify steward's sealed six-lot report of record at pin
  a2bc488a — every lot refuted-as-stated, mostly on evidence-gate and
  scope clauses and load-bearing tier-0 dependencies, with the named
  core identities surviving independent exact attack. It makes no
  ledger or tier change; adopted whole beside the adopted legs.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-08-05T05:57:59Z
---

# Sealed verification report — six-lot frozen docket

- **Vehicle:** `main.collatz.g2p.verify_g2p_pool8` (isolated verify steward).
- **Commissioning branch:** `main.collatz.g2p`.
- **Frozen commit:** `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc`.
- **Committed-byte extraction:**
  `<verify-node>/tmp/frozen_a2bc488a/`.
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
- **Lot 3 page read:**
  `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/_index.md`
  (the graved-leg record, findings (A)--(D), only).
- **Lot 3 code tree read:**
  `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/census_horizon/`
  (`_index.md`, `main.py`, and `exit_side_survival.py`).
- **Lot 4 code/data tree read:**
  `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/extended_levels/`
  (the evidence index, `rs_census.py`, `rs_class_aggregates.py`, all filed
  `rs_*.json`, `class_aggregates_*.json`, `verdict_*.json`, and
  `PROBE_DIGESTS.txt`).
- **Lots 5--6 page read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/_index.md`.
- **Lots 5--6 code tree read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/`
  (`_index.md`, `main.py`, and `util/parity_window_transfer.py`,
  `seed_window_audit.py`, `mod2_phase_compression_check.py`; the remaining
  utility files were read only as route context).

**Path placeholders and adopted legs.** `<verify-node>` below denotes the
verify steward's own node estate (branch `main.collatz.g2p.verify_g2p_pool8`),
a session home outside the corpus; `<commissioning-branch>` denotes the
commissioning branch whose live ledger the sanctioned dependency reads
consulted. The verifier legs are adopted at the verification homes of the
claims they attack, named in the adoption section that closes the harness
index below.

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
- At the lot-3 PREPARE boundary, `git status --porcelain` printed nothing,
  `MERGE_HEAD` was absent, and `git log --merges main.collatz.g2p..HEAD`
  printed nothing. The merge-base again printed the literal pin and the pin
  resolved. The frozen extraction remained the sole lot source. Subscriptions
  printed `[]`; inbox metadata printed 0 total, so the UUID log remains empty.
- At the lot-5/6 PREPARE boundary, `git status --porcelain` printed nothing,
  `MERGE_HEAD` was absent, and `git log --merges main.collatz.g2p..HEAD`
  printed nothing. The merge-base again printed the literal pin, which again
  resolved. The same archived committed bytes were the sole lot source.
  Subscriptions printed `[]`; inbox metadata printed 0 total. At EXECUTE the
  same two checks again printed `[]` and 0 total. Thus the UUID log remains
  empty through all four isolation cycles and the inbox was never opened.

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
cd <verify-node>/tmp/frozen_a2bc488a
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
`git show <commissioning-branch>:math/lemmas.md`.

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
`git show <commissioning-branch>:math/lemmas.md`.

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

This lot asserts four results, at different stated rungs, about the
non-dipping cheap windows with gap (g>\Theta_\epsilon(j)).

1. The **computational-evidence census leg** defines
   \(B(g,j)=\sum_{E=E_0}^{E_0+2}\binom{E-1}{g-1}
   (2^{\max(j-E,0)}+1)\), with
   \(E_0=\lfloor g\log_2 3\rfloor\). It asserts the seven filed financing
   intervals and capacities, both self-validations, the four exact DECAY-tail
   checks, saturation rows, 46 exact checks, three rejected controls, and a
   separately fenced deterministic survival-rate measurement.
2. Finding **(B), labeled elementary-proved**, says that no nondecreasing
   per-gap majorant (f\ge1) can close the class at any constants: the gap
   range is said to be unbounded, so summing (g f(g,j)) diverges and every
   successful closure must decay in (g).
3. Finding **(C), labeled candidate**, says the exponential estimate
   (N_j(g)\le2^{j-cg}), at (c=0.07839), is sufficient with exponential
   margin at four levels and, using (B), is equivalent in shape to the needed
   residue estimate and to continuation of L341(v)'s decaying branch.
4. Finding **(D), labeled candidate**, says the per-word exit cap is already
   exactly 2 throughout the class and concludes that no census of the form
   “admissible words times exits per word,” including a strip refinement, can
   yield DECAY. It carries three saturation rows, a fixed 5.2% margin, and the
   assertion that this holds at every level.

## Lot 3 (c) — checklist

### Canonical modes

1. **“Almost all” upgraded to “all”: failure in the instrument conclusion.**
   The cap-saturation statement itself can be proved for every (j\ge2), but
   saturation of one factor is upgraded to a universal claim about *any* word
   census without controlling the admissible-word factor.
2. **Induction presupposing termination: not applicable.** No induction over
   Collatz return is used.
3. **Probabilistic/averaging heuristic as proof: locally fenced, but an
   unsupported analytic sentence remains.** The sampled exit-survival fit is
   candidly called a measurement. The separate assertion that the
   strip-refined word rate “is still (>1)” is supplied with neither proof nor
   a test and is used in (D)'s universal conclusion.
4. **Circular Collatz-equivalent premise: no instance found.** The lot attacks
   an instrument and does not assume global termination.
5. **Exceptional sets dropped from density arguments: not applicable.** No
   density-to-universal orbit inference carries the result.
6. **2-adic conjugacy misuse: not applicable.** No 2-adic shift transport is
   used in findings (A)--(D).
7. **Finite verification overreach: failure.** `main.py` checks monotonicity at
   the first two threshold steps and compares one distant endpoint, but the
   evidence page says it certifies strict increase “at and above” the threshold
   through (2\Theta). Three saturation rows likewise do not certify the
   universal any-word-census conclusion.
8. **Relaxed/averaged convergence substituted for an orbit: no instance in the
   fenced measurement.** The survival script explicitly denies asymptotic or
   proof status.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.**
2. **Infinite-family uniformity from finite instances: failure.** The evidence
   gates and (D) overstate what their finite rows check; the independent
   all-(j) saturation proof repairs only the factor-2 fact, not the universal
   census conclusion.
3. **Consequence sentences are claim surfaces: failure.** “Any closure needs a
   bound that decays,” “equivalent in shape,” and “no census of that shape” are
   separately false or unsupported consequences, even though several preceding
   numerical displays are correct.
4. **Sequence quantifiers carry inventory bounds: failure.** For fixed (j),
   exits lie in the finite block (B_j), so returned windows have finite
   support in (g). “No filed/usable support bound is known” is not the stated
   “the (g)-range is unbounded,” and the elementary argument never supplies
   the inventory hypothesis needed for its infinite sum.
5. **Reproducibility notes are claims: failure.** The advertised “exact
   integers and Fraction only” gate makes verdict decisions using floats at
   `main.py:129,132`; its `38.3 log2 j` column actually uses
   (38.3\lfloor\log_2 j\rfloor). The author rerun does print 46/46 and the
   deterministic rates, but those checks do not have the advertised semantic
   coverage.
6. **Verdict spelling: satisfied in the verdict section below.**
7. **Certified-bracket functions fail loudly: failure of justification.**
   `T_upper` calls a 4000-term floor-exponent sum plus an unexplained four-term
   pad an “exact upper bound.” The finite conclusions are true, but the filed
   code gives no valid remainder derivation. The independent harness replaces
   it with a closed geometric series and an exact rational root bracket.
8. **A leg with no failing input is decoration: mixed.** The three author red
   controls do reject their named negations, but they do not challenge the
   mislabeled logarithm column, the claimed necessity, or the any-census
   inference. The verifier legs reject explicit one-cell, one-count, and
   decreasing-word-profile mutations.

The neighbouring dedupe-before-testing discipline is not implicated. The
evidence-tests-its-own-clauses discipline fails at the monotonicity, exact-log,
necessity, and universal-census clauses just identified.

## Lot 3 (c) — weakest steps

1. **Finding (B)'s infinity step.** At a fixed level there are only finitely
   many odd exits in (B_j), hence only finitely many returned-window gaps.
   Summing a positive formal majorant over all (g\in\mathbb N) diverges, but
   that does not prove that the actual supported sum diverges or that a
   nondecreasing bound combined with a support estimate cannot close it.
2. **Finding (C)'s necessity step.** Exponential decay is sufficient, not
   necessary. Set (g_j=j^2),
   (N_j(g_j)=\lfloor2^j/j^5\rfloor), and (N_j(g)=0) otherwise. Then
   \(\sum_g gN_j(g)\le2^j/j^3\), but for every fixed (c>0), eventually
   (j-cj^2<0) while (N_j(j^2)\ge1), so
   (N_j(j^2)>2^{j-cj^2}). Thus (B) cannot yield the stated equivalence.
3. **Finding (D)'s product inference.** Making the exits-per-word factor
   constant 2 does not make the admissible-word count nondecreasing. A
   restricted word language can shrink with (g); the text's strip-rate
   assertion is precisely the missing theorem, not a consequence of
   saturation.

## Lot 3 (c) — strongest attack

Four fresh runs were judged from their printed artifacts.

- The frozen author scripts reran and printed `CENSUS_HORIZON PASS checks=46
  fails=0` plus the three deterministic survival tables. This confirms the
  output claim, not the claimed coverage.
- `independent_horizon.py`, using integer power comparison rather than
  `bit_length` and adjacent edge certificates rather than author bisection,
  reproduced every low/high/capacity boundary. It then rejected every filed
  `38.3 log2 j` cell: the cells are rounded
  (38.3\lfloor\log_2j\rfloor), not the quantity in their heading. It also
  proves exactly (3^{100000}<2^{158497}), so the evidence comments'
  (0.07839=\log_2 3-1.50658) is false, and proves that the displayed rational
  ratio uses 1.58496 rather than \(\log_2 3\).
- `sufficiency_exact.py` independently confirms all four sufficiency checks
  from (2^{-0.07839}<19/20) and the closed first-moment formula. Its spike
  family above is a counterexample to the claimed necessity/equivalence, not a
  numerical plausibility argument.
- `saturation_check.py` proves the saturation inequality for every
  (2\le j\le100000) by an integer recurrence. It also finds a direct false
  table cell: at (j=100000), the least (g) with (E_0(g)\ge j) is 63093,
  not the filed 63094. A decreasing admissible-word profile demonstrates the
  logical gap in the universal product conclusion.

The runnable sources are under `harness/lot_c/`; exact stdout is preserved in
`tmp/execute/results/`. The author route and verifier route share the formula
being adjudicated, but not the (E_0) primitive, edge-search primitive, tail
summation primitive, or all-level saturation primitive.

## Lot 3 (c) — dependency check

At filing time, the sanctioned read
`git show <commissioning-branch>:math/lemmas.md` gives **L341 tier 0** and **L535 tier
0**, with no stale mark. Both are load-bearing: L341(i)--(vi) supply the pin,
word rigidity, census, confinement, Chernoff bound, and threshold; L535's D3
weld licenses restricting (B) to three (E)-values. Contract part (e)
therefore fails independently of the direct errors above. L565 is the target
container, not a premise. There is no batch-internal citation and no cycle.

L683 moved from tier 1 at the freeze to tier 2 in the live ledger, as the seed
anticipated. It is not consumed anywhere in findings (A)--(D); under both
readings it is irrelevant. The contextual L343/L329/L330 vocabulary is not
used to prove these four findings.

## Lot 3 (c) — verdict

**Lot verdict: refuted-as-stated.** The core horizon edges, four exponential
sufficiency instances, and factor-2 saturation survive independent exact
attacks. The census leg nevertheless carries false labels/equalities and a
false (j=100000) crossing cell; finding (B)'s elementary proof conflates an
unknown usable support bound with infinite support; finding (C)'s asserted
necessity/equivalence has an explicit countermodel; finding (D)'s universal
word-census conclusion lacks its admissible-word theorem; and the package
consumes two tier-0 rows. Per asserted result: the census leg falls as a whole,
(B) falls at its labeled rung, (C)'s sufficiency survives but its package
falls, and (D)'s saturation fact survives but its package falls.

## Lot 4 (d) — restatement

At the eight even levels (j=16,18,\ldots,30), the package claims an
exhaustive exact census by two agreeing instruments. It asserts: (i) the
registered non-dipping filter excludes no window, with the eight filed global
interior minima above the eight dip floors; (ii) the (0.66j+1) chained-run
display fails at every enumerated level, with both threshold proxies agreeing
on each violation count; (iii) the normalized LOW count rises from the earlier
baseline through (j=30), while the normalized HIGH weight rises from (j=20)
through (j=30), without claiming an asymptotic contradiction; and (iv) the
listed commands reproduce the instruments and outputs. The crossover near
(j=44\)–46 is expressly only a display.

## Lot 4 (d) — checklist

### Canonical modes

1. **“Almost all” to “all”: failure in consequence prose.** Eight even levels
   support “every enumerated level,” not the broader “every feasible level” or
   “untestable by any feasible census” language.
2. **Termination-presupposing induction: not applicable.** Each enumeration is
   finite and the returned-window loop has a stated step cap in `rs_census.py`.
3. **Probabilistic/averaging heuristic as proof: no load-bearing instance.**
   The crossover and peak-floor trend are labeled measured/display.
4. **Circular Collatz-equivalent premise: no instance found.**
5. **Exceptional sets dropped from density: not applicable.** The claims are
   exhaustive finite counts, not sampled densities.
6. **2-adic conjugacy misuse: not applicable.**
7. **Finite verification overreach: failure only in the feasibility
   consequences.** The core numerical statements stay fenced to the eight
   levels; impossibility of a future feasible census does not follow.
8. **Relaxed/averaged convergence substituted for an orbit: not applicable.**

### Named patterns

1. **Model-class transport: not applicable.**
2. **Infinite-family uniformity from finite cases: failure** in the
   “any feasible census” consequence, not in the explicitly enumerated rows.
3. **Consequence sentences are surfaces: failure.** Exact “halving every two
   levels” is false, and feasibility impossibility is not established.
4. **Sequence inventory bounds: satisfied for the eight named levels.** Each
   program explicitly enumerates the finite odd exits in (B_j).
5. **Reproducibility notes: failure.** From a clean copy, the index's verbatim
   `rs_class_aggregates.py` command computes all rows and then exits 1 because
   the program writes `census/class_aggregates.json` without creating the
   absent `census/` directory.
   The blanket “exact integers throughout” description is also too strong:
   `rs_class_aggregates.py:46-48` converts exact Fractions to three-decimal
   floats and stores those strings as the reported normalized shapes.
6. **Verdict spelling: satisfied below.**
7. **Certified brackets fail loudly: applicable control survives.**
   `rs_census.py` turns timeout or step-cap exhaustion into status
   `incomplete` and exit 2.
8. **Decoration: the numerical legs have failing inputs, but claimed
   independence fails.** Both author programs can agree under the same forward
   enumeration bug. The reverse verifier leg rejects a one-window mutation.

Dedupe-before-testing is not implicated. Evidence-tests-its-own-clauses fails
for the promised clean rerun and instrument-independence clauses.

## Lot 4 (d) — weakest steps

1. The two purportedly independent instruments both iterate odd exits forward,
   apply the identical Syracuse step/valuation primitive, and use the identical
   gap and chain predicates. They are presentations of one algorithmic core,
   not protection against its bug class.
2. The rerun recipe assumes an output directory which neither committed bytes
   nor the script creates. Thus the recipe's success claim is false even when
   every computed row agrees.
3. The exact ratios
   \(26623/32,69535/128,77671/256,159487/1024\) do not halve successively.
   The trend narrows, but the unqualified “halving every two levels” sentence
   overstates it.

## Lot 4 (d) — strongest attack

`verbatim_rerun.sh` ran the evidence page's exact eight-level
`rs_class_aggregates.py` command from a clean committed-byte copy. It printed
the filed rows through (j=24), then raised `FileNotFoundError` for
`census/class_aggregates.json` and returned 1. This is a direct falsification
of a reproducibility statement.

With that missing directory deliberately supplied, the bounded concurrent
rerun of both pinned programs completed all eight levels and matched every
frozen JSON field other than runtime seconds. Thus the stored numeric agreement
is reproducible even though the published clean-run recipe is not.

`independence_attack.py` parsed both instruments and found the same five
load-bearing forward-core primitives in each; it also checked every frozen
filter and proxy-violation datum exactly and rejected exact halving at each of
(24\to26\), (26\to28\), and (28\to30).

The structurally disjoint `independent_reverse_sample.py` built reverse
adjacency graphs and traversed returns back to exits. At (j=16,18,20) it
reproduced respectively 4,478/17,718/70,710 windows, minima
703/1,819/4,255, and every filed slope-A/ceiling-B aggregate. Its enumeration
direction and primitive cannot share the two author programs' forward-walk bug;
a one-window mutation was rejected.

## Lot 4 (d) — dependency check

The live parent ledger still places **L341 at tier 0**, without a stale mark.
The package consumes its threshold/corridor convention when identifying the
enumerated class and interpreting the two proxies, so contract part (e) fails.
L565 is the target page rather than a premise. No batch-internal result is
consumed and there is no citation cycle. L683's move from tier 1 to tier 2 is
irrelevant under both readings.

## Lot 4 (d) — verdict

**Lot verdict: refuted-as-stated.** The frozen numerical core survives the
disjoint sampled recount: the filters are vacuous at the checked levels and the
display violations are real. The lot nevertheless contains a clean-rerun
command that necessarily fails, falsely characterizes two shared-core programs
as independent, states a non-exact halving trend without qualification, extends
finite data to feasibility consequences, and consumes tier-0 L341. Per asserted
result: the eight-level finite count/filter/display data survive, while the
agreement/reproducibility and generalized-consequence package falls.

## Lot 5 (e) — restatement

For every adaptive gap-one block word, (T6) identifies the band representative
at block index (N) with DICT's augmented endpoint mantissa:

\[
b_N=G_N={x_N^{\min}+1+3^{D_N}t_N\over 2^{d_N}}.
\]

Here (t_N) is encoded by the next (d_N) seed digits after the completed
prefix and (s_N) is the immediately following gap digit, at zero-based tape
position (L_N+d_N). The asserted transfer is

\[
b_N\text{ even}\quad\Longleftrightarrow\quad
s_N=\operatorname{bit}_{L_N+d_N}(\nu)=1.
\]

The claim is pointwise, not a frequency theorem. It includes the clock and
carry welds, the no-wrap equality rather than merely a congruence, the finite
evidence counts, mutation teeth, and agreement of the named code paths.

## Lot 5 (e) — checklist

### Canonical modes

1. **“Almost all” to “all”: no direct instance found.** The finite scans are
   labeled corroboration rather than proof of the pointwise quantifier.
2. **Termination-presupposing induction: no instance found.** Both weld
   inductions are finite-prefix inductions.
3. **Probabilistic/averaging proof: no instance found.** Random ensembles are
   coverage only.
4. **Circular Collatz-equivalent premise: no such equivalence is consumed, but
   a tier-0 premise failure is present.** DICT/N1 and endpoint transport are
   local statements, not a kill; their unverified rung still fails part (e).
5. **Exceptional-set loss: not applicable.** No density argument carries T6.
6. **2-adic conjugacy misuse: no instance found.** Negative seeds are exact
   anchors; no positive-integral theorem is transported from them.
7. **Finite verification overreach: no direct identity overreach.** The page
   distinguishes finite evidence from the candidate proof.
8. **Relaxed convergence for actual orbit: not applicable.**

### Named patterns

1. **Model-class transport: not applicable.**
2. **Infinite-family uniformity from finite cases: no direct instance.** The
   universal identity is argued algebraically, not inferred from 5,732 rows.
3. **Consequence sentences: no false parity consequence found.** The page
   expressly disclaims frequency and support bounds.
4. **Sequence inventory bounds: satisfied.** The gap-one inventory and
   position (L_N+d_N) are explicit.
5. **Reproducibility: passed.** Fresh committed-byte reruns printed 5,732
   transfer rows, 1,225 orbit-native rows, 952 prescribed-word rows, and
   120,800 endpoint positions; all seven advertised mutations fired.
6. **Verdict spelling: satisfied below.**
7. **Certified brackets: not applicable.**
8. **Decoration: controls have teeth.** The independent harness prints a
   left-offset witness and an (x-1) sign-flip witness. The advertised “six
   paths” are not six bug-independent algorithms: several reuse the same band,
   cylinder, or endpoint kernel. Agreement is corroboration, not sixfold
   independence.

Dedupe-before-testing is not implicated. Evidence-tests-its-own-clauses is
satisfied for finite counts and mutations, but cannot repair tier-0 proof edges.

## Lot 5 (e) — weakest steps

1. The no-wrap step imports the all-low endpoint bound and (3\nmid C_N);
   without it (G_N\equiv b_N\pmod {P_N}) does not imply equality.
2. The window endpoint is genuinely (L_N+d_N), not either adjacent bit.
   This is the highest-risk off-by-one step.
3. The proof explicitly composes DICT/N1 and THEOREM D at tier 0. Those are
   premises rather than names for notation.

## Lot 5 (e) — strongest attack

The disjoint harness enumerated 1,016 depth words in reverse order and checked
6,152 exact rows. It found each cylinder residue by high-bit-first two-lift
trials against the actual shortcut orbit and computed (C_N) as a closed
deposit sum, rather than using either author's recurrence. Every transfer
equality survived and both gap-bit values occurred.

The endpoint attack is discriminating: on `(2,2,2,2,2,2,2,1,2)` at (N=7),
the true position 22 has bit 0 while position 21 has bit 1, so shifting left
reverses the verdict. On the constant-depth-2 witness the (x-1) numerator is
not divisible by the required power of two. No indexing or sign counterexample
was found. The successful attack is proof custody: the frozen no-wrap and
window-split edges consume unverified tier-0 theorem packages.

## Lot 5 (e) — dependency check

The frozen text itself marks moved-corner DICT/N1 **tier 0** and calls tier-0
THEOREM D the prior result carrying the parity half; the all-low bound from the
latter is used in the no-wrap step. The parity-transfer-law carrier is likewise
a candidate route premise. None is a tier-at-least-1 row in the live parent
ledger. L528 and L529 are open target shells with no tier, not substitutes for
these route theorems. Contract part (e) therefore fails.

L683 was tier 1 at the pin and is tier 2 live. T6 does not consume FLOOR, so
the mandated dual reading is identical: L683 is irrelevant under both states.
L260/L261 and L146/L147 are wall/sign context only. There is no batch-internal
dependency or citation cycle.

## Lot 5 (e) — verdict

**Lot verdict: refuted-as-stated.** The transfer identity survived the exact
off-by-one, sign, and disjoint-enumeration attacks, and every advertised finite
rerun reproduced. The candidate proof nevertheless rides load-bearing tier-0
DICT/N1 and endpoint-transport claims, so it does not close at its labeled
strength. The asserted path count also overstates bug-class independence,
though that is not needed for the verdict.

## Lot 6 (f) — restatement

(T1) asserts four exact finite-window identities: plus rides drop three rail
bits; the binary word has
(A=2T-n+N_{11}+\delta=R+X); and consequently
(W=K+3X=3A-\phi_0+\phi_n+L) with the displayed lower bound.

(T3) asserts that depth-1 child parity is decided by
((d,M\bmod2,\phi,\psi)) everywhere, and depth-2 parity is decided by that key
at capital at least 3 but not at capital 2. It identifies (R,X), gives five
forcing/ride laws, C-mod3 and C-cage, and then states that these uniform clauses
give the **exact successor capital**. That successor assertion belongs to the
package even though several displayed laws specify only one rail valuation.

## Lot 6 (f) — checklist

### Canonical modes

1. **“Almost all” to “all”: failure in successor-capital prose.** Uniform
   child parity does not make the full next capital uniform.
2. **Termination-presupposing induction: not applicable.** T1 telescopes a
   fixed finite window.
3. **Probabilistic/averaging proof: no instance found.**
4. **Circular Collatz-equivalent premise: no instance found.** PT is checked
   as local integer algebra.
5. **Exceptional-set loss: not applicable.**
6. **2-adic conjugacy misuse: not applicable.**
7. **Finite verification overreach: failure in the claimed increment.** The
   40-key scan establishes parity constancy, not exact successor capital.
8. **Relaxed convergence for actual orbit: not applicable.**

### Named patterns

1. **Model-class transport: not applicable.**
2. **Infinite-family uniformity from finite cases: parity survives symbolic
   audit; successor capital does not.**
3. **Consequence sentences: failure.** Page lines 137--140 say the clauses give
   exact successor capital; two fixed-origin states with the same filed key
   give different successor capitals.
4. **Sequence inventory bounds: the T1 finite-window inventory is explicit.**
   C-mod3 has a possible truncated-endpoint ambiguity, but the verdict does not
   rely on it.
5. **Reproducibility: passed.** `main.py` printed both ledger rows and the
   40-key boundary; the mod-2 checker printed 786,408 states, and all seven
   mutations fired.
6. **Verdict spelling: satisfied below.**
7. **Certified brackets: not applicable.**
8. **Decoration: controls have teeth.** The independent charge-two mutation
   fails on a ride with actual drop 3, and the successor pair is a direct
   failing input.

Dedupe-before-testing is not implicated. Evidence-tests-its-own-clauses fails
for exact successor capital: neither author program tests that consequence.

## Lot 6 (f) — weakest steps

1. The proof moves from “child parity is a function of the key” to “the exact
   successor capital is given.” Parity is one bit; capital reads arbitrarily
   deeper bits of (b'\pm1).
2. Several forcing laws determine only the funded rail after the hop. The
   other rail can become funded and vary with higher residue bits.
3. T1 is safe only because (K,L) exclude rides and every 22 hop is partitioned
   into (R,X); the independent enumeration rechecked these boundaries.

## Lot 6 (f) — strongest attack

The symbolic harness replaced the author's large forward sweep by a complete
quotient table modulo (2^{e+1}). It confirmed depth-1 decidability and found
multivalued depth-2 keys exactly at capital 2. It also checked T1 on all 43
nondegenerate all-odd fixed-origin words through 12 blocks (six contain rides),
rejecting the two-bit ride mutation.

But it produced a fixed-origin counterexample to exact successor capital. The
words `(1,2,1,1)` at (N=2) and `(1,2,2,2,1,1)` at (N=4) lie inside the
displayed `d=1, psi>=3` twin-ride clause and both have

\[
(d,M\bmod2,\phi,\psi,d')=(1,0,1,3,1),
\]

and both use (j=0) with an odd depth-1 child and exact funded-rail value
(psi'=1). The first has (D=3,b=25,b'=19), successor capital 2; the second
has (D=7,b=2185,b'=1639), successor capital 3. Thus even the listed twin-ride
law fixes only one rail, not the advertised full successor capital.

## Lot 6 (f) — dependency check

Under the primary reading, PT and the rail valuations are definitional local
algebra re-derived on this page and in the independent harness; M1 is
corroboration, not consumed. T1 has no failed external premise, and T3 falls
directly on its own consequence.

Under the conservative dual reading, the frozen “Evidence stood on” section
treats the tier-0 parity-transfer-law package as PT's carrier. If classified as
a consumed claim rather than verified definition, both T1 and T3 additionally
fail part (e). The lot falls under either reading. L683's tier-1-at-pin,
tier-2-live move is irrelevant under both states; FLOOR is not used. There is
no batch-internal citation or cycle.

## Lot 6 (f) — verdict

**Lot verdict: refuted-as-stated.** Per asserted result, T1's exact ledger
survived its independent telescoping, enumeration, and mutation attacks under
the definitional-PT reading. T3's parity decision boundary also survived, but
its claimed exact-successor-capital increment is disproved by two canonical
fixed-origin states with the same filed key. The package falls even without
the conservative tier-0-carrier reading.

## Harness index

- Structurally disjoint exact leg:
  `<verify-node>/harness/lot_a/independent_exact.py`

  ```sh
  python3 <verify-node>/harness/lot_a/independent_exact.py --max-h 2000000
  ```

- Exact-point mutation attack:
  `<verify-node>/harness/lot_a/mutation_gate.py`

  ```sh
  python3 <verify-node>/harness/lot_a/mutation_gate.py <verify-node>/tmp/frozen_a2bc488a --timeout 120
  ```

The disjointness argument, exact-arithmetic discipline, and failing inputs are
recorded in `harness/lot_a/README.md`.

- Lot (b) structurally disjoint reverse-graph census:
  `<verify-node>/harness/lot_b/independent_split_census.py`

  ```sh
  <verify-node>/tmp/venv_stdlib/bin/python <verify-node>/harness/lot_b/independent_split_census.py
  ```

- Lot (b) exact boundary and consequence attack:
  `<verify-node>/harness/lot_b/boundary_audit.py`

  ```sh
  <verify-node>/tmp/venv_stdlib/bin/python <verify-node>/harness/lot_b/boundary_audit.py
  ```

Both lot-(b) legs use Python integers/Fractions only. Their disjointness,
negative controls, expected outputs, and commands are recorded in
`harness/lot_b/README.md`.

- Lot (c) frozen author rerun:
  `<verify-node>/harness/lot_c/rerun_census_horizon.sh`

  ```sh
  bash <verify-node>/harness/lot_c/rerun_census_horizon.sh
  ```

- Lot (c) independent exact legs:
  `<verify-node>/harness/lot_c/independent_horizon.py`,
  `sufficiency_exact.py`, and `saturation_check.py`

  ```sh
  python3 <verify-node>/harness/lot_c/independent_horizon.py
  python3 <verify-node>/harness/lot_c/sufficiency_exact.py
  python3 <verify-node>/harness/lot_c/saturation_check.py
  ```

The exact-arithmetic discipline, structural disjointness, concrete failing
inputs, and expected outputs are recorded in `harness/lot_c/README.md`.

- Lot (d) bounded two-instrument rerun and attacks:
  `<verify-node>/harness/lot_d/`

  ```sh
  python3 <verify-node>/harness/lot_d/rerun_both.py --timeout 2100
  python3 <verify-node>/harness/lot_d/independence_attack.py
  python3 <verify-node>/harness/lot_d/independent_reverse_sample.py
  bash <verify-node>/harness/lot_d/verbatim_rerun.sh
  ```

The full rerun deletes only nondeterministic runtime seconds before comparing
JSON. The reverse leg uses exact integers and a disjoint enumeration direction;
the static/data leg uses exact integers/Fractions. Disjointness and failing
inputs are detailed in `harness/lot_d/README.md`.

- Lot (e) structurally disjoint reverse/high-bit-lift transfer:
  `<verify-node>/harness/lot_e/independent_reverse_transfer.py`

  ```sh
  python3 <verify-node>/harness/lot_e/independent_reverse_transfer.py --max-blocks 9
  ```

  Exact-integer discipline, closed-sum/orbit-lift disjointness, and the
  off-by-one and sign-flip inputs are in `harness/lot_e/README.md`.

- Lot (f) symbolic boundary, exact ledger, and successor-capital attack:
  `<verify-node>/harness/lot_f/symbolic_boundary_and_ledger.py`

  ```sh
  python3 <verify-node>/harness/lot_f/symbolic_boundary_and_ledger.py --max-blocks 12
  ```

  Exact-integer discipline, symbolic-table/closed-sum disjointness, the
  charge-two control, and the two-state counterexample are in
  `harness/lot_f/README.md`.

### Adoption of the harness

The legs above are adopted, byte-identical unless noted, at the verification
home of the claim each attacks. Rerun commands against the committed copies
are on the `README` page beside each group.

| Filed leg | Adopted at |
|---|---|
| `lot_a/independent_exact.py` | `math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/independent_exact.py` |
| `lot_a/mutation_gate.py` | `math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/mutation_gate.py` |
| `lot_b/independent_split_census.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_b/independent_split_census.py` |
| `lot_b/boundary_audit.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_b/boundary_audit.py` |
| `lot_c/independent_horizon.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_c/independent_horizon.py` |
| `lot_c/sufficiency_exact.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_c/sufficiency_exact.py` |
| `lot_c/saturation_check.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_c/saturation_check.py` |
| `lot_d/independence_attack.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_d/independence_attack.py` (one declared path repair) |
| `lot_d/independent_reverse_sample.py` | `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/verify/lot_d/independent_reverse_sample.py` |
| `lot_e/independent_reverse_transfer.py` | `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/pool8/lot_e/independent_reverse_transfer.py` (one declared path repair) |
| `lot_f/symbolic_boundary_and_ledger.py` | `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/verify/pool8/lot_f/symbolic_boundary_and_ledger.py` (one declared path repair) |

Every declared repair is paths only; no assertion, datum, or verdict path
changed in any leg. `independence_attack.py`'s: the frozen extraction root,
which the steward reached through its node estate, is now a required
argument, as in the sibling `mutation_gate.py`. `independent_reverse_transfer.py`'s
and `symbolic_boundary_and_ledger.py`'s: the rerun line in each docstring now
names the committed copy instead of the node estate.

Three wrappers are deliberately not adopted, all of them author reruns bound
to the steward's scratch extraction rather than independent verifier content:
`lot_c/rerun_census_horizon.sh`, `lot_d/rerun_both.py`, and
`lot_d/verbatim_rerun.sh`. The engines they drive are committed corpus
evidence that re-runs directly from its own claim home, and each wrapper's
finding is recorded in the lot text above — including `verbatim_rerun.sh`'s,
whose missing-output-directory defect is repaired on the extended-levels
evidence page. Their loss costs no independent leg.
