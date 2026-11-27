---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/report
title: L325 Refutation Review
desc: |
  Refutation-charge whole-claim review of L325 as frozen at
  2026-11-11T00:26:38Z, the statement with the base time of (e)
  fixed, by a fresh-context session (Claude Opus 5.5): clauses (a),
  (b), (c) and (e), every Scope and Conventions consequence sentence
  and the author evidence attacked, 28 independent exact checks and
  a sealed rerun of the author evidence; verdict refutation-failed;
  five findings, none a counterexample or an unproved load-bearing
  step.
tags: []
sources: []
created: 2026-11-11T02:56:00Z
updated: 2026-11-11T02:56:00Z
---

# L325 Refutation Review

***

## Subject

- **Reviewer.** The reviewer: a fresh-context session (Claude Opus 5.5) commissioned under a refutation charge. The reviewer is not the author, not a collaborator on L325, and not the grader. It started with no prior context on this claim and worked only from the assignment and the frozen extraction.
- **Frozen subject.** These repository-relative paths, as frozen at 2026-11-11T00:26:38Z. The reviewer read them from the preparer's extraction described in the assignment:
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`: the `id` and `statement` fields, then the Scope and Conventions paragraphs. Three parenthetical standing remarks were withheld.
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`: whole, less one withheld paragraph between (c) and (e).
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/_index.md`: whole, less the `evidence/verify/` link row.
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/main.py`: whole.
  - `tools/`: 25 modules, whole.
  - `wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md`, `wiki/theory/spine_potential/L92_renormalized_value_identity/_index.md`, `wiki/theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md` and `wiki/theory/spine_potential/L683_garcia_tal_floor/_index.md`: the `id` and `statement` fields only.
  - `wiki/standing.md`: the header and the rows of L63, L92, L326 and L683.
- **Examination date.** 2026-11-11 (UTC).
- **Claim scope and convention.** The whole `statement:` field of L325: clauses (a), (b), (c) and (e). Clause (d) is absent by the statement's own convention. The map is T(x) = (3x+1)/2 on odd x and x/2 on even x, on Z_{>=1}. Odd points are in Syracuse form, as the statement's closing bracket says. Clause (e) is conditional: it assumes the floor (finite odd-point reciprocal sum on every divergent orbit). The Scope and Conventions paragraphs are part of the subject, and their consequence sentences are audited below.
- **Independent reasoning.** Parts (b) to (d) of this report, and the consequence-sentence audit within (b).
- **Code** (this folder; to be filed as `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/`):
  - `independent_check.py`: the independent computational legs, 28 checks. It uses the standard library only and imports nothing from the subject. Its output is in `independent_check.output.txt`.
  - `rerun_sealed.py`: reruns the author's `evidence/main.py` from a frozen tree, with the live checkout taken off the import path. Its output is in `author_evidence_rerun.output.txt`.
- **Rerun instructions.** Run from this folder at nice 10:
  - `nice -n 10 python3 -B independent_check.py` (exit 0 iff all 28 checks pass, ~3 s).
  - `nice -n 10 <py> -B rerun_sealed.py <root> --quick` and `nice -n 10 <py> -B rerun_sealed.py <root>`. Here `<py>` is an interpreter with the third-party packages `tools` imports (typer, yaml), and `<root>` is the frozen extraction root or a clone's root.
  - `rerun_sealed.py` runs that tree's `evidence/main.py` and exits with its status. It exits 3 if any imported module came from outside that tree and the interpreter's own library directories.

## Independence

- **Separation from authorship.** The reviewer has no authorship role and no contact with the author, the preparer or the grader. It received no reconciliation, encouragement or verification content.
- **Material allowed and actually read:**
  - `assignment.md`.
  - `subject/MANIFEST.tsv`.
  - The L325 card extract, `_proof.md`, `evidence/_index.md` and `evidence/main.py`.
  - Five `tools` files, read whole: `tools/__init__.py`, `tools/core/__init__.py`, `tools/core/harness.py`, `tools/core/maps.py` and `tools/core/dyadic.py`. These hold every symbol `main.py` uses.
  - The other `tools` modules, read only through a grep of their import lines and of their `format.` call sites. This was to judge the import closure.
  - The four cited `statement` fields and the four frozen standing rows.
  - At filing, the four live standing rows (part (e)).
- **The frozen subject stayed unchanged.**
  - Every extracted file has the byte size the manifest records.
  - Every whole-file entry matches its manifest blob id. This was computed locally from the extracted bytes, with no repository access.
  - The two cut files differ from their blobs by design.
  - No file under `subject/` was written. All runs used `-B`, and no bytecode appeared there.
- **Repository contact.** There were two contacts:
  - The section 6 fetch and grep for the four standing rows.
  - Running the repository interpreter, which section 3 permits. That interpreter's import path includes the live checkout, and the frozen `tools` package imports `wiki.core` at module load (from `tools/core/ledger.py` and `tools/core/screen.py`). The prescribed rerun therefore executed `wiki.core` from the checkout. Its contents were not read. The only thing printed was whether it came from `subject/`, and it did not. The sealed rerun replaces it with an empty stub and gives identical results.
- **No other sources.** There was no web access, no search, no other agent or session, and no other folder under the workspace.
- **Exposure.** No excluded mathematical material reached the reviewer. The session's context carried the organization-wide agent instruction file, which the harness loads automatically. It covers coding, git and communication conventions and says nothing about L325, its dependencies or any review. The withheld markers were seen only as markers.

## (a) Restatement

The reviewer writes n_t for the T-orbit value at T-time t, and x_j for the j-th odd point. The statement uses x for both; see finding F2.

**Setting.** T acts on positive integers. A positive T-orbit is (n_t)_{t>=0}.

- Its odd points x_0, x_1, ... are its odd values in time order, repeats included.
- Consecutive odd points satisfy x_{j+1} = (3x_j+1)/2^{v_j}. Since x_{j+1} is odd, this forces v_j = v_2(3x_j+1) >= 1.
- e_p = v_0 + ... + v_{p-1}, R_p = 3^p/2^{e_p}, and P_p = prod_{j<p}(1 + 1/(3x_j)).
- y_p = x_p/R_p. V_j is the number of indices p with 2^j <= x_p < 2^{j+1}.
- P_inf and y_inf are the limits of nondecreasing sequences, taken in (0, infinity].
- "Divergent" means unbounded.

**(a)** For every positive T-orbit, it is unbounded exactly when x_k tends to infinity. Every positive orbit that is not eventually periodic takes each value at most once.

**(b)** For every positive orbit and every j >= 1, x_j is congruent to (-1)^{v_{j-1}} mod 3. Consequences:

- No odd point after the first is divisible by 3.
- So at most one odd point of any positive orbit, and only x_0, is divisible by 3.
- Any forward window that excludes the first odd point contains no odd point divisible by 3.

**(c)** This clause covers every positive orbit whose odd points are pairwise distinct, which includes every divergent orbit. On such an orbit these five conditions are equivalent: (1) sum_j 1/x_j < infinity; (2) P_inf < infinity; (3) y_inf < infinity; (4) sum_j 1/R_j < infinity; (5) sum_j V_j/2^j < infinity. The equivalence goes through these relations:

- for every p, 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p, by way of t - t^2/2 >= (5/6)t on [0, 1/3];
- y_p = x_0 P_p;
- sum_{j<p} 1/R_j = 3(y_p - x_0);
- sum_j V_j 2^{-(j+1)} <= sum_j 1/x_j <= sum_j V_j 2^{-j}, with the left inequality strict whenever sum_j 1/x_j is finite.

**(e)** Fix a T-time s_0 >= 0. For k > s_0, let N = k - s_0 and let O_k be the number of t in [s_0, k) with n_t odd. Call k W-tame when 3^{O_k} <= 2^{N+W}.

- **Conditional claim.** Assume every divergent positive T-orbit has sum_j 1/x_j < infinity. Then for every divergent orbit, every s_0 and every fixed W, only finitely many k are W-tame. The values n_k at W-tame times are distinct positive integers below n_{s_0} 2^W P_inf.
- **Per-orbit form** (labelled "Contrapositive"). If a divergent orbit has infinitely many W-tame times for some W and s_0, then on that orbit sum_j 1/x_j = infinity and sum_j V_j/2^j = infinity.

**Scope and Conventions content in the subject.**

- (e) proves floor => face-emptiness. "Face-emptiness" means no divergent orbit has infinitely many W-tame times.
- L683 supplies the floor, so the composition gives the tame-face exclusion.
- The converse is unproved. A hypothetical dip profile is described, and it is not a counterexample to L683.
- (I1) 2^{e_p} x_p = 3^p x_0 P_p and (I2) y_p = x_0 + (1/3) sum_{j<p} 1/R_j are the a = 3, b = 1 case of L92, but proved here without relying on it.
- On divergent orbits ln P_p <= 1/2 + (1/6) ln p (L63 (ii)). So reciprocal sums grow at most logarithmically, and L326 cuts that rate by a further third.

## (b) Checklist verdicts

### Canonical failure modes
- **"almost all" quietly upgraded to "all":** not present. No clause or consequence uses density, "almost all" or an exceptional set. Every clause is pointwise, for every orbit (or every divergent orbit) and every index.
- **Induction that presupposes termination:** not present. The arguments are a pigeonhole, a telescoping product, a summation from y_0 and a finite ledger over N steps. None assumes an orbit reaches 1. The final remark says nothing presupposes divergent orbits exist, and the reviewer confirms it.
- **Probabilistic or averaging heuristics presented as proofs:** not present. The one heuristic, the dip profile, appears only in Scope and Remarks, labelled as hypothetical and unproved. No conclusion uses it.
- **Circular use of a statement equivalent to the claim:** not present. (e) assumes the floor and concludes face-emptiness. The floor is a different statement: the converse is open, and the subject says so. (c) proves each equivalence from identities and inequalities.
- **Exceptional sets dropped from density arguments:** not applicable. There are no density arguments.
- **Finite verification cited as more than base-case coverage:** not present. Every clause has an analytic proof. The evidence index calls the program machine evidence over stated finite ranges. The (b) sweep's word "exhaustive" is scoped to its stated range and the first 40 odd points. The ~2^71 verified range is not used.
- **Convergence of a relaxed or averaged system standing in for the actual objects:** not present. Every object is an actual integer T-orbit. P_inf, y_inf and the sums are limits on the orbit itself.
- **(Collatz) 2-adic conjugacy misuse:** not present. There is no 2-adic or shift argument. (b) is a congruence on integers, and the ledger is exact on integers.

### Named patterns
- **Model-class transport instead of entailment:** not applicable. There are no axiom systems or certificate classes.
- **Uniformity from finitely many instances:** not present. The constants 3, 18/5, 1/3 and 1/2 come analytically and hold for every orbit and every p, with no family parameter. In (e), the bound depends on the orbit, s_0 and W. Finiteness is claimed separately for each, and no uniform count is asserted.
- **Extremal claims in the claim's own units:** passed, with a note. "Exact two-sided constants" claims no sharpness. The extremum of S_p/ln P_p over all positive odd inputs is 1/ln(4/3) ≈ 3.4761, attained only at the one-term prefix (1), so 18/5 is valid but never attained (legs C3 and C4). The infimum is 3, never attained for p >= 1 (C5). If "exact" means "sharp", the right constant is not sharp (F4). "Left strict when finite" was checked: strict on every finite prefix (D2), and analytically below.
- **Consequence sentences are claim surfaces:** each was attacked separately (list below). The Scope composition sentence rests on a tier-0 claim (F1). The others hold, some with wording defects (F2 to F4).
- **Carry hypotheses actually used:** passed. (e) uses distinct T-values (from divergence through (a)) and the floor on the orbit at hand, and the statement carries both. (c)'s relations hold on every orbit.
- **A composition inherits its unproved premises:** the frozen statement passed, since it carries the floor as an explicit hypothesis. The Scope sentence that composes (e) with L683 inherits L683's live tier 0 (F1).
- **Reproducibility notes are claims:** passed, with notes.
  - The rerun line was run in both modes through the prescribed substitution and through the sealed runner. Every run printed ALL CHECKS PASS (8 checks) and exited 0.
  - "Both modes cover every check" is true: `--quick` changes only the (b) sweep bound, from 2*10^5 to 2*10^4.
  - The runtime note (~0.3 s quick, ~1 s full) is consistent with the measured 0.16 s and 0.74 s.
  - The substitution matters in one respect. The frozen `tools` import closure includes `wiki.core`, which the extraction does not supply. The sealed rerun shows the result does not depend on it (F5).
- **Verifier quotations are claims:** not applicable to the reviewer. The standing text is excluded, and no verifier ruling is quoted in the visible subject. This check falls to the grader.
- **Verdict words spelled in full:** complied with.
- **Certified-bracket functions fail loudly:**
  - Author code: not applicable, since it uses exact integer and Fraction arithmetic and no enclosures.
  - Reviewer code: the log routine raises SeriesCapExhausted when it hits its term cap, and that path is tested.
  - Anchors: ln 2, ln 3, ln(4/3), ln 10^6, and a hand-derived ledger 7 -> 11 -> 17 -> 26 -> 13.
  - A first set of anchors, 19-digit truncations, failed against the correct enclosures. They were replaced by 30-place intervals before any leg was relied on.
- **A harness leg with no failing input is decoration:**
  - Author legs 1, 2, 3, 5 and 6 each fail on a false congruence, identity, bracket or ledger.
  - Author leg 4 checks a polynomial identity and t(1-3t) >= 0 on a fixed grid. It can fail only on a mistyped constant, and it never evaluates ln or the displayed bracket on an orbit (F5).
  - Leg 6's tame sub-check follows from its ledger sub-check.
  - Reviewer leg C has discrimination checks C6 and C7 (17/5 and 31/10 fail, certified). E2 is a two-sided equivalence over 462,725 non-tame and 1,298,625 tame cases.
- **Gate reads caches:** passed. `main.py` recomputes everything and reads no files.
- **Neighboring disciplines:** no statistical inference is drawn from sample counts, so correlated or merged orbits do not bear on any conclusion. Coverage of each check:
  - author (b) sweep: odd x_0 <= 2*10^5, first 40 odd points;
  - author identities and dyadic bracket: four reference orbits, all reaching 1, so outside the divergent class; these are class-free identities, so this is base-case coverage only;
  - author ledger: sampled windows;
  - clause (a) and the finiteness conclusion of (e) are not computational.

  Every clause rests on its proof.

### Consequence-sentence audit
1. **(b), "at most one odd point ... necessarily the first ... divisible by 3":** holds, counting repeats and for even starts (A1 is a full finite-case proof; A2 covers every n <= 60000).
2. **(b), "forward window not containing the first odd point has none":** holds.
3. **(c), "(in particular any divergent orbit)":** holds. Every T-orbit has infinitely many odd times, so pairwise distinct odd points are equivalent to divergence. The hypothesis class is exactly the divergent orbits, which is consistent with "nothing presupposes divergent orbits exist".
4. **(e), "tame values ... below x_{s_0} 2^W P_inf":** holds strictly with x_{s_0} as the T-clock value. It fails under the definitional odd-point reading (F2).
5. **(e), "Contrapositive ...":** holds per orbit. This is stronger than the literal contrapositive of the displayed implication, but the proof uses the floor only on the orbit at hand. The label is imprecise (F4).
6. **Scope, "L683 supplies its floor hypothesis, so the forward composition gives the tame-face exclusion" and "the floor is supplied by the separate theorem":** valid as an implication, since map, object and quantifier match L683's statement. As an outright assertion it rests on L683 at tier 0 (F1).
7. **Scope, "not an exhibited divergent orbit or a counterexample to L683":** holds trivially.
8. **Scope, dip profile "never being W-tame":** consistent. Tame values are O(p^{1/9}) by the re-proved sieved cap, while dips are ~ p log p.
9. **Conventions, "ln P_p <= 1/2 + (1/6) ln p on divergent orbits":** holds for p >= 1 and was re-proved. It is false at p = 0 as written (F3).
10. **Conventions, "filed form is sharper ... k_p <= p":** holds on L63's charter clock. On L325's odd-point clock k_p = p, and the two forms are equal (F4).
11. **Conventions, "reciprocal sums grow at most logarithmically":** holds: sum_{j<p} 1/x_j <= 9/5 + (3/5) ln p for p >= 1.
12. **Conventions, "the floor asks bounded, not just log":** correct interpretation.
13. **Conventions, "L326 cuts that log rate by a further 1/3":** holds (1/9 = (2/3)(1/6)) and was re-proved without L326.
14. **Conventions, "(I1)/(I2) are the a = 3, b = 1 instance of L92":** holds against L92's statement text: (i') gives (I1) and (i) gives (I2).
15. **Remarks, "diverges like a harmonic tail":** the divergence is right, but sum 1/(p log p) grows like log log p, so the wording is loose (F4).
16. **Remarks, "tameness demands x_k of polynomial size O(p^{1/9})":** holds by the re-proved sieved cap.

## (c) Weakest steps, re-derived

**1. Ledger to finitely many tame times, in (e).**

- Even step: 2 n_{t+1} = n_t. Odd step: 2 n_{t+1} = 3 n_t (1 + 1/(3 n_t)).
- The product over [s_0, k) gives 2^N n_k = n_{s_0} 3^{O_k} P_win.
- If k is tame, 3^{O_k}/2^N <= 2^W, so n_k <= n_{s_0} 2^W P_win.
- Odd times are distinct odd-point indices, so P_win is a sub-product of P_inf, whose factors all exceed 1. So P_win <= P_inf, strictly on a divergent orbit since later odd points exist.
- The floor on this orbit gives P_inf finite, by (1) => (2).
- Divergence gives distinct T-values by (a). So k -> n_k injects tame times into the positive integers below a fixed bound, and they are finite.
- Only this orbit's floor is used, which yields the per-orbit "Contrapositive".
- Legs E1 and E2 check the ledger on all 352,270 windows for n <= 400 in integer form, and "tame <=> n_k <= n_{s_0} 2^W P_win" for W in {-1, 0, 1, 2, 5, 1/2}.

**2. The (1) <=> (2) constants.**

- Let t_j = 1/(3x_j), which lies in (0, 1/3].
- g(t) = t - ln(1+t) has g(0) = 0 and g' = t/(1+t) >= 0, so ln(1+t) <= t.
- f(t) = ln(1+t) - t + t^2/2 has f(0) = 0 and f' = t^2/(1+t) >= 0, so ln(1+t) >= t - t^2/2.
- t - t^2/2 - (5/6)t = t(1-3t)/6 >= 0 on [0, 1/3].
- Summing gives 3 ln P_p <= S_p <= (18/5) ln P_p. Both sides are nondecreasing in p.
- Legs C1 and C2 certify the displayed bracket itself on 28,561 actual orbit prefixes, which the author never evaluates.

**3. Pigeonhole and distinctness, in (a), which (c) and (e) consume.**

- Unbounded but not tending to infinity means infinitely many indices land in a finite set, so some value repeats.
- T is deterministic, so a repeat gives periodicity from the first occurrence. A periodic orbit is bounded: a contradiction.
- This works whether x_k means odd points or T-values.
- The contrapositive gives distinct values for orbits that are not eventually periodic.
- Dyadic bracket: each x lies in one block, with 2^{-(j+1)} < 1/x <= 2^{-j}. Grouping nonnegative terms is legitimate by Tonelli's theorem.
- Left strictness holds when the sum is finite, as a convergent sum of strictly positive differences. When the sum is infinite both sides are infinite, so the qualifier is needed.
- Legs D1 and D2 check this on 25,814 prefixes, with the block index computed by doubling.

## (d) Strongest attack

**The attack.** Read the parenthetical bound of (e) by the statement's own definition, where x_j is the j-th odd point.

- **Window form** (leg F1): take n_0 = 12, s_0 = 0, k = 1 and W = 0. Then O_1 = 0, P_win = 1, and k = 1 is tame. The tame value is n_1 = 6. The odd-point bound is x_0 * 1 * 1 = 3 < 6, so it fails. The T-clock bound is 12, so it holds.
- **P_inf form:** take any divergent orbit with first odd point a and finite P_inf, and start it at 2^m a. The tame value at k = 1 is 2^{m-1} a, which exceeds a P_inf for large m.

**Why it fails as a refutation.**
1. (e) sets its frame: "on the T-clock fix a base time s_0". N, O_k, "times k" and "tame values" are T-clock objects, and the proof's ledger defines x_k as the T-clock value.
2. The finiteness claim holds under either reading.
3. The P_inf form cannot be witnessed without a divergent orbit.

The result is a notation defect (F2), not a disproof.

**Other attacks that failed:**

- sharpness of 18/5 (the supremum is 1/ln(4/3), and no sharpness is claimed);
- dyadic strictness when the sum is infinite (correctly excluded);
- a recurring multiple of 3, or one arising from even starts (impossible; checked for every n <= 60000);
- whether (c)'s class is empty or wrong (it equals the divergent class);
- whether the "Contrapositive" overreaches (it does, but the proof covers it);
- whether the rerun depends on unfrozen code (no);
- the p = 0 edge (a real defect, but in Conventions context only, F3).

The strongest finding is the dependency reading of the Scope sentence (F1).

## (e) Dependencies

**Reading.** At 2026-11-11T01:24Z the reviewer fetched and read `wiki/standing.md` on the default branch, limited to these rows:

- `| L63 | [quantified drift floor](theory/wall/drift/L63_quantified_drift_floor/_index.md) | wall | proved | 1 |  |`
- `| L92 | [renormalized value identity](theory/spine_potential/L92_renormalized_value_identity/_index.md) | spine_potential | proved | 0 | `Collatz.L92.claim` |`
- `| L326 | [mod3 sieved packing cap](theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md) | g2_divergence | proved | 0 | `Collatz.L326.claim` |`
- `| L683 | [garcia tal floor](theory/spine_potential/L683_garcia_tal_floor/_index.md) | spine_potential | proved | 0 | `Collatz.L683.claim` |`

Every live row is identical to its frozen row. No row carries a stale mark, and no reading was pending.

**Premises of the frozen statement's proof: none.**

- All proofs are self-contained, and no ledger row is cited as a step.
- (e) takes the floor as an explicit hypothesis, which is assumed, not certified: the implication is warranted and the antecedent stays unresolved.
- The statement shows this qualification.
- No consumed row is missing from the assignment's list.

**Each cited row:**

- **L683 (proved, tier 0):** not a premise of the statement or its proof. It is consumed only by the Scope sentence (F1).
  - The composition is valid as an implication, since map, object and quantifier match.
  - As an outright assertion of tame-face exclusion it rests on a tier-0 row, so this review cannot warrant it at tier 1.
  - The visible text gives no tier qualifier. The two standing remarks withheld at exactly that point may provide one, and the grader should check.
- **L63 (proved, tier 1):** context only, re-proved independently for p >= 1.
  - The i-th smallest of p distinct odd positive integers is at least 2i - 1.
  - So ln P_p <= 1/3 + (1/6) ln(2p-1) <= 1/3 + (ln 2)/6 + (1/6) ln p < 1/2 + (1/6) ln p.
  - Leg G1 certifies it for k <= 1500.
- **L326 (proved, tier 0):** context only (Conventions and Remarks), re-proved from (b) and distinctness without L326.
  - At most one multiple of 3, with factor at most 10/9.
  - The other q <= p distinct integers that are ±1 mod 6 have i-th smallest at least 3i - 2.
  - So ln P_p <= ln(10/9) + 1/3 + (1/9) ln(3p-2), which is L326's global cap. It gives the rate 1/9 = (2/3)(1/6) and the O(p^{1/9}) size of tame values.
  - Leg G2 certifies it for p <= 1500.
- **L92 (proved, tier 0):** frame agreement only, not consumed. (I1) and (I2) are re-derived, and checked by B1 and B2 in integer form x_p 2^{e_p} = 3^p x_0 + sum_{j<p} 3^{p-1-j} 2^{e_j}. The "instance of L92" sentence matches L92's statement.

**Prospective reading.** If L683 reaches tier >= 1 with no stale mark, F1 closes. Nothing else depends on any dependency's standing.

## Findings filed
- **F1 (dependency, Scope).** The sentences "L683 supplies its floor hypothesis, so the forward composition gives the tame-face exclusion" and "the floor is supplied by the separate theorem" assert a conclusion resting on L683, which is tier 0 live. The statement and proof do not use it. Repair: make the sentence conditional on L683 and its tier, or confirm that the withheld standing remark does. Until then the tame-face exclusion is not warranted at tier 1.
- **F2 (notation, clause (e)).** x_j is defined as an odd point, but (e) uses x_{s_0} and x_k for T-clock values, beside sum_j 1/x_j over odd points. The definitional reading falsifies the parenthetical bound (witness: n_0 = 12, s_0 = 0, k = 1, W = 0, tame value 6 against bound 3; the P_inf form fails via prepended halvings). Repair: write n_t for T-clock values.
- **F3 (edge case, Conventions).** "ln P_p <= 1/2 + (1/6) ln p" has no p >= 1 restriction. At p = 0, ln P_0 = 0 while ln 0 is undefined (−infinity). L63 itself requires k_p >= 1.
- **F4 (wording, no mathematical effect).**
  - "Contrapositive" labels a stronger per-orbit statement, which is proved.
  - "Exact" constants holds only in the sense "explicit": 18/5 is not sharp, and the supremum is 1/ln(4/3).
  - "Filed form is sharper" mixes two clocks.
  - "Harmonic tail" should say log log p.
  - v_j is left implicit, but it is forced and well defined.
- **F5 (evidence and reproducibility).**
  - Author leg 4 never evaluates ln or the displayed bracket on an orbit; reviewer legs C1 and C2 fill this gap.
  - Leg 6's tame sub-check is implied by its ledger sub-check.
  - The frozen tools import closure reaches `wiki.core` outside the extraction, so the assignment's "all are supplied" is not quite complete. The sealed rerun shows this is immaterial, with identical 8/8 results.

## Verdict

**refutation-failed.** The frozen statement of L325 survived every attack in this report: clauses (a), (b), (c) and (e), every displayed constant and inequality, and its self-contained proof.

- No counterexample, invalid step, unproved load-bearing step or canonical failure mode was found in the statement or its proof.
- Clause (e) is correctly conditional on the floor. The implication is warranted and the floor stays unresolved.
- This verdict does not cover the Scope paragraph's unconditional tame-face exclusion. That sentence rests on L683, at tier 0 live (F1), and needs the conditional wording or the grader's check of the withheld standing remark.
- F2 to F5 are repairs in place. They do not change the truth of the statement in its clause-fixed reading.
