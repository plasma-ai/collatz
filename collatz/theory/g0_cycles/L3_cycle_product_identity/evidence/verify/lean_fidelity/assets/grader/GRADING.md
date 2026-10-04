# Grading of the L3 whole-statement fidelity examination report

> Portable filing edition. The grading and verdict below are the grader's;
> the grade applies to the examiner's sealed original report. An integrator
> edited the grader bullet, three eligibility-table cells and two limit
> sentences and added this notice; RETENTION.json lists every edition change.

**Verdict form: acceptance.** Every claim of the frozen report that bears on its
verdict passes against the frozen subject, the keeper reruns, and the formal
surface. No claim is void. No correction is required. Coverage is whole for the
shared scope, clauses (i)–(v), and the conjunction. The report's own verdict,
**refutation-failed** for whole-statement semantic fidelity of the frozen prose to
`Collatz.L3.statement`, is warranted by the evidence it retains. The standing the
combined evidence supports is stated in the final section; this grading edits and
promotes nothing.

## Grader, inputs, and independence of this grading

- Grader: Claude Fable 5.1 in a fresh, blind and sealed context; no
  incoming-message subscriptions at preparation. Distinct from the registration
  author, from the examiner (the independent examiner), and from the
  operator. I did not author or collaborate on the subject or the report and
  did not build on either.
- Pin: the examined worktree revision of 2026-09-14, not in this repository's
  history, equal to the charter pin line. Canonical origin: the default branch as
  it stood on 2026-09-14T03:01:42Z, a supplied provenance fact.
- All 22 installed inputs and all 11 admitted operating files hash-match the
  commission and the operating-inputs manifest. `git archive <pin> subject` gives
  six files byte-identical to the static inputs and to the keeper's `subject/`.
- Reads outside the inputs and the six subject files: 17, listed with hashes and
  purposes in `ACTUAL_READS.json` (operating pages, `lean/Surface.lean`, toolchain,
  four generic Mathlib definition files inside the pinned mathlib package, charter,
  PREPARE step, operating-inputs manifest). Repository-root
  `SUBJECT_PROVENANCE.json` was hashed only, not read. No excluded material was
  exposed; no channel, network, other package, repository or worktree was used.

## Examiner eligibility and independence, as disclosed

| Disclosure | Finding | Witness |
| --- | --- | --- |
| Reviewer is the independent examiner, separate from the registration author (whose registration commit of 2026-09-14 is not in this repository's history) and its collaborators; no tier asserted; grader not identified to it | pass, as disclosed | REPORT.md "Independence, actual reads, and integrity"; REPORT.json `tier_asserted: null`, `grading: Reserved for a later distinct grader` |
| Blind and sealed configuration, disabled sync and agents, zero ceilings, no incoming-message subscriptions | pass, as disclosed | REPORT.json `subscription_table_empty_at_prepare: true`. My inputs contain no primary isolation evidence (examiner config, incoming-message table); the commission grades independence as disclosed |
| Read set: 31 distinct external files, 19 operating/environment/provenance and 12 generic Mathlib sources; no excluded exposure | pass | Examiner `ACTUAL_READS.json` has exactly 31 entries, all under the examiner worktree; 12 under `lean/.lake/packages/mathlib/`, none in another package; the 12 operating/environment files present in my worktree equal the files at the pin; the `SUBJECT_PROVENANCE.json` copy equals the committed file |
| Operating pages compared to the pin before reading; full `wiki/lean_authoring.md` displayed with truncation, fidelity section fully read | pass; disclosed over-read of an allowed operating page, not contamination | Examiner `ACTUAL_READS.json` `matches_pin: true` on nine pages; the page is in the commission's allowed list |
| Nine package pins match the commission | pass | `git -C lean/.lake/packages/<pkg> rev-parse HEAD` for all nine equals the commission |
| Six subject files extracted with the commissioned `git archive`, hashes matched | pass | Subject table in REPORT.md equals my extraction hashes byte for byte |

Eligibility finding: the examiner is eligible as a non-author reviewer, and I am
eligible as a grader distinct from both. Limit: the examiner's commission text,
the history of its separation from the author, and primary channel records are
not among my inputs; the independence facts are graded as disclosed and
corroborated by the read log.

## Subject fidelity

- The report names the pin, tree, canonical origin, the six paths with bytes and
  SHA-256, and the target `Collatz.L3.claim : Collatz.L3.statement`; all identities
  equal my extraction. It correctly states that the surface contains the statement
  and not the claim theorem.
- Declaration provenance: the eleven declaration spans of `FORMAL_SURFACE.lean`
  (each `def`/`abbrev` through its next blank line, with trailing newline) hash to
  exactly the `declaration_sha256` and `bytes` recorded in `SUBJECT_ORIGIN.json`
  for all eleven names (`collatzTZ` … `statement`). The surface is therefore the
  canonical declaration bodies as root recorded them.
- Every line citation in the report's correspondence table (8–9, 11–13, 15–19,
  28–32, 34–45, 47–53, 55–62, 64–72, 74–75) matches the frozen surface.
- The report examines nothing written after the pin and no other statement.

## Per-claim results

| # | Claim in the report | Result | Witness and reasons |
| --- | --- | --- | --- |
| 1 | Verdict: refutation-failed for whole-statement semantic fidelity | pass | My clause-by-clause check below finds no discrepancy; the contextual readings the verdict depends on are stated in the report |
| 2 | Subject identity table (pin, tree, six hashes) | pass | Byte-equal to `git archive` extraction |
| 3 | Reviewer identity and separation | pass, as disclosed | See eligibility table |
| 4 | 31 external reads, 19 + 12 split, no excluded paths | pass | Counted and classified from the examiner's `ACTUAL_READS.json` |
| 5 | Operating pages and Lean environment match the pin | pass | Hash comparison against my worktree at the pin |
| 6 | (a) Restatement in the reviewer's own words | pass | Preserves nonzero integer domain, traversal length n>0, k as odd visits at positions 0..n-1, minimum over visited values, inherited positivity and k≥1 in (iii)–(iv), the two window conditions, the negative clause |
| 7 | Shared scope: `collatzTZ`, `IsNonzeroTCycleTraversal`, odd positions/count | pass | Lines 8–19: branch on `x % 2 = 0`; nonzero for all j≤n; step equations for j<n; closure; positions filtered by `X j % 2 = 1` on `Finset.range n`; count is the card |
| 8 | (i) ↔ `productIdentity` | pass | ℚ identity `2^n/3^k = ∏_{odd positions}(1+1/(3 X j))`; no sign restriction; indices not values |
| 9 | (ii) ↔ `positiveCycleBound` | pass | Hypotheses `0<k`, `∀ j≤n, 0<X j`; five conjuncts: factors >1, `3^k<2^n` in ℕ, `0<A`, `A≤k·log(1+1/(3m))`, `k·log(1+1/(3m))<k/(3m)`, natural logs; endpoints and strictness as in the prose |
| 10 | (iii) ↔ `approximationForm` | pass | `0 < n/k − logb 2 3 < 1/(3·m·log 2)`; `Real.logb b x = log x / log b` (Base.lean 43–44), so base 2 argument 3; inherited hypotheses repeated |
| 11 | (iv) ↔ `convergentWindow` | pass | Two implications with the same positive hypotheses; antecedents `2k² ≤ 3·m·log 2` (ℝ) and `k² ≤ m` (ℤ); conclusion `∃ j, (n:ℚ)/k = (logb 2 3).convergent j`; `Real.convergent` is the recursive simple-continued-fraction convergent (Basic.lean 323–325), equal to `GenContFract.of` convergents (ContinuedFractions.lean 38–42) |
| 12 | "In particular" is a sufficiency, justified by ln 2 > 2/3 | pass | For m>0 and k²≤m: 2k² ≤ 2m < 3m·ln 2 since 3·ln 2 > 2; `check.py` certifies ln 2 > 2/3 with exact rationals |
| 13 | (v) ↔ `negativeFlip` | pass | Hypothesis `∀ j≤n, X j ≤ −1`; conclusions factors in (0,1), `2^n<3^k` in ℕ, plus `0<k` |
| 14 | Extra `0<k` in (v) follows from the traversal hypotheses | pass | Re-derived: an all-even closed walk gives X n = X 0 / 2^n, so closure forces X 0 = 0, excluded |
| 15 | Conjunction ↔ `statement` | pass | Line 75 equals the manifest pretty-print in `KERNEL_SURFACE.json` |
| 16 | Integer remainder and division: `(−5) % 2 = 1`; both branches divide exactly for every integer | pass | Keeper theorems `negative_odd_remainder`, `map_branch_equations` re-elaborated (exit 0); my mutation to `= −1` fails with "decide proved that the proposition −5 % 2 = −1 is false"; `Int.emod_two_eq_zero_or_one` (Init.lean 279–280) |
| 17 | Minimum over range n+1 has exactly the lower bounds of positions <n | pass | Keeper `min_lower_bounds` kernel-checked; axioms printed as the report states |
| 18 | Count and product are over visits, not distinct values | pass | [1,2,1,2,1]: n=4, k=2, product 16/9 = 2⁴/3²; deduplication gives 4/3; kernel-checked `repeated_positive_product`, `distinct_value_product_is_wrong` |
| 19 | Approximation interface: A/(k ln 2) = n/k − α; A<k/(3m) gives bound 1/(3m ln 2) | pass | Re-derived algebraically |
| 20 | log₂3 is irrational; index-zero convergent is legitimate | pass | 3^b = 2^a impossible by parity; existential over ℕ is unaffected by indexing |
| 21 | Denominator-reduction remark (Legendre interface) | pass | Interface reasoning only; not part of the fidelity verdict; correct as stated |
| 22 | Attack table, eleven rows with exact witnesses | pass | All six traversal witnesses, products, counts and minima recomputed by `check.py` rerun; [1,2,1] product 4/3, 2 ln 2 − ln 3 = ln(4/3) < 1/3 |
| 23 | Strongest attack: universal negative nonconvergence is false | pass | [−1,−1] gives 1 = convergent 0; [−5,−7,−10,−5] gives 3/2 = convergent 2; CF of log₂3 = [1;1,1,2,2,3,1,5,…], convergents 1, 2, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306 certified by the rational-interval leg |
| 24 | Contextual reading of "do not transfer": entailed for (ii)–(iii), vacuous for (iv) | pass, grader concurs | On a negative cycle `2^n<3^k` with k>0 gives A<0 and n/k−α<0, contradicting the (ii)–(iii) conclusions; both (iv) antecedents are false for m≤−1. This is the one interpretive judgment whole coverage depends on; it is disclosed, and the stronger reading is excluded from the verdict |
| 25 | Period counter-reading (least period) does not change the assertions | pass | Repetition scales n, k, A and the bounds by t, keeps m and n/k, and a repeated window implies the primitive window |
| 26 | (e) Dependencies: no corpus theorem in the statement's semantic closure; no live ledger authorized | pass | `KERNEL_SURFACE.json` `depends: []`; the statement uses only its five shared definitions and generic Mathlib objects |
| 27 | Checklist: every canonical mode and named pattern given a verdict; two disciplines addressed | pass | 8 canonical modes and 12 named patterns present, matched against `wiki/verification.md` |
| 28 | Checks: surface, Lean keeper, Python keeper pass; mutations rejected; keeper axioms | pass | My reruns: `check.py` exit 0; `FidelityChecks.lean` exit 0 with the four axiom lines exactly as reported; seven `witnesses.json` mutations, one subject-byte mutation, one Lean-prefix mutation and the Lean remainder mutation all exit nonzero |
| 29 | Rerun instructions are location-independent | pass | Keeper README commands run from the installed copy; `check.py` resolves inputs relative to itself and checks the six subject hashes |
| 30 | Limits (no claim theorem, axiom audit, proof, dependency tiers; finite probes only) | pass | Accurate and complete for the report's scope |
| 31 | REPORT.json summary agrees with REPORT.md | pass | Verdict, per-clause coverage, counts, checks, limits agree |
| 32 | Failed intermediate keeper elaborations were mechanical | not verifiable, not verdict-bearing | Transcripts are excluded; only the retained passing source is relied on |

## Coverage per clause

| Clause | Formal part | Coverage | Grader's own check |
| --- | --- | --- | --- |
| Shared scope | lines 8–22 | whole | map branches, nonzero domain, closure, odd visits, minimum |
| (i) | `productIdentity` | whole | ℚ identity over odd positions |
| (ii) | `positiveCycleBound` | whole | five conjuncts, strictness, natural logs |
| (iii) | `approximationForm` | whole | `logb 2 3`, denominator `3·m·log 2`, inherited hypotheses |
| (iv) | `convergentWindow` | whole | both windows, `Real.convergent` meaning, sufficiency of k²≤m |
| (v) | `negativeFlip` | whole | factors in (0,1), `2^n<3^k`, nontransfer entailed |
| Conjunction | `statement` | whole | equals manifest pretty-print |

## Type/prose correspondence checks performed by the grader

Independently of the report I compared each prose token with the surface: the
map `T` and its parity test (`Int` `%` is Euclidean, kernel-confirmed), the domain
(nonzero integers via `∀ j ≤ n, X j ≠ 0`), period n>0 and closure `X n = X 0`, k as
the cardinality of odd positions in `range n`, `x_min` as `inf'` over `range (n+1)`,
casts (ℚ in (i) and in the convergent ratio, ℝ in (ii)–(iv), ℕ powers), `Real.log`
as the natural logarithm, `Real.logb 2 3 = log 3 / log 2`, and `Real.convergent`
as the simple-continued-fraction convergent. Division by zero cannot arise on the
hypotheses of any clause. I found no quantifier, hypothesis, domain, cast, or
constant that differs from the prose. The formal statement is at least as strong
as the prose at every point where they are not identical (the extra `0<k` in (v);
the "in particular" window stated as its own implication).

## Defects

None requiring correction. Editorial notes for root's filing, not defects of the
verdict: (1) the executed commands in "Checks performed" cite examiner-local
paths, while the keeper README already gives the clone-relative form; (2) the
independence section rests on disclosed configuration inspection whose primary
records are not in this packet.

## Warranted standing under TIER_LAW.md (combined evidence)

The combined supplied evidence supports a **whole-statement kernel warrant** for
L3, not a partial one, and therefore supports tier 2 eligibility, on these legs:

1. **Declaration exists.** `KERNEL_SURFACE.json` (manifest row as of
   2026-09-14T03:01:42Z) lists `Collatz.L3.statement` and `Collatz.L3.claim`; the
   claim's type is the statement constant by the claim-surface rule the audit
   enforces. `DEPENDENCY_STANDING_CURRENT.json` (the default branch as it stood
   on 2026-09-14T06:34:12Z, read at 2026-09-14T06:45Z) records the Lean tree
   unchanged from the origin's.
2. **Axiom audit.** The manifest row's axioms are exactly `propext`,
   `Classical.choice`, `Quot.sound`. `KERNEL_AUDIT_HISTORY.json` projects a dated
   `collatz gate --lean --strict` pass (exit 0, "lean build+audit" PASS) at the same
   revision and Lean subtree. This is a receipt projection, not a replay; it is
   evidence that the audit passed, not a clean-checkout gate citation.
3. **Whole-statement fidelity by a non-author.** The accepted report establishes
   semantic fidelity of the 868-byte prose to `Collatz.L3.statement`, whose eleven
   declaration bodies hash-match the canonical declarations recorded in
   `SUBJECT_ORIGIN.json`. Coverage is whole, including the consequence sentences
   under the documented reading of "do not transfer".
4. **Dependencies.** Kernel `depends` is empty. Page-declared L1 and L2 stand at
   tier 2, proved, with no stale mark, in the current standing as of
   2026-09-14T06:34:12Z.
   L3 currently stands proved at tier 1.

Conditions that remain root's at filing, none of which this grading discharges:
(a) cite a clean-checkout gate at the adopted revision run by a non-author, as
`lean/README.md` requires at tier-2 promotion; (b) bind the identity of the five
shared bare-namespace definitions (`collatzTZ`, `IsNonzeroTCycleTraversal`,
`shortcutTraversal*`) to the adopted revision, because the manifest's
`sha256Unfolded` does not track bare-namespace constants; the `SUBJECT_ORIGIN.json`
hashes confirmed here do this as of 2026-09-14T03:01:42Z; (c) name the reviewer
and this grader on the claim card and file the report, keeper and this grading
under the claim's `evidence/verify/`. If (a) cannot be cited, the evidence still
supports the present tier 1 with the whole-statement fidelity finding recorded;
nothing in the evidence supports less than tier 1.

## Limits of this grading

- The examiner's commission, the history of its separation from the author and
  primary isolation records were not supplied; independence is graded as
  disclosed and corroborated by the read log and hash matches.
- The canonical checkout was excluded; the surface-to-canonical link rests on
  `SUBJECT_ORIGIN.json` and the manifest row, both root-supplied, cross-checked
  internally as described.
- No Lean check was executed on the canonical tree; keeper reruns used the
  standalone files under the pinned toolchain and cache.
- This is a grading of the report, not a second examination or a proof
  verification; it asserts no tier and edits no corpus metadata.
