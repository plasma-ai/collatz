---
name: theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/report
title: "Refutation review of claim L13503: endpoint count in fourfold bands"
desc: |
  Refutation-charge whole-claim review of L13503 (the endpoint count in
  fourfold bands), examined 2026-11-30 by a fresh-context reviewer
  (Claude Opus 5.5), not the author. Attacks: every lemma re-derived, the
  published Subspace theorem's use checked hypothesis by hypothesis
  against the library's page, the constants recomputed in rational
  interval arithmetic, endpoints counted backward and over every band
  system up to X = 2^26, the step from equal bin sums to equal numerators
  tested at sizes up to 2^153, and the rank argument of clause (b)
  sampled with a control. Findings: one false inequality whose conclusion
  holds, and two inaccurate remarks outside the claim. Verdict:
  refutation-failed.
tags: []
sources: []
created: 2026-11-30T01:32:53Z
updated: 2026-11-30T01:32:53Z
---

# Refutation review of claim L13503: endpoint count in fourfold bands

***

## Subject

- **Reviewer.** A fresh-context reviewer, not the author, given only this assignment. Model: Claude Opus 5.5. I had no part in building the claim, its proof or its evidence.
- **Claim and convention.** Claim L13503 is the `statement:` field, clauses (a), (b) and (c). The convention is `[map: odd-point Syracuse map]`: O(z) = (3z + 1)/2^(v2(3z + 1)) on the odd positive integers. Here v2 is the exponent of 2, log2 and log3 are logarithms to base 2 and 3, and ln is the natural logarithm.
- **Frozen subject.** Frozen 2026-11-30 00:25:33Z. Repository-relative paths:
  - `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index.md`: its `statement:` field and Statement section only.
  - `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof.md`.
  - `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/_index.md`.
  - `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/main.py`.
  - Premise page, read whole: `library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem.md`.
- **Scope.** Clauses (a) to (c), taken as a theorem conditional on the finite-place rational Subspace theorem as published. The claim consumes no ledger rows.
- **Independent reasoning.**
  - I re-derived every lemma of sections 1 to 11.
  - I audited every remark of section 12 and every leg of the evidence.
  - I wrote and ran four programs of my own, using exact integer and rational arithmetic. They are given whole under "Computations".
- **Code and rerun.** The files are `constants.py`, `endpoints.py`, `bins.py` and `orbit_b.py`, filed beside this report.
  - Rerun each one from the repository root with `nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/<file>`.
  - `endpoints.py` and `bins.py` also accept `--quick`.
  - They need only the repository environment (Python 3.14 with numpy). They read no input and write no file.

## Independence

- **Separation.** I am not the author. My context held only the hand-off message, this assignment, `contract.md` and the folder `subject/`.
- **What I read.** I read in full:
  - `assignment.md` and `contract.md`;
  - `subject/statement.md` and `subject/_proof.md`;
  - `subject/evidence/_index.md` and `subject/evidence/main.py`;
  - `subject/premises/subspace_theorem.md`.

  I did not open `handoff_reviewer.md.txt`, any other file of the repository, any other claim, or any file of the checkout. I did not search the web.

- **What I ran.**
  - The frozen evidence command in the named checkout, with and without `--quick`. I did not open that checkout's files.
  - My four programs, from my scratch folder, with the checkout's interpreter (`-I`), at `nice -n 19`, one at a time.
- **Frozen text.** The assignment calls the `subject/` folder the frozen extraction, and that is what I reviewed. I could not compare it byte for byte with the checkout, because I was not allowed to open the checkout. Rerunning the evidence there gave exactly what the extracted `main.py` and `_index.md` describe: 57 checks in the full run and 43 with `--quick`, with the same pinned values. That agrees with the checkout standing at the extracted text.
- **Changes.** I changed nothing in `subject/` or in the checkout. Running the sanctioned evidence command may let Python write its usual bytecode cache inside the checkout. I wrote files only in my scratch folder.
- **Material outside the allowed set.** The harness put the organization's general instruction file and its tool descriptions into my context. They hold coding and writing conventions and nothing about this claim, its author, its corpus or any other claim. No excluded communication and no search exposure occurred.

## (a) Restatement

Let O be the odd Syracuse map above. A path of length n is a sequence z_0, ..., z_n of odd positive integers with z_(i+1) = O(z_i). Since O is a function, the path is fixed by z_0.

**Bands.** Fix a real X ≥ 2. A band system below X is a finite increasing list of reals L_1 < ... < L_J with:

- L_1 ≥ 1;
- L_(j+1) ≥ 8 L_j for each j;
- 4 L_J ≤ X.

Its bands are the half-open intervals [L_j, 4L_j), which are pairwise disjoint, and U is their union.

**Steps.** The step from z_i to z_(i+1) is clean when both values lie in the same band. Any other step is exceptional, including every step with an end outside U.

**Clock and counted set.** The clock is k = ⌈(7/10) log2 X⌉. For eps > 0, E(X, U, eps) is the set of endpoints z_k of paths of length k with:

- z_0 in U and z_k in U;
- at most eps·k exceptional steps.

The values z_1, ..., z_(k-1) are unrestricted; they may lie outside U or above X.

**Claim.** There exist one real eps_0 with 0 < eps_0 ≤ 10^-4 and one real X_0 such that the following holds for every real X ≥ X_0 and every band system below X. The constants do not depend on X, the band system, any orbit or any cycle.

- **(a)** E(X, U, eps_0) has at most X^0.499 elements.
- **(b)** Let (z_i) be an O-orbit with pairwise distinct values; every orbit that tends to infinity is one. If, among some N consecutive indices, at most eps_0·N/16 have their value outside U, then N ≤ 2X^0.499 + 2k + 2J/eps_0.
- **(c)** Let O permute cyclically a set of K odd positive integers, all in [z, 4z), with z real and z ≥ X_0/4. Then K ≤ (4z)^0.499 and K(n − K log2 3) < 2z^(−0.002), where n = Σ v2(3x + 1) over the set. Clause (c) does not depend on X or the band system, although it is written inside their quantifier.

X_0 is not effective, and nothing is claimed at any explicit X. The claim rests on the finite-place rational Subspace theorem with two variables and the places ∞, 2 and 3, as published.

**Statement field against Statement section.** They agree on every definition: path, band system with its three conditions, bands and U, clean and exceptional steps, the clock k, the set E and its unrestricted intermediate values. They also agree on the quantifiers (one eps_0 and one X_0 for every X ≥ X_0 and every band system) and on each clause and constant. The section only adds explanations: "a band covers two octaves", "they may lie outside U and above X", and "n ... is the number of points of the corresponding cycle of the shortcut map". The last is correct, since each odd x contributes e(x) steps of the shortcut map. The section points to Standing for the theorem, which the field names directly. There is no mathematical difference.

## (b) Checklist verdicts

**Canonical failure modes**

| Failure mode | Verdict | Basis |
|---|---|---|
| "almost all" quietly upgraded to "all" | Pass | No density or "almost all" statement appears. Clause (b) carries "at most eps_0·N/16 outside U" as an explicit hypothesis. |
| Induction that presupposes termination | Pass | The only induction is on k − j over a finite path (Lemma 2.1). Clause (b) assumes pairwise distinct values, which divergent orbits have. No orbit is assumed to reach 1. |
| Probabilistic or averaging heuristics presented as proofs | Pass | The fourth moment is an exact counting inequality: orthogonality and Hölder on Z/MZ (Lemma 8.4). No random model is used. |
| Circular use of a statement equivalent to the claim | Pass | The only outside input is the Subspace theorem. |
| Exceptional sets dropped from density arguments | Pass | Paths with a value below Z are counted separately, at most (k+1)Z of them. Marked blocks and remainders enter the record count (Lemma 4.2) and the loss Δ (Lemma 4.1(iii)). Exceptional edges enter Lemma 8.1 and the factor 8^(2 eps k) of Lemma 8.2. |
| Finite verification cited as more than base-case coverage | Pass | The proof cites computation only for the numeric inequality (9.1) at (40000, 10^-9). That is a certified evaluation, which I reproduced by another route, not a check of instances of the claim. The ~2^71 verified range is not used. Section 12 and the evidence page say that no finite computation tests the claim (see F2 and F4). |
| Convergence of a relaxed or averaged system standing in for the actual objects | Pass | The counted strings are a superset of the actual toll strings. No limit object replaces the integers. |
| Repository addition: 2-adic conjugacy misuse | Pass | The key step, Lemma 2.2, uses that v_j is an integer, which is a 3-adic integrality fact. Lemma 7.1 works with the integers x = Du and y = Pv. Section 12 shows the conclusion fails for starts with 3-power denominators, so the integer hypothesis carries weight and is used. No fact about the 2-adic shift is transferred to the integers. |

**Named patterns**

| Pattern | Verdict | Basis |
|---|---|---|
| Model-class transport instead of entailment | Inapplicable | No axiom system or certificate class is classified. |
| Uniformity over an infinite family from finitely many instances | Pass | Every uniformity is proved. Sch_m depends only on m (Lemma 3.2). X_1(4, 0.003) depends only on fixed forms and a fixed exponent (Lemma 7.1). Each "large X" threshold depends only on (m, eps), which I checked lemma by lemma. No constant is inferred from instances. |
| Extremal claims audited in the claim's own units | Inapplicable to the claim | The claim asserts no sharpness or extremum. The boundary statements it does make I recomputed in their own units, the left sides of (9.1) and the clock exponent itself, using exact rational enclosures (`constants.py`): (40000, 10^-9) is admissible, (40000, 2.5·10^-9) is not, and the clock window is 0.6927 to 0.709. Pass. |
| Consequence sentences are claim surfaces | Defects outside the claim's chain | I attacked every "so" and "hence" of the proof and of section 12. One proof sentence states a false strict inequality whose conclusion still holds (F1). Two remarks of section 12, which the proof marks as not part of the claim and which no step uses, are inaccurate (F2, F3). No consequence sentence that the claim rests on fails. |
| Carry hypotheses actually used | Pass | Lemma 8.2 carries "the record of an admissible path with every value ≥ Z and endpoint in [Y, 2Y)", which is what (8.2) needs. Lemma 3.2 carries "values ≥ Z_m". Lemmas 6.1 and 8.5 carry "every value ≥ Z". Clause (b) carries distinct values. Clause (c) carries z ≥ X_0/4. The dependence on the published theorem is carried in the last sentence of the statement field. |
| A composition inherits its unproved premises | Pass | The single outside component is applied within its stated hypotheses (see (e)), and the claim is stated as resting on it. No consumed clause is left owed. |
| Reproducibility notes are claims | Pass | I reran the stated command. Full run: 57 checks, exit 0, 3 s. `--quick`: 43 checks, exit 0, under 1 s. "About three seconds" and "under a second" both hold. My backward route reproduces the pinned counts 33, 45, 82, 247, 296, 801 and 352. My own code reproduces 156 and 90, and the four bin energies 5820, 2895, 5764, 3087 at X = 2^100. |
| Verifier quotations are claims | Inapplicable to this reviewer | The card's standing text is outside my subject. The frozen pages quote no verifier. |
| Verdict words spelled in full | Pass | This report spells them in full. |
| Certified-bracket functions fail loudly | Pass | The evidence's arb comparisons count only when certain; an uncertain comparison returns false and fails the check. No routine returns a bracket under a step cap. My `constants.py` uses explicit series tail bounds and exits nonzero on any failed comparison. Values derived by hand agree with it: eta_s = 0.496136 and eta_l = 0.497385. |
| A harness leg with no failing input is decoration | Pass, with a note | Every leg can fail. A changed constant or formula fails items 1, 2, 8 and 9. A broken fact of Lemma 3.1 or a broken identity fails items 4 and 5. A changed count fails the pinned items 4 to 7. The controls of item 10 are built to show failures. Note, see F2: item 7's "bin energy at most integer energy" observes one schedule in a model that pairs positions differently from the proof. No lemma implies it at that size, and it fails in other cases (F4). |
| A gate that reads caches instead of re-running | Pass | `main.py` reads no file and recomputes every pinned value. I reran it. |

**The two neighbouring disciplines**

- **Correlated samples before statistical inference.** Inapplicable. Neither the proof, nor the evidence, nor this review draws a statistical inference. My sampled test of clause (b) serves only as a check that can fail, and its control does fail.
- **Evidence contract coverage.** The evidence page states its coverage correctly: no finite computation tests the claim, and Lemmas 3.2, 4.2 and 7.1 have no finite check. The one exception is the labelling described in F2. My programs add finite checks of Lemma 3.2, the records and the endpoint coverage. Nothing finite covers Lemma 7.1; only the published theorem does.

## (c) Weakest steps, re-derived

**W1. Lemma 7.1 (the separation lemma).**

Suppose w ≠ 0 meets (7.1).

1. Choose u ≡ D′w (mod P) with |u| ≤ P/2. Then |u| = P·‖D′w/P‖ ≤ 4P/M.
2. Since Du ≡ w (mod P), the number v = (Du − w)/P is an integer.
3. If u = 0, then P divides w, which is impossible because 0 < |w| ≤ X^(−c)P < P. If v = 0, then w = Du and D divides w, which is impossible because 0 < |w| < D.
4. Put x = Du and y = Pv = x − w. Both are nonzero, and |x| ≥ D.
5. The six local values:
   - at ∞, |x|·|x − y| = D|u||w|;
   - at 2, |x|_2 ≤ 1/D because D divides x, and |y|_2 ≤ 1;
   - at 3, |x|_3 ≤ 1, and |y|_3 ≤ 1/P because P divides y.

   Their product is at most |u||w|/P ≤ 4|w|/M ≤ 4X^(−c).
6. The height satisfies max(|x|, |y|) ≤ DP/2 + D ≤ DP ≤ X^C.
7. With δ = c/(2C), once X^(c/2) ≥ 4 the product is at most X^(−c/2) ≤ ‖(x, y)‖^(−δ).

The data are fixed once (C, c) is fixed: S = {∞, 2, 3}, the forms {x, x − y} at ∞ and {x, y} at 2 and at 3 (each pair independent), and δ. So the theorem confines every such vector, for every X, P, D, M and w, to one finite list of rational lines. A vector with both coordinates nonzero lies on a line y = λx with λ ≠ 0, and |1 − λ| = |w|/|x| ≤ X^(−c). The value λ = 1 gives w = 0. Each of the finitely many λ ≠ 1 is excluded once X^(−c) < |1 − λ|.

Vectors that are not primitive are within the page's formulation. They also follow from the primitive formulation: dividing out the gcd N multiplies the product by (N_S/N)^2 ≤ 1, where N_S is the part of N made of primes in S, and divides the height by N. The lemma is used with (C, c) = (4, 0.003).

**W2. Lemmas 8.2 and 8.3 (from bins to numerators).**

- **Bounds on the record.** Take a record of a qualifying path. By Lemma 8.1 every z_i lies in [Y/(4·8^b), 4·8^b X], and 8^b ≤ 2X^0.00021. Multiplying the step ratios gives 2^(A_i − A_s) ≤ 64·3^(i−s)(X/Y)8^(2b).
- **Every string.** A_i − A_s is part of the record. So C(λ) ≤ 128 r 3^(r−1)(X/Y)8^(2 eps k) holds for every λ in {1, 2}^r, whether or not a path realizes λ.
- **Size of w.** |w| is at most twice that bound. With M ≥ q/Y and 3^r ≤ H^(19/20), |w|/M ≤ (512/3) r X^(0.00042 − τ/20). Since τ/20 − 0.00042 = 0.0050537 > 0.004, this gives |w| ≤ X^(−0.004)·M.
- **Sizes of M, P and D.**
  - M ≤ X^0.16, because (7/10)α - 19/20 = 0.15947.
  - P ≥ 3^(k/4) ≥ X^0.277.
  - D ≥ 2^(k/3 − 1) ≥ X^0.2333/2.
  - PD ≤ 2X·12^k = X^(3.5095 + o(1)).
- **Equal bins give w = 0.** Equal bin sums put M(x_1 + x_2 − x_3 − x_4) within 2 of a multiple of M. So ‖D′w/P‖ < 2/M, and Lemma 7.1 gives w = 0.
- **Descent.** Then Σ 3^(t−1−i) 2^(A_i − A_s)(σ_i − σ′_i) = 0 with |σ_i − σ′_i| ≤ 2. Modulo 3 only the last term survives, and its coefficient is prime to 3, so σ_(t−1) = σ′_(t−1). Dividing by 3 and repeating gives σ = σ′ at every position.
- **Count.** The allowed strings form a product: 6 quadruples per single position and 15 per pair. Hence En ≤ 6^(r−2p)15^p.

**W3. Records (Lemmas 3.2, 4.1(iii) and 4.2).**

- **Schedules.** In a clean block of m edges with values ≥ Z_m, the advances are the differences of f_i = ⌊u + iα + c_i⌋ with 0 ≤ c_i ≤ c_m < γ_m.
  - f_i exceeds g_i = ⌊u + iα⌋ by at most 1, and at most at one index i ≥ 1: two raised indices i < i′ would force ‖(i′ − i)α‖ < γ_m.
  - (g_i − g_0) is constant on each of the at most m + 1 arcs into which the points {−iα} cut [0, 1).
  - So there are at most (m + 1)^2 sequences.
  - Since f_m − f_0 < mα + c_m + 1, the number of ones exceeds dm − 2.
- **Pairs.** A piece I holds at least |I|/m − 1 full blocks, of which at most eps·k are marked. Each unmarked block gives at least dm − 3 positions of Π. So p ≥ (|I|/m − 1 − eps k)(dm − 3) ≥ d|I| − Δ.
- **Count.** There are:
  - at most 2^(H2(eps)k) marked sets;
  - at most (m + 1)^(2k/m) Sturmian choices;
  - at most C(T + l, l) advance lists on the at most l = m·eps·k + 6m other positions.

  Those advances are nonnegative with sum at most A_k − A_j ≤ A_k ≤ T = (24/7)k + 1. This holds for any range [j, k), so it covers the suffix of section 6 as well as [0, k).

## (d) Strongest attack

**Where the attack aimed.** The passage from equal bin sums to (8.3) is the one step that fails at every size I can compute.

- **The scan.** I modelled 2016 cases from X = 2^30 to 2^153: Sturmian records with three phases, two values of Y, and D shifted by 0 or 3. In 834 cases some quadruple of strings has equal bin sums but unequal integer sums. The bin energy reaches 2.57 × 6^r.
- **The evidence's own passing case.** At X = 2^100, piece I_3 has 52 such quadruples once every string the proof allows is used. With pieces that short, the proof's p is 0 and all strings are allowed.

**The attack on the mechanism.** So I attacked the mechanism that is supposed to remove this failure for large X.

- **(i) Could X_1 depend on P, D, M or w?** No. The forms and δ are fixed by (C, c).
- **(ii) Could (x, y) lie on an axis, where the slope argument fails?** No. u ≠ 0 and v ≠ 0 follow from |w| < min(P, D).
- **(iii) Must the vectors be primitive?** No. The page allows non-primitive vectors, and the primitive form implies that version anyway.
- **(iv) Are the product and height bounds right, including PD ≤ X^4?** Yes, recomputed.
- **(v) Do the bounds hold for strings that no path realizes?** Yes. They use only data fixed by the record.
- **(vi) Are the size conditions of Lemma 8.2 uniform in Y, the band system and the path?** Yes. Each exponent recomputed exactly:

  | Condition | Computed value | Needed |
  |---|---|---|
  | τ/20 − 0.00042 | 0.0050537 | > 0.004 |
  | (7/10)α − 19/20 | 0.15947 | < 0.16 |
  | (7/40)α | 0.27737 | > 0.2 |
  | 7/30 | 0.2333 | > 0.2 |
  | 1 + (7/10) log2 12 | 3.5095 | < 4 |

The attack failed.

**What the finite failures mean.** They are what the proof leads one to expect.

- The condition |w| ≤ X^(−0.004)·M alone needs X^0.00105 ≥ (512/3)r, that is log2 X of about 10^4.
- The constant factors absorbed into o(1) in section 9 need far more. For example the factor 2^((2d + log2(12/5))dm) ≈ 2^34748 at m = 40000, set against the margin 0.000446·log2 X of the second line of (9.1), needs log2 X above about 7.8·10^7.
- The non-effective X_1 comes on top of that.

**Second attack: exhaustive models.** For every X = 2^B with 14 ≤ B ≤ 26, I found:

- the largest count over all single bands [L, 4L) with L real;
- the largest count over all band systems below X.

For X < 2^14000, every eps_0 ≤ 10^-4 has eps_0·k < 1, so E(X, U, eps_0) is exactly the set of endpoints of clean paths. The largest count over all band systems is 1286 at X = 2^26, against X^0.499 ≈ 8046. The counts grow roughly like X^0.40.

Every one of 89,015 pairs of a path and its band, including 5,530 paths with up to 3 exceptional edges in a four-band system, is covered:

- Its endpoint is reproduced from its record, b_k and toll strings: (8.1) for all of them, and Lemma 2.2 on the suffix [k − n, k) for the 67,318 endpoints ≤ Y_0.
- Its bin sum lies in Lemma 8.5's target set of at most 9 integers: 43,394 checks over two choices of Y.

No counterexample and no uncovered family was found.

## (e) Dependencies

- **Ledger claims consumed: none.** The frozen proof names no claim of the corpus. Its only cross-reference is the library page of the Subspace theorem; the page's mentions of L1151, L5196 and L5197 concern other consumers and are not used. Dependency reading: the frozen list in the assignment, "none". Since no claim is consumed, no live standing reading is needed, and none was available to me.
- **Published theorem consumed: one.** It is the finite-place rational Subspace theorem as the library page states it, at read status "claims checked". The claim is a theorem conditional on that published statement, and the last sentence of the statement field says so. Nothing presents the conclusion as independent of it.

The theorem is used in Lemma 7.1 only, and hypothesis by hypothesis it is used exactly as the page states it:

| Page hypothesis | Use in Lemma 7.1 |
|---|---|
| Finite S containing ∞ | S = {∞, 2, 3} |
| r linearly independent forms per place, rational coefficients | r = 2; {x, x − y} at ∞ and {x, y} at 2 and at 3; each pair independent; integer coefficients |
| Normalisation \|p\|_p = 1/p | \|x\|_2 ≤ 1/D because D divides x; \|y\|_3 ≤ 1/P because P divides y; the other two finite values are ≤ 1 |
| Max norm | ‖(x, y)‖ ≤ DP ≤ X^C |
| x need not be primitive | x = Du and y = Pv are used as they are |
| Conclusion: finitely many proper rational subspaces | In Q², these are the origin and the rational lines. (x, y) is nonzero with both coordinates nonzero. |
| Scope: dimension, places, forms and exponent fixed | All fixed by (C, c) = (4, 0.003), with δ = 0.003/8. So the list of lines, and hence X_1, is uniform in P, D, M and w, as the lemma says. |

The page's remark on strict inequalities is not used.

**Other material used without a stated source.** The proof also uses textbook facts:

- Σ_{j ≤ εk} C(k, j) ≤ 2^(H2(ε)k) for ε ≤ 1/2;
- C(a + b, b) ≤ 2^((a + b)H2(b/(a + b)));
- Hölder's inequality and Parseval on Z/MZ;
- 2^p ≠ 3^j for positive integers, so ‖jα‖ > 0;
- the existence of inverses modulo 3^t.

I checked each one as it is used. They are standard results, not claims of the corpus (see F5). The proof rests on nothing else.

## Findings

**F1. A false strict inequality in the proof of clause (b); its conclusion holds (minor).**

- **Where.** `_proof.md`, section 10, paragraph "The exceptional edges": "by (1.1) the value at most doubles, and `L_(j+1) >= 8 L_j > 2 * 4 L_j`, so the edge cannot pass to a higher band."
- **Witness.** 2·4L_j = 8L_j, so "8L_j > 2·4L_j" is false for every L_j.
- **Why the conclusion still holds.** For z in [L_j, 4L_j), O(z) ≤ 2z < 8L_j ≤ L_(j+1). The strict sign comes from z < 4L_j, which the band definition already supplies. The same chain gives "the rank rises by at most 1 on any edge".
- **Effect.** None on the validity of clause (b). My sampled test (`orbit_b.py`) confirms the bound "at most 4D_0 + J exceptional edges" on 12,000 windows with factor ≥ 8. Its control shows that the factor matters: with factor 4.5 the bound fails by up to 19.
- **Correction.** "... the value at most doubles, and 2z < 8L_j ≤ L_(j+1) ...". This text is outside the `statement:` field.

**F2. The X = 2^48 control and evidence item 7 use a pairing model, not the proof's p (minor; remark and evidence label).**

- **Where.**
  - Section 12, "Nothing at an explicit size": "the energy of the bins of that piece is 156, above the `6^(r-2p) 15^p = 90` of Lemma 8.3".
  - The matching control in `evidence/_index.md` item 10 and in the docstring of `main.py`.
  - Item 7, which uses the same model.
- **The mismatch.** In the proof, p_l counts positions of Π, and those exist only inside blocks of m ≥ 8 positions cut within each piece (section 4). The piece [8, 11) has 3 positions and contains no block. So p = 0, every one of the 8 strings is allowed, and Lemma 8.3's bound there is 6^3 = 216. The evidence instead pairs every position with a_i = 1 (`piece_strings`), which gives p = 1, six strings and the bound 90.
- **Witness (`bins.py`, part 2).** At X = 2^48, Y = X/2, M = 119, on the evidence schedule:
  - with all 8 strings, the bin energy is 420, the integer energy is 216, and 204 quadruples are bad;
  - with the 6 paired strings, 156 against 90, and 66 bad.

  So the remark's conclusion holds in the proof's own terms, with the numbers 420 > 216. The three named true paths check out: clean, following the modelled schedule, numerators C = 46, 38 and 37, bins 15, 12 and 12.

- **Item 7 at X = 2^100 (r = 6 < 8).** With the proof's p = 0, the bin energies of the four pieces are 32440, 32440, 32596 and 37944, all ≤ 6^6 = 46656. But piece I_3 has 52 quadruples with equal bin sums and unequal integer sums. So even at 2^100 the step to (8.3) fails there. Item 7's pass holds only in the pairing model. It should not be read as the step being in force at that size, and the evidence does not say it is.
- **Correction.** Either quote 420 against 216, or say "in a model where every position with a_i = 1 is paired". This text is outside the `statement:` field. No effect on the proof.

**F3. The remark on the map 5x + 1 overreaches at short clocks (outside the claim).**

- **Where.** Section 12, "The map 5x + 1": "That gives at most `X^(log5 2 + o(1))` endpoints, about `X^0.431`, at any clock of order log X", and the contrast drawn from it.
- **Defect.** The remark's own argument needs k ≥ ⌈log5(4X)⌉, about 0.4307·log2 X. At shorter clocks the bound is false.
- **Witness (a proof).** Take the band [L, 4L) with L = X/4 and a clock k = ⌈c log2 X⌉.
  1. Put S_i = ⌊i log2 5⌋ and e_i = S_(i+1) − S_i, which is 2 or 3.
  2. The odd z_0 with this exponent pattern form one residue class modulo 2^(S_k + 1).
  3. For those z_0 in [L, 1.9L], z_i = (5^i z_0 + c_i)/2^(S_i) with 0 ≤ c_i ≤ i·5^(i−1). So L ≤ z_i < 3.8L + 2k < 4L for large L, and every such path is clean.
  4. The endpoints are distinct, since z_k is an increasing affine function of z_0.
  5. Their number is at least 0.9L/(2·5^k) − 1 ≥ X^(1 − c log2 5)/45 − 1.
  6. For c < (1 − log5 2)/log2 5 ≈ 0.2452 this exceeds X^(log5 2 + η) for some η > 0. For c < 0.2153 it even exceeds X^(1/2).
- **Instances.**
  - X = 2^30, k = 3: this family gives 1,887,436 distinct clean endpoints, against X^(log5 2) ≈ 7752.
  - X = 2^20, exhaustive: the clean endpoints for k = 1, ..., 10 number 157286, 62912, 25164, 10064, 4026, 1617, 659, 273, 118 and 55, against X^(log5 2) ≈ 392.
- **A second gap.** The "o(1)" also needs eps → 0 or exception-free paths. With eps fixed, the record entropy contributes a positive multiple of k.
- **Consequence.** The sentence "what is special here is that for 3x + 1 it needs the longer clock" overstates the contrast. The 5x + 1 count also needs a clock of order at least 0.2 log2 X.
- **Effect.** None on the claim. The remark is marked "not part of the claim" and "in outline", and no step uses it.
- **Correction.** Restrict the remark to clocks k ≥ ⌈log5(4X)⌉ and to vanishing tolerance.

**F4. At finite sizes the step from equal bins to (8.3) fails throughout the computable range (observation, not a defect).**

- **Witness (`bins.py`, part 1).**
  - Bad quadruples occur in 834 of 2016 modelled cases at every tested B from 33 to 153.
  - The largest bad case is at B = 153, r = 10: 32 bad quadruples.
  - The highest ratio of bin energy to 6^r is 2.5741, at B = 45.
  - Every integer energy equals 6^r exactly, which confirms the 3-adic descent and the count 6.
- **Meaning.**
  - This agrees with the proof. The step is used only for X ≥ X_1(4, 0.003) and after the size conditions of Lemma 8.2. The proof's own effective conditions need log2 X of about 10^4 for |w| ≤ X^(−0.004)·M, and above about 7.8·10^7 for the constants of section 9.
  - It supports what the proof page, the evidence and section 12 already say: no finite computation tests the claim, and the result cannot be combined with a finite verification bound.
  - It also locates any finite excess of the count: such an excess would come from this step, or from the o(1) absorption of section 9. It would show only that X_0 exceeds that X, never that the statement is false.

**F5. Standard facts the proof uses without citation (disclosure for the assignment).** These are the entropy bounds for binomial sums, Hölder and Parseval on Z/MZ, the irrationality of log2 3, and modular inverses. They are textbook results, not ledger claims. I checked each one as it is used. I report them because the assignment asks for any material outside the proof. I do not count them as premises, and they do not affect the verdict.

## The commissioned attacks, one by one

1. **Clause (a) on its own.** It survives (W1 to W3). Exhaustive counts over all band systems for 2^14 to 2^26 never exceed X^0.499. The largest is 1286 against 8046 at 2^26.
2. **Clause (b) on its own.** The rank argument holds (F1 is a sign typo with a valid conclusion). Exceptional edges in W ≤ 2D_0 (an end outside U) + (2D_0 + J) (rank falls) = 4D_0 + J. Of the N − k windows, at most 2D_0 have an end outside U, and fewer than (4D_0 + J)/eps_0 have more than eps_0·k exceptional edges. With D_0 ≤ eps_0 N/16 this leaves at least N/2 − k − J/eps_0 admissible windows with distinct endpoints in E, so N ≤ 2X^0.499 + 2k + 2J/eps_0. The bound J ≤ 1 + (1/3) log2(X/4) is correct.
3. **Clause (c) on its own.** The paths backward around the cycle are clean and lie in the single band [z, 4z), which is a band system below X = 4z as long as X_0 ≥ 4, and the proof's "large X" ensures that. So C ⊆ E and K ≤ (4z)^0.499. Also n − Kα = Σ log2(1 + 1/(3x)) ∈ (0, K/(3z ln 2)], so K(n − Kα) ≤ (4z)^0.998/(3z ln 2) ≤ (4/(3 ln 2))z^(−0.002) = 1.9236·z^(−0.002) < 2z^(−0.002).
4. **Statement field against Statement section.** Identical in definitions and quantifiers; see (a).
5. **Labels.** Correct. v_i ∈ [2L, 4L) inside a band. Outside U, b = 0 and t = 2.
6. **Lemma 2.1 across exceptional edges.** Correct, since it uses only 2^b(2 − b) = 2 for b ∈ {0, 1}. Checked on 5,530 paths with 1 to 3 exits.
7. **Lemma 2.2 and 2X < q.** Correct. In fact v_k < X. q ≥ X^(1+τ). Checked with j = 0 on 89,015 pairs and on the suffix for 67,318 small endpoints.
8. **Lemma 3.1 at its edges.**
   - z = 1: δ = d and α + δ = 2, so a = 2. 188 edges at z = 1, all with a = 2.
   - Values at the band edges: L was taken at both ends of each path's admissible interval. The formula a_i = ⌊log2((3z + 1)/L)⌋ − ⌊log2(z/L)⌋ holds exactly on every clean edge.
9. **Lemma 3.2.**
   - |Sch_m| is 31, 38, 47 and 65 for m = 8, 9, 10 and 12, each ≤ (m + 1)^2.
   - All observed windows (855,746 for m = 8) lie in Sch_m.
   - The fewest ones observed are 3, 3, 4 and 4, against dm − 2 = 1.32, 1.74, 2.15 and 2.98.
10. **Records and Lemma 4.1.** Π never crosses a block, hence never a piece. The direction of (iii), a lower bound on p, is the one (5.1) and Lemma 8.3 need. Checked with m = 8: pairs disjoint, no toll pair (2, 1) on a pair, and p ≥ d|I| − Δ.
11. **Lemma 4.2 for a suffix and for the whole path.** Correct. Since every a_i ≥ 0, A_k − A_j ≤ A_k ≤ T.
12. **Product form (5.1).** Correct: 3^p·2^(|I|−2p) = 2^|I|(3/4)^p ≤ 2^(h|I| + dΔ).
13. **Section 6.** n < k for large X, since 19/(20α) = 0.5994 < 0.7. v_k ≤ 2Y_0 < 3^n. Checked.
14. **Lemma 7.1, hypothesis by hypothesis.** See (e) and W1. It survives.
15. **The pieces and (8.1).** The residue reduction 3^(k−t)c mod 3^k ↔ c mod 3^t is correct. (8.1) checked exactly on 89,015 pairs.
16. **Lemma 8.1.** Correct: at most j + 1 runs, each less than 4×, and exits at most 2×. Checked on every stretch of every path.
17. **Lemma 8.2.** Every exponent recomputed exactly (`constants.py`). The bounds hold for every string because they depend only on the record.
18. **From equal bins to (8.3), and from (8.3) to each position.** Valid for X ≥ X_1 by Lemma 7.1. The 3-adic descent is exact. The step fails at finite sizes (F4), as the proof says.
19. **The counts 6 and 15.** Correct. The integer energy equals 6^r in all 2016 cases.
20. **Lemma 8.4.** Correct (Fourier transform, Hölder with four exponents 4, orthogonality).
21. **Target bins and Lemma 8.5.** The interval has length 4MY/q + 4 < 9, so at most 9 residues. Every endpoint is counted: membership checked 43,394 times, never failing, and never more than 9 integers.
22. **Section 9.**
    - eta_s ∈ [0.49613, 0.49614) and eta_l ∈ [0.49738, 0.49739).
    - At (40000, 10^-9) the two left sides are 0.497197 and 0.498554, both below 0.499. At (40000, 2.5·10^-9) the second is 0.499247, above 0.499.
    - The order m, then eps, then Z_m, then X_0 is consistent.
    - No threshold depends on the band system or on a path.
23. **Clause (b).** See item 2 and F1.
24. **Clause (c).** See item 3.
25. **Every remark of section 12.**
    - *Nothing at an explicit size:* the three paths and the sums 84 and 83 are verified. The energy numbers are mislabelled (F2). "Cannot be combined with a finite verification bound" is true.
    - *The clock:* the exponent crosses 1/2 between 0.6927 and 0.6928, and the pieces fit at 0.708 but not at 0.709, both verified. "As Lemma 8.2 needs" refers to the proof's own sufficient condition s_5 < 2k/3. It is accurate about the proof as written and claims nothing at other clocks. The count 352 at the short clock is reproduced by the backward route.
    - *Width of the bands:* correct, since 2 ≡ 5 (mod 3).
    - *Gap between bands:* correct. Sections 1 to 9 use only disjointness; clause (b) needs the factor, as my ratio-4.5 control shows.
    - *Seeds that are not integers:* correct. For an odd y in [L, 4L) with L ≥ 1, the predecessor (2^e y − 1)/3 with the stated e lies in the band and has odd numerator. Repeating gives about 3X/8 endpoints.
    - *The map 3x − 1:* hedged ("appears", "not checked") and consistent with what is stated.
    - *The map 5x + 1:* overreaches (F3).
    - *Other moments:* correct, since 3 ≡ 6 (mod 3).
26. **Does the evidence check what it says, and can it fail?** Yes on both counts, with the labelling caveat of F2. Its reproducibility notes hold.
27. **Finite checks presented as more than they are?** No. Every page says finite checks do not test the claim. F2 and F4 make the reading of items 7 and 10 precise.
28. **Breaking clause (a) in a computable model.** No finite excess, no uncovered family, and the bin step fails at every computed size (see (d) and F4). If the claim failed at a computable X, the failing step would be the passage from equal bins to (8.3) in Lemma 8.3, or the o(1) absorption of section 9. Such a failure shows only that X_0 is larger than that X. It cannot refute a statement asserted only for X ≥ X_0 with X_0 not effective. Agreement at finite sizes likewise proves nothing about large X.

## Computations

**Independent routes.**

| What | The author's route | My route |
|---|---|---|
| Constants | python-flint `arb` ball arithmetic at 256 bits | Exact rational intervals from the series ln x = 2 artanh((x−1)/(x+1)), with explicit tail bounds, outward rounding to 2^-400, no floating point. Formulas transcribed from the proof page. |
| Endpoint counts | Forward from each start of [X/4, X), stopping early | Backward from every odd y of the band, branching over every exponent e from 1 to 6 with no uniqueness assumed, plus a forward scan of every start below X with a sweep over all real L |
| Energies | Builds numerators from product options | Enumerates all masks, then filters, with numpy `unique` counts |

A bug in arb, or a mis-transcribed expression, would not repeat in the series enclosures. A wrong band test or stopping rule in forward enumeration would not repeat in backward enumeration with branching. Agreement between the routes is supporting evidence, not proof.

**Frozen evidence, rerun.** The `uv run --no-sync --directory <checkout> python wiki/.../evidence/main.py` command:

| Run | Checks | Exit status | Time |
|---|---|---|---|
| Full | 57 | 0 | 3 s |
| `--quick` | 43 | 0 | under 1 s |

### `constants.py`

File `constants.py`:

```python
"""Independent check of the constants of L13503 in rational interval arithmetic.

Route: every logarithm is enclosed by an exact rational interval built from the
series ln x = 2 artanh((x - 1)/(x + 1)) with an explicit tail bound, after
reducing x by a power of 2. Endpoints are Fractions rounded outward to a
2^-PREC grid. No floating point and no ball-arithmetic library is used. A
comparison is reported true only when it holds for every point of the
intervals. The program raises if any expected comparison fails.
"""

from fractions import Fraction as F
import math

PREC = 400  # grid 2^-PREC for outward rounding
TERMS = 150  # artanh terms; |y| <= 1/3 gives a tail below 2^-470


def down(x: F) -> F:
    return F(math.floor(x * 2**PREC), 2**PREC)


def up(x: F) -> F:
    return F(math.ceil(x * 2**PREC), 2**PREC)


class I:
    """Closed interval [lo, hi] with Fraction endpoints."""

    def __init__(self, lo, hi=None):
        lo = F(lo)
        hi = lo if hi is None else F(hi)
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(down(self.lo + o.lo), up(self.hi + o.hi))

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return self + (-o)

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        ps = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return I(down(min(ps)), up(max(ps)))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, I) else I(o)
        assert o.lo > 0 or o.hi < 0, 'division by an interval containing 0'
        inv = I(down(1 / o.hi), up(1 / o.lo)) if o.lo > 0 else I(down(1 / o.hi), up(1 / o.lo))
        return self * inv

    def __rtruediv__(self, o):
        return I(o) / self

    def lt(self, c) -> bool:
        c = c if isinstance(c, I) else I(c)
        return self.hi < c.lo

    def gt(self, c) -> bool:
        c = c if isinstance(c, I) else I(c)
        return self.lo > c.hi

    def __repr__(self):
        return f'[{float(self.lo):.12f}, {float(self.hi):.12f}]'


def artanh_interval(y: F) -> I:
    """Enclose artanh(y) for rational |y| <= 1/3."""
    assert abs(y) <= F(1, 3)
    lo = hi = F(0)
    p = y
    y2 = y * y
    for j in range(TERMS):
        term = p / (2 * j + 1)
        lo += down(term)
        hi += up(term)
        p *= y2
    tail = abs(p) / ((2 * TERMS + 1) * (1 - y2))
    if y >= 0:
        hi += up(tail)
    else:
        lo -= up(tail)
    return I(lo, hi)


LN2 = artanh_interval(F(1, 3)) * 2  # ln 2 = 2 artanh(1/3)


def ln(x) -> I:
    """Enclose ln x for a positive rational x."""
    x = F(x)
    assert x > 0
    e = 0
    while x >= F(3, 2):
        x /= 2
        e += 1
    while x < F(3, 4):
        x *= 2
        e -= 1
    return LN2 * e + artanh_interval((x - 1) / (x + 1)) * 2


def log2(x) -> I:
    return ln(x) / LN2


def H2(x: F) -> I:
    """Binary entropy of a rational x in (0, 1/2]."""
    x = F(x)
    return -(I(x) * log2(x) + I(1 - x) * log2(1 - x))


failures = []


def check(name: str, ok: bool, detail: str = '') -> None:
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''))
    if not ok:
        failures.append(name)


# sanity: ln 2 against a hand-known enclosure 0.693147180559945 < ln 2 < 0.693147180559946
check('ln 2 enclosure', LN2.gt(F('0.693147180559945')) and LN2.lt(F('0.693147180559946')), repr(LN2))

alpha = log2(3)
d = 2 - alpha
h = 1 - d * d
log2_6 = 1 + alpha
log2_15 = alpha + log2(5)
g = (1 - 2 * d) * log2_6 + d * log2_15
tau = F(7, 10) * alpha - 1
saving = 4 * h - g
eta_s = 19 * h / (20 * alpha)
eta_l = F(7, 10) * h - F(19, 20) * (tau / alpha) * saving

print('section 1 and 9 constants')
check('alpha in [1.58496, 1.58497)', alpha.gt(F('1.58496')) and alpha.lt(F('1.58497')), repr(alpha))
check('d in [0.41503, 0.41504)', d.gt(F('0.41503')) and d.lt(F('0.41504')), repr(d))
check('h in [0.82774, 0.82775)', h.gt(F('0.82774')) and h.lt(F('0.82775')), repr(h))
check('g in [2.06075, 2.06076)', g.gt(F('2.06075')) and g.lt(F('2.06076')), repr(g))
check('tau in [0.10947, 0.10948)', tau.gt(F('0.10947')) and tau.lt(F('0.10948')), repr(tau))
# h = (1 - 2d) + d alpha is an algebraic identity: (1 - 2d) + d (2 - d) = 1 - d^2
check('g = log2 6 - d log2(12/5) (both enclosures overlap)',
      not ((log2_6 - d * log2(F(12, 5))).lt(g.lo) or (log2_6 - d * log2(F(12, 5))).gt(g.hi)))
check('eta_s in [0.49613, 0.49614)', eta_s.gt(F('0.49613')) and eta_s.lt(F('0.49614')), repr(eta_s))
check('eta_l in [0.49738, 0.49739)', eta_l.gt(F('0.49738')) and eta_l.lt(F('0.49739')), repr(eta_l))

print('section 8 size conditions')
ratio = F(19, 20) * tau / (F(7, 10) * alpha)
check('lim r/k in (0.0937, 0.0938)', ratio.gt(F('0.0937')) and ratio.lt(F('0.0938')), repr(ratio))
check('1/4 + 4 lim r/k < 2/3', (F(1, 4) + 4 * ratio).lt(F(2, 3)), repr(F(1, 4) + 4 * ratio))
check('tau/20 - 0.00042 > 0.004', (tau / 20 - F(42, 10**5)).gt(F('0.004')), repr(tau / 20 - F(42, 10**5)))
check('(7/10) alpha - 19/20 < 0.16', (F(7, 10) * alpha - F(19, 20)).lt(F('0.16')))
check('(7/40) alpha > 0.2', (F(7, 40) * alpha).gt(F('0.2')))
check('1 + (7/10) log2 12 < 4', (1 + F(7, 10) * log2(12)).lt(4), repr(1 + F(7, 10) * log2(12)))
check('19/(20 alpha) < 7/10', (F(19, 20) / alpha).lt(F(7, 10)))
# Lemma 8.2: 8^(eps k) <= 2 X^0.00021 for eps <= 1e-4 and k <= 0.7 log2 X + 1:
# 8^(eps k) = 2^(3 eps k) <= 2^(0.00021 log2 X + 0.0003) and 2^0.0003 < 2.
check('3 * 10^(-4) * 7/10 = 0.00021 and 3 * 10^-4 < 1', F(3, 10**4) * F(7, 10) == F(21, 10**5))

print('section 12 clock window')
def exponent(kappa):
    return kappa * h - F(19, 20) * (kappa - 1 / alpha) * saving
def fits(kappa):
    return F(1, 4) + 4 * F(19, 20) * (1 - 1 / (alpha * kappa))
check('exponent > 1/2 at 0.6927', exponent(F('0.6927')).gt(F(1, 2)), repr(exponent(F('0.6927'))))
check('exponent < 1/2 at 0.6928', exponent(F('0.6928')).lt(F(1, 2)), repr(exponent(F('0.6928'))))
check('pieces fit at 0.708', fits(F('0.708')).lt(F(2, 3)), repr(fits(F('0.708'))))
check('pieces do not fit at 0.709', fits(F('0.709')).gt(F(2, 3)), repr(fits(F('0.709'))))

print('display (9.1)')
def sides(m: int, eps: F):
    mu = m * eps
    budget = F(24, 7)
    rho = 2 * log2(m + 1) / m + H2(eps) + I(budget + mu) * H2(mu / (budget + mu))
    kappa = F(3, m) + d * mu
    wide = 2 * d + log2(F(12, 5))
    return eta_s + F(7, 10) * (rho + d * kappa), eta_l + F(7, 10) * (rho + wide * kappa), rho, kappa

s1, s2, rho, kappa = sides(40000, F(1, 10**9))
print(f'    (40000, 1e-9): rho = {rho}, kappa = {kappa}')
check('(40000, 1e-9): first side < 0.499', s1.lt(F('0.499')), repr(s1))
check('(40000, 1e-9): second side < 0.499', s2.lt(F('0.499')), repr(s2))
s1, s2, rho, kappa = sides(40000, F(25, 10**10))
check('(40000, 2.5e-9): second side > 0.499', s2.gt(F('0.499')), repr(s2))
check('(40000, 2.5e-9): first side < 0.499', s1.lt(F('0.499')), repr(s1))
check('eps_0 = 1e-9 satisfies 0 < eps_0 <= 1e-4 and eps_0/16 < 1e-10',
      0 < F(1, 10**9) <= F(1, 10**4) and F(1, 10**9) / 16 < F(1, 10**10))

print('clause (c) constant')
# 4^0.998 < 4, so 4^0.998 / (3 ln 2) < 4 / (3 ln 2) < 2 iff ln 2 > 2/3
check('4 / (3 ln 2) < 2', (4 / (3 * LN2)).lt(2), repr(4 / (3 * LN2)))

print('section 12, the map 5x + 1')
check('log5 2 in (0.4306, 0.4307)', (LN2 / ln(5)).gt(F('0.4306')) and (LN2 / ln(5)).lt(F('0.4307')), repr(LN2 / ln(5)))

print('Lemma 3.2 at m = 8: gamma_8 and Z_8')
# ||j alpha|| for j <= 8, enclosed
gam = None
for j in range(1, 9):
    v = j * alpha
    n = math.floor(v.lo)
    assert math.floor(v.hi) == n
    frac = v - n
    dist_lo = min(frac.lo, 1 - frac.hi)
    gam = dist_lo if gam is None else min(gam, dist_lo)
print(f'    gamma_8 >= {float(gam):.6f}')
z8 = 52
check('Z_8 = 52 satisfies 8 / (3 * 52 ln 2) < gamma_8', (F(8) / (3 * z8 * LN2)).lt(gam))

print('FAILURES:', failures if failures else 'none')
raise SystemExit(1 if failures else 0)
```

Command: `nice -n 19 .venv/bin/python -I .../refutation_review/constants.py`. It runs in under a second and exits 0.

Output relied on:

```text
  [ok] ln 2 enclosure   [0.693147180560, 0.693147180560]
section 1 and 9 constants
  [ok] alpha in [1.58496, 1.58497)   [1.584962500721, 1.584962500721]
  [ok] d in [0.41503, 0.41504)   [0.415037499279, 0.415037499279]
  [ok] h in [0.82774, 0.82775)   [0.827743874192, 0.827743874192]
  [ok] g in [2.06075, 2.06076)   [2.060755859421, 2.060755859421]
  [ok] tau in [0.10947, 0.10948)   [0.109473750505, 0.109473750505]
  [ok] g = log2 6 - d log2(12/5) (both enclosures overlap)
  [ok] eta_s in [0.49613, 0.49614)   [0.496135826636, 0.496135826636]
  [ok] eta_l in [0.49738, 0.49739)   [0.497385382415, 0.497385382415]
section 8 size conditions
  [ok] lim r/k in (0.0937, 0.0938)   [0.093738191582, 0.093738191582]
  [ok] 1/4 + 4 lim r/k < 2/3   [0.624952766326, 0.624952766326]
  [ok] tau/20 - 0.00042 > 0.004   [0.005053687525, 0.005053687525]
  [ok] (7/10) alpha - 19/20 < 0.16
  [ok] (7/40) alpha > 0.2
  [ok] 1 + (7/10) log2 12 < 4   [3.509473750505, 3.509473750505]
  [ok] 19/(20 alpha) < 7/10
  [ok] 3 * 10^(-4) * 7/10 = 0.00021 and 3 * 10^-4 < 1
section 12 clock window
  [ok] exponent > 1/2 at 0.6927   [0.500013125319, 0.500013125319]
  [ok] exponent < 1/2 at 0.6928   [0.499977128841, 0.499977128841]
  [ok] pieces fit at 0.708   [0.663653865012, 0.663653865012]
  [ok] pieces do not fit at 0.709   [0.668430093693, 0.668430093693]
display (9.1)
    (40000, 1e-9): rho = [0.001477616823, 0.001477616823], kappa = [0.000091601500, 0.000091601500]
  [ok] (40000, 1e-9): first side < 0.499   [0.497196771052, 0.497196771052]
  [ok] (40000, 1e-9): second side < 0.499   [0.498553926564, 0.498553926564]
  [ok] (40000, 2.5e-9): second side > 0.499   [0.499246767231, 0.499246767231]
  [ok] (40000, 2.5e-9): first side < 0.499   [0.497860360284, 0.497860360284]
  [ok] eps_0 = 1e-9 satisfies 0 < eps_0 <= 1e-4 and eps_0/16 < 1e-10
clause (c) constant
  [ok] 4 / (3 ln 2) < 2   [1.923593387852, 1.923593387852]
section 12, the map 5x + 1
  [ok] log5 2 in (0.4306, 0.4307)   [0.430676558073, 0.430676558073]
Lemma 3.2 at m = 8: gamma_8 and Z_8
    gamma_8 >= 0.075187
  [ok] Z_8 = 52 satisfies 8 / (3 * 52 ln 2) < gamma_8
FAILURES: none
```

### `endpoints.py`

File `endpoints.py`:

```python
"""Independent finite tests of L13503, clause (a), in models that can be computed.

Routes (all exact integer or Fraction arithmetic; numpy only for vectorised
integer orbit steps):

A. One band [X/4, X): the endpoints are found BACKWARD from every odd y of the
   band, branching over every exponent e with (2^e y - 1)/3 an odd integer of
   the band (no uniqueness is assumed). They are compared with a FORWARD scan.
B. Every band system: a forward scan of every odd start below X records the
   minimum and maximum of its k-path; a clean path lies in [L, 4L) exactly for
   L in (max/4, min]. A sweep over L gives the largest single-band count, and a
   dynamic programme over L with L' <= L/8 gives the largest count over all band
   systems below X. For X below 2^14000 every eps_0 <= 1e-4 has eps_0 k < 1, so
   E(X, U, eps_0) is exactly the set of endpoints of clean paths.
C. Lemma 3.1 (exact formula for a_i, edges and z = 1) and Lemma 3.2 (Sch_m built
   from the arcs and the raised index; every clean m-block with values >= Z_m
   must give a sequence of Sch_m with more than d m - 2 ones).
D. Records and coverage on every clean path of A and B and on every path with
   at most 3 exceptional edges in a four-band system: the identity across exits,
   Lemma 2.3, Lemma 8.1, display (8.1), Lemma 2.2 on the suffix [k - n, k) for
   endpoints <= Y_0, Lemma 4.1 with blocks of m = 8 on the suffix and on the six
   pieces, and the membership of the bin sum of every endpoint >= Y_0 in the
   target set of Lemma 8.5 for two choices of Y.
"""

import bisect
import heapq
import math
import sys
from collections import Counter
from fractions import Fraction as F

import numpy as np

failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


def clock(B):
    """Least k with 10 k >= 7 B, i.e. ceil((7/10) log2 X) at X = 2^B."""
    k = 0
    while 10 * k < 7 * B:
        k += 1
    return k


def step(z):
    """Odd map by repeated halving; returns (O(z), e)."""
    n = 3 * z + 1
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return n, e


# ---------------------------------------------------------------- A: backward
def backward_endpoints(L, k, chunk=1 << 21):
    ends = []
    branch = 0
    y_all_lo, y_all_hi = L + 1 if L % 2 == 0 else L, 4 * L
    for lo in range(y_all_lo, y_all_hi, 2 * chunk):
        y = np.arange(lo, min(y_all_hi, lo + 2 * chunk), 2, dtype=np.int64)
        cur, org = y, np.arange(y.size)
        for _ in range(k):
            ps, os_ = [], []
            cnt = np.zeros(cur.size, dtype=np.int16)
            for e in range(1, 7):
                cand = (cur << e) - 1
                ok = (cand % 3 == 0)
                p = cand // 3
                ok &= (p >= L) & (p < 4 * L) & ((p & 1) == 1)
                cnt += ok
                ps.append(p[ok])
                os_.append(org[ok])
            if cnt.size:
                branch = max(branch, int(cnt.max()))
            cur, org = np.concatenate(ps), np.concatenate(os_)
        ends.append(y[np.unique(org)])
    return np.concatenate(ends), branch


# ---------------------------------------------------------------- B: forward
def forward_scan(B, k, chunk=1 << 22):
    X = 1 << B
    out = []
    for start in range(1, X, 2 * chunk):
        z0 = np.arange(start, min(X, start + 2 * chunk), 2, dtype=np.int64)
        z, mn, mx = z0.copy(), z0.copy(), z0.copy()
        for _ in range(k):
            n = 3 * z + 1
            z = n // (n & -n)
            np.minimum(mn, z, out=mn)
            np.maximum(mx, z, out=mx)
        sel = mx < 4 * mn
        out.append(np.stack([z0[sel], mn[sel], mx[sel], z[sel]], axis=1))
    return np.concatenate(out)


def band_sweep(rows, X):
    """Return sorted candidates c4 = 4L with N(L) and the best band system."""
    ivs = []
    for z0, mn, mx, zk in rows.tolist():
        lo4, hi4 = mx, min(4 * mn, X)
        if lo4 < hi4 and hi4 >= 4:
            ivs.append((lo4, hi4, zk))
    cands = sorted({c for lo4, hi4, _ in ivs for c in (lo4, hi4) if 4 <= c <= X} | {X})
    ivs.sort()
    heap, counts, distinct, ptr, N = [], Counter(), 0, 0, []
    for c in cands:
        while ptr < len(ivs) and ivs[ptr][0] < c:
            lo4, hi4, zk = ivs[ptr]
            heapq.heappush(heap, (hi4, zk))
            counts[zk] += 1
            if counts[zk] == 1:
                distinct += 1
            ptr += 1
        while heap and heap[0][0] < c:
            hi4, zk = heapq.heappop(heap)
            counts[zk] -= 1
            if counts[zk] == 0:
                distinct -= 1
        N.append(distinct)
    best, prefix = [], []
    for i, c in enumerate(cands):
        j = bisect.bisect_right(cands, c // 8) - 1
        below = prefix[j] if j >= 0 else 0
        best.append(N[i] + below)
        prefix.append(max(best[-1], prefix[-1] if prefix else 0))
    return cands, N, best


# ---------------------------------------------------------------- C: schedules
ALPHA = F(
    '1.584962500721156181453738943947816508759814407692481060455752654541098227794358562522280474918'
)
D_CONST = 2 - ALPHA


def norm_dist(x):
    fr = x - math.floor(x)
    return min(fr, 1 - fr)


def gamma_Z(m):
    gam = min(norm_dist(j * ALPHA) for j in range(1, m + 1))
    # least integer Z >= 1 with m / (3 Z ln 2) < gamma; ln 2 > 0.6931
    Z = math.floor(F(m) / (3 * F('0.6931') * gam)) + 1
    return gam, Z


def schedules(m):
    pts = sorted({(-i * ALPHA) - math.floor(-i * ALPHA) for i in range(m + 1)})
    pts.append(F(1))
    sch = set()
    for a, b in zip(pts, pts[1:]):
        u = (a + b) / 2
        g = [math.floor(u + i * ALPHA) for i in range(m + 1)]
        for raised in [None] + list(range(1, m + 1)):
            f = [g[i] + (1 if i == raised else 0) for i in range(m + 1)]
            adv = tuple(f[i + 1] - f[i] for i in range(m))
            if all(x in (1, 2) for x in adv):
                sch.add(adv)
    return sch


# ---------------------------------------------------------------- D: path data
def path(z0, k):
    zs, es = [z0], []
    for _ in range(k):
        z, e = step(zs[-1])
        zs.append(z)
        es.append(e)
    return zs, es


def analyse(zs, es, lows4, B, k, schs, stats):
    """lows4: band lower edges times 4 (integers or Fractions). Checks D and C.

    schs maps m to (Sch_m, Z_m, window statistics); Lemma 4.1 uses m = 8.
    """
    m = 8
    Zm = schs[8][1]
    X = 1 << B
    q = 3**k

    def band(z):
        for j, l4 in enumerate(lows4):
            if l4 <= 4 * z < 4 * l4:
                return j
        return -1

    bands = [band(z) for z in zs]
    labels = [1 if (j >= 0 and 2 * z >= lows4[j]) else 0 for z, j in zip(zs, bands)]
    tolls = [2 - b for b in labels]
    v = [t * z for t, z in zip(tolls, zs)]
    a = [es[i] - labels[i] + labels[i + 1] for i in range(k)]
    A = [0]
    for x in a:
        A.append(A[-1] + x)
    exc = [i for i in range(k) if bands[i] < 0 or bands[i] != bands[i + 1]]
    ok = True
    # identity on every edge and a_i >= 0
    ok &= all((v[i + 1] << a[i]) == 3 * v[i] + tolls[i] for i in range(k))
    ok &= all(x >= 0 for x in a)
    # Lemma 2.3
    ok &= A[k] <= B + 2 * k + 1
    # Lemma 8.1 for every stretch
    pre = [0]
    for i in range(k):
        pre.append(pre[-1] + (1 if i in exc else 0))
    ok &= all(zs[j] <= 4 * 8 ** (pre[j] - pre[i]) * zs[i] for i in range(k + 1) for j in range(i, k + 1))
    # Lemma 3.1 on clean edges, exact: a_i = floor(log2((3z+1)/L)) - floor(log2(z/L))
    def flog(num, l4):  # floor(log2(4 num / l4)) for l4 = 4L and num >= L
        ratio = F(4 * num) / F(l4)
        assert ratio >= 1
        t = 0
        while ratio >= 2 ** (t + 1):
            t += 1
        return t
    for i in range(k):
        if i in exc:
            continue
        l4 = lows4[bands[i]]
        if a[i] != flog(3 * zs[i] + 1, l4) - flog(zs[i], l4):
            ok = False
        if a[i] not in (1, 2) or (a[i] == 1 and (labels[i], labels[i + 1]) == (0, 1)):
            ok = False
        if i + 1 < k and (i + 1) not in exc and a[i] + a[i + 1] < 3:
            ok = False
        if zs[i] == 1:
            stats['z_equal_1_edges'] += 1
            ok &= a[i] == 2
    # Lemma 3.2 on every clean mm-window with values >= Z_mm
    for mm, (sch, Zmm, wst) in schs.items():
        for i in range(k - mm + 1):
            if any(j in exc for j in range(i, i + mm)) or min(zs[i:i + mm + 1]) < Zmm:
                continue
            w = tuple(a[i:i + mm])
            wst['windows'] += 1
            wst['seen'].add(w)
            if w not in sch or sum(1 for x in w if x == 1) <= D_CONST * mm - 2:
                ok = False
    # Lemma 2.2 with j = 0 and display (8.1)
    inv = pow(pow(2, A[k], q), -1, q)
    tail = sum(3 ** (k - 1 - i) * 2 ** A[i] * tolls[i] for i in range(k))
    ok &= v[k] < q and v[k] == tail * inv % q
    r = 0
    while 3 ** (20 * (r + 1)) * X**19 <= q**19:
        r += 1
    s1 = k // 4
    cuts = [0, s1] + [s1 + l * r for l in range(1, 5)] + [k]
    if not all(cuts[i] <= cuts[i + 1] for i in range(6)):
        stats['pieces_do_not_fit'] += 1
        return ok
    xs, Ds, Ps, Cs = [], [], [], []
    for s, t in zip(cuts, cuts[1:]):
        P = 3**t
        D = 2 ** (A[k] - A[s])
        C = sum(3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) * tolls[i] for i in range(s, t))
        xs.append(F(pow(D, -1, P) * C % P, P))
        Ds.append(D)
        Ps.append(P)
        Cs.append(C)
    total = sum(xs)
    ok &= (total - math.floor(total)) == F(v[k], q)
    # small endpoints: Lemma 2.2 on the suffix of length n
    n = 0
    while 3 ** (20 * n) < 4**20 * X**19:
        n += 1
    if zs[k] ** 20 <= X**19:
        stats['small'] += 1
        if n <= k:
            j0 = k - n
            Pn = 3**n
            tailn = sum(3 ** (k - 1 - i) * 2 ** (A[i] - A[j0]) * tolls[i] for i in range(j0, k))
            ok &= v[k] < Pn and v[k] == tailn * pow(pow(2, A[k] - A[j0], Pn), -1, Pn) % Pn
            ranges = [(j0, k)]
        else:
            stats['n_above_k'] += 1
            ranges = []
    else:
        stats['large'] += 1
        ceilY0 = 1
        lo_, hi_ = 1, X
        while lo_ < hi_:  # least integer Y with Y^20 >= X^19
            mid = (lo_ + hi_) // 2
            if mid**20 >= X**19:
                hi_ = mid
            else:
                lo_ = mid + 1
        ceilY0 = lo_
        for Y in {zs[k], max(ceilY0, zs[k] // 2 + 1)}:
            if not (Y <= zs[k] < 2 * Y and Y**20 >= X**19 and Y <= X):
                ok = False
                continue
            M = -(-q // Y)
            js = [math.floor(M * x) for x in xs[1:5]]
            theta = -(xs[0] + xs[5])
            theta -= math.floor(theta)
            lo, hi = M * theta - 4, M * theta + F(4 * M * Y, q)
            nint = math.ceil(hi) - math.floor(lo) - 1
            ok &= nint <= 9
            jsum = sum(js)
            hit = any(lo < jsum + M * s < hi
                      for s in range(math.floor((lo - jsum) / M) - 1, math.ceil((hi - jsum) / M) + 2))
            ok &= hit
            stats['target_checks'] += 1
        ranges = [(s, t) for s, t in zip(cuts, cuts[1:])]
    # Lemma 4.1 with blocks of m positions inside each piece (or the suffix)
    if min(zs) >= Zm:
        eps = F(len(exc), k)
        Delta = (F(3, m) + D_CONST * m * eps) * k + D_CONST * m
        for s, t in ranges:
            Pi = []
            for b0 in range(s, t - m + 1, m):
                if any(j in exc for j in range(b0, b0 + m)):
                    continue
                Pi += [i for i in range(b0, b0 + m - 1) if a[i] == 1]
            ok &= all(Pi[j + 1] >= Pi[j] + 2 for j in range(len(Pi) - 1))
            ok &= all((tolls[i], tolls[i + 1]) != (2, 1) for i in Pi)
            ok &= len(Pi) >= D_CONST * (t - s) - Delta
            stats['pi_pairs'] += len(Pi)
    return ok


def main():
    t_quick = '--quick' in sys.argv
    print('A. one band [X/4, X): backward against forward')
    pinned = {14: 33, 16: 45, 18: 82, 20: 247, 22: 296, 24: 801}
    top_B = 24 if t_quick else 26
    sweep_top = 22 if t_quick else 26
    results = {}
    for B in range(14, top_B + 1):
        k = clock(B)
        L = 1 << (B - 2)
        ends_b, branch = backward_endpoints(L, k)
        results[B] = (k, ends_b, branch)
        bound_ok = len(ends_b) ** 1000 < 2 ** (499 * B)
        extra = f'author pinned {pinned[B]}' if B in pinned else ''
        check(f'B = {B}, k = {k}: {len(ends_b)} endpoints, max in-band predecessors {branch}, below X^0.499',
              bound_ok and branch <= 1 and (B not in pinned or pinned[B] == len(ends_b)), extra)
    ends16, _ = backward_endpoints(1 << 14, 8)
    check('short clock k = floor(log3(X/4)) = 8 at X = 2^16: 352 endpoints, above X^0.499',
          len(ends16) == 352 and 3**8 <= 1 << 14 < 3**9 and 352**1000 > 2 ** (499 * 16), str(len(ends16)))

    print('B. every band system below X (forward scan and sweep over L)')
    sch = {m: schedules(m) for m in (8, 9, 10, 12)}
    gz = {m: gamma_Z(m) for m in sch}
    for m in sch:
        check(f'm = {m}: |Sch_m| = {len(sch[m])} <= (m+1)^2 = {(m + 1) ** 2}, Z_m = {gz[m][1]}',
              len(sch[m]) <= (m + 1) ** 2)
    wstats = {m: {'windows': 0, 'seen': set()} for m in sch}
    schs = {m: (sch[m], gz[m][1], wstats[m]) for m in sch}
    stats = {'small': 0, 'large': 0, 'target_checks': 0, 'pi_pairs': 0, 'n_above_k': 0,
             'pieces_do_not_fit': 0, 'z_equal_1_edges': 0}
    npaths = 0
    for B in range(14, sweep_top + 1):
        k = clock(B)
        X = 1 << B
        rows = forward_scan(B, k)
        cands, N, best = band_sweep(rows, X)
        top = cands.index(X)
        fwd_top = sorted(int(zk) for z0, mn, mx, zk in rows.tolist() if mn >= X // 4 and mx < X)
        same = B not in results or fwd_top == sorted(results[B][1].tolist())
        imax = max(range(len(N)), key=lambda i: N[i])
        bmax = max(best)
        check(f'B = {B}: forward top band = backward ({N[top]}); best single band {N[imax]} at L = {F(cands[imax], 4)}; '
              f'best band system {bmax}; X^0.499 = {2 ** (0.499 * B):.0f}',
              same and N[top] == len(fwd_top) and bmax ** 1000 < 2 ** (499 * B))
        # C and D on every clean path, with its band taken at both ends of its L-interval
        ok = True
        for z0, mn, mx, zk in rows.tolist():
            zs, es = path(z0, k)
            for l4 in (min(4 * mn, X), F(2 * mx + 1, 2)):
                if not (4 <= l4 <= X and mx < l4 <= 4 * mn):
                    continue
                ok &= analyse(zs, es, [l4], B, k, schs, stats)
                npaths += 1
        check(f'B = {B}: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on {len(rows)} clean paths', ok)

    print('D. four bands with exceptional edges at X = 2^20')
    B, X = 20, 1 << 20
    k = clock(B)
    lows = [300, 2600, 21000, 1 << 18]
    assert all(lows[i + 1] >= 8 * lows[i] for i in range(3)) and 4 * lows[-1] <= X
    larr = np.array(lows, dtype=np.int64)
    z0 = np.concatenate([np.arange(l | 1, 4 * l, 2, dtype=np.int64) for l in lows])
    z = z0.copy()

    def bidx(zv):
        j = np.searchsorted(larr, zv, side='right') - 1
        inside = (j >= 0) & (zv < 4 * larr[np.maximum(j, 0)])
        return np.where(inside, j, -1)

    prev = bidx(z)
    nexc = np.zeros(z.size, dtype=np.int64)
    for _ in range(k):
        n = 3 * z + 1
        z = n // (n & -n)
        cur = bidx(z)
        nexc += ((prev < 0) | (cur != prev)).astype(np.int64)
        prev = cur
    sel = (prev >= 0) & (nexc <= 3)
    by_exc = Counter()
    ends_by = {j: set() for j in range(4)}
    ok = True
    for zz, ne in zip(z0[sel].tolist(), nexc[sel].tolist()):
        zs, es = path(zz, k)
        by_exc[ne] += 1
        for j in range(ne, 4):
            ends_by[j].add(zs[-1])
        ok &= analyse(zs, es, [4 * l for l in lows], B, k, schs, stats)
    check(f'four bands: {sum(by_exc.values())} paths with at most 3 exceptional edges, all lemma checks hold', ok,
          f'paths by exceptional count {dict(sorted(by_exc.items()))}; endpoints with <= 0..3: '
          f'{[len(ends_by[j]) for j in range(4)]}')

    for m in sch:
        st = wstats[m]
        seen = st['seen']
        check(f'm = {m}: {st["windows"]} clean windows, {len(seen)} distinct advance sequences, all in Sch_m, '
              f'min ones {min(sum(1 for x in w if x == 1) for w in seen) if seen else "-"} > d m - 2 = {float(D_CONST) * m - 2:.2f}',
              seen <= sch[m])
    st = stats
    print(f'    totals: clean (path, band) pairs {npaths}; small endpoints {st["small"]}, large {st["large"]}, '
          f'target checks {st["target_checks"]}, Pi positions {st["pi_pairs"]}, n > k cases {st["n_above_k"]}, '
          f'pieces not fitting {st["pieces_do_not_fit"]}, edges at z = 1 {st["z_equal_1_edges"]}')
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
```

Command: `nice -n 19 .venv/bin/python -I .../refutation_review/endpoints.py`. The full run takes 17 s and exits 0; `--quick` takes 4 s and exits 0.

Output relied on (full run):

```text
A. one band [X/4, X): backward against forward
  [ok] B = 14, k = 10: 33 endpoints, max in-band predecessors 1, below X^0.499   author pinned 33
  [ok] B = 15, k = 11: 30 endpoints, max in-band predecessors 1, below X^0.499
  [ok] B = 16, k = 12: 45 endpoints, max in-band predecessors 1, below X^0.499   author pinned 45
  [ok] B = 17, k = 12: 100 endpoints, max in-band predecessors 1, below X^0.499
  [ok] B = 18, k = 13: 82 endpoints, max in-band predecessors 1, below X^0.499   author pinned 82
  [ok] B = 19, k = 14: 107 endpoints, max in-band predecessors 1, below X^0.499
  [ok] B = 20, k = 14: 247 endpoints, max in-band predecessors 1, below X^0.499   author pinned 247
  [ok] B = 21, k = 15: 263 endpoints, max in-band predecessors 1, below X^0.499
  [ok] B = 22, k = 16: 296 endpoints, max in-band predecessors 1, below X^0.499   author pinned 296
  [ok] B = 23, k = 17: 396 endpoints, max in-band predecessors 1, below X^0.499
  [ok] B = 24, k = 17: 801 endpoints, max in-band predecessors 1, below X^0.499   author pinned 801
  [ok] B = 25, k = 18: 912 endpoints, max in-band predecessors 1, below X^0.499
  [ok] B = 26, k = 19: 1099 endpoints, max in-band predecessors 1, below X^0.499
  [ok] short clock k = floor(log3(X/4)) = 8 at X = 2^16: 352 endpoints, above X^0.499   352
B. every band system below X (forward scan and sweep over L)
  [ok] m = 8: |Sch_m| = 31 <= (m+1)^2 = 81, Z_m = 52
  [ok] m = 9: |Sch_m| = 38 <= (m+1)^2 = 100, Z_m = 58
  [ok] m = 10: |Sch_m| = 47 <= (m+1)^2 = 121, Z_m = 64
  [ok] m = 12: |Sch_m| = 65 <= (m+1)^2 = 169, Z_m = 296
  [ok] B = 14: forward top band = backward (33); best single band 44 at L = 4007; best band system 57; X^0.499 = 127
  [ok] B = 14: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 352 clean paths
  [ok] B = 15: forward top band = backward (30); best single band 33 at L = 7447; best band system 43; X^0.499 = 179
  [ok] B = 15: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 436 clean paths
  [ok] B = 16: forward top band = backward (45); best single band 45 at L = 16219; best band system 59; X^0.499 = 253
  [ok] B = 16: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 546 clean paths
  [ok] B = 17: forward top band = backward (100); best single band 108 at L = 32243; best band system 136; X^0.499 = 358
  [ok] B = 17: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 1078 clean paths
  [ok] B = 18: forward top band = backward (82); best single band 93 at L = 39911; best band system 113; X^0.499 = 506
  [ok] B = 18: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 1383 clean paths
  [ok] B = 19: forward top band = backward (107); best single band 126 at L = 89083; best band system 144; X^0.499 = 715
  [ok] B = 19: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 1720 clean paths
  [ok] B = 20: forward top band = backward (247); best single band 247 at L = 261029; best band system 310; X^0.499 = 1010
  [ok] B = 20: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 3440 clean paths
  [ok] B = 21: forward top band = backward (263); best single band 281 at L = 454511; best band system 340; X^0.499 = 1427
  [ok] B = 21: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 4314 clean paths
  [ok] B = 22: forward top band = backward (296); best single band 312 at L = 890039; best band system 378; X^0.499 = 2017
  [ok] B = 22: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 5496 clean paths
  [ok] B = 23: forward top band = backward (396); best single band 419 at L = 2081371; best band system 504; X^0.499 = 2851
  [ok] B = 23: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 6978 clean paths
  [ok] B = 24: forward top band = backward (801); best single band 812 at L = 4188839; best band system 965; X^0.499 = 4028
  [ok] B = 24: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 13959 clean paths
  [ok] B = 25: forward top band = backward (912); best single band 927 at L = 8374951; best band system 1084; X^0.499 = 5693
  [ok] B = 25: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 17472 clean paths
  [ok] B = 26: forward top band = backward (1099); best single band 1104 at L = 16340015; best band system 1286; X^0.499 = 8046
  [ok] B = 26: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on 21428 clean paths
D. four bands with exceptional edges at X = 2^20
  [ok] four bands: 5530 paths with at most 3 exceptional edges, all lemma checks hold   paths by exceptional count {0: 265, 1: 371, 2: 1687, 3: 3207}; endpoints with <= 0..3: [265, 575, 1816, 3570]
  [ok] m = 8: 855746 clean windows, 9 distinct advance sequences, all in Sch_m, min ones 3 > d m - 2 = 1.32
  [ok] m = 9: 768975 clean windows, 10 distinct advance sequences, all in Sch_m, min ones 3 > d m - 2 = 1.74
  [ok] m = 10: 683024 clean windows, 11 distinct advance sequences, all in Sch_m, min ones 4 > d m - 2 = 2.15
  [ok] m = 12: 513493 clean windows, 13 distinct advance sequences, all in Sch_m, min ones 4 > d m - 2 = 2.98
    totals: clean (path, band) pairs 83485; small endpoints 67318, large 21697, target checks 43394, Pi positions 332632, n > k cases 0, pieces not fitting 0, edges at z = 1 188
FAILURES: none
```

### `bins.py`

File `bins.py`:

```python
"""Finite-size tests of the passage from equal bin sums to (8.3) in L13503, the
X = 2^48 control read with the proof's own p, and the outline remark on 5x + 1.

1. For X = 2^B, B = 30, 33, ..., 153, records are modelled by Sturmian advance
   schedules a_i = floor(u + (i+1) alpha) - floor(u + i alpha) for three phases
   u, with D = 2^(A_k - A_s + delta) for delta in {0, 3}, and Y in {X/2, the
   least integer >= X^0.95}. On each of the pieces I_1..I_4 of section 8 every
   string in {1, 2}^r is used (a superset of the allowed strings; Lemma 8.2 and
   Lemma 7.1 cover every string). For each case the program counts the
   quadruples with j1 + j2 = j3 + j4 (mod M) (bin energy), the quadruples with
   C1 + C2 = C3 + C4 (integer energy, which must equal 6^r by the 3-adic
   argument and the count 6), and the "bad" quadruples: equal bin sums with
   unequal integer sums. Pair statistics are computed with numpy on exact
   integers; bins are computed with Python integers.
2. X = 2^48, piece [8, 11), Y = X/2, the schedule of the evidence: the bin
   energy over all 8 strings (p = 0, the proof's own value, since a piece of
   3 positions contains no block of m >= 8 positions) and over the 6 strings
   allowed when the position 8 is paired (p = 1, the evidence's model).
3. The map 5x + 1 at short clocks: an exact coset family of clean paths of
   length 3, and exhaustive counts at X = 2^20 for clocks 1..10.
"""

import math
import sys
from fractions import Fraction as F

import numpy as np

ALPHA = F(
    '1.584962500721156181453738943947816508759814407692481060455752654541098227794358562522280474918'
)
failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


def clock(B):
    k = 0
    while 10 * k < 7 * B:
        k += 1
    return k


def piece_r(B, k):
    r = 0
    while 3 ** (20 * (r + 1)) * 2 ** (19 * B) <= 3 ** (19 * k):
        r += 1
    return r


def ceil_y0(B):
    X19 = 2 ** (19 * B)
    lo, hi = 1, 2**B
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**20 >= X19:
            hi = mid
        else:
            lo = mid + 1
    return lo


def energies(Cs, js, M):
    """Return (bin energy, integer energy, bad quadruples)."""
    C = np.array(Cs, dtype=np.int64)
    J = np.array(js, dtype=np.int64)
    cp = (C[:, None] + C[None, :]).ravel()
    jp = ((J[:, None] + J[None, :]) % M).ravel()
    _, cb = np.unique(jp, return_counts=True)
    _, ci = np.unique(cp, return_counts=True)
    span = int(cp.max()) + 1
    if M * span < 2**62:
        key = jp * span + cp
        _, cboth = np.unique(key, return_counts=True)
    else:
        _, cboth = np.unique(np.stack([jp, cp], axis=1), axis=0, return_counts=True)
    eb = int((cb.astype(object) ** 2).sum())
    ei = int((ci.astype(object) ** 2).sum())
    eboth = int((cboth.astype(object) ** 2).sum())
    return eb, ei, eb - eboth


def schedule(k, u):
    f = [math.floor(u + i * ALPHA) for i in range(k + 1)]
    a = [f[i + 1] - f[i] for i in range(k)]
    A = [0]
    for x in a:
        A.append(A[-1] + x)
    return a, A


def piece_data(A, k, s, t, delta, M):
    P = 3**t
    D = 2 ** (A[k] - A[s] + delta)
    Dinv = pow(D, -1, P)
    r = t - s
    base = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
    Cs, js = [], []
    for mask in range(1 << r):
        lam = [1 + ((mask >> j) & 1) for j in range(r)]
        C = sum(b * l for b, l in zip(base, lam))
        Cs.append(C)
        js.append(Dinv * C % P * M // P)
    return Cs, js, lam


def part1(Bs):
    print('1. equal bin sums against equal numerators, Sturmian records, all strings')
    phases = [F(3, 100), F(41, 100), F(79, 100)]
    last_bad = None
    worst = (0, None)
    cases = bad_cases = 0
    ok_int = True
    for B in Bs:
        k = clock(B)
        q = 3**k
        r = piece_r(B, k)
        s1 = k // 4
        if r < 1 or s1 + 4 * r > k:
            continue
        nbad = 0
        for u in phases:
            a, A = schedule(k, u)
            for Y in (2 ** (B - 1), ceil_y0(B)):
                M = -(-q // Y)
                for delta in (0, 3):
                    for l in range(4):
                        s, t = s1 + l * r, s1 + (l + 1) * r
                        Cs, js, _ = piece_data(A, k, s, t, delta, M)
                        eb, ei, bad = energies(Cs, js, M)
                        cases += 1
                        ok_int &= ei == 6**r
                        if bad:
                            nbad += 1
                            bad_cases += 1
                            last_bad = (B, k, r, float(u), Y == 2 ** (B - 1), delta, l + 1, eb, 6**r, bad)
                        ratio = F(eb, 6**r)
                        if ratio > worst[0]:
                            worst = (ratio, (B, r, float(u), delta, l + 1, eb, 6**r))
        print(f'    B = {B:3d}: k = {k:3d}, r = {r:2d}, cases with bad quadruples: {nbad} of 48', flush=True)
    check('integer energy of every piece equals 6^r (all strings)', ok_int)
    print(f'    {cases} cases, {bad_cases} with bad quadruples; largest B with a bad case: {last_bad}')
    print(f'    largest bin energy / 6^r: {float(worst[0]):.4f} at (B, r, u, delta, piece, E_bin, 6^r) = {worst[1]}')
    return last_bad


def part2():
    print('2. the control at X = 2^48 read with the proof\'s p')
    B = 48
    k = clock(B)
    q = 3**k
    r = piece_r(B, k)
    s, t = k // 4, k // 4 + r
    Y = 2 ** (B - 1)
    M = -(-q // Y)
    # the evidence schedule f_i = floor(log2(3^(i+1)/2)) = floor((i+1) alpha) - 1
    f = [math.floor((i + 1) * ALPHA) - 1 for i in range(k + 1)]
    A = [x - f[0] for x in f]
    check('k = 34, r = 3, piece [8, 11), M = 119', (k, r, s, t, M) == (34, 3, 8, 11, 119), str((k, r, s, t, M)))
    Cs, js, _ = piece_data(A, k, s, t, 0, M)
    eb_all, ei_all, bad_all = energies(Cs, js, M)
    adv8 = A[9] - A[8]
    # allowed strings when position 8 is paired (a_8 = 1): tolls at (8, 9) not (2, 1)
    keep = [i for i in range(8) if not (adv8 == 1 and (1 + (i & 1), 1 + ((i >> 1) & 1)) == (2, 1))]
    eb_6, ei_6, bad_6 = energies([Cs[i] for i in keep], [js[i] for i in keep], M)
    print(f'    a_8 = {adv8}; all 8 strings: E_bin = {eb_all}, E_int = {ei_all}, bad = {bad_all}; '
          f'6 paired strings: E_bin = {eb_6}, E_int = {ei_6}, bad = {bad_6}')
    check('with p = 1 (evidence model) E_bin = 156 > 90 = 6 * 15', eb_6 == 156 and ei_6 == 90)
    check('with p = 0 (the proof: no block of m >= 8 positions in a piece of 3) E_bin = 420 > 6^3 = 216',
          eb_all == 420 and ei_all == 216, f'E_bin = {eb_all}')
    check('equal bin sums with unequal integer sums exist at X = 2^48 (the (8.3) step fails there)', bad_all > 0)
    # the three true paths named in section 12, followed with a halving loop
    Lb = 1 << 46
    D = 2 ** (A[k] - A[s])
    Dinv, P = pow(D, -1, 3**t), 3**t
    seen = []
    for z0 in (106591132944889, 107144640137721, 105186503309817):
        zs, es = [z0], []
        for _ in range(k):
            n, e = 3 * zs[-1] + 1, 0
            while n % 2 == 0:
                n, e = n // 2, e + 1
            zs.append(n)
            es.append(e)
        clean = all(Lb <= z < 4 * Lb for z in zs)
        b = [1 if z >= 2 * Lb else 0 for z in zs]
        adv = [es[i] - b[i] + b[i + 1] for i in range(k)]
        tol = [2 - x for x in b]
        C = sum(3 ** (t - 1 - i) * 2 ** (sum(adv[s:i])) * tol[i] for i in range(s, t))
        seen.append((clean, adv == [A[i + 1] - A[i] for i in range(k)], C, Dinv * C % P * M // P))
    print(f'    three named paths: (clean, schedule as modelled, C, bin) = {seen}')
    check('the three named paths are clean, follow the schedule, C = 46, 38, 37, bins 15, 12, 12',
          [x[:2] for x in seen] == [(True, True)] * 3 and [x[2:] for x in seen] == [(46, 15), (38, 12), (37, 12)])
    # the evidence's passing instance at X = 2^100, Y = X/4, same schedule: all strings against paired strings
    B = 100
    k = clock(B)
    q = 3**k
    r = piece_r(B, k)
    M = -(-q // 2 ** (B - 2))
    f = [math.floor((i + 1) * ALPHA) - 1 for i in range(k + 1)]
    A = [x - f[0] for x in f]
    rows = []
    for l in range(4):
        s, t = k // 4 + l * r, k // 4 + (l + 1) * r
        Cs, js, _ = piece_data(A, k, s, t, 0, M)
        pairs = [i - s for i in range(s, t - 1) if A[i + 1] - A[i] == 1]
        keep = [mk for mk in range(1 << r)
                if all((1 + ((mk >> j) & 1), 1 + ((mk >> (j + 1)) & 1)) != (2, 1) for j in pairs)]
        eb, ei, bad = energies(Cs, js, M)
        eb2, ei2, bad2 = energies([Cs[i] for i in keep], [js[i] for i in keep], M)
        rows.append((len(pairs), eb, ei, bad, eb2, ei2, bad2))
    print(f'    X = 2^100, Y = X/4, r = {r}: per piece (pairs, E_bin all, 6^r, bad all, E_bin paired, '
          f'6^(r-2p) 15^p, bad paired) = {rows}')


def odd5(z):
    n = 5 * z + 1
    return n // (n & -n)


def part3():
    print('3. the map 5x + 1 at short clocks (remark of section 12)')
    log5_2 = 0.43067655807339306
    # exact coset family: e = (2, 2, 2), z1 = (5 z0 + 1)/4, z2 = (25 z0 + 9)/16, z3 = (125 z0 + 61)/64
    for B in (24, 30):
        L = 1 << (B - 2)
        k = 3
        # odd z0 with v2(5 z0 + 1) = 2 three times: find the class mod 2^7 by search
        good = []
        for z in range(1, 1 << 7, 2):
            y, ok = z, True
            for _ in range(3):
                n = 5 * y + 1
                e = (n & -n).bit_length() - 1
                if e != 2:
                    ok = False
                    break
                y = n >> 2
            if ok:
                good.append(z)
        z0 = np.concatenate([np.arange(L + ((g - L) % 128), (19 * L) // 10 + 1, 128, dtype=np.int64) for g in good])
        z = z0.copy()
        inside = np.ones(z.size, dtype=bool)
        for _ in range(k):
            z = odd5(z)
            inside &= (z >= L) & (z < 4 * L)
        ends = np.unique(z[inside])
        bound = 2 ** (log5_2 * B)
        check(f'5x+1, B = {B}, k = 3: coset class {good} mod 128 in [L, 1.9L] gives {ends.size} distinct clean endpoints, '
              f'all {z0.size} starts clean; X^log5(2) = {bound:.0f}', bool(inside.all()) and ends.size > bound)
    B = 20
    L = 1 << (B - 2)
    z0 = np.arange(L + 1, 4 * L, 2, dtype=np.int64)
    counts = []
    for k in range(1, 11):
        z = z0.copy()
        inside = np.ones(z.size, dtype=bool)
        for _ in range(k):
            z = odd5(z)
            inside &= (z >= L) & (z < 4 * L)
        counts.append(int(np.unique(z[inside]).size))
    print(f'    5x+1 at X = 2^20, band [X/4, X), clean endpoints for k = 1..10: {counts}; '
          f'X^log5(2) = {2 ** (log5_2 * B):.0f}; ceil(log5(4X)) = {math.ceil(22 / math.log2(5))}')


def main():
    quick = '--quick' in sys.argv
    Bs = list(range(30, 91, 6)) if quick else list(range(30, 154, 3))
    part1(Bs)
    part2()
    part3()
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
```

Command: `nice -n 19 .venv/bin/python -I .../refutation_review/bins.py`. The full run takes 11 s and exits 0; `--quick` runs B = 30, 36, ..., 90.

Output relied on (full run):

```text
1. equal bin sums against equal numerators, Sturmian records, all strings
    B =  30: k =  21, r =  1, cases with bad quadruples: 0 of 48
    B =  33: k =  24, r =  3, cases with bad quadruples: 30 of 48
    B =  36: k =  26, r =  3, cases with bad quadruples: 31 of 48
    B =  39: k =  28, r =  3, cases with bad quadruples: 15 of 48
    B =  42: k =  30, r =  3, cases with bad quadruples: 17 of 48
    B =  45: k =  32, r =  3, cases with bad quadruples: 20 of 48
    B =  48: k =  34, r =  3, cases with bad quadruples: 20 of 48
    B =  51: k =  36, r =  3, cases with bad quadruples: 12 of 48
    B =  54: k =  38, r =  3, cases with bad quadruples: 4 of 48
    B =  57: k =  40, r =  3, cases with bad quadruples: 11 of 48
    B =  60: k =  42, r =  3, cases with bad quadruples: 17 of 48
    B =  63: k =  45, r =  4, cases with bad quadruples: 8 of 48
    B =  66: k =  47, r =  5, cases with bad quadruples: 24 of 48
    B =  69: k =  49, r =  5, cases with bad quadruples: 25 of 48
    B =  72: k =  51, r =  5, cases with bad quadruples: 24 of 48
    B =  75: k =  53, r =  5, cases with bad quadruples: 20 of 48
    B =  78: k =  55, r =  5, cases with bad quadruples: 18 of 48
    B =  81: k =  57, r =  5, cases with bad quadruples: 16 of 48
    B =  84: k =  59, r =  5, cases with bad quadruples: 17 of 48
    B =  87: k =  61, r =  5, cases with bad quadruples: 14 of 48
    B =  90: k =  63, r =  5, cases with bad quadruples: 17 of 48
    B =  93: k =  66, r =  6, cases with bad quadruples: 11 of 48
    B =  96: k =  68, r =  7, cases with bad quadruples: 30 of 48
    B =  99: k =  70, r =  7, cases with bad quadruples: 27 of 48
    B = 102: k =  72, r =  7, cases with bad quadruples: 24 of 48
    B = 105: k =  74, r =  7, cases with bad quadruples: 24 of 48
    B = 108: k =  76, r =  7, cases with bad quadruples: 24 of 48
    B = 111: k =  78, r =  7, cases with bad quadruples: 22 of 48
    B = 114: k =  80, r =  7, cases with bad quadruples: 24 of 48
    B = 117: k =  82, r =  7, cases with bad quadruples: 16 of 48
    B = 120: k =  84, r =  7, cases with bad quadruples: 19 of 48
    B = 123: k =  87, r =  8, cases with bad quadruples: 17 of 48
    B = 126: k =  89, r =  9, cases with bad quadruples: 24 of 48
    B = 129: k =  91, r =  9, cases with bad quadruples: 24 of 48
    B = 132: k =  93, r =  9, cases with bad quadruples: 24 of 48
    B = 135: k =  95, r =  9, cases with bad quadruples: 24 of 48
    B = 138: k =  97, r =  9, cases with bad quadruples: 24 of 48
    B = 141: k =  99, r =  9, cases with bad quadruples: 24 of 48
    B = 144: k = 101, r =  9, cases with bad quadruples: 24 of 48
    B = 147: k = 103, r =  9, cases with bad quadruples: 25 of 48
    B = 150: k = 105, r =  9, cases with bad quadruples: 22 of 48
    B = 153: k = 108, r = 10, cases with bad quadruples: 21 of 48
  [ok] integer energy of every piece equals 6^r (all strings)
    2016 cases, 834 with bad quadruples; largest B with a bad case: (153, 108, 10, 0.79, True, 3, 4, 40634424, 60466176, 32)
    largest bin energy / 6^r: 2.5741 at (B, r, u, delta, piece, E_bin, 6^r) = (45, 3, 0.41, 3, 1, 556, 216)
2. the control at X = 2^48 read with the proof's p
  [ok] k = 34, r = 3, piece [8, 11), M = 119   (34, 3, 8, 11, 119)
    a_8 = 1; all 8 strings: E_bin = 420, E_int = 216, bad = 204; 6 paired strings: E_bin = 156, E_int = 90, bad = 66
  [ok] with p = 1 (evidence model) E_bin = 156 > 90 = 6 * 15
  [ok] with p = 0 (the proof: no block of m >= 8 positions in a piece of 3) E_bin = 420 > 6^3 = 216   E_bin = 420
  [ok] equal bin sums with unequal integer sums exist at X = 2^48 (the (8.3) step fails there)
    three named paths: (clean, schedule as modelled, C, bin) = [(True, True, 46, 15), (True, True, 38, 12), (True, True, 37, 12)]
  [ok] the three named paths are clean, follow the schedule, C = 46, 38, 37, bins 15, 12, 12
    X = 2^100, Y = X/4, r = 6: per piece (pairs, E_bin all, 6^r, bad all, E_bin paired, 6^(r-2p) 15^p, bad paired) = [(2, 32440, 46656, 0, 5820, 8100, 0), (3, 32440, 46656, 0, 2895, 3375, 0), (2, 32596, 46656, 52, 5764, 8100, 0), (3, 37944, 46656, 0, 3087, 3375, 0)]
3. the map 5x + 1 at short clocks (remark of section 12)
  [ok] 5x+1, B = 24, k = 3: coset class [127] mod 128 in [L, 1.9L] gives 29491 distinct clean endpoints, all 29491 starts clean; X^log5(2) = 1293
  [ok] 5x+1, B = 30, k = 3: coset class [127] mod 128 in [L, 1.9L] gives 1887436 distinct clean endpoints, all 1887436 starts clean; X^log5(2) = 7752
    5x+1 at X = 2^20, band [X/4, X), clean endpoints for k = 1..10: [157286, 62912, 25164, 10064, 4026, 1617, 659, 273, 118, 55]; X^log5(2) = 392; ceil(log5(4X)) = 10
FAILURES: none
```

### `orbit_b.py`

File `orbit_b.py`:

```python
"""Sampled test of the rank argument of clause (b) of L13503.

On long orbit prefixes with pairwise distinct values (random odd starts below
2^200, followed until the value 1), random band systems with
L_(j+1) = rho * L_j, and random windows W of N consecutive indices, the program
counts D_0 (indices of W with value outside U) and the exceptional edges inside
W, and checks the bound "at most 4 D_0 + J exceptional edges" of section 10.
With rho >= 8 the bound must hold. A control with rho = 4.5, where one step can
pass to a higher band, must produce a violation, so the leg can fail.
Deterministic: a fixed linear congruential generator, no library randomness.
"""

import bisect
import sys

failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


state = 0x2545F4914F6CDD1D


def rnd(bits):
    global state
    out = 0
    for _ in range((bits + 31) // 32):
        state = (state * 6364136223846793005 + 1442695040888963407) % 2**64
        out = (out << 32) | (state >> 32)
    return out % (1 << bits)


def orbit(z):
    vals = [z]
    while vals[-1] != 1:
        n = 3 * vals[-1] + 1
        while n % 2 == 0:
            n //= 2
        vals.append(n)
    assert len(set(vals)) == len(vals)
    return vals


def trial(vals, rho_num, rho_den):
    i0 = rnd(20) % (len(vals) - 2)
    N = 2 + rnd(20) % (len(vals) - i0 - 1)
    W = vals[i0:i0 + N]
    top = max(W)
    L = 1 + rnd(8) % 64
    lows = []
    # build lower edges L_(j+1) = rho L_j (rational rho), stopping with 4 L_J <= X = 4 * top
    while 4 * L <= 4 * top:
        lows.append(L)
        L = -(-L * rho_num // rho_den)  # integer edges with ratio at least rho
    if not lows:
        return None

    def band(z):
        j = bisect.bisect_right(lows, z) - 1
        return j if j >= 0 and z < 4 * lows[j] else -1

    bs = [band(z) for z in W]
    D0 = sum(1 for b in bs if b < 0)
    exc = sum(1 for i in range(N - 1) if bs[i] < 0 or bs[i] != bs[i + 1])
    return exc, 4 * D0 + len(lows), D0, len(lows)


def main():
    orbits = [orbit(rnd(200) | 1) for _ in range(40)]
    print(f'    {len(orbits)} orbit prefixes, lengths {min(map(len, orbits))}..{max(map(len, orbits))}')
    for rho in ((8, 1), (9, 1), (41, 4)):
        worst = None
        tight = 0
        for _ in range(4000):
            res = trial(orbits[rnd(16) % len(orbits)], *rho)
            if res is None:
                continue
            exc, bound, D0, J = res
            worst = exc - bound if worst is None else max(worst, exc - bound)
            tight += exc == bound
        check(f'rho = {rho[0]}/{rho[1]}: exceptional edges in W <= 4 D_0 + J in 4000 trials',
              worst <= 0, f'max (exc - bound) = {worst}, equality in {tight} trials')
    worst = 0
    for _ in range(4000):
        res = trial(orbits[rnd(16) % len(orbits)], 9, 2)
        if res is not None:
            worst = max(worst, res[0] - res[1])
    check('control rho = 4.5: some window violates the bound (the factor 8 is used)', worst > 0,
          f'max (exc - bound) = {worst}')
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
```

Command: `nice -n 19 .venv/bin/python -I .../refutation_review/orbit_b.py`. It runs in under a second and exits 0.

Output relied on:

```text
    40 orbit prefixes, lengths 334..617
  [ok] rho = 8/1: exceptional edges in W <= 4 D_0 + J in 4000 trials   max (exc - bound) = -1, equality in 0 trials
  [ok] rho = 9/1: exceptional edges in W <= 4 D_0 + J in 4000 trials   max (exc - bound) = -1, equality in 0 trials
  [ok] rho = 41/4: exceptional edges in W <= 4 D_0 + J in 4000 trials   max (exc - bound) = -1, equality in 0 trials
  [ok] control rho = 4.5: some window violates the bound (the factor 8 is used)   max (exc - bound) = 19
FAILURES: none
```

## Verdict

**refutation-failed.**

The claim survives every commissioned attack under the full contract, as a theorem conditional on the finite-place rational Subspace theorem as published, which its `statement:` field discloses. No counterexample, no unproved step on which the proof rests, and no checklist failure in the claim's chain of reasoning was found.

Three text corrections are recommended. All lie in reviewed bytes outside the `statement:` field and do not bear on the statement or its proof:

- **F1.** Section 10: replace "8L_j > 2·4L_j" with "2z < 8L_j ≤ L_(j+1)".
- **F2.** Section 12 and the evidence's control and item 7: the energy numbers 156 and 90 belong to a pairing model. In the proof's own terms they are 420 and 216.
- **F3.** Section 12, the 5x + 1 remark: restrict it to clocks k ≥ ⌈log5(4X)⌉ and to vanishing tolerance.

F4 and F5 are observations and a disclosure that support this verdict.
