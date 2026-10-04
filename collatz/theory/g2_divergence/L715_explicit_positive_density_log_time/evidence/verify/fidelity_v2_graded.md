---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_graded
desc: |
  Independently graded whole-statement fidelity of the frozen v2 L715
  ordinary-map statement, exact arithmetic constants and public interface.
created: 2026-09-07T16:39:50Z
updated: 2026-09-07T16:39:50Z
---

# theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_graded

***

**Grading ruling: pass. Fidelity verdict: refutation-failed.** This is the graded account of the exact submitted fidelity report, published in edited form as the [reviewer report](fidelity_v2_report.md). It is distinct from that submitted report and explicitly retains its material limitations. The independent grader recommends tier 2 together with the successful non-author clean-checkout kernel gate. This account supplies the whole-statement fidelity assessment; the claim card records its adopted standing. It does not claim an independent analytical proof or a tier-1 proof audit.

**Publication note.** This filed account derives from the independent grading report and its proposed durable account. Publication removes runtime identifiers and administrative counts, normalizes headings and references, supplies clone-relative reproduction instructions, and identifies every frozen input by repository path and date rather than by file digest. In this edition the inventory `../assets/fidelity_v2/subject.json` and the assets `native/manifest-L715.json`, `paper-identity.json` and `source/excerpt-index.json` were edited to remove digest members, and the reproduction helpers `independent/source-manifest.json`, `independent/README.md` and `independent/reproduce.py` were edited to drop their per-file digests and the digest check that read them; every other preserved asset is byte-identical to the filed file, except that the nine governing-policy pages, byte-identical to the committed files as they stood on 2026-09-07T12:32:13Z, the native source time, are cited by path and date in `subject.json` instead of being kept as copies, and two comment spellings in `independent/Fidelity.lean` and `independent/FidelitySpec.lean` are written in American English under convention 9 with no declaration changed; the mathematical fields of the four edited subject files (byte ranges, statement digests, identity fields) are unchanged. `native/manifest-L715.json` is the L715 row of `lean/Manifest.json` as `lake exe audit --emit` wrote it at the native source state of 2026-09-07T12:32:13Z; its `statement.sha256` and `statement.sha256Unfolded` fingerprints are that tool's own output for the audited statement and are kept as part of the reviewed subject. The mathematical findings and limitations are unchanged. The [reviewer report](fidelity_v2_report.md) is separately retained with its editorial omissions identified; this graded account governs the evidentiary weight of its historical claims.

The native source is the default branch as it stood on 2026-09-07T12:32:13Z. The source-plus-assets revision is `f1f9195dffcd7b88641c4eb84eb7f0cfb2247aa6`. The grader's frozen package (of 2026-09-07, not retained in this history) adds only grading inputs. All three carry the Lean tree as it stood on 2026-09-07T12:32:13Z. The native source state is in this repository's history; the source-plus-assets and grader-package revisions are not. The exact reviewed pages are preserved as plain files under `../assets/fidelity_v2/`: the recoverable expressions, native definitions, statement and consequence extracts, environment pins and full-card source record that [the frozen subject inventory](../assets/fidelity_v2/subject.json) lists by asset path and original path; the governing-policy pages it lists are the committed files as they stood on 2026-09-07T12:32:13Z, cited by path and date. These historical identities identify provenance; reproduction uses the retained assets and the native proof in this repository and does not require private Git history. No link expands the mathematical audit scope.

The reviewer was a fresh Claude Fable 5.1 context; the distinct non-author grader was a fresh Astra (`gpt-6-astra`) context. Neither had an earlier authorship or collaboration role in this assessment. The grader checked the report and input identities, governing commission, actual instructions and available continuity records. No excluded mathematical input or steering was found. An attempted broad dependency search was rejected by the shell before execution. Historical process-argument capture was incomplete. Closure and byte-stability checks were point-in-time observations. These limits do not constitute mathematical proof or establish complete historical visibility.

The whole statement and every public consequence were in scope. The v2 card describes `M_bound` as a fixed auxiliary natural in a closed arithmetic recipe; it imposes no caller-selected constant and no extra fidelity obligation to prove a proof-internal seed bound. The analytical proof and earlier examinations were excluded. The reviewer had only the precise statement/consequence extracts, not the full card's proof summary or standing advocacy. The grader could inspect the full frozen card for scope and standing but did not follow proof links. The paper PDF was not directly inspected; the primary comparisons are the retained licensed formal expressions and the specification's displayed recurrences.

## Statement, interface and independent comparison


For a natural start, define the ordinary map

`C(n) = n/2` when `n % 2 = 0`, and `C(n) = 3*n + 1` otherwise.

For real `K` and natural `X`, let

`A(K,X) = #{n : ℕ | n < X ∧ 0 < n ∧ ∃ k : ℕ, (k : ℝ) ≤ K*ln(n : ℝ) ∧ C^[k](n)=1}`.

With the **fixed** rational `c` and natural `X0` defined by the closed arithmetic recipe below, the entire statement is

`0 < c ∧ 0 < X0 ∧ ∀ X : ℕ, X0 ≤ X → (c : ℝ)*(X : ℝ) ≤ (A(523/50,X) : ℝ)`.

`523/50` is real division, exactly `10.46`. The public weaker clock is real `262/25 = 10.48`, with the same `c` and `X0`. No caller chooses a seed, mixing parameter, convergence witness used to select constants, or family-dependent threshold. The only argument to each public count theorem is `X` with the hypothesis `X0 ≤ X`.

| Native surface | Full interpretation checked | Disposition |
| --- | --- | --- |
| `coefficientPositive` | Strict positivity of the fixed rational `densityConstant` | Matches clause 1 |
| `cutoffPositive` | Strict positivity of fixed natural `cutoff` | Matches clause 2 |
| `sharpCountingBound` | Universal natural `X`, inclusive threshold hypothesis, real multiplication and cast of a natural count, ordinary clock `523/50` | Matches clause 3 |
| `statement`, `claim : statement` | Conjunction of all three clauses; no omitted positivity or parameter hypotheses | Complete public formal endpoint |
| `densityConstant_pos`, `cutoff_pos` | Individual positivity types using these constants | Match the two named clauses |
| `positive_density` | The same sharp count for `X` and `cutoff ≤ X` | Matches the third clause |
| `positive_density_ten48` | Same constants, endpoint and domains, with `262/25` | Matches the derived public corollary |

The supplied public-type extract matches the preserved compiler output. Its source environment was compared byte for byte with the frozen native source, including the claim modules, Core definitions, manifest and environment pins. The grader did not independently re-extract types by opening or inspecting proof bodies. The clean gate separately built and audited that formal corpus. The frozen manifest has `depends: []`, the stated conjunction and unfolded digest, and the permitted axiom profile `propext`, `Classical.choice`, `Quot.sound`; checking the part names alone was not the fidelity test.

## Closed arithmetic recipe: value-level examination

All arithmetic in this section is natural arithmetic unless a rational or real cast is shown. Division of naturals is floor division; `a ∸ b = max(a-b,0)`. Write `clog₂` for the supplied `Nat.clog 2`, the natural ceiling logarithm, and `root₆` for `Nat.nthRoot 6`, the natural floor sixth root. These are exact terminating definitions, not floating-point approximations or numerical enclosure programs.

The following is an independent common expression for the primary licensed excerpts, the native definitions and the delivered specification. It explicitly fixes every consumed value; it does not choose parameters by satisfying the desired count inequality.

```text
A = 6409; E = 2^170; L = b = 2^80.
T = 10*6409*2^(3*E).
R = 2^E*(T + 3*(8192+3) + 1) + 1.
g(t) = t + 10*8^32768*(t+1)^3 + 1 + T.
Pstar = g^[R-1](T); P = Pstar+1; S0 = 2^34*(Pstar+1).

D1 = (128*A*2^(3*E))^2 + 2.
Dpoint = 2*(D1 + L^2 + 1) + 4.
Dmoment = 2^(8192*A*2^(3*E)).
D2 = max Dpoint (max Dmoment 2).
Dscale = 2 + P + Pstar^10
         + (8^(4*8192)*(1+Pstar)^3)^3 + (100*S0)^2.
Dbad = (2^38*A)^2 + 2^38*(P+65).
D3 = max 1 (max Dscale Dbad).
D = max D1 (max D2 D3).
Cprimitive = (32*6409*D)^6409.
Cmix = 2*(Cprimitive*20^6409) + 2 + 2^481.
F = 2^467*b*16^b*(Cmix+1).
N = 20000*(clog₂(F)+64).
Nterminal = 20000*(clog₂(21*F)+96).

beta(0) = b.
beta(j+1) = beta(j) + beta(j)/100.
Q(u,k,0) = k.
Q(u,k,j+1) = u + (3*u)/5 + Q(u+u/100,k,j).
q = Q(b,beta(N)/4,N).
M = 4^(2*b + 1 + 3^q).
m = root₆(88*M*Cmix) + 1.
J = max (N+Nterminal) (max (200*(clog₂(m) ∸ 78)) (20*10^9)).
t(u) = 2*u ∸ (19*u)/12.
Eacc(0) = 0.
Eacc(j+1) = Eacc(j) + 17 + j/100 + t(beta(j)).
B = Eacc(J) + (2*beta(J))/3.
c = 3 / (256*(M : ℚ)*((2^m : ℕ) : ℚ)).
X0 = 32*(2^B*M + 1).
```

| Native definition group | Common expression and source interface |
| --- | --- |
| `renewalPriority`, `renewalWhiteStops`, `survivalNext`, `survivalMaxTime`, `renewalPmax` | `T`, `R`, `g`, its `R-1` iterate at `T`, `Pstar`; source's composed Case-3 survival/search functions and canonical maximum |
| `renewalCase1`, `renewalCase2Point`, `renewalCase2Moment`, `renewalCase2` | `D1`, `Dpoint`, `Dmoment`, `D2`; preserves both `+2`/`+4` offsets and nested floor `2` |
| `renewalCase3Scale`, `renewalOuterBad`, `renewalCase3`, `renewalThreshold` | `Dscale`, `Dbad`, `D3`, `D`; source record projections fixed to `Aweight=8192`, `P=Pstar+1`, `S0=2^34*(Pstar+1)` |
| `primitiveCoefficientAt`, `primitiveCoefficient`, `mixingCoefficientAt`, `mixingCoefficient`, `densityFloor` | `Cprimitive`, `Cmix`, `b`, evaluated at the fixed `E,L` |
| `coreEnvelope`, `seedGeneration`, `terminalStart`, `goodMarkedStart` | `F`, `N`, `Nterminal` at terminal parameter zero, `N+Nterminal` |
| `seedFloor`, `backwardConductor`, `exactSeedConductor` | `beta`, `Q`, `q`, including its terminal floor `beta(N)/4` |
| `onePeriodRootBound`, `seedRootBound`, `unitSeedConductor` | `M`, `m`; all exponents are naturals and the sixth-root increment is outside the root |
| `roomStart`, `publicGeneration` | `200*(clog₂(m) ∸ 78)`, `J`, including the fixed `20*10^9` branch |
| `ternaryGrowthExponent`, `ternaryAccumulatedExponent`, `ternaryIntervalHeight`, `publicCutoff` | `t`, `Eacc`, `2^B*M`, `X0` |
| `densityConstantAt`, `cutoffAt`, `densityConstant`, `cutoff` | Final rational and natural expressions, specialized to the same argument-free `b,Cmix` |

Three potentially fragile correspondences were re-derived rather than inferred from names:

1. The licensed survival chain composes `laterSearchBound = laterSearchStart + T`, `laterSearchStart = heightExitBound + 1`, and `heightExitBound = t + gap(t)`, where `gap(t)=10*base^Kcut*(t+1)^3`. Substitution gives exactly `g`, with iteration beginning at `T` and performed `R-1` times. Here `R = positive-natural-expression + 1 ≥ 1`; the index has the same natural-subtraction convention. The specialization uses `base=8`, `Kcut=32768=4*8192`. The source's parameter-record value projections needed for these expressions are supplied; omitted proof fields introduce no new numeric choices. An unrelated record field with value 8193 is not substituted for the consumed 8192.
2. The three recursive translations have the same zero equations and successor equations. Induction on the index identifies `seedFloor` with `beta`, `backwardConductor` with `Q`, and `ternaryAccumulatedExponent` with `Eacc`. In particular the conductor changes its floor argument at each recursive call while preserving the terminal `k`, and the accumulated exponent uses generation `j`, not `j+1`. Floors apply to `3*u`, `19*u` and `2*beta(J)` before their respective division; they are not replaced with a product of a separately rounded quotient. The room threshold uses truncated subtraction, with no silent signed arithmetic.
3. Unfolding the final specializations sets terminal `e=0`, so `(e+21)*F=21*F`, then `goodMarkedStart=N+Nterminal`, `publicGeneration=J`, and the interval exponent is exactly `B`. Both endpoints use the same `M` and `m`. The denominator performs rational division only after casting the natural `M` and `2^m`; natural division here would produce a different coefficient. The maps from `Cprimitive` through `Cmix`, `F`, `N`, `q`, `M`, `m`, `J`, `B` form a closed dependency chain.

Every integer and operation in this displayed recipe was compared with both primary excerpt and native expression, including the `1` and `2` maximum branches. No astronomical evaluation was used. Positivity is structural: `M=4^a>0`, `2^m>0`, hence the rational denominator is positive and `c>0`; `2^B*M+1≥1` implies `X0≥32>0`. The sixth-root and logarithm definitions are well-defined on all their natural inputs, and in these logarithm calls the inputs are positive. These conclusions need no analytic seed assertion.

## Clause, convention and consequence attacks

| Surface attacked | Independent reason / witness | Disposition |
| --- | --- | --- |
| Ordinary map versus shortcut or odd-only map | The native branch is exactly `n/2` or `3*n+1`; supplied source `Even n` agrees with remainder parity. `collatzC_eq_step` kernel-checks this equality. Each iterate counts one ordinary application. | Refutation failed |
| Starts and endpoints | `Nat.count p X` is the cardinality of the filter on `Finset.range X`. The predicate retains `0<n`, so it means `1≤n<X`, both parities. No inclusive upper endpoint, odd restriction or real cutoff variable is hidden. | Refutation failed |
| Clock, casts and logarithm | `Real.log` is natural log; both coefficients divide in the reals, `523/50=10.46` and `262/25=10.48`. Natural division would give 10, detected by the keeper. The inequality is non-strict. | Refutation failed |
| Zero-time and non-vacuity | Start 1 qualifies at `k=0`, start 2 at `k=1`, and zero is excluded. The keeper proves 27 cannot qualify at the sharp clock by excluding hits before 63 and bounding its log clock below 63. It need not certify the report's ancillary exact first-hit count of 111. | Refutation failed; no universal inference from samples |
| Least hitting time | From an existing bounded hit, the least natural hitting index exists and is no larger; conversely that least index is a witness. The keeper keeps the existence hypothesis for `Nat.find`. The unrelated shortcut-map `totalStoppingTime` with junk value zero is not used. | Refutation failed |
| Fixed quantifiers and no caller hypotheses | `densityConstant` and `cutoff` have no arguments. The public count ranges over every natural `X≥X0`; no constant depends on `X`, a family member, or a caller's chosen orbit. | Refutation failed |
| Exact arithmetic and practicality | The closed arithmetic recipe above fixes all values. Finite definability is not a feasibility guarantee: already `J≥20*10^9`, `Eacc(J)≥17*J` by its nonnegative recurrence. The report's separate asymptotic estimate of `c*X0` is unnecessary and is not adopted. | Refutation failed for the stated limitation |
| Lower natural density at least `c` | For every natural `X≥X0>0`, divide the count inequality by `X` to obtain `A(10.46,X)/X≥c`. Since `0≤A(10.46,X)≤X`, these ratios lie in `[0,1]`; their liminf is well-defined and preserves this eventual lower bound. Changing strict to inclusive counting changes at most one term, whose ratio tends to zero. | Valid consequence, checked in prose, not a keeper theorem |
| Same-constant weaker clock | For each positive integer `n`, `ln n≥0` and `523/50≤262/25`, so the same witness meets the weaker budget. Monotonicity of the count gives the same `c,X0` inequality. The keeper proves this implication independently; the supplied public type is identical. | Refutation failed |
| “Sharp” and negative consequences | In context “sharp” identifies the smaller of the two stated budgets, with no optimality claim. A lower density bound asserts no density limit, density one, convergence of all starts, analogous density for every target, or exclusion of a hypothetical divergent orbit. | Correct scope; “sharper clock” would be clearer |
| Full card's proof summary and generated proof link | They identify analytical machinery and the location of the formal proof. They are permitted scope/standing evidence, not extra arithmetic propositions requiring textual proof review. The public endpoint was checked as above and by the kernel gate. | No scope enlargement |

No consumed corpus claim was discovered in the definitional closure or consequences. The frozen manifest explicitly has `depends: []`. The source expressions are definitional provenance, not imported truth premises. In accordance with the actual commission, no live ledger or dependency-standing page was read. The resolved revision for this empty dependency reading is the native source pin above. The underlying analytical implementation is certified here only to the extent of the successful kernel gate under its allowed axioms; it was not given an independent tier-1 proof review.

## Contract and canonical checklist adjudication

The report has identifiable subject/independence facts and parts (a) restatement, (b) checklist, (c) weakest correspondences, (d) strongest attacks and (e) dependencies. The commissioned fidelity scope expressly excludes analytical-proof modes; marking those modes outside scope is correct, not missing proof review. The useful retained route is hand composition/recurrence reasoning plus definition-only statement keepers. This is one claim, not a computational batch or a claim of two independent review cycles. Repeating the keeper for grading is not presented as a second analytical proof route.

| Canonical failure mode / named pattern | Grader's explicit disposition for this fidelity assignment |
| --- | --- |
| Almost all upgraded to all | Absent: a positive lower density is retained, no universal convergence claim |
| Induction presupposes termination | Absent in recurrence/least-witness correspondence; analytic proof excluded |
| Probabilistic/averaging heuristics as proof | Absent from fidelity warrant; heuristic magnitude estimate expressly not adopted |
| Circular use of a Collatz-equivalent statement | No such premise in statement fidelity; analytic proof excluded |
| Exceptional sets dropped from density arguments | No deletion in the counted set or liminf consequence; analytical counting proof excluded |
| 2-adic conjugacy transport | Inapplicable to this definitional/ordinary-map interface examination |
| Finite verification overreach | Absent: 1,2,27 are falsification probes, not proof of the universal count |
| Relaxed/averaged dynamics substituted for actual orbit | Absent: the iterated ordinary map is explicit |
| Model-class transport instead of entailment | Inapplicable: no classification extension is claimed |
| Uniformity from finitely many instances | Absent: closed constants and universal quantifier inspected, not inferred from samples |
| Extremal claims in their own units | No extremum is asserted; 10.46 is the sharper of the two clocks |
| Consequence sentences | All enumerated in the clause and consequence table; none stronger than its premises |
| Carry used hypotheses | Public caller hypothesis is `cutoff≤X`; conditional keeper equality hypotheses remain visible; v2 does not impose proof-internal seed certification |
| Composition inherits unproved premises | No corpus-premise composition in the fidelity argument; failed constant certificate is not silently consumed as a proved keeper theorem |
| Reproducibility notes | Successful delivered target rerun from exact sources; earlier source separately reconstructed; failed bridge and mutation limits retained |
| Verifier quotations | No earlier verifier ruling in the reviewer extraction. The full-card tier-0 standing agrees with its pending fidelity roadmap. The verdict quoted below preserves the delivered ruling and limits |
| Verdict words in full | `refutation-failed` used in full; no ambiguous abbreviation |
| Certified brackets fail loudly | Inapplicable: no capped numerical enclosure procedure used |
| Harness with no failing input | Successful statement keepers have substantive boundaries; constant mutation harness receives no evidentiary weight because its baseline fails and it was not run to completion |
| Gate reads cached summaries | Absent: actual clean gate and current keeper sources executed, including a fresh corpus build and live audit |

Neighboring disciplines: no statistical inference from overlapping orbits is used. Source fidelity and computational coverage have been separately checked against actual expressions, exact delivered versions and rerun results. No equality of output logs is treated as an independent computation.


## Kernel checks and exact limitations

The non-author grader executed the clean-checkout kernel gate on the frozen Lean tree as it stood on 2026-09-07T12:32:13Z, the public native source state. The gate archived the Lean sources into a clean temporary project, obtained the pinned dependency cache, built the full corpus and ran the live axiom audit. It exited zero, with only the permitted axioms and a fresh committed self-test stamp. This checked stamp freshness, not a new execution of the audit self-test. No author corpus object cache, altered source, manifest, toolchain or modified stamp supplied the result. This establishes the kernel requirement for that source, while the preceding independent comparison supplies statement fidelity.

**Filing gate.** After the successful keepers were landed in the native Lean tree with comment corrections only (described below), a collaborator who authored neither the proof nor the keepers ran the same clean-checkout gate over the default branch's Lean tree as it stood on 2026-09-07T16:43:09Z, the state that landed them. The gate archived that Lean tree into a clean temporary project, obtained the pinned dependency cache, built the full corpus (9200 jobs), audited 11235 constants in 545 modules and 31 claims with `AUDIT PASS`, and found the committed self-test stamp fresh. The repository battery (`tools gate --lean --strict`) passed all nine legs on the same tree. This gate covers the landed fidelity files and the unchanged proof; it adds nothing to the fidelity assessment itself.

**Rebinding gate of 2026-10-04.** A non-author ran the clean-checkout gate over the
default branch's Lean tree as it stood on 2026-10-04T22:49:57Z (`bash scripts/gate.sh
--clean`, exit 0; `Build completed successfully (9211 jobs).`, `audited 11323 constants in 556 modules, 32 claims, 0 compiler axioms: AUDIT PASS`,
`Lean gate passed.`). The two native fidelity modules are unchanged since
the one documented comment edit of 2026-09-17; the warrant binds to this gate
and covers that tree.

The exact delivered `FidelitySpec.lean` and `Fidelity.lean` were independently rebuilt in a fresh project containing only the seven authorized native definition sources and three environment pins. The explicit target `Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fidelity` exited zero. The checked keeper axiom profiles contained only `propext`, `Classical.choice`, `Quot.sound`.

The important conditional type remains:

```lean
statement_iff_spec
  (hc : densityConstant = Spec.c) (hX : cutoff = Spec.X0) :
  Collatz.L715.statement ↔ Spec.theorem11
```

`corollary12_of_statement` likewise assumes those two equalities. `statement_iff_native_shape` retains the native constants. None of these proves constant correspondence. The statement keepers do verify the count, map, ordinary clock, quantifiers, least-witness convention, concrete non-vacuity probes and the weaker-clock implication.

The current `FidelityBridge.lean` is retained as a failed experiment, not imported by the successful set. Its first-layer delivered bisection reproduced kernel deep recursion and deterministic timeout; that bisection also had a truncated-file syntax error. The grader did not run the full bridge target to completion. The actual evidence warrants failure of the recorded attempts, not impossibility of any future kernel proof on this toolchain.

The submitted report cited an earlier single-module constant comparison without delivering that earlier file separately. The grader reconstructed it from the supplied current-review transcript's initial source and successive exact patches, then validated reconstruction by continuing the patches to the exact current delivered `Fidelity.lean`. This earlier source is now available as [an explicitly failed experiment](../assets/fidelity_v2/independent/failed/Fidelity-envlean-2.lean). Its independent rerun exited one with only two kernel deep-recursion errors, at theorem heads 76 and 90, and no unsolved-goal diagnostics. Successful elaboration of a reconstructed proof attempt is not kernel acceptance. The human arithmetic reasoning above does not depend on that failed execution or its raw log.

The submitted report correctly cautions:

> Keeper coverage is partial at the kernel level. The statement-side checks are kernel-checked with the constant correspondence as explicit hypotheses.

It also states that no executed mutation results are available and that constant correspondence must be weighed as hand-and-elaborator evidence, not a kernel certificate. Those limits are part of this accepted account. Introductory comments in the exact historical keeper files suggesting unconditional proved correspondence or uniformly small kernel checks are stale; the actual theorem types and results above control their interpretation.

The seven-mutation harness supplies no accepted test results: its unmutated bridge already fails. Its assertion that any single-token change would leave an unsolved goal is not a measured coverage result, and syntax sensitivity does not establish differing arithmetic values. In particular `renewalCase3Scale` is at least 2 for every natural argument, so

```text
max 1 (max (renewalCase3Scale Aweight Pmax P S0) bad)
  = max (renewalCase3Scale Aweight Pmax P S0) bad.
```

The grader kernel-checked this identity in [GraderDiagnostics.lean](../assets/fidelity_v2/independent/grader/GraderDiagnostics.lean). Thus dropping that `max 1` preserves the value. This is a useful counterexample to a value-changing interpretation of the mutation list; it is not a mismatch in the actual constants. No mutation harness result is used to warrant tier 2.

The report's other notes are nonblocking at the frozen subject: “sharp” means the sharper stated clock; the specification's generation-cap gloss uses 16 while its actual displayed accumulated recurrence and both formal recipes use 17, so the unavailable paper-side gloss is not certified; positivity is structural; and the bare Core map is pinned by its exact source bytes even though a claim-namespace digest alone would not pin it. The report's heuristic magnitude estimate for `c*X0` is not adopted.

## Reproduction and standing

[The keeper instructions](../assets/fidelity_v2/independent/README.md) and [source manifest](../assets/fidelity_v2/independent/source-manifest.json) identify every source copied into the definition-only reproduction project. The successful delivered sources are preserved as [Fidelity.lean](../assets/fidelity_v2/independent/Fidelity.lean) and [FidelitySpec.lean](../assets/fidelity_v2/independent/FidelitySpec.lean).

The repository-native copies `Fidelity.lean` and `FidelitySpec.lean` at `lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/`, as landed on 2026-09-07T16:43:09Z, preserve every non-comment byte of those originals. Only comments were corrected to distinguish unconditional statement checks from the explicit constant-equality hypotheses, identify the historical originals, and remove an unchecked first-hit aside. To compare, diff `lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Fidelity.lean` and `lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/FidelitySpec.lean` as they stood on 2026-09-07T16:43:09Z (the one later edit to them, on 2026-09-17, changed the spelling of one word in a `FidelitySpec.lean` comment) against [Fidelity.lean](../assets/fidelity_v2/independent/Fidelity.lean) and [FidelitySpec.lean](../assets/fidelity_v2/independent/FidelitySpec.lean).

The failed bridge and grader diagnostic remain evidence assets and are not imported by the native corpus.

The pinned Lean toolchain is `leanprover/lean4:v4.32.0-rc1`; mathlib is `79aee35d9696d759b73eed71d7dde666750bc35e`. The ordinary-clone reproduction instructions use the exact retained inputs and sources; no historical raw log or machine-local file is needed. For a current checkout, compare its statement and consumed definitions with the frozen subject, then run the full-corpus clean gate at the checked-out revision as described in the keeper instructions. Building the definition-only keeper is a separate check.

The exact submitted verdict was **“Whole-statement fidelity: refutation-failed.”** The grader's ruling is **pass for L715** under the actual v2 fidelity commission. Retain the exact mathematical statement, `status: proved`, `lean: Collatz.L715.claim` and the empty dependency list. Tier 2 is adopted on the claim card on the basis of the pinned kernel proof, this graded whole-statement fidelity account, and the filing gate recorded above, over the default branch's Lean tree as it stood on 2026-09-07T16:43:09Z, to which the warrant binds; the grader's earlier clean gate over the Lean tree as it stood on 2026-09-07T12:32:13Z is the supporting run. The separate paper-source record, unresolved research bridge to prescribed starts, and all negative consequences remain unchanged. No independence of the underlying analytical proof, universal convergence, successful constant certificate or executed mutation campaign is claimed. Raw execution and custody logs remain private; this record retains the necessary mathematical reasoning, exact source and limitations.
