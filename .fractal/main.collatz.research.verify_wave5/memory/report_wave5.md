---
name: report_wave5
desc: Fresh-context adversarial verification report for KAPPA, WELDMIN, FIFTH, and DICHOTOMY at frozen pin 078a0492.
tags: []
sources: []
created: 2026-07-31T12:00:00Z
updated: 2026-07-31T09:47:52Z
---

# report_wave5

## Header block

- **Verify vehicle:** `main.collatz.research.verify_wave5`.
- **Commissioning parent:** `main.collatz.research`; because the
  commissioning chain authored or repaired every lot, the independent
  countersigning grader is `main.collatz`.
- **Frozen branch and commit:** `main.collatz.research` at
  `078a0492eb6911dc3263b4f392ff34aa1f0e526e`.
- **Artifact discipline:** every target byte was obtained by
  `git archive 078a0492eb6911dc3263b4f392ff34aa1f0e526e <paths> | tar -x`;
  no target was read from a working tree. Blob hashes of the five target
  `_index.md` pages matched the pin.
- **Lot A target:** `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`
  and its complete `evidence/` tree.
- **Lot B targets:** `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index.md`
  with its complete `evidence/` tree, and
  `math/models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/_index.md`
  with its complete `evidence/` tree.

- **Lot C targets:** `math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index.md`, its `evidence/_index.md` and evidence tree, and `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/main.py`.
- **Lot D targets:** `math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/_index.md`,
  `receiver_dichotomy.md`, `g1_statement_draft.md`, and the complete
  `evidence/` tree beside them.
- **Context read, not targeted:** the pinned `_index.md` pages for L527, L528,
  L529, L19, L568, L577, L683, and L146 named in the commission.
- **Excluded surfaces:** every prior verification-record section and every
  pinned `evidence/verify/` tree was treated as record, never as a target or
  evidence.
- **Preserved harness:** `.fractal/main.collatz.research.verify_wave5/memory/harness/`;
  machine-readable results are under its `results/` directory.
- **Aggregate rerun command:**

  ```sh
  .fractal/main.collatz.research.verify_wave5/tmp/venv/bin/python \
    .fractal/main.collatz.research.verify_wave5/memory/harness/run_all.py \
    --artifact-root .fractal/main.collatz.research.verify_wave5/tmp/artifact \
    --results-dir .fractal/main.collatz.research.verify_wave5/memory/harness/results
  ```

  The fresh aggregate run returned 0 in 1.717 seconds and printed
  `WAVE5_DISJOINT_HARNESS_PASS`. All verifier decisions use arbitrary-precision
  integers or `fractions.Fraction`; floats occur only in display text.

## Independence

The four isolation facts were read from command output rather than inferred.

1. **Committed-clean/no merge:** PREPARE printed `nothing to commit, working
   tree clean`; `MERGE_HEAD` was absent; and
   `git log --merges main.collatz.research..HEAD` printed nothing. Execute
   subsequently wrote only this node's authorized memory, harness, plan, and
   scratch surfaces.
2. **Merge-base unmoved:** both the baseline and the pre-verdict recheck gave
   `078a0492eb6911dc3263b4f392ff34aa1f0e526e` for
   `git merge-base HEAD main.collatz.research`.
3. **Pin resolves:** `git cat-file -e
   078a0492eb6911dc3263b4f392ff34aa1f0e526e` succeeded, and `rev-parse`
   returned that exact commit.
4. **Frozen bytes:** all 105 extracted files came from `git archive` at that
   pin. No target read used the live checkout.

At the first PLAN and on subsequent checks, `fractal radio subs` printed only
its header: the subscription table was empty, and nothing was unsubscribed.
Inbox metadata printed `0 unread (0 total)` and `[]`. **Inbox-arrival UUIDs:
none.** No inbox body was opened, no message was answered, and no channel was
subscribed before filing.

The verification order was A, B, C, D solely because the docket prescribed
that order. The four lots are mutually independent; there is no
batch-internal citation and no cycle. Lot A's tree happens to host Lot C's
docstring surface, but that shared location is not a premise.

## Lot A claim KAPPA — (a)–(e)

### (a) Restatement

KAPPA is the whole pinned compression package: the exact cross-place identity
\(B-n-T_p=k_p/R_{p+1}\); the growing-run word
\(A_2^{N_2}A_3^{N_3}\cdots\), with \(A_j=1^{2j}0^j\) and
\(N_j=12H_j\), satisfying DIV*, H1, and FLOOR while its own periodizations
make \(B_R\) Liouville with \(c=2^{36}/3^{23}<3/4\); and the compression law
\(\kappa(v)=(P+1)/H(v)\), including the conditional mixed-plateau clause,
the critical-band carry pricing, the \(\Delta\in\{1,2\}\) triangle
obstruction, and the advertised 18-check evidence leg.

### (b) Item-by-item checklist

| Audit mode | Verdict |
|---|---|
| “almost all” quietly upgraded to “all” | **not-applicable**: the construction and algebra have explicit quantified domains. |
| induction that presupposes termination | **not-applicable**: the word is generated by a closed recurrence, not a terminating-orbit induction. |
| probabilistic or averaging heuristics presented as proofs | **passes**: the Liouville and triangle estimates are exact rational inequalities. |
| circular use of a statement equivalent to Collatz | **passes at the stated scope**: the F-TIF/L527 equivalence and the mixed-plateau closure are labeled conditional rather than used to close L527. |
| exceptional sets dropped from density arguments | **not-applicable**: no density-to-universal inference carries KAPPA. |
| 2-adic conjugacy misuse | **passes**: the package explicitly declines positive-integer realizability and 2-adic integrality for the plateau witness. |
| finite verification cited beyond base-case coverage | **passes for the mathematical construction**: monotonicity is formula-driven, not extrapolated from sampled \(j\). |
| relaxed/averaged convergence substituted for the actual orbit | **not-applicable**: the real Bernstein series and exact word are the stated objects. |
| Model-class transport instead of entailment | **not-applicable**. |
| Uniformity over an infinite family from finitely many instances | **passes mathematically**: \(N_j=12H_j\) and the tail estimates quantify over all stages. |
| Consequence sentences are claim surfaces | **fails on the evidence consequence, and is at least ambiguous on IX(e)**: “18 exit-determining exact checks” is false; the stronger phrase “bounded carry is not necessary for \(B=n\)” has no exhibited \(B=n\) object. The latter reading is not needed for the verdict. |
| Sequence quantifiers carry inventory bounds | **passes**: block indices, one-indices, completion lengths, and the mixed-plateau hypothesis are named. |
| Reproducibility notes are claims | **fails**: the checker uses decisive binary-float fields at lines 210, 221, and 371, contrary to “floats confined to report strings”; N5b at lines 517–523 has predicate literal `True`. |
| Verdict words spelled in full | **passes in this report**. |
| Certified-bracket functions fail loudly | **not-applicable**: no capped enclosure is used as a certificate. |
| A harness leg with no failing input is decoration | **fails**: changing N5b's claimed boundary from true \(\{1,2\}\) to false \(\{7,8\}\) still returns 0 and prints PASS. |

Under the pointed-elsewhere rules, no orbit-ensemble significance claim calls
for deduplication. The evidence-tests-its-own-clauses rule **fails** at N5b:
the predicate is independent of the sentence it purports to check.

### (c) Weakest steps re-derived

1. **Plateau separation.** Directly expanding 21,672 bits (14,448 ones) gives
   the first differing one at indices \((196,294,292)\). With
   \(F_2=65/17\), \(\rho_2=64/81\), and \(N_2=48\), direct common-denominator
   summation gives
   \[
   0<F_2-B<4\rho_2^{48}<3^{-2H_2},
   \qquad c=3(8/9)^{12}=2^{36}/3^{23}<3/4.
   \]
   The stage formulas make both run lengths tend to infinity and make the
   block minima of \(P_N\) tend to infinity.
2. **Compression/triangle arithmetic.** Independent exact values begin
   \[
   \kappa=48,\ 2408/33,\ 175278/1807,\ldots
   \]
   and increase, while
   \[
   \rho(1)=2,\qquad \rho(2)=10/9,\qquad \rho(3)=6/7.
   \]
   Thus an absolute-value triangle estimate cannot close the two witnessed
   small-\(\Delta\) cases.
3. **Evidence fidelity.** The preserved source mutation changes only N5b's
   asserted set to \(\{7,8\}\). The pinned checker still returns 0 and prints
   the false sentence as PASS. This is a direct counterexample to the package's
   evidence-coverage claim.

### (d) Strongest attack and disposition

The strongest attack **succeeded**: it changed the mathematical content named
by N5b while leaving its tautological predicate untouched. The false version
still passed. A separate attack on the plateau construction failed—the direct
bit expansion reproduced its separation and Liouville inequalities. The
IX(e) nonvacuity criticism is secondary and reading-dependent; the evidence
counterexample alone decides the package.

### (e) Dependency check

The live parent ledger, SHA-256
`c043e3278164b2deaee0271ccf42725418f1af5dc452ef94394430dc09c51000`,
has L577, L582, and L683 proved at tier 1 with no stale mark. These cover the
anchor facts, finite-word completion context, and FLOOR input actually
consumed. L527 is the open target, not a premise. L600 and L601 stand at tier
0: the page uses L600 as context and explicitly makes its F-TIF/L601 reading
conditional. Under the intended conditional/definitional reading, they are
not consumed tier-\(\ge1\) premises. Under a stronger reading that imports
L601's equivalence or L600's theorem as independently warranted, (e) would
**fail now** and would pass only if the cited row later stood at tier
\(\ge1\); KAPPA makes no such stronger conclusion. The package is already
refuted independently of this dual reading.

## Lot A — disjoint reproduction leg

The author periodizes by composing affine block maps. The verifier instead
materializes bit positions and performs one direct exact Bernstein
accumulation, so a block-composition or exponent-index bug is not shared.
`lot_a_disjoint.py` also runs the content mutation. Its result is
`.fractal/main.collatz.research.verify_wave5/memory/harness/results/lot_a.json`.

## Lot A — verdicts

**KAPPA: refuted-as-stated.** The core cross-place and plateau mathematics
survived, but the package as filed falsely advertises an exact,
exit-determining 18-check evidence surface: N5b is decorative and three
verdict predicates use binary floats.

## Lot B claim WELDMIN — (a)–(e)

### (a) Restatement

WELDMIN comprises both repaired leads. WELD deletes the former “from rung 5
on” forcing extrapolation, records the exact \((65,41)\) principal-sheet
counterexample, strengthens five gates, and retains the fenced lift/band
dichotomy. MINGAP replaces T3 float comparison by `Fraction`, marks the
\(b(P)\ge5\) helper superseded in favor of the \(b(P)\ge6\) carrier, and
records the intended refreshed JSON while retaining the mod-\(Q\) invariant,
the exact \(6b(P)\) floor within its stated compiler discipline, and the
boundary witness.

### (b) Item-by-item checklist

| Audit mode | Verdict |
|---|---|
| “almost all” quietly upgraded to “all” | **passes**: exhaustive domains and finite-only observations are separately labeled. |
| induction that presupposes termination | **passes**: nontermination is certified by monotone replay; termination cases are finite-state/counter arguments, not assumed. |
| probabilistic or averaging heuristics presented as proofs | **not-applicable**. |
| circular use of a statement equivalent to Collatz | **passes**: the band route is explicitly classified as a restatement of L527, not a reduction. |
| exceptional sets dropped from density arguments | **passes**: word-space and value-space exceptional sets are fenced as different spaces. |
| 2-adic conjugacy misuse | **passes**: the principal-sheet sign and the \(-\widehat X\) orbit are tracked explicitly. |
| finite verification cited beyond base-case coverage | **passes**: the 40 weld samples and finite program screens are labeled finite; the general \(6b(P)\) statement has a separate argument. |
| relaxed/averaged convergence substituted for the actual orbit | **not-applicable**. |
| Model-class transport instead of entailment | **passes**: bisimulation, step-exact, orbit, and reachability grades are separated. |
| Uniformity over an infinite family from finitely many instances | **passes**: the finite \(q\le3\) compiler census is corroboration, not the carrier of the general formula. |
| Consequence sentences are claim surfaces | **passes**: the false rung-5 consequence is deleted and replaced by its exact witness; no replacement forcing claim is made. |
| Sequence quantifiers carry inventory bounds | **passes**: rung, modulus, state count, seed grid, and compiler-grade bounds are stated. |
| Reproducibility notes are claims | **passes**: the weld driver, seven-mutant audit, 207-line mingap aggregate, and refreshed JSON all reproduced. |
| Verdict words spelled in full | **passes in this report**. |
| Certified-bracket functions fail loudly | **not-applicable**. |
| A harness leg with no failing input is decoration | **passes**: all seven weld mutants died at named predicates; reverse enumeration and semantic JSON comparison have explicit mismatches that fail. |

No merged-orbit significance statistic is used, so the dedupe-before-testing
rule is not applicable. Each retained repair clause has an exit-determining
leg; the evidence-tests-its-own-clauses rule passes.

### (c) Weakest steps re-derived

1. **Exact weld counterexample.** With
   \(D=|2^{65}-3^{41}|=420491770248316829\) and \(\nu=5704<2^{19}\),
   \[
   \widehat X=\nu D\bmod 2^{65}=408327914157482536
   \]
   and
   \(2^{2401340274730607}\equiv\widehat X\pmod D\).
   A forward digit recurrence has nineteen zero band digits and state
   \(-65\cdot2^{46}\), whose magnitude is below \(D\). This directly
   contradicts the deleted extrapolation.
2. **T3 repair.** Exact ratios \(k/2^k\) are decreasing after their initial
   tie and the terminal value is
   \(20/2^{20}=5/262144<1/50000\), by integer cross multiplication.
3. **MINGAP finite endpoint.** Reverse generation gives exactly
   \(13^2=169\) two-state and \(25^3=15625\) three-state programs. Greatest
   bisimulation is computed by deleting incompatible state pairs, a different
   fixed-point direction from signature refinement. The five-observation
   quotient argument and its zero-branch/monotone-replay cases rule out
   \(b(P)=5\), leaving the current carrier \(b(P)\ge6\); the preserved JSON
   matches this status and marks the older \(b\ge5\) helper superseded.

### (d) Strongest attack and why it failed

The strongest attack rebuilt the finite program space in reverse and computed
the greatest bisimulation relation by pair deletion, rather than accepting
the author's partitions. It found the same program counts, halting/replay
census, \(b(P)\ge6\) endpoint, and JSON semantics. On WELD, a direct modular
power plus digit recurrence reproduced the counterexample without enumerating
the coset. No conflicting cell or missing mutation tooth was found.

### (e) Dependency check

L19 is proved tier 1 and supplies only the tag-system setting; L315 is proved
tier 2 and is context. The repaired mod-\(Q\), bisimulation, \(6b(P)\), T3,
and boundary arguments are self-contained within the stated compiler
discipline. L600 and L601 are tier 0 but are explicitly context/conditional
interfaces, not proof premises; L568's dictionary is independently re-derived
in the form used. Published compiler benchmarks are quoted only with their
grades and do not carry the repaired finite claims. No load-bearing cited row
is stale or below tier 1.

## Lot B — disjoint reproduction leg

For WELD, the author enumerates a coset orbit; the verifier uses one modular
exponentiation and a forward digit recurrence. For MINGAP, the author uses
forward program generation and signature refinement; the verifier reverses
both program traversal and the bisimulation fixed point. These routes cannot
share a coset-enumeration cutoff or a partition-signature bug. The result is
`.fractal/main.collatz.research.verify_wave5/memory/harness/results/lot_b.json`.

## Lot B — verdicts

**WELDMIN: refutation-failed.** The exact deleted extrapolation, strengthened
gates, Fraction repair, superseded-helper disclosure, refreshed output, and
retained fenced mathematics survived the exhibited attacks.

## Lot C claim FIFTH — (a)–(e)

### (a) Restatement

FIFTH is three narrow repairs: the transport page now rejects an endpoint-only
binder law and records the exact \((5,3)\to(8,5)\) plus-sheet interior
argmin; its evidence index says `three_twist.py` has five named checks; and the
tail-fed aggregate docstring gives only an environment-dependent runtime
warning.

### (b) Item-by-item checklist

| Audit mode | Verdict |
|---|---|
| “almost all” quietly upgraded to “all” | **passes**: the census is exactly fourteen recorded cells, not all rungs. |
| induction that presupposes termination | **not-applicable**. |
| probabilistic or averaging heuristics presented as proofs | **not-applicable**. |
| circular use of a statement equivalent to Collatz | **not-applicable** to the repaired surfaces. |
| exceptional sets dropped from density arguments | **not-applicable**. |
| 2-adic conjugacy misuse | **passes**: the guard and representative family are exact modular statements. |
| finite verification cited beyond base-case coverage | **passes**: the page explicitly disclaims unrecorded rungs and other denominator mechanisms. |
| relaxed/averaged convergence substituted for the actual orbit | **not-applicable**. |
| Model-class transport instead of entailment | **not-applicable**. |
| Uniformity over an infinite family from finitely many instances | **passes**: no uniform all-rung binder conclusion is claimed. |
| Consequence sentences are claim surfaces | **passes**: the old endpoint-only consequence is absent and the replacement names the interior witness and complete argmin sets. |
| Sequence quantifiers carry inventory bounds | **passes**: the strict guard makes the exponent domain finite and the seven-pair inventory is stated. |
| Reproducibility notes are claims | **passes**: the count is exactly five and the runtime sentence makes no ceiling claim. |
| Verdict words spelled in full | **passes in this report**. |
| Certified-bracket functions fail loudly | **not-applicable**. |
| A harness leg with no failing input is decoration | **passes**: a false first-cell argmin \(\{0\}\) is rejected. |

There is no orbit-ensemble significance claim, so deduplication is
not-applicable. The repaired sentences are each checked by a predicate that
would fail if changed, satisfying evidence-tests-its-own-clauses.

### (c) Weakest steps re-derived

1. Generate every global \(3\)-smooth witness \(3^i2^r<D\) once, then
   distribute it to every split \(r=t+j\). This reverse exhaustion gives
   pair counts
   \[
   58,1304,5880,32128,92328,191268,1257096
   \]
   and total \(1,580,062\), with zero aggregate improvements in all fourteen
   sheets.
2. At the first plus sheet, multiplier \(3\) gives \(z=2\), raises the
   \(t=0\) bound \(3\to8=y_0\), but leaves aggregate \(3\) uniquely at
   \(t=1\). The next plus argmins are exactly \(\{0,\ldots,3\}\) and
   \(\{0,\ldots,10\}\); the corresponding minus argmins are uniquely
   \(t=T\).
3. AST inspection, without executing the cited checker, finds exactly five
   top-level checks named N2(i), N2(i-b), N2(ii), N2(iii), N2(iv). The tail
   driver docstring contains “may take several minutes depending on the
   environment” and expressly disclaims an environment-independent ceiling.

### (d) Strongest attack and why it failed

The strongest attack reversed the enumeration to hunt the exact bug class
that had produced the former cutoff/endpoint error: the author loops by
offset, while the verifier generates smooth witnesses globally and pushes
them backward to offsets. It nevertheless reproduced every count and argmin.
The source inventories also matched literally and structurally.

### (e) Dependency check

L261 is proved tier 2 and L146 is proved tier 1; both have no stale mark.
L568 is proved tier 0 but supplies the named conductor/coset coordinate
dictionary only; the repaired census algebra was re-derived from the displayed
integers. L419 is refuted context, not a premise, and L580 is expressly
disclaimed. **Dual reading:** if L568's BOTH-SIGNS or missing-bound clauses
were consumed as theorems beyond coordinates, (e) fails at its current tier 0;
under a future tier-\(\ge1\), non-stale reading it would pass. The three FIFTH
repairs consume no such stronger reading.

## Lot C — disjoint reproduction leg

The author's enumeration direction is
\((t,i,j,\delta,\sigma)\). The verifier enumerates a unique global smooth
witness \((i,r)\), distributes it to all \(r=t+j\), and updates both signs
together. An offset cutoff cannot be shared. The result is
`.fractal/main.collatz.research.verify_wave5/memory/harness/results/lot_c.json`.

## Lot C — verdicts

**FIFTH: refutation-failed.** The corrected binder sentence, five-check
inventory, and environment-hedged runtime sentence all survived.

## Lot D claim DICHOTOMY — (a)–(e)

### (a) Restatement

DICHOTOMY is the complete dead-receiver filing: diagonal collapse in
\(\mathrm{GL}_2(\mathbb Z[1/6])\); left-quotient unipotent erasure; the four
place/coset conventions and exact left/right cusp formulas; the integrality
short-vector bound; L683-conditional total escape via S-arithmetic Mahler;
the claimed strict \(O(\log n)\) thick phase; the Diophantine dictionary and
escape-rate rename; six reopening requirements; the four-leg probe; and the
purported G1-D refutation with a three-gap G1-A draft and scoped
\(e^*\)-ceiling.

### (b) Item-by-item checklist

| Audit mode | Verdict |
|---|---|
| “almost all” quietly upgraded to “all” | **not-applicable**: no almost-everywhere premise is upgraded. |
| induction that presupposes termination | **not-applicable**. |
| probabilistic or averaging heuristics presented as proofs | **passes**: no probabilistic heuristic carries a theorem. |
| circular use of a statement equivalent to Collatz | **passes**: L528/L529 are targets/context, not premises. |
| exceptional sets dropped from density arguments | **not-applicable**: no exceptional-set deletion carries a conclusion. |
| 2-adic conjugacy misuse | **passes**: the unipotent erasure and dyadic scaling are direct ring calculations. |
| finite verification cited beyond base-case coverage | **fails**: `THICK_PHASE_IS_O_LOG_N` is printed after checking only seven terminating orbits and only `last < steps`. |
| relaxed/averaged convergence substituted for the actual orbit | **passes**: the empirical-measure conclusion is explicitly a vague/subprobability escape statement, conditional on Mahler. |
| Model-class transport instead of entailment | **passes**: G1-A is stated as an open interface, not inferred from symbolic entropy. |
| Uniformity over an infinite family from finitely many instances | **fails**: L683 provides \(A(n)<\infty\) separately, with no uniform control in \(n\). |
| Consequence sentences are claim surfaces | **fails twice**: the same-coset iff contradicts Theorem B(i), and the claimed refutation of universal G1-D lacks an inhabited antecedent. |
| Sequence quantifiers carry inventory bounds | **fails for \(O(\log n)\)**: the hidden orbit-dependent quantity \(A(n)\), hence \(s_k/n\), is not uniformly bounded. |
| Reproducibility notes are claims | **fails**: the thick-phase sentinel does not test the bound named by the sentinel. |
| Verdict words spelled in full | **passes in this report**. |
| Certified-bracket functions fail loudly | **not-applicable**. |
| A harness leg with no failing input is decoration | **fails**: replacing every displayed predicted logarithmic value by \(-10^{100}\) still returns 0 with the same sentinel. |

The deterministic seed family makes the dedupe-before-testing significance
rule not-applicable. The evidence-tests-its-own-clauses rule **fails** for the
thick-phase leg: its sole predicate is unrelated to logarithmic growth.

### (c) Weakest steps re-derived

1. **Explicit internal counterexample.** For seed \(n=3\),
   \(a_0=0\), \(g_0=I\), while
   \(a_1=1\) and
   \[
   g_1=\begin{pmatrix}3/2&1/2\\0&1\end{pmatrix}
      \in\mathrm{GL}_2(\mathbb Z[1/6]).
   \]
   Therefore both \(S_3=\{\infty,2,3\}\) left cosets are the identity although
   \(a_0\ne a_1\). This refutes the iff at
   `math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/receiver_dichotomy.md:78-95`;
   Theorem B(i) on the same page supplies the second half of the contradiction.
2. **Surviving receiver algebra.** Factoring
   \(g_k=u_k\operatorname{diag}(3^{a_k}/2^k,1)\) with
   \(u_k\in\mathrm{GL}_2(\mathbb Z[1/2])\) proves Theorem A. For the right
   reading, dyadic rescaling to a primitive integer vector gives exactly
   \[
   x\equiv x_ky\pmod{3^{a_k}},\qquad
   m^R=\lambda_1/3^{a_k/2}.
   \]
   A direct residue-box scan—not basis reduction—verified 43 rows, and
   \((x_k,1)=g_k(n,1)^T\) gives \(\lambda_1\le x_k\).
3. **Escape versus thick-time uniformity.** At odd steps
   \[
   n+s_{k+1}=(n+s_k)\left(1+\frac1{3x_k}\right).
   \]
   L683 therefore gives bounded \(s_k\) for each divergent orbit and hence
   exponential \(m^R\to0\). The primary S-arithmetic Mahler criterion supports
   escape from every compact set. But the same calculation yields only
   \[
   k\le c^{-1}\!\left[
      \log_2 n+
      \log_2\!\left(1+\frac{A(n)}3e^{A(n)/3}\right)+1
   \right],
   \quad c=1-\tfrac12\log_2 3.
   \]
   L683 asserts \(A(n)<\infty\) pointwise, not a uniform bound in \(n\).
   The \(O(\log n)\) conclusion does not follow.

The named external interface survived audit: Theorem 1.1 and Lemma 4.5 of
[Kleinbock–Shi–Tomanov, *S-adic version of Minkowski's geometry of numbers
and Mahler's compactness criterion*](https://arxiv.org/abs/1111.0163) give
Mahler separation from zero and balance content against norm by an \(S\)-unit.
After determinant normalization, this is the direction Corollary D consumes.

### (d) Strongest attack and disposition

The named Mahler attack **failed**: the primary theorem supports the required
compactness implication. Stronger internal attacks succeeded. The
\(S_3\) pair \(k=0,1\) refutes the unrestricted iff. The G1-D paragraph proves
only that its conclusion is impossible; without a divergent/pd/positive-entropy
witness, the universal implication may be vacuously true. Finally,
the absurd-prediction mutation proves that the thick-phase evidence is
decorative.

### (e) Dependency check

The live ledger has L146, L31, and L683 proved at tier 1, without stale marks.
L146 supplies the affine prefix identity, L31 the drift vocabulary used by
the rename, and L683 the only in-tree premise in Corollary D. The
S-arithmetic Mahler interface is external and was checked from the primary
source above. L528/L529 are open targets/context. L527 supplies a written
definition in the G1-A draft, not a theorem premise. Thus the surviving
Theorems A–C and L683-conditional escape pass (e); the package nevertheless
falls on its own false and unsupported consequences.

## Lot D — disjoint reproduction leg

The author's \(\lambda_1\) algorithm is exact Lagrange–Gauss reduction with a
completeness bound. The verifier instead scans every second coordinate in the
Minkowski-certified square of radius \(\lfloor\sqrt{3^a}\rfloor+1\) and tests
the two least absolute first-coordinate representatives. A reduced-basis bug
cannot be shared. The same leg checks prefix matrices, inverse-cocycle order,
the shadow product, the explicit \(S_3\) counterexample, and the thick-driver
mutation. Its result is
`.fractal/main.collatz.research.verify_wave5/memory/harness/results/lot_d.json`.

## Lot D — verdicts

**DICHOTOMY: refuted-as-stated.** Three independent failures suffice: the
unrestricted same-coset iff is explicitly false; G1-D is not refuted without
an inhabited antecedent; and the strict \(O(\log n)\) statement lacks the
uniform input it needs while its named checker does not test it. The diagonal
collapse, Theorems A–C after removing the false iff gloss, the
L683-conditional \(m^R\) escape, the Mahler interface, the inverse-cocycle
order, and the six reopening requirements survived.

## Attacks that failed

- KAPPA's direct cross-place identity, plateau schedule, Liouville constant,
  increasing compression ratios, and \(\Delta=1,2\) triangle obstruction
  survived exact independent arithmetic.
- Every WELDMIN attack failed: direct modular/digit reconstruction, reverse
  program generation, greatest-bisimulation deletion, exact T3 comparison,
  and mutation review agreed with the repaired package.
- FIFTH's reverse enumeration found no omitted multiplier, cutoff error, or
  endpoint-only residue; its three repair surfaces match.
- DICHOTOMY's named Mahler interface survived primary-source audit. The
  diagonal collapse, unipotent erasure, right congruence lattice, integrality
  vector, and pointwise L683-conditional escape also survived.

## Verdict summary

| Lot | One package claim | Candidate verdict | Decisive reason |
|---|---|---|---|
| A | KAPPA | **refuted-as-stated** | decorative N5b and false exact/reproducibility claim |
| B | WELDMIN | **refutation-failed** | both repairs and retained fenced mathematics survived disjoint reconstruction |
| C | FIFTH | **refutation-failed** | corrected binder/count/runtime surfaces reproduced exactly |
| D | DICHOTOMY | **refuted-as-stated** | false unrestricted iff, vacuous G1-D refutation, and unsupported/decorative \(O(\log n)\) leg |

These are candidate verifier verdicts only. They assert no tier and make no
promotion; grading and any tier action belong jointly to the commissioning
parent and countersigning root.

***
