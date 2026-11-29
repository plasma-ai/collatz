---
name: theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/grade
title: "Grade: refutation review of L13487 (bounded-spread plateau exclusion)"
desc: |
  Grade of the refutation-charge review of L13487, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the proof, reruns of the frozen evidence and
  the reviewer's programs, every number recomputed by a third route in
  decimal arithmetic, rulings on the heights above the table's and on
  compiled-cache files, and two optional corrections word for word. Grade
  pass; accepted verdict refutation-failed; tier 1 asserted as of
  2026-11-29 on the conditions it lists.
tags: []
sources: []
created: 2026-11-29T13:17:13Z
updated: 2026-11-29T13:17:13Z
---

# Grade: refutation review of L13487 (bounded-spread plateau exclusion)

***

**Result.** The grade is **pass**, and the verdict I accept is **refutation-failed**. I assert **tier 1** for L13487 as of 2026-11-29, under the conditions in section 8. The grade depends on no correction. Two corrections lie outside the `statement:` field (C1 and C2, section 7). Both are optional for the grade, and I recommend making both at filing.

## 1. Role, independence, what I read and what I ran

- **Role.** I am a fresh-context grader, not the author and not the reviewer. I was given only this assignment: the grading assignment and the message that handed it to me. My model is Claude Opus 5.5.
  - The report names the same model for the reviewer. The two contexts are separate.
  - I had no part in the claim, its proof, its evidence or the report.
- **Read, in full.**
  - In the assignment folder: `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md` and `report.md`.
  - In `subject/`: `statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`, `premises/L13486.md`, `context/PATHS.txt` and the six context pages.
  - Nothing else. I opened no file of the frozen checkout, followed no link inside any page, and did no web search.
- **Exposure.** At the start I was shown the organization's general instruction file for agents.
  - It covers workflow and writing conventions and contains no mathematics of this claim.
  - It governed only how I ran commands and wrote.
  - No other material from outside the folder reached me.
- **Ran**, one at a time, at low priority:
  - the frozen evidence in the frozen checkout, by the prescribed command, once with `--quick` and once without;
  - the reviewer's four programs, copied into the grader's scratch folder from the report's fenced blocks (`compare_copies.py` confirmed that each copy is identical to its block);
  - my own program `grade_check.py`, and the helper `check_corrections.py` (section 9).
- **Writes.**
  - My programs ran with the compiled cache turned off and wrote only in the grader's scratch folder. Nothing was written in the assignment folder.
  - The prescribed evidence command does not turn the cache off. So my two runs of it may, like the reviewer's, have left compiled-cache files in the frozen checkout. I did not look. Section 6, item 3, rules on this.

## 2. Assignment check (against `independence.md`)

| Item | What the assignment gives | Ruling |
| --- | --- | --- |
| 1. Refutation charge | §1, and the hand-off message | Met |
| 2. Statement, convention, consumed ledger rows | The field, `[map: T]`, and one row, L13486 | The list is right; see D1 |
| 3. Exact subject | Paths, frozen 2026-11-29 at 12:16:19Z, and an extraction | Met, with D2 and D3 |
| 4. Complete checklist and contract | `contract.md`, stated to be copied whole | Met; I see no shortening |
| 5. Verification home; keep reasoning and code | §5 | Met |
| 6. Dependency standing at filing | §6 supplies the frozen row | Incomplete; see D4 |
| 7. Batch or second cycle | A single claim, first cycle | Not applicable |

**D1. Basis of the consumed-row list.** The assignment says it took the list from the proof page's own sentence that its one input is L13486. Item 2 calls an author's summary insufficient.

Ruling: immaterial. On my own reading of the frozen text, the list is right:

- The proof uses L13486, clauses (i) to (iv), and nothing else.
- L824 appears only as the name of the logarithmic-depth family. Section 7 of the proof restates that family's definition in full, and the definition needs none of L824's assertions.
- The evidence docstring names another page only as the source of its recursion. Check 1 validates that recursion against the definition, and the proof does not use it.

The reviewer checked the same independently, in part (e) of the report.

**D2. Context pages beyond the cut.** The extraction adds six research pages. Item 3's cut says the extraction holds "nothing else beyond the second-cycle material".

Ruling: immaterial.

- The exclusions paragraph allows "the mathematical context needed to judge its intended application".
- The pages are labelled as context, not as premises or evidence.
- They say nothing about L13487 and contain no verdict, standing or argument for it.
- They state the tiers of other claims: L13486 at tier 1 (which the supplied row also shows), L577, L823 and L824 at tier 1, and L601 at tier 0. None of these is a premise here.

By the content test, the report uses these pages only in F15 (no contradiction, no counterexample) and in one cross-check of the family's definition in (e). No finding rests on them. They widened the attack surface rather than narrowing it.

**D3. No revision identifier.** The subject is named by its paths and the freeze time. The hand-off names a checkout that is said to stand at the frozen text. If this commission counts as private under item 3, the missing identifier is a defect.

Ruling: immaterial.

- The reviewer read the subject only from the extraction.
- The checkout was used only to rerun the evidence. Its output matches the extracted `main.py`: the same 31 labelled checks, and the same table and list constants.
- The verdict rests on the proof, and on programs that do not use the checkout's code.

**D4. Live standing at filing.** Item 6 asks the assignment to say how dependency standing is checked at filing. The assignment supplies the frozen row but says nothing about the live ledger. The reviewer recorded the reading it used and flagged the gap.

Ruling: cured by condition 1 of the tier (section 8).

**Hand-off message.** It carried the refutation charge, the limits on reading and running, and procedural rules. It carried no mathematical content, encouragement or reconciliation. Nothing excluded was supplied to the reviewer.

## 3. Contract check

The report contains every part of the contract, so it is not void:

- **Subject block:** role and independence facts, paths and freeze date, scope and convention, the independent reasoning, and the code location and rerun commands.
- **Independence section:** separation from authorship, the material allowed and read, the frozen subject unchanged (with the cache disclosure), and the disclosure of the instruction file.
- **(a) Restatement:** faithful. It keeps every quantifier, the range of B, the length aM + s_M of the parity word, and the bound β_j ≤ ⌊(M−j−1)/2⌋ + 1.
- **(b) Checklist:** a verdict on all 20 rows (the 7 canonical modes, the 12 named patterns and the repository's 2-adic item), plus the two neighbouring disciplines.
- **(c)** Three weakest steps, re-derived.
- **(d)** The strongest attack and why it failed, with the further attacks.
- **(e)** The dependency reading used, and a table of every use of L13486, site by site.
- Findings F1 to F15 with their witnesses, and the verdict in full words.
- The programs in fenced blocks, with their commands and the output relied on.

Three small inaccuracies in the report change no ruling:

- F9 calls the heights where the hypotheses hold again "isolated". Except at d = 12 they are short runs of consecutive heights (section 5, F9).
- Part (d) and F14 say the d = 14 search covers heights up to 470. It covers every y < 2^471, so every height up to 471.
- The independence section says nothing was written in the frozen checkout, then qualifies this with the cache disclosure.

## 4. My own checks

### 4.1 Re-derivations

Write Λ = d log2 3.

**Heights.**

- From (R), y_i = 2^(b_i) q y_(i+1) − (1−u). So y_0 + η_n = 2^(s_n) q^n y_n, with 1 − u ≤ η_n < 1/(1−2q) < 2.
- Hence log2 y_n = log2(y_0 + η_n) + gn − e_n, where B − 1 < log2(y_0 + η_n) < B + 2^(−B)/ln 2. Also |e_n| ≤ Δ, because e_0 = 0.
- If window 0 is admissible then M ≥ 7. So d ≥ 9, y ≥ 2^d − 1 ≥ 511 and B ≥ 9, and the slack 1/100 suffices. This gives (Ub) and (Lb).
- Window j inherits the slope, the spread bound and ht, and y_j ≥ 2^8. So L13486 applies to every window with the same ρ, Δ and ht.

**Lemma D.** Let n = n_j and β = β_j ≤ (n−5)/2. Call a convergent usable when 2m + 1 ≤ n. The usable convergents are pairwise consecutive, because any convergent of an intermediate degree is also usable.

- *Case m_r ≥ β + 1.* Take N = m_(r−1) + m_r, the exact contact of π_(r−1), and m' = m_r − 1 ≥ β.
  - Then 2m_(r−1) + 1 ≤ N ≤ 2m' + 1, and N − m_(r−1) − 1 = m'.
  - So F_j(N, m_(r−1)) ≥ F_j(2m'+1, m') > 0, because ub increases and ht does not decrease.
  - Together with A(j, m_r), both π_(r−1) and π_r satisfy (A). This contradicts (iv).
  - So m_r ≥ β forces m_r = β. Then π_r is forced at 2β + 1, because A(j, β) holds (β < (n−1)/2).
- *Case m_r < β.*
  - Then m_r ≤ (n−7)/2, so C = m_r + ⌈n/2⌉ ≤ n − 3 and C ≥ 2m_r + 1.
  - The last clause of (i) gives contact at least C.
  - With x = ⌈n/2⌉ − 1 − β ≥ 2, F_j(C, m_r) − F_j(2β+1, β) = (Λ − g)x + g(β − m_r) + ht(β) − ht(m_r) > 0.
  - So (iii) forces π_r at C.
- In both cases a_j ≤ β. And a_j = 0 would force y_j = −(1−u) < 0, which is impossible.

**Lemma C.**

- Put P_1 = (P−Q)/(c_1 z) and H' = (H−1)/(c_1 z). Then QH' − P_1 = (QH−P)/(c_1 z), which has no term below C_j − 1.
- The polynomial QP' − Q'P_1 = Q'(QH' − P_1) − Q(Q'H' − P') has degree at most a_j + a_(j+1). It has no term below min(C_j − 1, C_(j+1)).
- Both entries of that minimum exceed a_j + a_(j+1):
  - a_(j+1) ≤ (n_j − 6)/2 < ⌈n_j/2⌉ − 1;
  - a_j ≤ (n_j − 5)/2 < ⌈(n_j − 1)/2⌉.
- So QP' = Q'P_1. Since Q' and P' are coprime and Q' ≠ 0, we get Q = RQ' and P_1 = RP' with R ≠ 0. Hence a_(j+1) ≤ a_j.

**Lemma G and the last step.**

- For t ≤ C − m, P_t = (P − QH_(<t))/(c_t z^t) is QH_t truncated below degree m.
- Since c_(t+i)/c_t ≤ 2^i and 2q < 1/2, |P_t(q)| < 2|Q|_q.
- The window identity from (W) gives y_(j+t) = (1−u)|P_t(q)|/|Q(q)|. This ratio does not change when Q is scaled, so take Q = qhat.
- 3^(dm) qhat(q) is a nonzero integer. It is nonzero because Q(q) = 0 would make z − q a common factor of Q and P.
- So |qhat(q)| ≥ 3^(−dm) 2^L, with L ≥ ρm² + mE− by (ii). Also by (ii), |qhat|_q < 2 m^(m/2) 2^(ρm² + mE+).
- So log2 y_(j+t) < 2 + mΛ + (m/2) log2 m + mΔ, and this bound increases with m.
- At window J, take t = ⌊n_J/2⌋ ≤ ⌈n_J/2⌉ and p = J + t. The chain of Lemma C gives a_J ≤ β_0. Then (Lb) and (F) contradict each other.
- The strict inequalities come from Lemma G and from (Lb), so the non-strict (F) suffices.

**Section 6.**

- φ(m+1) − φ(m) = Λ − 2g − Δ − (log2(m+1) + m log2(1 + 1/m))/2 > (log2 3 − 1/2)d − 13/4 − Δ. This uses log2(m+1) < d − 7, g < 3 and log2 e < 3/2.
- Under the stated condition on the spread, A(j, ·) is monotone. Then:
  - β_j is the least m at which A(j, m) holds;
  - window j is admissible exactly when n_j ≥ 7 and A holds at ⌊(n_j − 5)/2⌋;
  - admissibility is closed downward in j, because τ_j < τ_(j+1).
- The condition holds for Δ = 1 at every d ≥ 7, and for Δ = 4 at every d ≥ 8.

**Section 7.**

- Run j multiplies the value by 2^(d_j log2 3 − a(d_j) − b_j)·(1 + c/(3^(d_j) y_j)). Since y_j > 2^j y, the correction factors add less than 2^(2−L0)/ln 2 bits.
- A pair plateau of depth d' has exactly 2^(d'−7) long gaps.
- The left end of the interval absorbs log2 y ∈ [L0 − 1, L0) and the choice at plateau 6.
- So B ∈ {⌊L0 + S_d⌋ − 1, ⌊L0 + S_d⌋, ⌊L0 + S_d⌋ + 1}.

**Section 8, first paragraph.**

- For B ≥ 0, A(j, m) gives mΛ > (m+2)Δ + 1, so Δ < Λ.
- The word 1^(M/2) 0^(M/2) has spread at least M/4 at every slope.
- 2^(d−8) > Λ for every d ≥ 13.

I found no gap. Every use of L13486 matches a clause of its statement field, with that clause's hypotheses met, as the report's table U1 to U10 says.

### 4.2 Reruns

- **Frozen evidence.**
  - With `--quick`: 23 of 23 checks pass, in about 7 s.
  - Full: 31 of 31 pass, in about 44 s.
  - Exit status 0 both times. Every printed value matches the card.
- **The reviewer's programs.** Each copy is identical to its block in the report. Each exited with status 0, and its output equals the output printed in the report, line for line:
  - `thresholds.py`, run with `--verbose`. This includes the rows for L0 = 1000 at d = 20 and for L0 = 10^6 at d = 27 that F10 quotes.
  - `search.py 9 10 11 12 13 14:471`: no counterexample, in about 9 s.
  - `search.py caps`.
  - `capcheck.py`.

### 4.3 My own route

`grade_check.py` (section 9) differs from both the evidence and the review in its arithmetic and in its algorithm.

- **Arithmetic.** It uses the standard decimal module at 80 digits. It raises if a value lies within 10^−30 of a decision point.
- **Algorithm for d ≤ 20.** It takes the integer thresholds from the definitions, sorts them, and makes one sweep over the heights. No monotonicity is assumed.
- **Algorithm for all depths, with Δ = 1.** It bisects using the monotonicity of Section 6, and certifies both boundaries.
- **Residues.** It builds the residue class of a seed bit by bit. This is a different primitive from the reviewer's lifting block by block.

Every result agrees with the card and with the report:

- **Table.** B_max is 90, 221, 470, 1041, 2057, 4442, 8647, 15991 and 36130. The hypotheses fail at B_max + 1 each time. Both ratios round to the card's values. B_max/(gM) is below 1 exactly at d = 12, 13, 15 and 17.
- **Spread 4.** B_max is 242, 585, 1202, 2727, 5441, 10231 and 23869, each below gM.
- **Spread M/4.** A(0, ⌊(M−5)/2⌋) fails at B = 9 for every d from 12 to 60.
- **Section 6 witness.** At d = 20, Δ = 22 and B = 9, A(0, m) holds exactly for 18 ≤ m ≤ 1473. So β_0 = 8192 and window 0 is not admissible. The simpler definition would admit it.
- **Cross-check.** The sweep and the bisection agree at all 6072 heights for d = 9 to 16.
- **Depth lists.** Both lists, for d = 9 to 60, are exactly as on the card.
- **Entering heights.** On 24 actual seeds at d = 9 to 12, log2(entering value) − L0 − S_d lies in [−1.9651, −0.0072], inside (−2, 0].
- **Direct search at d = 10.** No integer below 2^21 follows any plateau word, by direct simulation. The reviewer's height cap at d = 10 is 20.
- **F9** is reproduced exactly (section 5).

## 5. Ruling on each finding

- **F1. Accepted.** I compared the field and the Statement section clause by clause, and they agree.
- **F2. Accepted.** See "Heights" in 4.1.
- **F3. Accepted.** My own check of each use agrees with the table U1 to U10.
- **F4. Accepted.** The reviewer's sharpening (C ≤ n_j − 3, x ≥ 2) is right. The proof's weaker bound n_j − 2 is also true, so no change is needed.
- **F5. Accepted.**
- **F6. Accepted.**
- **F7. Accepted.** My route reproduces the witness.
- **F8. Accepted.** My route reproduces every number.
- **F9. Accepted as an observation**, and reproduced exactly. Up to 3M the hypotheses hold again above B_max at these heights:

  | d | B_max | Heights where the hypotheses hold again |
  | --- | --- | --- |
  | 12 | 90 | 102 |
  | 13 | 221 | 229 to 234 |
  | 14 | 470 | 484 and 485 |
  | 15 | 1041 | none |
  | 16 | 2057 | none |
  | 17 | 4442 | 4453 to 4458 |
  | 18 | 8647 | 8657 to 8665 |
  | 19 | 15991 | 15998 to 16011 |
  | 20 | 36130 | 36138 to 36150 |

  Each second run begins 7 to 14 heights above B_max. For the consequences, see section 6, item 1.

- **F10. Accepted.** It is reproduced, and my check on actual integers confirms the interval.
- **F11. Accepted, with a stronger ruling than the report's.** The sentence is false as worded, not merely loose. The correction is C1.
- **F12. Accepted.** The correction is C2. No program change is needed: the docstring of `main.py` already states the true coverage (d = 12 and 13). I agree that the last leg of check 5 is weak but is not decoration. It would fail if the threshold code wrongly reported the hypotheses as holding at a realizer's height.
- **F13. Accepted.**
- **F14. Accepted, within its stated limits.** The search is complete at d ≤ 13, partial at d = 14 (every y < 2^471), and absent at d ≥ 15. I checked the derivation of the height cap:
  - (I) is A(0, β_0), (III) is A(J, ⌊(n_J − 5)/2⌋), and (II) is (F).
  - ψ_j(m) decreases in g and in Δ. So its largest value over the allowed range is at g = 1 + frac(Λ) and Δ = 0.
  - The filter on pairs drops only pairs for which (I) and (II) certainly cannot both hold.

  The search is supporting evidence only. The claim rests on the proof.

- **F15. Accepted.** I read the six pages.
  - The two families of `tending_controls` have gaps between about 3d/16 and 5d/16, or large shielding runs and gaps of 10d. Plateau gaps are G + b ≈ 0.585d − 2. So their words are not plateau words.
  - No page exhibits an integer that follows a plateau word of depth at least 7.
  - The pages' conditional and finite results are consistent with the claim. These include `odd_step_refinement` §3, `j2_substitution`, and the lattice pages with their controls at d = 6 and q = 16/81.
  - `tending_controls` §2 agrees with the disclaimer in Section 8.

## 6. The four explicit rulings

1. **F9: what it changes.**
   - **Statement section: no change.** No sentence of it is false, misleading or incomplete in the light of F9.
     - The section defines B_max as the end of the unbroken run of heights that starts at 9, and says that the hypotheses fail at B_max + 1.
     - Its exclusion, "no integer below 2^(B_max) follows any such plateau word", is one-sided and true.
     - The sentence on spread 4 concerns the same kind of B_max, and it is true.
     - The seed lists test each possible entering height directly, so F9 does not affect them.
   - **Statement section: no addition.** I rule that no sentence should be added. A sentence saying that the theorem also excludes the heights where the hypotheses hold again would be a stronger reading of the card's computed consequence. The checklist requires such a reading to be filed as a new claim, not added in place.
   - **Proof page: one false sentence.** F9 makes one sentence of the proof page false. Section 8, "High entering heights", says that above the reach a shadow "can persist through a whole window, and nothing here excludes it". Yet at d = 13 and every B from 229 to 234, for example, the hypotheses hold, and the theorem excludes every integer at those heights.
     - Correction C1 rewrites the sentence. It lies outside the `statement:` field.
     - The other sentences of Sections 7 and 8 that use B_max state sufficient conditions, and they remain true. These are "the theorem then excludes every integer below 2^(B_max)" and "The theorem applies when B is below the reach".
2. **F11 and F12: corrections.**
   - **F11: correction C1.** C1 also covers F9. The sentence asserted, with no witness, that a shadow "can persist". C1 says only what the argument fails to exclude.
   - **F12: correction C2.** C2 makes the evidence page claim the shift identity on true orbits only at depths 12 and 13, which is what the program checks.

   Both corrections are optional for the grade:

   - C1 corrects a sentence that claimed less than is proved, so no reader can be led to rely on more.
   - C2 corrects the stated coverage of one sanity check that the claim does not rest on. The shift identity is proved in Lemma G, re-derived by the reviewer and by me, and also checked on rational orbits at d = 8, 11 and 14.

   Both are refuted as worded, so I recommend making them at filing.
3. **Compiled-cache files in the frozen checkout: they do not matter.**
   - They cannot change any byte of the subject. The interpreter writes caches only as separate files for imported modules, and `main.py` runs as a script, so it is never cached.
   - They cannot change what later runs compute. Before using a cache, the interpreter checks it against the recorded size and modification time of its source, and recompiles when they differ.
   - Nobody read them, so they carry no information to the reviewer or to me, and independence is untouched.
   - The verdict does not rest on the evidence run. The mathematics was reproduced by programs that ran with the cache off.
   - My two runs of the same prescribed command have the same effect, disclosed in section 1.
   - The cache files are untracked build products. A clean-checkout gate run from a fresh checkout is unaffected by them.
4. **Standing of L13486.**
   - **As the supplied row gives it:** status proved, tier 1, the lean column empty, and no stale mark in the row.
   - **To confirm at filing,** in the live ledger:
     - L13486 stands at tier 1 or higher;
     - L13486 carries no `standing: stale` mark;
     - its `statement:` field still reads exactly as supplied in the extraction.

     If the field has changed, the uses in the report's table U1 to U10 must be checked against the live field before the tier is recorded. This is condition 1 below.

## 7. Corrections, word for word

Neither correction is a condition of the grade, and both lie outside the `statement:` field. Each old text occurs exactly once in its extracted file, which is the whole file. Every new line has at most 72 characters. `check_corrections.py` verifies both facts.

**C1** (F9 and F11). Outside the `statement:` field. Optional for the grade; recommended.

File: `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_proof.md`

Old text:

```text
*High entering heights.* Above the reach, a shadow of degree between
the range of Lemma G and `beta_0` can persist through a whole window,
and nothing here excludes it. Excluding it would need a lower bound for
```

New text:

```text
*High entering heights.* Where the hypotheses fail, a shadow of degree
between the range of Lemma G and `beta_0` is not excluded by anything
here, and whether it can persist through a whole window is not
decided. The hypotheses fail at `B_max + 1`, but at a height above the
reach where they hold again the theorem still applies. Excluding such
a shadow would need a lower bound for
```

**C2** (F12). Outside the `statement:` field. Optional for the grade; recommended. No program change is needed.

File: `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/_index.md`

Old text:

```text
   depths 12 to 16 have the plateau's parities step by step, satisfy the
   two height bounds at every block and the shift identity on their true
   values, and the hypotheses of [the claim](../_index.md) fail at
   their heights, as the claim requires.
```

New text:

```text
   depths 12 to 16 have the plateau's parities step by step and satisfy
   the two height bounds at every block, and the hypotheses of
   [the claim](../_index.md) fail at their heights, as the claim
   requires. At depths 12 and 13 they also satisfy the shift identity
   on their true values.
```

## 8. Grade, verdict and tier

- **Grade:** pass.
- **Accepted verdict:** refutation-failed.
- **Tier.** I assert **tier 1** for L13487, the claim exactly as its frozen `statement:` field states it under `[map: T]`, as of 2026-11-29. The tier is warranted by this pass grade on a whole-claim review under a refutation charge, with the verdict refutation-failed. It holds under these conditions:
  1. **L13486 at filing.** In the live ledger, L13486 stands at tier 1 or higher and carries no `standing: stale` mark. Its `statement:` field reads as supplied in the extraction. If the field has changed, every use in the report's table U1 to U10 is checked against the live field before the tier is recorded.
  2. **The claim's field at filing.** L13487's `statement:` field is byte-identical to the frozen field reviewed here. Any change to it makes a new subject, which this record does not cover.
  3. **Other reviewed text.** The reviewed bytes outside the field are either unchanged, or changed only by C1 and C2, exactly as given in section 7. Each applied correction is disclosed on the card as a place where the current text differs from the reviewed text.
  4. **Filing.** The report is filed unchanged with its four programs, and this grade with its programs, in `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/`, so that the stated rerun commands work from the repository root.
- **Scope.**
  - The tier covers the implication stated in the field. It does not assert that the hypotheses hold anywhere beyond the heights, depths and seed sizes that the Statement section computes.
  - Those computed consequences were in the reviewed subject, and three exact routes reproduced them.
  - Any stronger reading is a new claim. That includes other seed sizes, depths beyond 60, and exclusion at heights above B_max.
- **For the record.**
  - No excluded text reached the reviewer, so no exposure statement is required.
  - I recommend that the record index note D2, the reviewer's disclosure of the instruction file, and the rulings on them here.
  - Any card sentence that describes this grade must match it: pass, refutation-failed written in full, and the conditions above. Neither the reviewer nor I could check such sentences, because the card's standing text was outside both readings.

## 9. Programs

All three use only the standard library (Python 3.10 or later). Each was run in the grader's scratch folder as shown, and each exited with status 0.

**grade_check.py**

```python
#!/usr/bin/env python3
"""Grader's own check of the numbers on the L13487 card and of finding F9.

Arithmetic. Logarithms come from the standard decimal module at 80
significant digits (its ln is correctly rounded, as are +, -, *, /).
Every value compared is at most about 10^33 in size, so its error is
below 10^-40; a sign or a floor counts only when the value is more than
10^-30 from the decision point, and otherwise the program raises.

Routes, both different from the evidence (ball arithmetic, bisection
per height) and from the review (rational atanh series, prefix and
suffix minima with bisect):

- sweep (d <= 20): from the definitions, the integer thresholds
  floor(psi_0(m)) of A(0, m) and the admissibility threshold of each
  window (the least of three floors) are sorted once; one pass over the
  heights in increasing order adds the degrees and windows that fail and
  reads beta_0 and J off running extremes. No monotonicity is assumed.
- direct (d <= 20, single heights): the same thresholds, scanned in full.
- bisect (all depths, spread 1 only): uses the monotonicity of Section 6
  of the proof (spread 1 meets its condition at every d >= 7) and
  certifies both boundary pairs.

Parts: selftest, table, reentry, spread4, control, section6, cross,
lists, interval (entering heights of actual integers, from residues
built bit by bit), brute10 (every integer below 2^21 at depth 10).
"""

import random
import sys
from decimal import ROUND_FLOOR, Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
TOL = Decimal(10) ** -30
LN2 = Decimal(2).ln()
LOG2_3 = Decimal(3).ln() / LN2
HALF = Fraction(1, 2)

TABLE = {
    12: (90, "1.41", "0.93"),
    13: (221, "1.73", "0.82"),
    14: (470, "1.84", "1.09"),
    15: (1041, "2.03", "0.89"),
    16: (2057, "2.01", "1.08"),
    17: (4442, "2.17", "0.89"),
    18: (8647, "2.11", "1.04"),
    19: (15991, "1.95", "1.21"),
    20: (36130, "2.21", "1.00"),
}
TAIL = [32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47]
TAIL += [49, 50, 51, 52, 54, 55, 56, 57, 58, 59]
LISTS = {1000: [20, 22, 25, 26, 27, 28, 29, 30] + TAIL, 10**6: [27, 29] + TAIL}
# finding F9 of the report: (count, first) of heights in (B_max + 1, 3M]
REENTRY = {12: (1, 102), 13: (6, 229), 14: (2, 484), 15: (0, None), 16: (0, None),
           17: (6, 4453), 18: (9, 8657), 19: (14, 15998), 20: (13, 36138)}


def dec(x) -> Decimal:
    """Return a rational number as a Decimal."""
    x = Fraction(x)
    return Decimal(x.numerator) / Decimal(x.denominator)


def log2_int(m: int) -> Decimal:
    """Return log2 m for an integer m >= 1."""
    return Decimal(m).ln() / LN2


def floor_cert(x: Decimal) -> int:
    """Return floor(x), requiring x to be more than TOL from an integer."""
    f = x.to_integral_value(rounding=ROUND_FLOOR)
    if x - f <= TOL or f + 1 - x <= TOL:
        raise ArithmeticError(f"floor not certified: {x}")
    return int(f)


def pos_cert(x: Decimal) -> bool:
    """Return x > 0, requiring |x| > TOL."""
    if x > TOL:
        return True
    if x < -TOL:
        return False
    raise ArithmeticError(f"sign not certified: {x}")


def a_of(d: int) -> int:
    """Return floor(d log2 3) - 2, exactly."""
    return (3**d).bit_length() - 3


class Plat:
    """Depth, slope and spread bound of the claim, in decimal arithmetic."""

    def __init__(self, d: int, rho, delta) -> None:
        """Bind the parameters."""
        self.d, self.big_m, self.a = d, 1 << (d - 6), a_of(d)
        self.lam = d * LOG2_3
        self.delta = dec(delta)
        self.delta_q = Fraction(delta)
        self.g = self.lam - self.a - dec(rho)
        self.cache = {}

    def mlog(self, m: int) -> Decimal:
        """Return (m/2) log2 m, with 0 log2 0 = 0."""
        return Decimal(0) if m <= 1 else Decimal(m) * log2_int(m) / 2

    def psi0(self, m: int) -> Decimal:
        """Return psi_0(m); A(j, m) at integer B reads B < psi_0(m) - g j."""
        if m not in self.cache:
            ht = 1 + self.mlog(m) + (m + 1) * self.delta
            self.cache[m] = (
                self.lam * m - self.g * (2 * m + 1) - self.delta - ht - Decimal(1) / 50
            )
        return self.cache[m]

    def cond_a(self, bp: int, j: int, m: int) -> bool:
        """Return whether A(j, m) holds at height bp."""
        return pos_cert(self.psi0(m) - self.g * j - bp)

    def slack_f(self, bp: int, beta0: int, p: int) -> Decimal:
        """Return the left side minus the right side of (F)."""
        left = bp - 1 + self.g * p - self.delta
        right = 2 + beta0 * self.lam + self.mlog(beta0) + beta0 * self.delta
        return left - right


class Thresholds:
    """Integer thresholds of every degree of window 0 and of every window."""

    def __init__(self, plat: Plat) -> None:
        """Compute floor(psi_0(m)) and the admissibility threshold of each window."""
        self.plat = plat
        big_m = plat.big_m
        self.top0 = (big_m - 1) // 2
        self.t0 = {m: floor_cert(plat.psi0(m)) for m in range(1, self.top0 + 1)}
        # window j (n = M - j >= 7) is admissible at B exactly when B <= w[j]
        self.w = []
        for j in range(big_m - 6):
            n = big_m - j
            low, top = (n - 5) // 2, (n - 1) // 2
            self.w.append(
                min(floor_cert(plat.psi0(m) - plat.g * j) for m in range(low, top + 1))
            )

    def finish(self, bp: int, max_bad: int, min_bad: int) -> tuple:
        """Return (holds, beta0, J, p, slack) from the failing extremes."""
        if min_bad == 0:
            return False, None, None, None, None
        beta0, big_j = max_bad + 1, min_bad - 1
        if 2 * beta0 > self.plat.big_m - 5:
            raise AssertionError("window 0 admissible but beta_0 too large")
        p = big_j + (self.plat.big_m - big_j) // 2
        slack = self.plat.slack_f(bp, beta0, p)
        return pos_cert(slack), beta0, big_j, p, slack

    def direct(self, bp: int) -> tuple:
        """Return the hypotheses at one height by full scans."""
        bad_m = [m for m, t in self.t0.items() if t < bp]
        bad_j = [j for j, t in enumerate(self.w) if t < bp]
        return self.finish(bp, max(bad_m, default=0), min(bad_j, default=len(self.w)))

    def sweep(self, b_end: int) -> dict:
        """Return the hypotheses at every height 9..b_end in one pass."""
        order_m = sorted(self.t0, key=self.t0.get)
        order_j = sorted(range(len(self.w)), key=self.w.__getitem__)
        pm = pj = max_bad = 0
        min_bad = len(self.w)
        out = {}
        for bp in range(9, b_end + 1):
            while pm < len(order_m) and self.t0[order_m[pm]] < bp:
                max_bad = max(max_bad, order_m[pm])
                pm += 1
            while pj < len(order_j) and self.w[order_j[pj]] < bp:
                min_bad = min(min_bad, order_j[pj])
                pj += 1
            out[bp] = self.finish(bp, max_bad, min_bad)
        return out


def bisect_route(plat: Plat, bp: int) -> tuple:
    """Return (holds, beta0, J, p, slack) using the monotonicity of Section 6."""
    big_m = plat.big_m
    bound = (LOG2_3 - HALF_D) * plat.d - 4
    if not plat.delta <= bound:
        raise ValueError("monotonicity condition of Section 6 not met")

    def adm(j: int) -> bool:
        low = (big_m - j - 5) // 2
        return low >= 1 and plat.cond_a(bp, j, low)

    if not adm(0):
        return False, None, None, None, None
    top0 = (big_m - 1) // 2
    lo, hi = 1, top0
    while lo < hi:
        mid = (lo + hi) // 2
        if plat.cond_a(bp, 0, mid):
            hi = mid
        else:
            lo = mid + 1
    beta0 = lo
    if not plat.cond_a(bp, 0, beta0) or (beta0 > 1 and plat.cond_a(bp, 0, beta0 - 1)):
        raise AssertionError("beta_0 boundary not certified")
    lo, hi = 0, big_m - 7
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if adm(mid):
            lo = mid
        else:
            hi = mid - 1
    big_j = lo
    if not adm(big_j) or (big_j < big_m - 7 and adm(big_j + 1)):
        raise AssertionError("J boundary not certified")
    p = big_j + (big_m - big_j) // 2
    slack = plat.slack_f(bp, beta0, p)
    return pos_cert(slack), beta0, big_j, p, slack


HALF_D = Decimal(1) / 2


def within(value: Decimal, shown: str) -> bool:
    """Return whether value rounds to the two-decimal display, with margin."""
    gap = abs(value - Decimal(shown))
    return gap < Decimal(1) / 200 - TOL


def part_selftest() -> bool:
    """Check the logarithms against exact integer facts."""
    ok = all(floor_cert(d * LOG2_3) == (3**d).bit_length() - 1 for d in range(1, 200))
    ok &= Fraction(2, 3) < Fraction(str(LN2)) < Fraction(6932, 10000)
    ok &= all(abs(log2_int(1 << k) - k) < TOL for k in (1, 7, 53, 200))
    ok &= 13 * LOG2_3 < 21
    # Section 6: the condition holds for spread 1 from d = 7 and spread 4 from d = 8 only
    cond = [(LOG2_3 - HALF_D) * d - 4 for d in (7, 8)]
    ok &= cond[0] >= 1 and cond[0] < 4 and cond[1] >= 4
    print(f"selftest: floors of d log2 3 for d < 200, ln 2 bounds, Section 6 constants: {ok}")
    return ok


SWEEPS = {}


def table_sweep(d: int, delta) -> tuple:
    """Return the thresholds and the sweep over 9..3M+2 for slope 1/2."""
    key = (d, Fraction(delta))
    if key not in SWEEPS:
        thr = Thresholds(Plat(d, HALF, delta))
        SWEEPS[key] = (thr, thr.sweep(3 * thr.plat.big_m + 2))
    return SWEEPS[key]


def first_run_end(res: dict) -> int | None:
    """Return the largest B with the hypotheses at every height 9..B."""
    bp = 9
    while res[bp][0]:
        bp += 1
    return None if bp == 9 else bp - 1


def part_table() -> bool:
    """The card's table for spread 1, with B_max/M and B_max/(gM)."""
    ok = True
    below = []
    for d, (shown, ratio_text, lam_text) in TABLE.items():
        thr, res = table_sweep(d, 1)
        plat = thr.plat
        b_max = first_run_end(res)
        fails_next = not res[b_max + 1][0]
        ratio = Decimal(b_max) / plat.big_m
        lam = Decimal(b_max) / (plat.g * plat.big_m)
        if lam < 1 - TOL:
            below.append(d)
        good = b_max == shown and fails_next and within(ratio, ratio_text)
        good &= within(lam, lam_text)
        ok &= good
        print(
            f"  d={d}: B_max={b_max} (card {shown}), fails at B_max+1: {fails_next},"
            f" B_max/M={ratio:.4f} (card {ratio_text}),"
            f" B_max/(gM)={lam:.4f} (card {lam_text}) -> {'ok' if good else 'MISMATCH'}"
        )
    ok &= below == [12, 13, 15, 17]
    print(f"table: depths with B_max/(gM) < 1: {below}; all rows match the card: {ok}")
    return ok


def part_reentry() -> bool:
    """Finding F9: heights above B_max, up to 3M, where the hypotheses hold again."""
    ok = True
    for d in TABLE:
        thr, res = table_sweep(d, 1)
        b_max = first_run_end(res)
        again = [bp for bp in range(b_max + 2, 3 * thr.plat.big_m + 1) if res[bp][0]]
        got = (len(again), again[0] if again else None)
        ok &= got == REENTRY[d]
        gaps = [again[0] - b_max] if again else []
        print(f"  d={d}: hold again above B_max={b_max} at {again}"
              f" (report: {REENTRY[d][0]} from {REENTRY[d][1]}); first gap {gaps}")
    thr, res = table_sweep(12, 1)
    for bp in (90, 91, 101, 102, 103):
        holds, beta0, big_j, p, slack = res[bp]
        print(f"  d=12 B={bp}: beta0={beta0} J={big_j} p={p} slack(F)={slack:.3f} -> {holds}")
    ok &= res[102][:4] == (True, 8, 34, 49)
    print(f"reentry: F9 reproduced: {ok}")
    return ok


def part_spread4() -> bool:
    """Spread 4, slope 1/2: B_max below g M at d = 14..20."""
    ok = True
    for d in range(14, 21):
        thr, res = table_sweep(d, 4)
        b_max = first_run_end(res)
        gm = thr.plat.g * thr.plat.big_m
        below = b_max is not None and Decimal(b_max) < gm - TOL
        ok &= below
        print(f"  d={d}: B_max={b_max}, gM={gm:.1f}, below: {below}")
    print(f"spread4: B_max below gM at every d = 14..20: {ok}")
    return ok


def part_control() -> bool:
    """Spread M/4: A(0, floor((M-5)/2)) fails at B = 9 for d = 12..60."""
    ok = True
    for d in range(12, 61):
        big_m = 1 << (d - 6)
        plat = Plat(d, HALF, Fraction(big_m, 4))
        ok &= not plat.cond_a(9, 0, (big_m - 5) // 2)
        if d >= 13:
            ok &= (1 << (d - 8)) > d * LOG2_3
    print(f"control: spread M/4 fails A(0, floor((M-5)/2)) at B = 9, d = 12..60: {ok}")
    return ok


def part_section6() -> bool:
    """d = 20, spread 22, B = 9: A(0, m) is not monotone; the two definitions differ."""
    plat = Plat(20, HALF, 22)
    top0 = (plat.big_m - 1) // 2
    holds = [m for m in range(1, top0 + 1) if plat.cond_a(9, 0, m)]
    interval = holds == list(range(holds[0], holds[-1] + 1))
    beta_def = 1 + max(m for m in range(1, top0 + 1) if m not in set(holds))
    adm_def = 2 * beta_def <= plat.big_m - 5
    adm_simple = 2 * holds[0] <= plat.big_m - 5
    bound = (LOG2_3 - HALF_D) * 20 - 4
    ok = interval and (holds[0], holds[-1]) == (18, 1473)
    ok &= beta_def == 8192 and not adm_def and adm_simple and plat.delta > bound
    print(
        f"section6: A(0, m) holds exactly for m in [{holds[0]}, {holds[-1]}]"
        f" (an interval: {interval}); beta_0 by definition {beta_def}, admissible"
        f" {adm_def}; least m {holds[0]}, admissible by the simpler definition"
        f" {adm_simple}; condition bound {bound:.3f}: {ok}"
    )
    return ok


def part_cross() -> bool:
    """Compare the sweep with the bisection route at every height, d = 9..16."""
    pairs = bad = 0
    for d in range(9, 17):
        thr = Thresholds(Plat(d, HALF, 1))
        res = thr.sweep(3 * thr.plat.big_m + 2)
        for bp, r in res.items():
            pairs += 1
            bad += r[:4] != bisect_route(thr.plat, bp)[:4]
    print(f"cross: sweep and bisection, d = 9..16, B = 9..3M+2: {pairs} heights, {bad} differ")
    return pairs > 0 and bad == 0


def entering(l0: int, d: int) -> list[int]:
    """Return the heights a seed of l0 >= 1000 bits can have at plateau d."""
    c3, rat = 6, Fraction(-a_of(6))
    for dd in range(7, d):
        c3 += (1 << (dd - 6)) * dd
        rat -= (1 << (dd - 6)) * (a_of(dd) + HALF)
    f = floor_cert(l0 + c3 * LOG2_3 + dec(rat))
    # the interval (x - 2, x + 2^(2-l0)/ln 2) with x = l0 + S_d; the upper
    # excess is below 10^-300, far inside the certified distance TOL
    return [f - 1, f, f + 1]


def s_d(d: int) -> Decimal:
    """Return S_d of Section 7 of the proof."""
    total = 6 * LOG2_3 - a_of(6)
    for dd in range(7, d):
        total += (1 << (dd - 6)) * (dd * LOG2_3 - a_of(dd) - HALF_D)
    return total


def part_lists() -> bool:
    """The two depth lists, d = 9..60, with a cross-check at d <= 20."""
    ok = True
    for l0, card in LISTS.items():
        good, cross = [], 0
        for d in range(9, 61):
            plat = Plat(d, HALF, 1)
            heights = entering(l0, d)
            results = [bisect_route(plat, bp) for bp in heights]
            if d <= 20:
                thr = Thresholds(plat)
                for bp, r in zip(heights, results):
                    if thr.direct(bp)[:4] != r[:4]:
                        raise AssertionError(f"routes differ at d={d}, B={bp}")
                    cross += 1
            if all(r[0] for r in results):
                good.append(d)
            if (l0, d) in ((1000, 20), (10**6, 27)):
                print(f"  L0={l0} d={d}: heights {heights},"
                      f" (beta0, J, p) {[r[1:4] for r in results]}")
        same = good == card
        ok &= same
        print(f"lists: L0={l0}: passing depths {good}; card list matches: {same};"
              f" {cross} heights cross-checked at d <= 20")
    return ok


def member(d: int, rng: random.Random) -> list[tuple[int, int]]:
    """Return (depth, letter) of the runs before and through plateau d."""
    runs = [(6, rng.randint(0, 1))]
    for dd in range(7, d + 1):
        for _ in range(1 << (dd - 7)):
            pair = rng.choice(((0, 1), (1, 0)))
            runs += [(dd, pair[0]), (dd, pair[1])]
    return runs


def residue(parities: list[int]) -> int:
    """Return the least y >= 0 whose T-orbit begins with the parities, bit by bit."""
    y, odd, c = 0, 0, 0
    for k, v in enumerate(parities):
        # T^k(y) = (3^odd y + c) / 2^k when the first k parities match
        if ((3**odd * y + c) >> k) % 2 != v:
            y += 1 << k
        if v:
            odd, c = odd + 1, 3 * c + (1 << k)
    return y


def part_interval() -> bool:
    """Section 7 on actual integers: log2(entering value) - L0 - S_d lies in (-2, 0]."""
    rng = random.Random(29112026)
    ok, gaps, cases = True, [], 0
    for d in (9, 10, 11, 12):
        for _ in range(3):
            runs = member(d, rng)
            parities = []
            for dd, b in runs:
                parities += [1] * dd + [0] * (a_of(dd) - dd + b)
            r = residue(parities)
            length = len(parities)
            for extra in (1000, 2500):
                y = r + ((rng.getrandbits(extra) | (1 << extra)) << length)
                l0 = y.bit_length()
                first = (1 << (d - 6)) - 1
                v, pos = y, 0
                for j, (dd, b) in enumerate(runs):
                    if j == first:
                        entering_value = v
                    for k in range(a_of(dd) + b):
                        if v % 2 != parities[pos]:
                            raise AssertionError("orbit does not follow the member")
                        v = (3 * v + 1) // 2 if v % 2 else v // 2
                        pos += 1
                t = Decimal(entering_value).ln() / LN2 - l0 - s_d(d)
                gaps.append(t)
                cases += 1
                ok &= -2 < t < TOL and entering_value.bit_length() in entering(l0, d)
    print(f"interval: {cases} actual seeds; log2(entering) - L0 - S_d in"
          f" [{min(gaps):.4f}, {max(gaps):.4f}], inside (-2, 0] and B in range: {ok}")
    return ok


def part_brute10() -> bool:
    """Depth 10: no integer below 2^21 follows any plateau word of 16 blocks."""
    d, big_m = 10, 16
    big_g = a_of(d) - d
    count = 0
    for y in range((1 << d) - 1, 1 << 21, 1 << d):
        v, alive = y, True
        for i in range(big_m):
            for _ in range(d):
                if v % 2 == 0:
                    alive = False
                    break
                v = (3 * v + 1) // 2
            if not alive:
                break
            zeros = 0
            while v % 2 == 0 and zeros <= big_g + 1:
                v //= 2
                zeros += 1
            if (i < big_m - 1 and zeros not in (big_g, big_g + 1)) or zeros < big_g:
                alive = False
                break
        count += alive
    print(f"brute10: integers below 2^21 that follow a whole plateau word at d = 10: {count}")
    return count == 0


def main() -> int:
    """Run the chosen parts and return the exit status."""
    parts = {
        "selftest": part_selftest,
        "table": part_table,
        "reentry": part_reentry,
        "spread4": part_spread4,
        "control": part_control,
        "section6": part_section6,
        "cross": part_cross,
        "lists": part_lists,
        "interval": part_interval,
        "brute10": part_brute10,
    }
    ok = True
    for name in sys.argv[1:] or list(parts):
        res = parts[name]()
        print(f"[{'ok' if res else 'FAIL'}] {name}")
        ok &= res
    print("ALL PARTS PASS" if ok else "SOME PART FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Command, as run (about 13 s, exit status 0):

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/grade_check.py`

Once it is filed beside this grade, run from the repository root:

`PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/grade_check.py`

The output I rely on:

```text
selftest: floors of d log2 3 for d < 200, ln 2 bounds, Section 6 constants: True
[ok] selftest
  d=12: B_max=90 (card 90), fails at B_max+1: True, B_max/M=1.4062 (card 1.41), B_max/(gM)=0.9254 (card 0.93) -> ok
  d=13: B_max=221 (card 221), fails at B_max+1: True, B_max/M=1.7266 (card 1.73), B_max/(gM)=0.8204 (card 0.82) -> ok
  d=14: B_max=470 (card 470), fails at B_max+1: True, B_max/M=1.8359 (card 1.84), B_max/(gM)=1.0867 (card 1.09) -> ok
  d=15: B_max=1041 (card 1041), fails at B_max+1: True, B_max/M=2.0332 (card 2.03), B_max/(gM)=0.8939 (card 0.89) -> ok
  d=16: B_max=2057 (card 2057), fails at B_max+1: True, B_max/M=2.0088 (card 2.01), B_max/(gM)=1.0803 (card 1.08) -> ok
  d=17: B_max=4442 (card 4442), fails at B_max+1: True, B_max/M=2.1689 (card 2.17), B_max/(gM)=0.8873 (card 0.89) -> ok
  d=18: B_max=8647 (card 8647), fails at B_max+1: True, B_max/M=2.1111 (card 2.11), B_max/(gM)=1.0403 (card 1.04) -> ok
  d=19: B_max=15991 (card 15991), fails at B_max+1: True, B_max/M=1.9520 (card 1.95), B_max/(gM)=1.2092 (card 1.21) -> ok
  d=20: B_max=36130 (card 36130), fails at B_max+1: True, B_max/M=2.2052 (card 2.21), B_max/(gM)=1.0027 (card 1.00) -> ok
table: depths with B_max/(gM) < 1: [12, 13, 15, 17]; all rows match the card: True
[ok] table
  d=12: hold again above B_max=90 at [102] (report: 1 from 102); first gap [12]
  d=13: hold again above B_max=221 at [229, 230, 231, 232, 233, 234] (report: 6 from 229); first gap [8]
  d=14: hold again above B_max=470 at [484, 485] (report: 2 from 484); first gap [14]
  d=15: hold again above B_max=1041 at [] (report: 0 from None); first gap []
  d=16: hold again above B_max=2057 at [] (report: 0 from None); first gap []
  d=17: hold again above B_max=4442 at [4453, 4454, 4455, 4456, 4457, 4458] (report: 6 from 4453); first gap [11]
  d=18: hold again above B_max=8647 at [8657, 8658, 8659, 8660, 8661, 8662, 8663, 8664, 8665] (report: 9 from 8657); first gap [10]
  d=19: hold again above B_max=15991 at [15998, 15999, 16000, 16001, 16002, 16003, 16004, 16005, 16006, 16007, 16008, 16009, 16010, 16011] (report: 14 from 15998); first gap [7]
  d=20: hold again above B_max=36130 at [36138, 36139, 36140, 36141, 36142, 36143, 36144, 36145, 36146, 36147, 36148, 36149, 36150] (report: 13 from 36138); first gap [8]
  d=12 B=90: beta0=7 J=35 p=49 slack(F)=10.495 -> True
  d=12 B=91: beta0=8 J=35 p=49 slack(F)=-10.698 -> False
  d=12 B=101: beta0=8 J=34 p=49 slack(F)=-0.698 -> False
  d=12 B=102: beta0=8 J=34 p=49 slack(F)=0.302 -> True
  d=12 B=103: beta0=8 J=33 p=48 slack(F)=-0.218 -> False
reentry: F9 reproduced: True
[ok] reentry
  d=14: B_max=242, gM=432.5, below: True
  d=15: B_max=585, gM=1164.5, below: True
  d=16: B_max=1202, gM=1904.0, below: True
  d=17: B_max=2727, gM=5006.1, below: True
  d=18: B_max=5441, gM=8312.1, below: True
  d=19: B_max=10231, gM=13224.2, below: True
  d=20: B_max=23869, gM=36032.5, below: True
spread4: B_max below gM at every d = 14..20: True
[ok] spread4
control: spread M/4 fails A(0, floor((M-5)/2)) at B = 9, d = 12..60: True
[ok] control
section6: A(0, m) holds exactly for m in [18, 1473] (an interval: True); beta_0 by definition 8192, admissible False; least m 18, admissible by the simpler definition True; condition bound 17.699: True
[ok] section6
cross: sweep and bisection, d = 9..16, B = 9..3M+2: 6072 heights, 0 differ
[ok] cross
  L0=1000 d=20: heights [31537, 31538, 31539], (beta0, J, p) [(1501, 10973, 13678), (1501, 10973, 13678), (1501, 10973, 13678)]
lists: L0=1000: passing depths [20, 22, 25, 26, 27, 28, 29, 30, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59]; card list matches: True; 36 heights cross-checked at d <= 20
  L0=1000000 d=27: heights [4845562, 4845563, 4845564], (beta0, J, p) [(169908, 1506689, 1801920), (169908, 1506689, 1801920), (169908, 1506689, 1801920)]
lists: L0=1000000: passing depths [27, 29, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59]; card list matches: True; 36 heights cross-checked at d <= 20
[ok] lists
interval: 24 actual seeds; log2(entering) - L0 - S_d in [-1.9651, -0.0072], inside (-2, 0] and B in range: True
[ok] interval
brute10: integers below 2^21 that follow a whole plateau word at d = 10: 0
[ok] brute10
ALL PARTS PASS
```

**compare_copies.py**

```python
#!/usr/bin/env python3
"""Compare the grader's copies of the reviewer's programs with report.md.

Each program sits in report.md in a fence opened by a line "```python"
right after a line "**<name>**" and a blank line. The script prints, for
each of the four names, whether the copy in this folder equals the
fenced block exactly (with one trailing newline).
"""

import sys
from pathlib import Path

NAMES = ("exact.py", "thresholds.py", "search.py", "capcheck.py")


def blocks(text: str) -> dict:
    """Return {name: block text} for the bold-titled python fences."""
    lines = text.split("\n")
    out = {}
    for i, line in enumerate(lines):
        for name in NAMES:
            if line == f"**{name}**" and lines[i + 2] == "```python":
                end = lines.index("```", i + 3)
                out[name] = "\n".join(lines[i + 3 : end]) + "\n"
    return out


def main() -> int:
    """Run the comparison."""
    report = Path(sys.argv[1]).read_text()
    here = Path(__file__).resolve().parent
    found = blocks(report)
    ok = True
    for name in NAMES:
        same = name in found and (here / name).read_text() == found[name]
        ok &= same
        print(f"{name}: identical to the report's block: {same}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Command, as run, with the reviewer's four programs in the same folder (exit status 0):

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/compare_copies.py <the assignment folder>/report.md`

Output:

```text
exact.py: identical to the report's block: True
thresholds.py: identical to the report's block: True
search.py: identical to the report's block: True
capcheck.py: identical to the report's block: True
```

**check_corrections.py**

```python
#!/usr/bin/env python3
"""Check the grade's corrections against the frozen extraction.

For each correction: the old text occurs exactly once in the extracted
file, every new line has at most 72 characters, and the replaced
paragraph is printed for reading.
"""

import sys
from pathlib import Path

C1_OLD = """\
*High entering heights.* Above the reach, a shadow of degree between
the range of Lemma G and `beta_0` can persist through a whole window,
and nothing here excludes it. Excluding it would need a lower bound for
"""
C1_NEW = """\
*High entering heights.* Where the hypotheses fail, a shadow of degree
between the range of Lemma G and `beta_0` is not excluded by anything
here, and whether it can persist through a whole window is not
decided. The hypotheses fail at `B_max + 1`, but at a height above the
reach where they hold again the theorem still applies. Excluding such
a shadow would need a lower bound for
"""
C2_OLD = """\
   depths 12 to 16 have the plateau's parities step by step, satisfy the
   two height bounds at every block and the shift identity on their true
   values, and the hypotheses of [the claim](../_index.md) fail at
   their heights, as the claim requires.
"""
C2_NEW = """\
   depths 12 to 16 have the plateau's parities step by step and satisfy
   the two height bounds at every block, and the hypotheses of
   [the claim](../_index.md) fail at their heights, as the claim
   requires. At depths 12 and 13 they also satisfy the shift identity
   on their true values.
"""


def main() -> int:
    """Run the checks."""
    subject = Path(sys.argv[1])
    ok = True
    for name, rel, old, new in (
        ("C1", "_proof.md", C1_OLD, C1_NEW),
        ("C2", "evidence/_index.md", C2_OLD, C2_NEW),
    ):
        text = (subject / rel).read_text()
        count = text.count(old)
        longest = max(len(line) for line in new.splitlines())
        ok &= count == 1 and longest <= 72
        print(f"{name}: old text occurs {count} time(s); longest new line {longest}")
        start = text.index(old)
        after = text.replace(old, new)
        para_start = after.rfind("\n\n", 0, start) + 2
        para_end = after.find("\n\n", start)
        print(after[para_start:para_end])
        print()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Command, as run (exit status 0):

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/check_corrections.py <the assignment folder>/subject`

The output I rely on is its two count lines. Each is followed by the corrected paragraph, as section 7 shows.

```text
C1: old text occurs 1 time(s); longest new line 70
C2: old text occurs 1 time(s); longest new line 71
```
