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
- **Later frozen docket roots (not yet read or adjudicated):**
  `math/g2_divergence/L565_ks_mass_closing_composite/` and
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

PENDING — not yet adjudicated.

## Lot 2 (b) — checklist

PENDING — not yet adjudicated.

## Lot 2 (b) — weakest steps

PENDING — not yet adjudicated.

## Lot 2 (b) — strongest attack

PENDING — not yet adjudicated.

## Lot 2 (b) — dependency check

PENDING — not yet adjudicated.

## Lot 2 (b) — verdict

PENDING — not yet adjudicated.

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
