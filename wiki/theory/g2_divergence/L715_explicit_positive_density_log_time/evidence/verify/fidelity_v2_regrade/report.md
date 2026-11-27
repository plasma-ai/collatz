---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/report
title: 'L715 Whole-Statement Fidelity Review'
desc: |
  Whole-statement fidelity review of L715 against the default branch as
  committed at 2026-11-11T00:13:33Z, by a fresh-context session (Claude
  Opus 5.5): restatement, checklist verdicts, three weakest steps, the
  recipe's call sites traced through Sections 8.1 and 8.2 and six further
  attacks, all failed; verdict faithful, no defect found.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:54:09Z
---

# L715 Whole-Statement Fidelity Review

## Subject

**Role and independence.** I am the reviewer for this whole-statement fidelity audit. I ran as a fresh-context session (model: Claude Opus 5.5), working in isolation. I am not the author of L715 or of its Lean files. I did not help build them, and no earlier context of mine has worked on them. I assert no tier.

**Frozen subject.** The files below, as they stood on the default branch as committed at 2026-11-11 00:13:33 UTC, supplied to me as a frozen extraction. Examination date: 2026-11-11 (UTC).

- Card: wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index.md (extract: the id:, statement:, lean: and depends_on: fields and the two Scope paragraphs).
- Lean modules read:
  - Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement (lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean);
  - ...Constants (Constants.lean in the same folder);
  - ...Proof (Proof.lean in the same folder), read for the type of the claim only;
  - Collatz.Core, Collatz.Core.Maps, Collatz.Core.Orbits, Collatz.Core.ParityVec and Collatz.Core.CycleEquation (lean/Collatz/Core.lean and lean/Collatz/Core/*.lean).
- Toolchain files: lean/lean-toolchain, lean/lakefile.toml, lean/lake-manifest.json.
- lean/Manifest.json (extract: the L715 row). Its declaration names are Collatz.L715.statement (role statement) and Collatz.L715.claim (role claim).
- Recipe source: library/mazur_2026_positive_density_log_time/section_8.md (extract) and library/mazur_2026_positive_density_log_time/mazur_2026_positive_density_log_time_v2_1.md (extract: the paper's Section 8 through the paragraph after display (8.6)).

**Exact claim scope and convention.** The card's statement: field, including its conventions sentence ("Here log is natural, every ordinary map application is one step, and k = 0 is permitted") and the tag [map: C], plus the "Exact scope." paragraph and the paragraph after it. The map is the ordinary (charter) map C, Collatz.collatzC.

**Independent reasoning.** This is a purely mathematical reading of the Lean source against the prose and the Section 8 recipe. No finding rests on computation, and I ran no Lean probes.

## Independence

- Separation from authorship: I received only the assignment and the frozen subject folder. I had no contact with the author, with any other reviewer or grader, or with any earlier review.
- Allowed material: the assignment and the files under subject/.
- Material actually read: the assignment and every file under subject/ (four extracts, eight verbatim Lean files, three toolchain files, MANIFEST.tsv). I did not read the repository, the wider workspace, Mathlib's source or the web, and I ran no search.
- Frozen subject unchanged: every file's size matched MANIFEST.tsv, and each verbatim file matched its recorded source entry. Checksums of all subject files taken at the start and at the end of the review were identical.
- Exposure: listing the commissioning folder to find subject/ showed the name of a sibling folder, clean_gate/. I did not open it; only its name reached me, and the name carries no mathematical content. The session context also held general organisation-wide working instructions with no claim content. No other excluded communication or search exposure occurred. Lean comments and docstrings are author prose; I audited the declarations.

## (a) Restatement

Prose: Let C send an even n to n/2 and an odd n to 3n+1. Let c (rational) and X0 (natural) be the specific numbers from the closed Section 8 recipe. They have no free parameter and do not depend on X. The claim has three parts: (1) c > 0; (2) X0 > 0; (3) for every natural X >= X0, the number of integers n with 1 <= n <= X-1 for which some natural k (k = 0 allowed) has k <= 10.46*ln(n) and C applied k times to n equal to 1 is at least c*X. Every application of C is one step, halvings included. The scope adds: odd and even starts both count; the upper end is strict; c and X0 are fixed before X varies; taking the least k gives the equivalent least-hitting-time form; n = 1 qualifies with k = 0; no mixing, seed or convergence hypothesis is left to the caller. The recipe gives c = 3/(256*M*2^m) and X0 = 32*(2^B*M + 1), with M, m and B computed from b = 2^80 and the Section 8.1 mixing coefficient C, which is a number, not the map.

Lean, unfolded: claim : statement, where statement is: 0 < densityConstant (in Q) AND 0 < cutoff (in N) AND for all X : N, cutoff <= X -> (densityConstant:R)*(X:R) <= (Nat.count (fun n => 0 < n AND exists k : N, (k:R) <= (523/50 : R) * Real.log (n:R) AND collatzC^[k] n = 1) X : R). Here collatzC n = if n % 2 = 0 then n/2 else 3n+1, and densityConstant and cutoff are the closed terms of Constants.lean. Unfolded, those terms are exactly the recipe (table in (d)).

## (b) Checklist verdicts (read against the fidelity charge)

- "Almost all" upgraded to "all": Pass. The statement is a lower bound on a count. Its only "for all" is over X >= X0, as in the prose. No Lean clause says every start reaches 1.
- Induction presupposing termination: Pass. Hitting is an existential witness, so no stopping time is involved. The Core totalStoppingTime, whose junk value 0 would wrongly count non-convergent starts, is not used. The recursions in Constants.lean are structural, and the P* iteration runs a fixed number of times.
- Probabilistic heuristics as proofs: Pass. The statement is a deterministic count over actual integers. Proof validity is outside this charge.
- Circular use: Pass. The statement has no hypotheses. The constants are closed arithmetic with no reference to orbits, the bound, or a chosen seed.
- Exceptional sets dropped: Pass. The count ranges over all n < X with 0 < n, with no parity or residue restriction.
- Finite verification overreach: Pass. The bound covers every X >= X0 and is not tied to a verified range.
- Relaxed or averaged system standing in for the actual objects: Pass. The Lean iterates the integer map collatzC itself, not collatzT, the Syracuse map or a model system.
- Model-class transport: Inapplicable. No axiom system or certificate class is classified.
- Uniformity from finitely many instances: Pass. The family parameter is X. Lean quantifies over all X >= cutoff, and the constants are closed and do not depend on X.
- Extremal claims in own units: Inapplicable. The statement makes no sharpness or extremum claim; "sharpCountingBound" is only a name.
- Consequence sentences: Pass. (1) The least-hitting-time equivalence holds by well-ordering: a witness k <= K exists if and only if the least hitting time exists and is <= K. (2) "1 qualifies at time 0" holds: collatzC^[0] 1 = 1 and 0 <= (523/50)*ln 1 = 0. (3) "No hypothesis left to the caller" holds: statement is a closed Prop with no binders. The evaluation-practicality sentence makes no mathematical claim.
- Carry hypotheses used: Pass. Neither side states a hypothesis. A mixing hypothesis inside the proof is discharged there, which is a proof and axiom-audit matter outside this charge.
- Composition inherits unproved premises: Pass. No claim is consumed. The closure is Core, Constants and Mathlib.
- Reproducibility notes: Inapplicable. The extract has no rerun lines, and the manifest row is treated as context only.
- Verifier quotations: Inapplicable. The standing text is excluded from my subject, and the extract quotes no verifier.
- Verdict words in full: Pass.
- Certified-bracket functions: Inapplicable. Nat.clog and Nat.nthRoot are exact integer functions, and the iteration count is fixed, not a cap.
- Harness leg with no failing input: Inapplicable. There is no harness.
- Gate reading caches: Inapplicable. No gate is relied on, and the manifest fingerprints are not used as evidence.
- 2-adic conjugacy misuse: Pass. The statement concerns integer collatzC orbits on N, with no 2-adic object.

## (c) Weakest steps

1. **Integer sixth root and ceiling log.** The recipe needs m = floor((88MC)^(1/6))+1 and ell(u) = ceil(log2 u); Lean uses Nat.nthRoot 6 (88*M*C) + 1 and Nat.clog 2 u.
   - Nat.clog 2 u is the least k with u <= 2^k. For u >= 1 this is ceil(log2 u). All three arguments (F, 21F, m) are >= 1.
   - Nat.nthRoot n a, for n >= 1, is the unique r with r^n <= a < (r+1)^n (lemmas Nat.pow_nthRoot_le and Nat.lt_pow_nthRoot_add_one). For n = 6 that is floor(a^(1/6)).
   - The paper's "\sqrt[6]{88\mathcal{M}C_N}" uses the floor-root glyph its opening sentence defines (\sqrt[6]{u_N} = floor(u^(1/6))), so it is not a separate constant C_N. The library page reads it the same way.
   - This step rests on Mathlib meanings that I could not re-read here.
2. **Truncated subtraction.**
   - roomStart: 200*(Nat.clog 2 m - 78) equals 200*(ell(m)-78)_+.
   - t(u): 2*u - 19*u/12 is (2u) - floor(19u/12). The truncation never fires, because floor(19u/12) <= 2u.
   - R* - 1 is exact, because R* >= 2.
3. **Counting clause.**
   - Nat.count p X counts n in 0..X-1, and the 0 < n conjunct removes 0, giving exactly 1 <= n < X.
   - The first argument of countBelow has type R, so 523/50 is elaborated as real division (10.46), not natural division (10). Proof.lean's (523/50 : R) <= 262/25 agrees.
   - k ranges over N, so k = 0 is allowed. f^[k] is k applications of collatzC, so each application is one step.
   - Real.log is the natural log.
   - The casts from Q and N to R are exact.
   - The classical decidability instance does not affect Nat.count's value.

## (d) Strongest attack

**Attack: a silent positional mismatch in the constant recipe.** Swapped natural-number arguments would type-check, so I traced every call site.

Section 8.1:

| Paper | Lean |
| --- | --- |
| A*, E*, L* | primitiveCoefficientAt (2^170) (2^80), binders (E L) |
| T* | renewalPriority E = 10*6409*2^(3E) |
| R* | renewalWhiteStops E = 2^E*(T*+3*(8192+3)+1)+1 |
| g, P* | survivalMaxTime 8 32768 T* R*, binders (base Kcut T R), giving (survivalNext 8 32768 T*)^[R*-1] T*, where survivalNext 8 32768 T* q = q + 10*8^32768*(q+1)^3 + 1 + T* |
| P, S* | Pmax+1 and 2^34*(Pmax+1) |
| D1 | renewalCase1 6409 E |
| Dpt | renewalCase2Point 6409 L E |
| Dexp | renewalCase2Moment 6409 E |
| D2 | max Dpt (max Dexp 2) |
| Dsc | renewalCase3Scale 8192 Pmax P S0, with 8^(4*8192) = 8^32768 |
| Dbad | renewalOuterBad 6409 P |
| D3 | renewalCase3 6409 8192 Pmax P S0, binders (A Aweight Pmax P S0) |
| D* | max D1 (max D2 D3) |
| C* | (32*6409*D*)^6409 |
| C | 2*(C* * 20^6409) + 2 + 2^481 |

Section 8.2:

| Paper | Lean |
| --- | --- |
| b, C | densityFloor = 2^80 and mixingCoefficient, bound to binders (b C) of densityConstantAt and cutoffAt |
| F | coreEnvelope b C |
| N | 20000*(Nat.clog 2 F + 64) |
| Nt | terminalStart b C 0 = 20000*(Nat.clog 2 (21F) + 96) |
| beta | seedFloor |
| Q | backwardConductor, where 3*b/5 is (3b)/5 |
| q | backwardConductor b (seedFloor b N / 4) N, at the seed generation N |
| M | 4^(2b+1+3^q) |
| m | Nat.nthRoot 6 (88*M*C) + 1 |
| J | max (N + Nt) (max (200*(clog 2 m - 78)) (20*10^9)) |
| t, E | ternaryGrowthExponent, ternaryAccumulatedExponent |
| B | E(J) + 2*seedFloor b J / 3, at the public generation J |
| X0 | 32*(2^B*M + 1) |
| c | 3/(256*(M:Q)*((2^m:N):Q)) |

Every binding, both generation indices, and every operator grouping match. The @[irreducible] attributes do not change any value. There is no opaque, axiom or sorry, and no chosen witness. **The attack failed.**

Other attacks, all failed:

- Map identity: collatzC is the charter map.
- Imports: Core and Constants declare no notation, instance, macro, open, set_option or variable; the only attribute is @[irreducible]. No corpus name can capture collatzC, cutoff, densityConstant, Nat.count or Real.log.
- Claim type: `theorem claim : statement` sits in namespace Collatz.L715 after `end SourceAssembly`, and the only `open` is scoped inside that sub-namespace. Innermost-namespace resolution therefore gives Collatz.L715.statement.
- Vacuity: c > 0 is a conjunct, and cutoff is a fixed natural number.
- Quantifier order: the constants are closed and are defined before the quantifier over X.
- Hidden hypotheses: statement has no binders.

## (e) Dependencies

**Dependency reading:** no claim is consumed.

- The card's depends_on is [].
- The manifest's depends is [].
- The statement-side imports are Collatz.Core, the claim's own Constants module and Mathlib. Constants imports only Mathlib.
- collatzC is Core vocabulary, and the recipe is a library page.
- I found no consumed claim that the assignment omits. I cannot read the live ledger; the grader checks it at filing.

**Well-definedness:** every definition the statement reaches is total and closed, and none relies on an unproved assertion.

- The corpus definitions are closed arithmetic or structural recursion on N.
- The only iteration runs a fixed number of times.
- The Mathlib functions used (Nat.count, Nat.clog, Nat.nthRoot, Function.iterate, Real.log, max, casts) are total.
- No witness is chosen. classical supplies only a decidability instance.

## Side observations (outside the charge)

- The paper's Theorem 1.1 is not in the subject, so I could not compare the card with the paper. I checked only that the library page's Sections 8.1 and 8.2 reproduce the paper's Section 8 displays symbol for symbol.
- Proof.lean also proves positive_density_ten48 (the 262/25 clock). It is not part of statement and does not affect claim's type.

## Computation

No finding rests on computation, and no code is filed. Only integrity checks on the subject were run, and their output is in the unfiled scratch/ folder.

## Lean probes

None were run. A probe needs the pinned Mathlib. The blindness rule forbids reading a copy outside the subject, and the commission forbids fetching one from the internet. The Mathlib meanings relied on are listed in (c). A grader with the pinned toolchain could confirm them with one-line checks, for example Nat.nthRoot 6 64 = 2, Nat.nthRoot 6 63 = 1 and Nat.clog 2 5 = 3.

## Verdict

**Faithful.** The Lean declaration Collatz.L715.statement renders the whole statement faithfully, clause by clause. That covers the map, both positivity clauses, the quantifier over every natural X >= X0, the strict positive count range, the 523/50 natural-log clock with k = 0 allowed and one step per ordinary map application, the inequality against c*X, and the definition of c and X0 by the Section 8 recipe. Collatz.L715.claim has exactly that statement as its type. No defect was found.
