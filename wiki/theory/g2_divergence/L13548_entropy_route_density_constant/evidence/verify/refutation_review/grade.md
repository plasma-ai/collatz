---
name: theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of claim L13548"
desc: |
  Grade of the refutation-charge review of L13548, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the three weakest steps, reruns of the
  frozen evidence and of the reviewer's six programs from copies shown
  identical to the report's, the schedule of Section 8 run exactly for
  every generation below 4000, the start-up sum with one kernel level
  removed at a time, rulings on nine findings with three corrections to
  the report, and seven corrections to the text word for word, none of
  them in the statement field and none required. It names four defects
  of the assignment and two disclosures of its own, and rules each
  immaterial. Grade pass; accepted verdict refutation-failed; tier 1
  asserted as of 2026-12-03 for the implication from Vandehey's Theorem
  5.1 to the statement, on the seven conditions it lists, the first that
  L13549 stands at tier 1.
tags: []
sources: []
created: 2026-12-03T04:20:49Z
updated: 2026-12-03T04:20:49Z
---

# Grade of the refutation review of claim L13548

***

**Grade: pass.** **Accepted verdict: refutation-failed.** **Tier:** tier 1 is asserted as of 2026-12-03, but only on conditions. The main one is that L13549 stands at tier 1 or higher in the live ledger before L13548's record is filed. Under the ledger standing as it was at the freeze, part (e) fails and the record warrants no tier above 0. Section 6 gives the details. My grade does not depend on any correction to the reviewed text. Every correction in Section 4 is optional.

## Grader and independence

**Role.** I am a fresh-context grader, not the author and not the reviewer, given only this grading assignment; model Claude Opus 5.5. I had no part in building the claim, its proof, its evidence, its assignment or its report.

**What I read.** I read every file in the grading folder except the grader's hand-off file:

- `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md` and `handoff_reviewer.md.txt`;
- all of `subject/`: `statement.md`, `route_index_extract.md`, the eight section pages, `premises/L13549_statement.md`, `evidence/_index.md`, `evidence/main.py`, the twelve files in `evidence/util/` and the two records in `evidence/assets/`.

**What I ran.** Every run used `nice -n 19`, one program at a time.

- The frozen evidence in the frozen checkout, with and without `--quick`. I did not open the checkout's files.
- The reviewer's six programs. I copied them into the grader's scratch folder. A program of mine confirmed that each copy is byte-identical to its block in the report. I then ran them with the frozen checkout's interpreter: eight runs in all, counting the three variants of `startup_profile.py`.
- Four programs of my own, listed at the end of this grade.
- One rerun of `check_constants.py` was started with a change of directory inside the same command line, which the hand-off message forbids. That program reads no file, and its output is identical to the report's.

**Exposure.**

- The environment supplied the same generic, org-wide coding instructions that the reviewer reports. They contain nothing about this claim.
- Once, while creating my scratch folder, I listed the directory that contains it. The listing showed folder names only. Among them were scratch folders named after this batch's other claims (L13547 and L13549) and their reviews and grades, plus many older folders. I opened none of them.
- The names carry no mathematical content and no verdict. Nothing in this grade could only have come from them, and none of my checks was directed by them. I record this so the integrator can see it.
- I did not open the grader's hand-off file, any file in the frozen checkout, any other file on the machine, or the web.

## 1. The assignment checked against "Independence and the assignment"

| Item | Finding |
|---|---|
| 1. Refutation charge | Present (§1). The long attack list in "The report" directs attacks. It carries no verdict, no encouragement and no reconciliation. |
| 2. Statement, convention, consumed rows | Present. **The list of consumed rows is right.** I derived it from the frozen bytes. The only ledger identifier in the subject is L13549 (statement field and Statement section). Section 14.4 consumes its clause (a) at (84). Sections 14.4 and 14.5 also appeal to "the routing theorem's legality argument" (Section 9). That appeal is not needed, because Section 7 supplies the argument (F1). Vandehey's Theorem 5.1 enters only through L13549. The outside sources named on the pages (El Jaouhari, Sections 3–4; "rStation paper 10, Section 4"; Leen's envelope) are cited for their framework only. The pages prove what they use: the packing bound in 8.2, (75)–(76) and the transport in 14.2–14.3, and inequality (2) in Section 2. I checked each. |
| 3. Exact subject and extraction cut | Paths and the freeze time (2026-12-03, 02:44:42Z) are given. The reviewer read an extraction built by the commissioner. The extraction contains: the statement field and Statement section; the eight proof pages; parts of the route index; the evidence (it has no `evidence/verify/` and no sentence recounting a review); and the premise's statement field and Statement section. The premise's standing row is given in the assignment text. Defects D1–D3 below. |
| 4. Contract and checklist | `contract.md` contains the report contract, the rules for independent routes, the grading rules, the full checklist and the repository's addition. I cannot compare it with its source, which I may not open. It contains every part that item 4 names. |
| 5. Verification home and preservation | Present (§5). |
| 6. Dependency standing | The standing was supplied: tier 0, conditional on Vandehey. The reviewer was told that a separate review was pending and was told to report on the reading that L13549 holds. Defect D4 below. |
| 7. Batch or second cycle | A single claim in its first cycle. No reproduction leg is required. The reviewer supplied one anyway. |

**Defects and rulings.**

- **D1 (item 3: required inputs).** `main.py` imports `Checker` and `evidence_parser` from a module named `tools` that is not in the subject (the reviewer's F3). The rerun command needs it, so it is a required input. **Ruling: a real defect, immaterial to the verdict.** The module only counts checks and parses arguments. Every load-bearing obligation is either a `require` call in the supplied `util/` modules or an `assert` in the supplied kernels. The reviewer's independent programs reproduce every load-bearing figure, and I reran them. Only the summary line "ALL CHECKS PASS" depends on unread code.
- **D2 (item 3: "with its Conventions and Scope paragraphs").** The extraction carries the statement field and the Statement section. From my folder I cannot tell whether the card has separate Conventions or Scope paragraphs. **Ruling: immaterial.** The statement field itself states the full convention and the scope sentence ("The statement is about the limit; no X from which a bound holds is given").
- **D3 (item 3: pinned revision).** No revision is named. The assignment names the subject by its paths and freeze time and says the checkout stands at the frozen text. Item 3 requires a revision only for a private commission, and nothing in my folder says this is one. **Ruling:** if it is private, the record lacks the revision. That is a defect of the record, not of the review's substance. The reviewer read the supplied extraction, and every frozen-evidence figure that the reviewer and I reproduced matches the extracted pages.
- **D4 (item 6).** The assignment does not tell the reviewer in so many words to report both readings. Contract part (e) does, and the reviewer did. **Ruling: immaterial.**
- **Not defects.**
  - The index extract includes Theorem 1.1 and "How the argument runs". These are the route page's own body text: an outline of the proof, with no standing, advocacy or review content. The cut allows them.
  - The Statement section says "(claims checked; proof not verified)" about the library page. It belongs to the card's Statement section, which travels. It states the hypothesis's status, which the statement field also states.

**Exclusions.** Nothing excluded reached the reviewer.

- The hand-off message gives paths, commands and the machine's rules only.
- The assignment gives no plans, no narrative, no explanation of why the claim should be true and no sibling verdict. It says that L13549's verdict is not known to the reviewer.
- While the reviewer worked, its folder held only `assignment.md`, `contract.md`, `subject/` and the hand-off file.
- The three concurrent reviewers shared the frozen checkout for running programs. The default run writes kernel binaries and fresh records into an untracked output folder in the checkout, so concurrent runs could overwrite each other's files. Those outputs are deterministic. The run compares each kernel's output with the retained record in memory, and the later stages refuse a truncated record. So interference could only make a check fail, never pass, and it carries no content from another review.

**Ruling: no isolation breach.** No assignment defect affects the verdict.

## 2. The report checked against the contract

- **Subject block:** present. It gives the role and independence facts, the frozen paths and the freeze date, the claim's scope and convention, the independent reasoning, and the code with rerun instructions.
- **Independence section:** present. It covers separation from the author, the material allowed and read, what ran, the frozen subject, and exposure. It discloses that unread `tools` code was executed. That code is not excluded material.
- **(a) Restatement:** accurate. Every quantifier and the convention are kept. It correctly notes that the simultaneity of the two deadlines is not part of the claim.
- **(b) Checklist verdicts:** 20 rows. They cover the seven canonical modes, the repository's 2-adic addition and all twelve named patterns. Inapplicable rows are marked. Both neighbouring disciplines are reported.
- **(c) Weakest steps:** W1 to W3.
- **(d) Strongest attack:** the attack on the floor 1/30, analytic and computational, plus five more attacks, each with the reason it failed.
- **(e) Dependencies:** L13549's clause (a) at (84), with H, z and r stated. Both readings are given. Vandehey's theorem is shown as an explicit hypothesis.
- **Findings and verdict:** findings F1–F9 with witnesses, and the verdict in full words.
- **Code:** six programs, each under its file name with its command and the output relied on.
  - All six copies are byte-identical to the report's blocks. Every kernel fraction hard-coded in them equals the frozen record (`compare_transcriptions.py`).
  - Every rerun output is identical to the report's printed block, including the frozen default run (`compare_outputs.py`).
  - The reviewer disclosed that it did not run the programs from their future location in the repository.
- **Also present:** the coverage of the reading, the standard facts with a judgment on each, the references to unsupplied sections, and what a finite failure does and does not show.

**Inaccuracies in the report.** None touches a contract part or the verdict.

- **R1.** Part (d) and F2 say that every one of the fifteen kernel bounds J_h < 2/p_h is load-bearing. That is false. My runs (`drop_one_level.py`) remove one level at a time:
  - removing only h = 3 leaves the sum (37) at 1.299484028 < 13/10;
  - removing only h = 8 leaves it at 1.299896808 < 13/10;
  - removing only h = 12 gives 1.300141356;
  - removing only h = 16 gives 1.300614368;
  - removing only h = 17 gives 1.364832559 (the reviewer's own run).

  So levels 12, 16 and 17 are each load-bearing on their own, and levels 3 and 8 are not. The thin margin is real; the blanket statement is not.

- **R2.** F9 says the bound "can therefore bind only once X ≈ e^{LK}". The onset it derives is n ≳ K² for the word length n. Since k ≈ (log X)/L, this means log X ≳ L·K², not X ≈ e^{LK}.
- **R3.** F6 says that N does not control the final error. See the ruling on F6.

**Ruling: no contract part is missing, and the report is not void.**

## 3. My own checks of the mathematics

### Weakest steps, derived again in my own words

**A. The floor √Z_j > 1/30 on every lift of one cylinder, for every generation ((31), (34), (35), (39), (41)).**

- *Packing (34).* Fix j and a residue t at precision S_j + Q_j, where Q_j = δ_j + δ_{j+1}. Fix one degree a.
  - Every word of Γ_j with degree a has the same weight, wt = 3^{S_j}·2^{−a}.
  - Its numerator B = 2^a·off(w) is an integer in (0, (3/4 + 2^{−8})·2^a], by (31).
  - B determines the word, given its length and degree (Section 4's decoding).
  - The words that send t to one source residue have B in a single class modulo 3^{S_j+Q_j}. So the weighted count at one source residue, times 3^{Q_j}, is at most 3/4 + 2^{−8} + 3^{Q_j}·wt.
  - The gate (33) gives 3^{Q_j}·wt < 2^{−8}. So the bound is 97/128 per degree, and H_j over the 2V_j + 1 degrees.

  This holds at every residue t, not only at integers.

- *Increment (35).*
  - By the composition rule (23), Z_{j+1}(t) = K_j A_j and Z_j(t) = K_j B_j. Here A_j is the transport of ρ_{δ_{j+1}} through the accepted blocks of length δ_j, and B_j is ρ_{δ_j} lifted to precision Q_j.
  - By (25), A_j ≤ ρ_{Q_j} and its missing mass is ε(δ_j). So ‖√A_j − √ρ_{Q_j}‖² ≤ ε(δ_j).
  - By Corollary 5.2, ‖√ρ_{Q_j} − √B_j‖² ≤ E(δ_j).
  - √(K f) is the norm of √f in L²(K). The reverse triangle inequality and (34) then give (35).
- *Start (39).* The mean of Z_0 over the lifts of r mod 3^22 equals 3^22·P(the first p letters form a word of Γ_0 and Y_22 ≡ r).
  - This is at least η_22 minus 3^22·P(Y_22 ≡ r, L_22 ≤ 60, and the valuation of the first p letters falls outside its window).
  - That second term is at most ρ_22(r)·ε_shift ≤ 2^22·2^{−40}.
  - My exact check gives the shifted exponent (w(p) − 22)²/(12(p − 22)) = 29.30 ≥ 41·(7/10).
  - Z_0 depends only on t mod 3^q, and r = 27758094806 is a unit. So the residue y chosen from the mean is a unit, and Z_0(t) > 16/9 at every lift t of y.
  - With (37), this gives the floor 1/30 at every lift and for every j.
- *Late generations.* (36), the gate for j ≥ 320 and the late tail follow from the stated persistence argument, which I checked. My program also runs the exact schedule for every j < 4000, with no failure.

**B. The joint floor (83).**

- *What G_i is.* G_i^{n,s} = 3^{S_i+δ_i}·P(the first S_i letters form a word of Γ_i, Y_n ≡ · (mod 3^{S_i+δ_i}), L_n = s).
- *Splitting each increment.* The increment G_{i+1} − Lift G_i equals Σ_{w∈Γ_i} U_{w,v_i}[D_τ], with v_i = δ_i + δ_{i+1} and τ = s − deg w. D_τ is minus the rejected part plus the oscillation of R^{t_i,τ}_{v_i} about the lift of R^{t_i,τ}_{δ_i}.
- *Bounding it.* The fixed-degree packing at precision v_i gives the factor 97/128 at every point. The rejection depends only on the first δ_i letters, so its sum is at most |W_i|·ε(δ_i)·sup π_{t_{i+1}}. By (75)–(76), the oscillation sum is at most min(1, |W_i|·sup π_{t_i−v_i})·O_{δ_i,v_i}.
- *Dividing by π_n(s).* For i + 1 < j, both t_{i+1} and t_i − v_i are at least n/13, so dividing by π_n(s) ≥ c_C·n^{−1/2} leaves O_C(1)·|W_i|·(ε + O). For i = j − 1, t_j ≥ δ_j > n/13 still bounds the rejection term. For the oscillation the factor 1 is used, and n < 13δ_j ≤ 15δ_{j−1}. My program confirms both inequalities exactly for every j < 4000.
- *Final error.* It is ≪_C √δ_j·sup_v O_{δ_j,v}·π_n(s), a function of j alone that tends to zero.
- *Decay of O.* O_{m,n}² ≤ 2·Σ_{h>m} F_h, uniformly in n. This uses (72), (73), the inequality J*_h(n) ≤ F_h for n ≥ h (adding independent noise to the total), the chain rule, D ≤ χ² and Pinsker's inequality. F_h decays faster than any power by the same r = 10m budget argument as (6), applied to the same k̄_{r,h}. With V_i = O(√(δ_i·log δ_i)) and δ_i growing geometrically, the η_i are summable.
- *Fixed N.* (82) holds for each fixed N by (75), (77) and (78).
- *Conclusion.* No constant depends on n, s or r.

**C. The routing count, the first hit, the count, the limits and the deadlines.**

- *Routing count.* F_w is affine with slope 3^{d_*}·2^{−K}. So the condition F_w(y) ≡ r_0 (mod 3^{q+d_*}) does not depend on the lift of y, and off(w) ≡ r_0 (mod 3^{d_*}).
  - Clause (a) of L13549 applies with H = q + d_*, z a unit lift of y, and r = r_0 = 1. It gives M > Λ^N·3^{−q−d_*}.
  - (85) is an exact disjoint sum over the prefix events.
  - Applying (83) at (n − d_*, s − K) with width C + 1, and (78) with the fixed shift (d_*, K), gives Q ≥ κ·M·3^{d_*}·2^{−K}·π_n(s) > α(κ)·π_n(s), once n ≫ K².
- *Validity and first hit.* A counted word has Y_k ≡ 1 (mod 3^k), so by Section 7 its inverse path from 1 consists of positive odd integers.
  - The first gap pair has odd total Λ + 1. So e_1 ≥ 4 and x_1 = (2^{e_1} − 1)/3 ≥ 5.
  - Since S(1) = 1, k is the first hitting time.
  - Because the forward orbit is unique, sources of different words are distinct, across all lengths.
  - (87) counts them exactly, and each source is below e^{as−bk} ≤ X.
- *The count.* With s = (u + bk)/a − θ_k − j, the local limit gives π_k(s) = u^{−1/2}(g(t_k) + o(1)).
  - ∫g = a/L.
  - The mean of the phase function ψ_W is (1 − e^{−W})/a.
  - The rotation by log₂3 is equidistributed uniformly in its starting phase.
  - The order of limits is: fix κ, κ′, M and W; take the lower-density limit in X; then let M → ∞ and W → ∞; then take the supremum over κ. This gives α(κ)/L for the odd sources.
- *Deadlines.* The clock identity is s + k = 3u/L + ((a + b)/a)·t_k·√u − θ_k − j, because L + a + b = 3a.
  - Above the critical deadline, discard the sources below X^γ.
  - At the critical deadline, keep t_k ≤ −ε. The resulting ε√u margin beats the u^{1/4} lost by discarding the sources below X·e^{−u^{1/4}}. Because g is even, half of ∫g remains.
- *Dyadic dilations.* These add exactly e ordinary steps. The critical deadline gains (3/L)·e·log 2 ≥ e. So the coefficient doubles.
- *The constants.* sup_κ 2α(κ)/L = Δ, so the bounds are Δ, Δ/2 and Δ/4 as stated. The strict comparisons of 14.6 hold (the reviewer's exact check, which I reran).

**D. The use of L13549.** Only clause (a) is used, and only at (84), exactly as stated. Clause (b) and the sentence "Moreover K < 3^{327513}" are not used. Section 9's legality argument is not needed (F1). One symbol clash is worth noting. L13549's L is Λ = 2·3^{327501}, while L13548's L is log(4/3). The reviewer checked this correspondence exactly.

### Other steps derived again
- **Statement texts.** The statement field, the Statement section, Theorem 1.2, and Theorem 14.1 with Corollary 14.2 agree. This covers every constant, the factor 450 = 900/2, the factors 1/2 and 1/4, and the notion of lower density.
- **Section 2.** Lemma 2.1: convexity, unit invariance, the identity χ²(p∗q) = ½·χ²(p)·χ²(q) on Z/3, and monotonicity. Also (3), and (2) by the Lagrange analysis with its extremal curve.
- **Section 3.** The maximum principle and (1).
- **Section 4.** The decoding and the budget (8)–(10). The per-digit inequality q_h·log 3 − e*_h ≥ a_0(k̄ − (1 − q_h)). The bound L < 1.91r from 3^120 < 2^191, and (6).
- **Section 5.** (12)–(15), with the Chernoff sum, and the induction beyond 2^30.
- **Section 6.** Proposition 6.2, including the exact identity N·log 3 + log a = L·log 2 and the bound a ≥ 3^s, and (19)–(20).
- **Section 7.** The validity criterion, through x_i = 2^{deg w_i}(t − off(w_i))/3^i and off(w) ≡ off(w_i) (mod 3^i), and (22)–(25).

### Read and checked line by line
- Both kernels:
  - The level-17 kernel scatters forward with floored terms, so its densities are lower bounds. Its error recursion is (16), with 64 rounding units per cell, which is conservative. Its information sum uses the fine upper and the coarse lower densities, and it asserts that nonunit parents have zero mass.
  - The depth-22 kernel tests the residue and prunes on Y_q ≥ 3/4. Both conditions are monotone along a prefix, so the pruning is valid. It floors each value of G at 2^{−48}.
- `certify_fixed_length_startup_385000.py`, `startup_helpers.py`, `certify_continuous_reference_entropy.py`, `certify_bootstrap_harmonic_entropy.py`, `certify_adaptive_entropy.py`, `certify_sharpened_adaptive_entropy.py`, `require.py`, `main.py`, and lines 186–191 of `certify_fixed_length_terminal_19.py` (the Section 14 comparisons).
  - The startup certificate takes the late-tail constants 5·2^{−106} and 20·2^{−33} from the page without computing the first terms. The reviewer's program and mine both confirm them.
  - The frozen evidence never proves L < 36/125 itself. The reviewer's `check_constants.py` does.
- The reviewer's six programs.

### Only read
- Lemma 7.1 beyond what (35) uses.
- Section 4's schedule of 1760 comparisons; the claim does not use it.
- The remark that closes Section 5.
- Corollary 14.3 and Section 14.8.
- Theorem 1.1.
- The Section 10–13 gates of the terminal certificate.
- Section 3's rational-function identities. I did not redo them by hand; the reviewer's symbolic checks, which I reran, cover them.

**Not read:** `certify_korobov_routing.py` and `certify_korobov_bridge_audit.py`. They check L13549's proof, which is outside this subject.

### Reruns
- **Frozen evidence.** `--quick` ends with `ALL CHECKS PASS (14 checks)`. The default run ends with `ALL CHECKS PASS (15 checks)`, takes about 17 s, and is identical to the report's printed block.
- **The reviewer's programs.** `check_constants.py`, `small_depth_model.py`, `transport_and_count.py`, `eta22_levels.py`, `digit_information_float.py`, and `startup_profile.py` with `spec`, `bootstrap-16` and `old-row`. Every output is identical to the report's. The exit codes are 0 for the first six runs and 1 for the two runs that are meant to fail.

### My own computations
These are by routes of my own (programs below).

- The kernel margins. The least is 2/79 − J_15(upper) = 8.083·10^{−5}, which is 3.2·10^{−3} relative.
- The seed exponent, and the (39) margins: 2.2184·10^{−3} as written, and 1.2386·10^{−2} with the kernel's η_22.
- Section 4's closing step stated with the factor it needs (F7).
- The exact fixed-length schedule for every j < 4000. This covers the gate (33), (29), (36), S_j ≥ 9.99·δ_j, V_j ≤ δ_j/10, the two Section 14.3 inequalities, and the late terms of (37) computed one by one. Their sum is 3.7·10^{−11}, below the page's 2^{−28}.
- The single-level sensitivity runs of R1.

## 4. Rulings on the findings

**No correction below is required by this grade. All are optional, and none lies inside the `statement:` field.** If a correction is made, it must match this text exactly and be disclosed on the card as the place where the current text differs from the reviewed text.

**F1. Accepted. It is not a defect of the proof.** Section 7's criterion, which is proved in the subject, gives everything the two sentences take from Section 9. For w in W(r_0), off(w) ≡ F_w(y) ≡ r_0 (mod 3^{d_*}). A counted word has offset ≡ 1 (mod 3^k). Optional correction in `R/s14_joint_information_density.md`.

Old:
```text
Every successful word has length $d_*$, total valuation $K$, and source over the
same depth-$q$ cylinder at every higher target lift. It is integral and positive
at positive odd integer targets, including the target one, by the routing
theorem's legality argument.
```
New:
```text
Every successful word has length $d_*$, total valuation $K$, and source over the
same depth-$q$ cylinder at every higher target lift. Its offset is congruent to
$r_0$ modulo $3^{d_*}$, so by the validity criterion of Section 7 it is valid at
every positive odd integer target over $r_0$, including the target one when
$r_0=1$; its inverse path there consists of positive odd integers.
```
Old:
```text
All are genuine positive integer predecessor paths by the routing and
inverse-word legality arguments.
```
New:
```text
All are genuine positive odd integer predecessor paths by the validity criterion
of Section 7, since each counted word has offset congruent to one modulo $3^k$.
```

**F2. Accepted as a disclosure, with R1 correcting the report's own wording.**

- The margins are thin and real. I computed them myself: (37) is 1.299278716 against 13/10, and J_15 leaves a margin of 8.083·10^{−5}.
- Levels 12, 16 and 17 are each load-bearing on their own; levels 3 and 8 are not.
- Section 6's refinement is load-bearing (`old-row` gives 1.8023).
- No change to the subject.

**F3. Accepted as a subject-boundary defect (D1), immaterial.** Optional, either of:

- (i) a later commission names the repository path of the module that `main.py` imports as `tools`;
- (ii) `main.py` defines its own check recorder inside `R/evidence/`.

If (ii), the replacement must:

- record one check per call;
- print one `[ok]` or `[FAIL]` line per check, with its label;
- print `ALL CHECKS PASS (n checks)` only when every check passed;
- exit with status 0 exactly when every check passed;
- still accept `--quick`.

**F4. Accepted.** The label overstates what the stage checks. Optional correction in `R/evidence/main.py`. Any record that quotes the printed line must be updated with it.

Old:
```text
    value = stage('(e) Section 8: root floor above 31/1000 on every lift of a cylinder of depth 3561250', startup)
```
New:
```text
    value = stage('(e) Section 8: finite gates, the sum (37) below 13/10 and the seed mass behind the root floor (41)', startup)
```

**F5. Accepted; no mismatch.** The page's 0.035401088729648 is at least the program's rounded-up bound, whose float rendering is 0.035401088729647. So the page's "upper bounds" holds. No change.

**F6. Not accepted as stated.** The bound on the final error, ≪_C √δ_j·sup_v O_{δ_j,v}, depends only on j and tends to zero. So choosing N large controls it for every j(n) ≥ N, and the page's order of choices is valid. The only thing left implicit is that n must be large enough that j(n) ≥ N. Optional clarification in `R/s14_joint_information_density.md`.

Old:
```text
Choose $N$ so that the tail in (81) and the final error are together less than
half of $1/900-\kappa'$, then let $n$ be large enough to make (82) smaller than
the other half.
```
New:
```text
Choose $N$ so that the tail in (81), together with the bound on the final error
for every $j\ge N$, is less than half of $1/900-\kappa'$; that bound depends only
on $j$ and tends to zero. Then let $n$ be large enough that $j(n)\ge N$ and that
(82) is smaller than the other half.
```

**F7. Accepted, both parts. Neither bears on the claim.**

(a) The sentence is true but imprecise. Optional correction in `R/s14_joint_information_density.md`.

Old:
```text
These are respectively the odd and ordinary numbers of steps along the counted
word; first hitting can only be earlier.
```
New:
```text
These are respectively the odd and ordinary numbers of steps along the counted
word, and by Section 14.5 they are its first hitting times.
```
(b) The closing step of Section 4 needs the factor (1 + 1/m)^7. My program shows 12^7·(1 + 1/m)^7·F_0(m) ≤ 0.2056 < 1/4 at m = 100·12^7, and both factors decrease in m. Section 4's bound (7) is not used by the claim. Optional corrections:

In `R/s04_adaptive_entropy_tail.md`, old:
```text
all later scales follow because $12^7F_0(100\cdot12^7)<1$.
```
New:
```text
all later scales follow because $12^7(1+1/m)^7F_0(m)<1$ for every $m\ge100\cdot12^7$; both factors decrease in $m$.
```
In `R/evidence/util/certify_sharpened_adaptive_entropy.py`, old:
```text
    require(12**7*factor_upper(100*12**7)<1)
```
New:
```text
    require(12**7*(1+Q(1,100*12**7))**7*factor_upper(100*12**7)<1)
```

**F8. Accepted.** The all-scale sentences belong to other claims' subjects. No change for this claim.

**F9. Accepted, with R2 correcting the report's conversion:** the onset requires log X ≳ L·K². This is consistent with the statement's "no X from which a bound holds is given". No change.

**Grader's further observation (no change needed).** Item 5 of the index's "How the argument runs" derives Theorem 1.2 "from links 1 to 3". Link 3 is described there by its route statement, which is L13549's clause (b). Section 14 uses only the count of link 3, which is clause (a). The roadmap is accurate at the level of sections. The Statement section names clause (a) correctly.

## 5. Grade

**pass.** The accepted verdict is **refutation-failed**:

- the assignment has no defect that matters;
- the report meets the whole contract;
- there was no isolation breach;
- every step on which the constant and the limit rest survives my own derivation and computation.

## 6. Tier

**Under the standing at the freeze and during the review** (L13549 at tier 0, recorded by its author):

- Part (e) fails, because a tier-0 premise is load-bearing.
- The record warrants no tier above 0. L13548 stays author-recorded at tier 0, with a passed refutation review on file (pass, refutation-failed) whose only unmet requirement is part (e).
- It is neither stale nor refuted, and it may not be used as a verified premise.

**Under the pending standing** (L13549 graded pass, with tier 1 asserted as of 2026-12-03 but its record not yet filed), **I assert tier 1 for L13548 as of 2026-12-03.** Each of these conditions must hold when L13548's verification record is filed:
1. **L13549's standing.** L13549 stands at tier 1 or higher in the live ledger, with no `standing: stale` mark. Its record is filed before this one, and the order (L13549 first, then L13548) is recorded on both cards. Until then, the reading above applies.
2. **L13549's text.** L13549's `statement:` field is unchanged from the frozen text I read, so that clause (a) still reads as consumed at (84).
3. **L13549's own conditions.** The library page matches the paper in everything L13549's proof uses. L13549's exposure ruling is stated on its record. Its other tier-law requirements are met. This grade is written conditional on L13549's tier: if L13549 loses tier 1 for any reason, this assertion lapses with it.
4. **The published theorem.** Vandehey's Theorem 5.1 (arXiv:1606.07911, version 1), for base 2 and moduli that are powers of 3, stays an explicit hypothesis of L13548. The frozen statement field and Statement section already say so. The theorem is assumed, not certified.
5. **L13548's statement.** L13548's `statement:` field stays as frozen. Any optional correction in Section 4 is made exactly as written there, outside that field, and is disclosed on the card.
6. **The tier law.** The tier law's other requirements are met, including any clean-checkout gate; I was not given its text. The frozen evidence passed in both modes in the frozen checkout on 2026-12-03.
7. **The card's text.** The card's standing text quotes this review and this grade accurately. The integrator checks this, since the card's text was not supplied to me. The record cites the frozen subject, the report, the reviewer's six programs, my four programs and this grade, and records the reviewer and the grader by role and model. The card's Standing paragraph and the record's index state my folder-name exposure and my ruling that it is immaterial. If a ruling by someone other than me is wanted, it should be obtained before this grade is relied on.

**What the tier covers.** The implication: if Vandehey's Theorem 5.1 holds as the library page states it, then every conclusion of the frozen statement holds:

- Δ > 2^{−3^{327513}} > 2^{−2^{2^{19}}};
- the lower density of the integers that reach 1 is at least Δ;
- with the ordinary deadline c·log n, the bound is Δ for every fixed c > 3/L, and Δ/2 at c = 3/L;
- with the Syracuse deadline c_S·log n, the bound for odd starts is Δ/2 for every fixed c_S > 1/L, and Δ/4 at c_S = 1/L.

All of these are liminf bounds. The finite inputs are covered as certified by the frozen evidence and reproduced by the independent programs.

**What it does not cover:**

- the truth of Vandehey's theorem, or the library page's fidelity to the paper (conditions inherited through L13549);
- any onset X (none is asserted, and the bounds can bind only when log X is at least of order L·K²);
- Theorem 1.1 and Sections 10–13 and 15;
- Corollary 14.3 and Section 14.8;
- the simultaneity of the two deadlines;
- the existence of a natural density;
- L13549's own proof, which its own review covers;
- the module imported as `tools`;
- tier 2, which needs a Lean proof.

## Programs of my own

Each program runs from the grader's scratch folder as `nice -n 19 <frozen checkout>/.venv/bin/python -I <program> <arguments>`. The placeholders mean:

- `<report>` is this review's `report.md`;
- `<record>` is the frozen kernel record `wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/assets/small_digit_information_results_17.txt`;
- `<folder>` is the folder holding the copied programs and their outputs.

### `compare_transcriptions.py`

```python
"""Compare the reviewer's programs as written to the grader's scratch folder with the fenced blocks of report.md.

Grader's own program.  Usage: compare_transcriptions.py <report.md> <folder> <kernel record>.
For each heading "### Program N: `name`" it takes the next ```python block and
compares it byte for byte with <folder>/<name>.  It also checks that every
kernel fraction hard-coded in those programs equals the line of the frozen
kernel record small_digit_information_results_17.txt for the same level.
"""

import re
import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
folder = Path(sys.argv[2])
record = Path(sys.argv[3]).read_text()
failures = []
pattern = re.compile(r'### Program \d+: `([^`]+)`\n\n```python\n(.*?)\n```\n', re.S)
found = pattern.findall(report)
print('programs found in the report:', [name for name, _ in found])
for name, body in found:
    written = (folder / name).read_text()
    same = written == body + '\n'
    print(('ok    ' if same else 'FAIL  ') + f'{name}: transcription identical ({len(body.splitlines())} lines)')
    if not same:
        failures.append(name)

levels = {int(h): (int(n), int(d)) for h, n, d in re.findall(r'level=(\d+) J_upper=(\d+)/(\d+)', record)}
for name, body in found:
    pairs = re.findall(r'(\d+): \((\d+), (\d+)\)', body) + re.findall(r'(\d+): F\((\d+), (\d+)\)', body)
    for h, n, d in pairs:
        h, n, d = int(h), int(n), int(d)
        if h in levels and n > 10**10:
            if levels[h] != (n, d):
                failures.append(f'{name} level {h}')
                print(f'FAIL  {name}: kernel fraction at level {h} differs from the record')
    if pairs:
        print(f'ok    {name}: {sum(1 for h, n, d in pairs if int(n) > 10**10)} kernel fractions checked against the record')
print('FAILURES:', failures if failures else 'none')
raise SystemExit(1 if failures else 0)
```

Command: `compare_transcriptions.py <report> <folder> <record>`. Output (exit 0):

```
programs found in the report: ['check_constants.py', 'small_depth_model.py', 'transport_and_count.py', 'eta22_levels.py', 'digit_information_float.py', 'startup_profile.py']
ok    check_constants.py: transcription identical (184 lines)
ok    small_depth_model.py: transcription identical (243 lines)
ok    transport_and_count.py: transcription identical (167 lines)
ok    eta22_levels.py: transcription identical (86 lines)
ok    digit_information_float.py: transcription identical (96 lines)
ok    startup_profile.py: transcription identical (198 lines)
ok    small_depth_model.py: 7 kernel fractions checked against the record
ok    digit_information_float.py: 15 kernel fractions checked against the record
ok    startup_profile.py: 15 kernel fractions checked against the record
FAILURES: none
```

### `compare_outputs.py`

```python
"""Check that each rerun output in the grader's scratch folder appears verbatim as a fenced block of report.md.

Grader's own program.  Usage: compare_outputs.py <report.md> <output file> ...
"""

import re
import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
blocks, current = [], None
for line in report.splitlines():
    if current is None and re.fullmatch(r'```\w*', line):
        current = []
    elif current is not None and line == '```':
        blocks.append('\n'.join(current))
        current = None
    elif current is not None:
        current.append(line)
failures = []
for name in sys.argv[2:]:
    text = Path(name).read_text().rstrip('\n')
    same = text in blocks
    print(('ok    ' if same else 'FAIL  ') + f'{Path(name).name}: identical to a printed block of the report ({len(text.splitlines())} lines)')
    if not same:
        failures.append(name)
print('FAILURES:', failures if failures else 'none')
raise SystemExit(1 if failures else 0)
```

Command: `compare_outputs.py <report> <the nine saved outputs>`. The outputs come from the eight reviewer runs (`startup_profile.py` three times, each other program once) and from the frozen default run. Output (exit 0):

```
ok    out_check_constants.txt: identical to a printed block of the report (52 lines)
ok    out_small_depth_model.txt: identical to a printed block of the report (66 lines)
ok    out_transport_and_count.txt: identical to a printed block of the report (13 lines)
ok    out_eta22_levels.txt: identical to a printed block of the report (35 lines)
ok    out_digit_information_float.txt: identical to a printed block of the report (18 lines)
ok    out_startup_profile_spec.txt: identical to a printed block of the report (11 lines)
ok    out_startup_profile_bootstrap-16.txt: identical to a printed block of the report (9 lines)
ok    out_startup_profile_old-row.txt: identical to a printed block of the report (9 lines)
ok    out_frozen_default.txt: identical to a printed block of the report (35 lines)
FAILURES: none
```

### `grader_checks.py`

```python
"""Grader's own exact checks for claim L13548 (Sections 4, 5, 8 and 14 inputs that the grade relies on).

Grader's own program; it imports nothing from the frozen evidence and reads
one file: the frozen kernel record, passed as the first argument.  Integers
and Fraction decide every comparison.

1. The kernel record against the bootstrap table: the margin 2/p_h - J_h(upper)
   at each level 3..17, and the least one.
2. The seed of Section 8.4: w(p), the shifted Chernoff exponent, the margin
   of (39) as written and with the kernel's eta_22, and that r is a unit.
3. Section 4's closing step stated with the factor it needs:
   12^7 (1 + 1/m)^7 F_0(m) < 1/4 at m = 100 * 12^7.
4. The fixed-length schedule of Section 8, run exactly far beyond the
   certificate's j < 320: the packing gate (33), the scale bounds (29), the
   late width envelope (36), V_j <= delta_j/10, S_j >= 9.99 delta_j, the
   facts n < 13 delta_j and 13 delta_j <= 15 delta_(j-1) that Section 14.3
   uses, and the late terms of (37) computed term by term against the
   page's tail bound 2^-28.
"""

import re
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


def log_upper(x, terms=40):
    """Upper bound of log(x), rational x >= 1, by halving into [1, 2] and the atanh series with remainder."""
    power = 0
    while x > 2:
        x /= 2
        power += 1
    z = (x - 1) / (x + 1)
    series = 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0))
    remainder = 2 * z**(2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    two = F(2)
    zt = (two - 1) / (two + 1)
    log2_hi = 2 * sum((zt**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0)) \
        + 2 * zt**(2*terms + 1) / ((2*terms + 1) * (1 - zt*zt))
    return series + remainder + power * log2_hi


def log2_lower(terms=40):
    z = F(1, 3)
    return 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0))


def ceil_log2(z):
    return (z - 1).bit_length()


def width(z):
    n = 16 * z * ceil_log2(z)
    r = isqrt(n)
    return r + (r * r < n)


def sqrt_up(x):
    """Upper bound of sqrt(x) for a nonnegative Fraction, at 2^-200."""
    scaled = x * (1 << 400)
    n = -(-scaled.numerator // scaled.denominator)
    r = isqrt(n)
    r += r * r < n
    return F(r, 1 << 200)


# ------------------------------------------------------------------ 1. kernel record
record = Path(sys.argv[1]).read_text()
levels = {int(h): F(int(n), int(d)) for h, n, d in re.findall(r'level=(\d+) J_upper=(\d+)/(\d+)', record)}
table = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
margins = {h: F(2, p) - levels[h] for h, p in table.items()}
check('kernel record: J_h(upper) < 2/p_h at every level 3..17', all(m > 0 for m in margins.values()))
least = min(margins, key=lambda h: margins[h])
print(f'      least margin 2/p_h - J_h(upper): {float(margins[least]):.3e} at h = {least};'
      f' relative to 2/p_h: {float(margins[least] / F(2, table[least])):.3e}')
for h in (15, 16, 17):
    print(f'      h = {h}: J_h(upper) = {float(levels[h]):.10f}, 2/p_h = {float(F(2, table[h])):.10f},'
          f' margin {float(margins[h]):.3e}')

# ------------------------------------------------------------------ 2. seed of Section 8.4
D = 385000
P = 33 * D // 4
wp = width(P)
print(f'      w(p) = {wp}, ceil(log2 p) = {ceil_log2(P)}')
exponent = F((wp - 22)**2, 12 * (P - 22))
check('shifted Chernoff exponent (w(p)-22)^2/(12(p-22)) >= 41 (7/10) >= 41 log 2, so eps_shift <= 2^-40',
      exponent >= 41 * F(7, 10))
print(f'      exponent {float(exponent):.4f} against 41 * 7/10 = {41 * 0.7:.1f}')
written = F(89, 50) - F(1, 1 << 18) - F(16, 9)
kernel_eta = F(580942593925936926324790140478170, 1 << 108)
exact = kernel_eta - F(1, 1 << 18) - F(16, 9)
check('(39) as written: 89/50 - 2^-18 > 16/9', written > 0)
print(f'      margin as written {float(written):.4e}; with the kernel eta_22 {float(exact):.4e}')
check('the selected residue r = 27758094806 is a unit mod 3, so every lift y mod 3^q is a unit', 27758094806 % 3 != 0)
check('q = p + d = 3561250 <= 3570000 (hypothesis of L13549 clause (a))', P + D == 3561250 <= 3570000)

# ------------------------------------------------------------------ 3. Section 4 closing step
m = 100 * 12**7
a0_lo = F(4, 3) * log2_lower()
F0_upper = (log_upper(F(m)) + 16) / (2 * a0_lo * m) + F(1, 1 << 64)   # exp(-5m/256) < 2^-64 since 5m/256 > 64
check('5m/256 > 64 (so exp(-5m/256) < 2^-64 because log 2 < 1)', F(5 * m, 256) > 64)
value = 12**7 * (1 + F(1, m))**7 * F0_upper
check('12^7 (1 + 1/m)^7 F_0(m) < 1/4 at m = 100 * 12^7', value < F(1, 4))
print(f'      12^7 (1 + 1/m)^7 F_0(m) <= {float(value):.6f}')

# ------------------------------------------------------------------ 4. the schedule
J_EXT = 4000
h_num, h_den = 11, 10
delta, S, V = D, P, wp
previous_delta = None
gate_ok = scale_ok = s_ok = env_ok = late_ok = window_ok = dilation_ok = True
least_gate = None
late_sum = F(0)
late_first = None
for j in range(J_EXT):
    following = delta + -(-delta // 10)
    gate = F(83 * S - 200 * V - 317 * (delta + following), 200)
    least_gate = gate if least_gate is None else min(least_gate, gate)
    gate_ok &= gate > 8
    # (29): d h^j <= delta_j < (d + 10) h^j and 10 delta - 7d/4 - 10 j <= S <= 10 delta - 7d/4, S >= 33 delta/4.
    scale_ok &= D * h_num**j <= delta * h_den**j < (D + 10) * h_num**j
    scale_ok &= 4 * (10 * delta - 10 * j) - 7 * D <= 4 * S <= 4 * 10 * delta - 7 * D and 4 * S >= 33 * delta
    # Section 14.3: n < S_j + delta_j + delta_(j+1) <= 13 delta_j, and 13 delta_j <= 15 delta_(j-1).
    window_ok &= S + delta + following <= 13 * delta
    if previous_delta is not None:
        dilation_ok &= 13 * delta <= 15 * previous_delta
    if j >= 320:
        s_ok &= 100 * S >= 999 * delta and 10 * V <= delta
        env_ok &= V * V * h_den**j <= 34001**2 * j * h_num**j
        # late terms of (37): sqrt(H_j) (sqrt(2^96 delta^-6) + sqrt(eps(delta))), H_j = (97/128)(2V + 1).
        H = F(97, 128) * (2 * V + 1)
        eps = F(2, 1 << (40 * ceil_log2(delta) // 21))
        term = sqrt_up(H * F(1 << 96, delta**6)) + sqrt_up(H * eps)
        late_sum += term
        if late_first is None:
            late_first = term
    S += delta
    V += width(delta)
    previous_delta = delta
    delta = following
check(f'packing gate (33) > 8 for every 0 <= j < {J_EXT}', gate_ok)
print(f'      least gate {least_gate} = {float(least_gate)}')
check(f'(29) scale and length bounds for every 0 <= j < {J_EXT}', scale_ok)
check(f'Section 14.3: S_j + delta_j + delta_(j+1) <= 13 delta_j and 13 delta_j <= 15 delta_(j-1) for j < {J_EXT}',
      window_ok and dilation_ok)
check(f'S_j >= 9.99 delta_j and V_j <= delta_j/10 for 320 <= j < {J_EXT}', s_ok)
check(f'(36) V_j <= 34001 sqrt(j) h^(j/2) for 320 <= j < {J_EXT}', env_ok)
check(f'late terms of (37) for 320 <= j < {J_EXT} sum below the page tail bound 2^-28', late_sum < F(1, 1 << 28))
print(f'      late terms: first (j = 320) {float(late_first):.3e}, sum over 320 <= j < {J_EXT}: {float(late_sum):.3e}'
      f' (page bound 2^-28 = {2.0**-28:.3e})')

print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
```

Command: `grader_checks.py <record>`. Output (exit 0):

```
ok    kernel record: J_h(upper) < 2/p_h at every level 3..17
      least margin 2/p_h - J_h(upper): 8.083e-05 at h = 15; relative to 2/p_h: 3.193e-03
      h = 15: J_h(upper) = 0.0252356222, 2/p_h = 0.0253164557, margin 8.083e-05
      h = 16: J_h(upper) = 0.0223498896, 2/p_h = 0.0224719101, margin 1.220e-04
      h = 17: J_h(upper) = 0.0198578203, 2/p_h = 0.0200000000, margin 1.422e-04
      w(p) = 33438, ceil(log2 p) = 22
ok    shifted Chernoff exponent (w(p)-22)^2/(12(p-22)) >= 41 (7/10) >= 41 log 2, so eps_shift <= 2^-40
      exponent 29.2965 against 41 * 7/10 = 28.7
ok    (39) as written: 89/50 - 2^-18 > 16/9
      margin as written 2.2184e-03; with the kernel eta_22 1.2386e-02
ok    the selected residue r = 27758094806 is a unit mod 3, so every lift y mod 3^q is a unit
ok    q = p + d = 3561250 <= 3570000 (hypothesis of L13549 clause (a))
ok    5m/256 > 64 (so exp(-5m/256) < 2^-64 because log 2 < 1)
ok    12^7 (1 + 1/m)^7 F_0(m) < 1/4 at m = 100 * 12^7
      12^7 (1 + 1/m)^7 F_0(m) <= 0.205581
ok    packing gate (33) > 8 for every 0 <= j < 4000
      least gate 12933/4 = 3233.25
ok    (29) scale and length bounds for every 0 <= j < 4000
ok    Section 14.3: S_j + delta_j + delta_(j+1) <= 13 delta_j and 13 delta_j <= 15 delta_(j-1) for j < 4000
ok    S_j >= 9.99 delta_j and V_j <= delta_j/10 for 320 <= j < 4000
ok    (36) V_j <= 34001 sqrt(j) h^(j/2) for 320 <= j < 4000
ok    late terms of (37) for 320 <= j < 4000 sum below the page tail bound 2^-28
      late terms: first (j = 320) 1.942e-12, sum over 320 <= j < 4000: 3.707e-11 (page bound 2^-28 = 3.725e-09)

FAILURES: none
```

### `drop_one_level.py`

```python
"""Run the reviewer's startup_profile.py (Program 6 of the report) with one kernel level removed from the bootstrap.

Grader's own program.  Usage: drop_one_level.py <path to startup_profile.py> <level h, 3..17>.
It changes exactly two lines of the reviewer's program in memory, so that the
variant drop-h keeps the kernel bounds J_h < 2/p_h for every level 3..17 except h,
and then runs it unchanged otherwise.  The reviewer's file is not modified.
"""

import sys
from pathlib import Path

path, level = sys.argv[1], int(sys.argv[2])
source = Path(path).read_text()
edits = [
    ("assert VARIANT in ('spec', 'no-bootstrap', 'old-row') or VARIANT.startswith('bootstrap-')",
     "assert VARIANT.startswith('drop-')"),
    ("elif VARIANT.startswith('bootstrap-'):\n"
     "    BOOTSTRAP = {h: p for h, p in PAGE_TABLE.items() if h <= int(VARIANT.split('-')[1])}",
     "elif VARIANT.startswith('drop-'):\n"
     "    BOOTSTRAP = {h: p for h, p in PAGE_TABLE.items() if h != int(VARIANT.split('-')[1])}"),
]
for old, new in edits:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
assert 3 <= level <= 17
sys.argv = [path, f'drop-{level}']
exec(compile(source, path, 'exec'), {'__name__': '__main__'})
```

The commands are `drop_one_level.py startup_profile.py 3`, then `8`, `12` and `16`, each taking about 60 s. Outputs: `drop-3` and `drop-8` exit 0; `drop-12` and `drop-16` exit 1, as expected for a level that is load-bearing.

```
variant drop-3: 1683 bins from h = 3, 1729349 row computations, largest ratio to 6*2^96 0.676376544 in (13333993, 13467333)
envelope J_h <= 6*2^96 h^-7 below 2^30: True
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.264082939131725, 1.264082939131725]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.299484028040969; margin below 13/10: 0.000516
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
ok    variant drop-3: gate > 8 for j < 320 and (37) < 13/10
```
```
variant drop-8: 1683 bins from h = 3, 1729349 row computations, largest ratio to 6*2^96 0.676824784 in (13333993, 13467333)
envelope J_h <= 6*2^96 h^-7 below 2^30: True
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.264495719418229, 1.264495719418229]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.299896808327473; margin below 13/10: 0.000103
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
ok    variant drop-8: gate > 8 for j < 320 and (37) < 13/10
```
```
variant drop-12: 1683 bins from h = 3, 1729349 row computations, largest ratio to 6*2^96 0.677092111 in (13333993, 13467333)
envelope J_h <= 6*2^96 h^-7 below 2^30: True
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.264740266670922, 1.264740266670922]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.300141355580165; margin below 13/10: -0.000141
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
FAIL  variant drop-12: gate > 8 for j < 320 and (37) < 13/10
```
```
variant drop-16: 1683 bins from h = 3, 1729349 row computations, largest ratio to 6*2^96 0.677651799 in (13333993, 13467333)
envelope J_h <= 6*2^96 h^-7 below 2^30: True
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.265213278907648, 1.265213278907648]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.300614367816892; margin below 13/10: -0.000614
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
FAIL  variant drop-16: gate > 8 for j < 320 and (37) < 13/10
```
