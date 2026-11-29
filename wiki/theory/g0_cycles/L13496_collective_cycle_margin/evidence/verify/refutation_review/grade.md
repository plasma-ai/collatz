---
name: theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/grade
title: "Grade: refutation review of claim L13496"
desc: |
  Grade of the refutation-charge review of L13496, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the three weakest steps, reruns of the
  frozen evidence and the reviewer's programs, a third computation of the
  certificate, rulings on the findings with two required and two optional
  corrections word for word. Grade pass; accepted verdict
  refutation-failed; tier 1 asserted as of 2026-11-29 on the conditions
  it lists, among them that the hypothesis (H68) is assumed and not
  certified.
tags: []
sources: []
created: 2026-11-29T11:13:03Z
updated: 2026-11-29T11:13:03Z
---

# Grade: refutation review of claim L13496

***

## Role and independence

- **Role.** I am a fresh-context grader. I am not the author of the claim and not its reviewer, and I had no part in building either. I was given only `grading_assignment.md` and the files it names. Model: Claude Opus 5.5. Date of grade: 2026-11-29.
- **What I read, in full.** `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`.
- **What I did not open.** I opened no file of the frozen checkout, no library page and no other claim. I did not open the reviewer's scratch folder either, although it sits beside the grader's scratch folder. I did no web search and used no network.
- **Other context.** At the start I was shown the organisation's general agent instructions. They say nothing about this claim, and I used them only for the command rules and the writing style. The hand-off message held:
  - my role and my read set;
  - the frozen checkout and its evidence command;
  - the grader's scratch folder and the command rules;
  - a description of how the reviewer received its assignment;
  - one fact about the checkout, recorded in the next item.

  It held no mathematical content.

- **The checkout.** Since the freeze, later work on other folders of the repository has been merged into the frozen checkout. The commissioner reports that it compared the checkout with the frozen revision and found no difference in the claim's own folder or in the `tools` package that `main.py` imports. I could not verify this, because I may not open the checkout or run git. One check of mine supports it: the extracted `main.py`, run from the grader's scratch folder, prints output byte-identical to the checkout's program in both modes (E3).
- **What I ran.** Every run used `nice -n 19` and the checkout's interpreter, one program at a time.
  - **E1. The frozen evidence.** I ran the exact command given, in full mode and with `--quick`. Both printed `ALL CHECKS PASS` (54 checks and 47 checks) and exited 0. I ran each mode twice more: once to save its output, and once with the shell's `time` keyword in front.
  - **E2. The reviewer's four programs.** I copied each one verbatim from `report.md`, and `compare_copies.py` confirmed that each copy is byte-identical to its fenced block. Each program printed exactly the output shown in the report and exited 0.
  - **E3. The extracted evidence program.** I ran a byte copy of `subject/evidence/main.py` in both modes through `run_timed.py`, which blocks bytecode writes. Its output is byte-identical (`cmp`) to the checkout program's output in both modes.
  - **E4. My own computation.** `grade_check.py` computes the certificate by a third route and checks remark 1 of section 9.
  - **E5. The corrections.** `check_corrections.py` confirms that each correction in section 5 below applies mechanically.

  Nothing was written outside the grader's scratch folder, apart from whatever the prescribed evidence command itself writes in the checkout. After all the runs, a search of the assignment folder found no new file.

## 1. The assignment checked against `independence.md`

1. **Refutation charge.** Present in section 1, with the required wording.
2. **Statement, convention and consumed rows.** All three are present. The list of consumed rows says "none", and that is correct for the frozen bytes. The subject makes five outside references, and none of them is consumed:
   - the flat-cycle ruling link in the Statement section, which supplies terminology only (m, R and flatness are defined in full in the statement itself);
   - Barina's 2020 report, which is the named source of (H68), an explicit hypothesis;
   - Barina's 2025 report, which the proof says it does not use;
   - Khinchin's Theorems 8 and 9, cited in a remark the proof does not use;
   - claim L13498, named in a comment in `main.py` as the family of the rational test cycles. The program builds those cycles itself and raises an error if one does not close.
3. **Exact subject and extraction cut.** The paths and the freeze time (2026-11-29, 10:23:34Z) are given, and by the repository's convention they name the subject.
   - The extraction carries the `statement:` field, the Statement section (conventions and scope), the proof, the evidence index and the evidence program.
   - It carries no `evidence/verify/` material, no sentence recounting an earlier review, and no premise rows (none are consumed).
   - The card's Standing, Status, History, Roadmap, tier and table are excluded.
   - The Statement section's words "see Standing" point to the Standing text without quoting it. The gloss on the flat-cycle link is terminology.

   The cut is correct.
4. **Contract and checklist.** `contract.md` states that it is copied whole. It contains the report contract, the rules on independent routes, the grading rules, the seven canonical failure modes, the twelve named patterns, the two neighbouring disciplines and the repository's addition. Its links to other pages are references, not shortened substitutes.
5. **Durable home.** Named.
6. **Dependency check.** Stated in section 6.
7. **Batch or second cycle.** Not applicable: this is a single claim in its first cycle.

**Exclusions.** Nothing excluded was supplied to the reviewer. Section 2 of the assignment says that (H68) is a hypothesis and that its published computation is outside the subject. That is a scope decision, and it matches the contract's rule that an explicit hypothesis is assumed, not certified. The list of attack targets repeats subject content and suggests directions to attack. It contains no advocacy. The hand-off message restated the charge and carried no mathematical content.

**Defects.**

- **D1.** The assignment says the named checkout "stands at the frozen revision". It does not, as a whole: other folders have changed since the freeze. This is immaterial, for three reasons:
  - the claim's folder and `tools` are byte-identical to the frozen text, as the commissioner reports;
  - the extraction that the reviewer read prints output byte-identical to the checkout's program (E3);
  - every load-bearing number was reproduced by programs that use exact arithmetic and the standard library only, so no installed package affects them.
- **D2.** The assignment puts the computation behind (H68) outside the subject. It does not say how to treat the clause of the `statement:` field that attributes (H68) to that computation. The reviewer flagged the clause, and I rule on it in section 4. This defect does not void the assignment.

**Ruling.** The assignment is valid.

## 2. The report checked against the contract

- **Subject block.** It gives the role, model, paths, freeze time, scope, convention, reasoning, code location and a general rerun form. Present.
- **Independence section.** It covers separation from the author, the material read, the material not opened, the subject's integrity and exposure. Present.
- **Parts (a) to (e).** All five are present under clear headings.
- **Checklist.** There is a verdict for all seven canonical modes, the repository's addition, all twelve named patterns and both disciplines. The inapplicable items are marked as such.
- **Attacks.** Part (d) shows six attacks and says why each failed.
- **Code.** All four programs are given in fenced blocks, each with its command and its output. I reproduced every output exactly (E2).

Points that do not void the report:

- **R1.** The report says the hand-off message held only command rules, paths and the role. The message also restated the charge. That restatement carries no mathematical content, so the omission is immaterial.
- **R2.** The report quotes absolute paths outside the repository: the checkout's location and the reviewer's scratch folder. These paths contain a home-directory user name and a folder name tied to one session. The general rerun form in its subject block names neither. The contract does not forbid such paths, but filed records should not carry session identifiers. Whether the filed copy is redacted is for the integrator to decide.
- **R3.** The report covers Lemma 4.1 (iii) and (iv) thinly. It relies on a general statement that the proof was checked line by line, the identity test in the q-models and the failure witness at q = 3. I re-derived the lemma myself (section 3). It is not among the weakest steps, so part (c) does not require it.
- **R4.** I amend two checklist verdicts:
  - "Reproducibility notes are claims" is a failure, not a pass with notes. One sentence about what the evidence covers is false (F9). The failure is confined to that sentence and is repaired by correction C2.
  - "Consequence sentences are claim surfaces" missed one sentence of remark 1 of section 9 (G1). It is not load-bearing, and its correction is optional.

**Ruling.** The report meets the contract and is not void.

On materiality: no excluded content reached the reviewer. The general agent instructions it disclosed hold nothing about this claim, so there is no exposure to rule on.

## 3. My own re-derivations and checks

**W1. Counting, clause (a).**

- Take a real V ≥ 1 and the integer j with 2^j ≤ V < 2^(j+1).
- T permutes each cycle, and distinct cycles are disjoint, so T^j is injective on P and maps P into P. The points x of P in [1, V] with T^j(x) < V/3 therefore map injectively into P ∩ [1, V/3]. There are at most F(V/3) of them.
- For any start x, let o be the number of odd steps among the first j. The formula of Lemma 2.2 gives 2^j T^j(x) = 3^o x + c, where c is the sum of 3^(o−a) 2^(s_a) over the odd positions s_a. Since the a-th odd position is at most j − 1 − (o − a), c ≤ 2^(j−o)(3^o − 2^o).
- For x < 2^(j+1) this gives T^j(x) < 2·3^o + 3^o = 3^(o+1). So for the remaining points, V/3 ≤ T^j(x) forces 3^(o+2) > V ≥ 2^j.
- The parity word of length j matches classes modulo 2^j one to one with words. So exactly binom(j, o) classes have o odd steps. Each class holds at most two integers of [1, V]: r and r + 2^j are at most V, but r + 2^(j+1) > V.
- Put α = log_3 2 and s = 17/10. Every term of the binomial tail satisfies s^(o+2−jα) > 1. Weighting each term by that factor and summing over all o gives the bound s²((1 + s)s^(−α))^j.
- 3^6309 < 2^10000 gives α > 6309/10000. Then 27^10000 < 2^9500 · 17^6309 · 10^3691 gives (1 + s)s^(−α) < 2^(19/20). I checked the direction of each step.
- So F(V) ≤ F(V/3) + 5.78 V^(19/20). The induction on floor(log_3 V) starts from F = 0 below 3. It closes because 3^19 · 2^20 ≥ 5^20 gives 10 · 3^(−19/20) ≤ 4.

**W2. The certificate and the quarter, clause (b) second sentence.**

- Lemma 6.1 uses (H68) exactly as stated. A point of P has a cycle, not 1, in its orbit, so it is at least 2^68. Since V_66 = (3/4) · 2^68, this gives F_j = 0 for j ≤ 66.
- For 1 ≤ r ≤ 2^j, the integers of [1, V_j] in the class of r are r, r + 2^j and r + 2^(j+1). Their differences are prime to 3, so one of them is a multiple of 3. A multiple of 3 cannot be in P, because a point of P satisfies 2^(h+1)x = 3u + 1. So each class holds at most two points of P.
- For x ≤ V_j the bound gives T^j(x) < 3^o(3 + 2^(−o)). So T^j(x) > V_(j−d) makes the defining inequality of o_*(j, d) hold at o, and o ≥ o_* follows from minimality alone. The proof needs no monotonicity. The evidence's bisection does need it, and it holds because 3^(o+1) + (3/2)^o increases with o. The bound o_* ≤ j + 1 holds because 3^(j+1) > 2^(j−d).
- By Tonelli's theorem, the sum of 1/x over P equals the integral of F(V)V^(−2). That integral is at most the sum over j ≥ 67 of F_j/V_j, because F ≤ F_j on [V_(j−1), V_j] and the integral of V^(−2) over that interval is exactly 1/V_j.
- The finite part (j ≤ 400) is below 684/1000. The tail is below 10 · 2^(−20)/(2^(1/20) − 1), which is below 300/2^20 since 31^20 < 2 · 30^20.
- So the total is below 685/1000, which is below 56/81. And 56/81 is a partial sum of the positive series 2 artanh(1/3) = ln 2, so it is below ln 2.
- Hence the sum of the margins is below 1/4. Each margin is positive, so each lies in (0, 1/4). Then n is an integer in (Kθ, Kθ + 1/4), and Kθ is not an integer, so n = ceil(Kθ).

**W3. The flat clause and the density, clause (c).**

- Flatness puts the m run starts in [z, mz]. Claim (a) then gives m ≤ 10(mz)^(19/20), so z ≥ 10^(−20/19) m^(1/19).
- If z ≤ K, every run start is at most mz ≤ K². A run that starts at y has exactly v2(y + 1) points. So 2^(k_i) ≤ K² + 1 ≤ 4K², and K = Σ k_i ≤ 2m log2(2K).
- If z > K, then directly z_0(K) < (K/2)^(1/19) < K < z.
- Lemma 4.1 (iv) and section 5 with Z = z give η_C < (50/ln 2) z^(−1/20) ≤ B(K).
- B(K) decreases because ln(2K)/K has derivative (1 − ln(2K))/K², which is negative when K > e/2.
- **Density.** For large K, 0 < η_C < 1 forces n = ceil(Kθ), and then ceil(Kθ) − Kθ = η_C < ε. Two such K differ by an h with hθ within ε of an integer. The least such h tends to infinity because θ is irrational. The K below the threshold are counted, not dropped.

**Other steps checked by hand.**

- Sections 1.1 to 1.6 and Lemma 2.1 are correct.
- Lemma 4.1 is correct:
  - an even point contributes 1/x to the sum of 1/T(x) − 1/x, and an odd point contributes −(x+1)/(x(3x+1));
  - (x+1)/(x(3x+1)) − 1/(3x) = 2/(3x(3x+1)) > 0;
  - log2(1 + u) < u/ln 2.
- Section 5 has one false sentence, discussed under F2. Its conclusion holds.
- In the evidence, `tails[min(odd, j + 1)]` would silently hide a threshold above j + 1. Lemma 7.2 proves that this cannot happen, the bisection construction raises an error if it did, and both constructions agree. No change is needed.
- Remark 2 is correct. For odd k ≥ 3, q_(k+1) ≥ 12. Since 0 < p_k − q_kθ < 1, ceil(q_kθ) = p_k. And B(K) ≥ 81 K^(−1/380) > 1/K.
- Remark 3 is correct: V_(f−2) < 2^f ≤ V_(f−1).
- On the 2-adic item: the evidence's rational cycles only illustrate the algebra of Lemma 4.1, which section 4 proves for integer cycles. Nothing is carried over from those cycles to the integers.

**Computations.**

- E1 to E3 are described above. The certificate's sum is 0.68352701449828…. The mass bound is 0.683813…. All nine rows of the floor table are decided.
- **E4, the third route.**
  - Binomial rows are built by Pascal's additive rule, row from row. The evidence uses `math.comb`, and the reviewer used the multiplicative recurrence.
  - Each threshold o_* is located from a floating-point estimate of (j − d) log_3 2, then certified by two exact comparisons: the inequality holds at o_* and fails at o_* − 1. The left side increases strictly with o, so this proves o_* is the least such o. The evidence uses an ascending linear search and a bisection, and the reviewer used a descending search.
  - Tails are suffix sums.
  - The results:
    - the sum is 0.68352701449828674960…, equal to the reviewer's 20 decimals;
    - b_67, b_68 and b_100 equal the reviewer's values;
    - the total with the tail is 0.683813… < 685/1000;
    - the spare is at least 1.3466 % of ln 2;
    - with a floor of 2^67 the bound is 0.695674… > ln 2.
  - All four routes share only the recursion of Lemma 7.2. I verified it in W2, and the reviewer tested it against T for j ≤ 16 (I reran that test).
  - Each leg can fail. The bracket and the digits fail on any change to a b_j; for example, three points per class give 1.0256. The floor leg fails if the weaker floor gave a mass below ln 2.
- **Timing.** On this machine, under `nice -n 19`:
  - the full evidence run takes 1.76 s in total;
  - the `--quick` run takes 1.00 s in total, and 0.995 s inside the process;
  - start-up of the interpreter alone takes 0.03 s.

## 4. Rulings on the findings

- **F1 (clause (a) holds, with exact constants): accepted.** Reproduced, including Lemma 3.1 for j ≤ 1200 and the tightest ratio, (4.84e-9)^(1/20) ≈ 0.385 at j = 3. The reviewer's observation is also right: no computation below 10^20 can test (a), because there F(V) ≤ V ≤ 10 V^(19/20). No change.
- **F2 (empty-set slip in section 5): accepted, and stronger than "cosmetic".** "Every finite set of them has … < …" is false for the empty set whenever no nontrivial cycle has a point ≥ Z. In particular, it is false for every Z if no nontrivial cycle exists, which is the expected case. The conclusion "at most" survives, because the empty sum is 0. Correction **C1**. The verdict does not depend on it; the tier does.
- **F3 (certificate reproduced): accepted.** Reproduced by my third route (E4).
- **F4 (floor 2^67 fails, so (H68) is needed at full strength): accepted.** Reproduced: 0.695674 > ln 2. This is not a defect.
- **F5 (from the total to every cycle): accepted.** Re-derived in W2.
- **F6 (clause (c) holds): accepted.** Re-derived in W3, including B(1) = B(2) and that K = 1 falls in the case z > K.
- **F7 ((H68) is used only where stated): accepted.** (H68) enters only through Lemma 6.1, which sets b_j = 0 for j ≤ 66 and makes the integrand vanish on [1, V_66], and through Step 7 of section 8. Step 6 reuses only the integer argument at the end of section 7.
- **F8 (the section 9 remarks are correct): accepted, with one exception (G1).** The constant lies in (81.42, 81.43). K_* lies in (4.807, 4.808) · 10^958. The convergent facts hold for odd k = 3 to 37. The value at Z = 2^68 lies in (6.83, 6.84).
- **F9 (section 10 overstates what the evidence covers): accepted.** `main.py` contains no check about convergents. A search for "convergent", "continued", "Khinchin" and "q_(k" finds nothing. The sentence is a false statement about what the harness covers, so it is a failure of the named pattern, confined to a sentence the proof does not rest on. I chose the text fix over adding a check: the proof does not use remark 2, and the reviewer's exact computation already confirms its numbers. Correction **C2**. The verdict does not depend on it; the tier does.
- **F10 (some legs have no failing input): accepted as an observation. No change is required.** The pair-map control and the fixtures are labelled as controls and fixtures. They show that a hypothesis is needed, and no conclusion rests on them.
- **F11 (quick-mode runtime): accepted as an observation.** I measured 1.00 s against the docstring's "under 1 s". The figure depends on the machine. Optional correction **C4**.
- **F12 (the `statement:` field and the Statement section agree): accepted.** I compared them sentence by sentence and found no mathematical difference.
- **Ruling on the reviewer's flag (the clause "which the published verification below 2^68 supplies").** No change to the `statement:` field is required.
  - The clause is an attribution: it says where (H68) comes from. It leaves the "Under (H68)" condition on both sentences that use (H68), so no conditional conclusion is presented as unconditional. That is the contract's test.
  - The clause consumes no claim of the corpus.
  - But neither the review nor this grade checked the clause, and neither could: the source and its library page were outside both read sets, and section 6 of the proof says the computation is not audited.
  - So the tier below covers the two "Under (H68)" sentences only as implications from (H68), and it does not cover the attribution. The card's Standing must say both. The attribution is consistent with the repository's checklist addition, which treats the published range of starts (about 2^71) as the finite verification for base cases.
- **F13 (no counterexample in the (3x + q)/2 models): accepted.** Reproduced. The steps that depend on q are named correctly: the bound of Lemma 2.2, (2a), section 1.5, and the q = 1 forms of Lemma 4.1 (i) and (iv).
- **F14 (independent routes): accepted.** Distinct primitives were used, and each bug class is named with the route that guards against it.
- **G1 (my own finding): remark 1 of section 9 is too broad.** "For K <= K_*, … the flat clause adds nothing to claim (b)" holds only under (H68).
  - Without (H68), at K = 10^800 ≤ K_* we have 1/4 < B(K) < 1. This is proved by exact comparisons in E4:
    - 81 < 50 · 10^(1/19)/ln 2 < 82;
    - 82^380 · 2 · 8003 < 3 · 10^800;
    - 324^380 · 2 > 10^800.
  - So clause (c) gives every flat nontrivial cycle with that K the equation n = ceil(Kθ). Claim (b) does not give this without (H68).
  - Correction **C3** is optional. The proof does not use the remark.

## 5. Corrections

All four corrections lie **outside the `statement:` field**. Each old text is a run of whole lines and occurs exactly once in its file (E5). The grade and the verdict depend on none of them. **The tier assertion depends on C1 and C2. C3 and C4 are optional.**

**C1 (F2), required for the tier.** File `wiki/theory/g0_cycles/L13496_collective_cycle_margin/_proof.md`, section 5.

Old:
```text
    sum of eta_C  <  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),
```
New:
```text
    sum of eta_C  <=  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),
```
Step 4 of section 8 keeps its strict "<", because it applies Lemma 4.1 (iv) to a single, nonempty cycle.

**C2 (F9), required for the tier.** Same file, section 10.

Old:
```text
the total and the `1/4`; the table and the remarks of section 9; Lemma
4.1 on three positive rational cycles of `T`; and controls that fail
when a hypothesis is dropped. It does not rerun the published
```
New:
```text
the total and the `1/4`; the table and the first and third remarks of
section 9 (the second, on convergents, is not checked); Lemma 4.1 on
three positive rational cycles of `T`; and controls that fail when a
hypothesis is dropped. It does not rerun the published
```

**C3 (G1), optional.** Same file, section 9, first remark.

Old:
```text
`min(1/4, B(K)) = 1/4`, and the flat clause adds nothing to claim (b).
```
New:
```text
`min(1/4, B(K)) = 1/4`, and under (H68) the flat clause adds nothing
to claim (b).
```

**C4 (F11), optional.** File `wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py`, module docstring. No check changes.

Old:
```text
Runtime: about 2 s full; under 1 s with --quick, which shortens the lemma
```
New:
```text
Runtime: about 2 s full; about 1 s with --quick, which shortens the lemma
```

## 6. Grade and verdict

**Grade: pass.** **Accepted verdict: refutation-failed.**

Every sentence of clauses (a), (b) and (c) survives:

- my re-derivation of the weakest steps;
- the reruns of the frozen evidence and of the reviewer's programs;
- a third exact computation of the certificate.

The defects found are confined to sentences outside the `statement:` field, and none of them carries part of the proof.

## 7. Tier

**Tier 1 is asserted as of 2026-11-29 for claim L13496, under these conditions:**

1. The tier covers the `statement:` field exactly as frozen on 2026-11-29 at 10:23:34Z. Any change to that field leaves the repaired statement without this tier.
2. (H68) is assumed, not certified. The two sentences that begin "Under (H68)" are warranted only as implications from (H68). The clause "which the published verification below 2^68 supplies" is the author's attribution, and this record does not certify it. The card's Standing paragraph must say so.
3. Corrections C1 and C2 are made exactly as given in section 5. The card must disclose them as the places where the current text differs from the reviewed text. If C3 or C4 is made, it must be disclosed in the same way.
4. The commissioner's report is correct that, in the frozen checkout, the claim's folder and the `tools` package are byte-identical to the frozen text.
5. The tier depends on no other claim's standing. The frozen statement and proof consume no claim.
6. I was not given the tier law, so I assert the tier only under the grading rules in `contract.md` and `independence.md`. Any further requirement of that law, such as a rerun of the evidence from a clean checkout at integration, must be met by the integrator.

There are two checks I could not make, because the card was outside my read set; the integrator must make them:

- every card sentence that quotes this grade or the review must match it;
- the card's table of floors must match the nine truncations and decisions pinned in `main.py`.

## Programs

All of these programs ran from the grader's scratch folder with the command form `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/<file> [arguments]`.

### grade_check.py

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/grade_check.py`

```python
#!/usr/bin/env python3
"""Grader's own checks for claim L13496.

1. The section-7 certificate by a third route, distinct from the evidence's
   two constructions and from the reviewer's:
   - binomial rows by Pascal's additive rule, each row built from the one
     before (no math.comb, no multiplicative recurrence), each row checked
     to sum to 2^j;
   - o_*(j, d) located from a floating-point estimate of (j - d) log_3 2 and
     then certified by two exact comparisons: the predicate
     3^o (3 * 2^o + 1) >= V_(j-d) 2^o holds at o_* and fails at o_* - 1.
     The predicate reads 3^(o+1) + (3/2)^o >= V_(j-d), whose left side
     increases strictly in o, so the two comparisons make o_* the least o;
   - each upper tail as a suffix sum of the row, accumulated from o = j down;
   - b_j by the recursion of Lemma 7.2 with b_j = 0 through j = 66;
   - the sum compared with 683/1000 and 684/1000 by integer
     cross-multiplication, and its first 20 decimals printed.
2. The same with b_j = 0 only through j = 65 (a floor of 2^67): with the
   tail the bound must exceed ln 2.
3. ln 2 bracketed by the positive series 2 artanh(1/3) and its geometric
   remainder; 56/81 < ln 2; the total below 685/1000; the quarter.
4. Remark 1 of section 9 read without (H68): at K = 10^800 the bound
   B(K) = c (2 log2(2K) / K)^(1/380), c = 50 10^(1/19) / ln 2, lies strictly
   between 1/4 and 1, by exact comparisons: 81 < c < 82 from the ln 2
   bracket (19th powers); log2(2K) < 1 + 8000/3 from 2^10 > 10^3;
   B(K) < 1 from 82^380 * 2 * 8003 < 3 * 10^800; B(K) > 1/4 from
   324^380 * 2 > 10^800.
"""

import math
import sys
from fractions import Fraction

sys.dont_write_bytecode = True

LAST = 400
DROPS = (1, 2, 3, 4)
LOG3_2 = math.log(2) / math.log(3)
FAILURES = []
# values printed in the reviewer's report, compared at the end
REPORTED_B = {
    67: 7349199705890754448,
    68: 18700603884912861120,
    100: 29269564332015368644491292496,
}
REPORTED_DIGITS = "0.68352701449828674960"


def check(label: str, ok: bool) -> None:
    """Print one check and record a failure."""
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILURES.append(label)


def reaches(j: int, d: int, o: int) -> bool:
    """Return whether 3^o (3 * 2^o + 1) >= V_(j-d) 2^o, V_i = 3 * 2^i."""
    return 3**o * ((3 << o) + 1) >= (3 << (j - d)) << o


def threshold(j: int, d: int) -> int:
    """Return o_*(j, d) from an estimate, certified by two exact comparisons."""
    o = max(0, int((j - d) * LOG3_2) - 1)
    while not reaches(j, d, o):
        o += 1
    while o > 0 and reaches(j, d, o - 1):
        o -= 1
    if not (reaches(j, d, o) and (o == 0 or not reaches(j, d, o - 1))):
        raise ArithmeticError(f"threshold not certified at j = {j}, d = {d}")
    if o > j + 1:
        raise ArithmeticError(f"threshold above j + 1 at j = {j}, d = {d}")
    return o


def certificate(zero_through: int) -> tuple[int, dict[int, int]]:
    """Return the numerator over 3 * 2^LAST and the bounds b_j."""
    row = [1]
    bounds: dict[int, int] = {}
    for j in range(1, LAST + 1):
        row = [1] + [row[o - 1] + row[o] for o in range(1, j)] + [1]
        if sum(row) != 1 << j:
            raise ArithmeticError(f"row {j} does not sum to 2^j")
        if j <= zero_through:
            continue
        suffix = [0] * (j + 2)
        for o in range(j, -1, -1):
            suffix[o] = suffix[o + 1] + row[o]
        bounds[j] = min(
            (bounds[j - d] if j - d > zero_through else 0)
            + 2 * suffix[threshold(j, d)]
            for d in DROPS
        )
    numerator = 0
    for j in range(LAST, zero_through, -1):
        numerator += bounds[j] << (LAST - j)
    return numerator, bounds


def decimals(numerator: int, denominator: int, digits: int) -> str:
    """Return the decimal truncation of a positive fraction."""
    scaled = numerator * 10**digits // denominator
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def ln2_bracket(terms: int = 40) -> tuple[Fraction, Fraction]:
    """Return rationals below and above ln 2 = 2 artanh(1/3)."""
    low = sum(Fraction(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(terms))
    omitted = Fraction(2, (2 * terms + 1) * 3 ** (2 * terms + 1))
    return low, low + omitted * Fraction(9, 8)


def main() -> int:
    """Run every check and return the exit status."""
    denominator = 3 << LAST
    tail = Fraction(300, 2**20)
    ln2_low, ln2_high = ln2_bracket()

    print("1. Certificate, third route (Pascal rows, certified thresholds)")
    numerator, bounds = certificate(66)
    check(
        "683/1000 < sum_(j=67..400) b_j / V_j < 684/1000",
        683 * denominator < 1000 * numerator < 684 * denominator,
    )
    digits = decimals(numerator, denominator, 20)
    print(f"  sum = {digits}...")
    print(f"  b_67 = {bounds[67]}, b_68 = {bounds[68]}")
    check("first 20 decimals equal the reviewer's printed value", digits == REPORTED_DIGITS)
    check(
        "b_67, b_68, b_100 equal the reviewer's printed values",
        all(bounds[j] == value for j, value in REPORTED_B.items()),
    )
    check("first 8 decimals equal the evidence's pinned 0.68352701", digits[:10] == "0.68352701")
    total = Fraction(numerator, denominator) + tail
    print(f"  with the tail 300/2^20: {decimals(total.numerator, total.denominator, 6)}...")

    print("2. Floor 2^67: b_j = 0 only through j = 65")
    weak, _ = certificate(65)
    weak_total = Fraction(weak, denominator) + tail
    print(f"  with the tail: {decimals(weak_total.numerator, weak_total.denominator, 6)}...")
    check("the floor-2^67 bound exceeds ln 2", weak_total > ln2_high)

    print("3. ln 2, the total and the quarter")
    check("ln 2 bracket is ordered and narrow", ln2_low < ln2_high < ln2_low + Fraction(1, 10**30))
    check("56/81 < ln 2", Fraction(56, 81) < ln2_low)
    check("sum + 300/2^20 < 685/1000 < 56/81", total < Fraction(685, 1000) < Fraction(56, 81))
    check("685/1000 / (4 ln 2) < 1/4", Fraction(685, 1000) < ln2_low)
    spare = (ln2_low - total) / ln2_high
    print(f"  spare fraction of ln 2 at least {float(spare):.6f}")

    print("4. Remark 1 without (H68): 1/4 < B(10^800) < 1")
    c_above_81 = 50**19 * 10 > (81 * ln2_high) ** 19
    c_below_82 = 50**19 * 10 < (82 * ln2_low) ** 19
    check("81 < 50 10^(1/19) / ln 2 < 82 (19th powers)", c_above_81 and c_below_82)
    check("log2 10 < 10/3: 2^10 > 10^3", 2**10 > 10**3)
    check("B(10^800) < 1: 82^380 * 2 * 8003 < 3 * 10^800", 82**380 * 2 * 8003 < 3 * 10**800)
    check("B(10^800) > 1/4: 324^380 * 2 > 10^800", 324**380 * 2 > 10**800)

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
1. Certificate, third route (Pascal rows, certified thresholds)
  [ok] 683/1000 < sum_(j=67..400) b_j / V_j < 684/1000
  sum = 0.68352701449828674960...
  b_67 = 7349199705890754448, b_68 = 18700603884912861120
  [ok] first 20 decimals equal the reviewer's printed value
  [ok] b_67, b_68, b_100 equal the reviewer's printed values
  [ok] first 8 decimals equal the evidence's pinned 0.68352701
  with the tail 300/2^20: 0.683813...
2. Floor 2^67: b_j = 0 only through j = 65
  with the tail: 0.695674...
  [ok] the floor-2^67 bound exceeds ln 2
3. ln 2, the total and the quarter
  [ok] ln 2 bracket is ordered and narrow
  [ok] 56/81 < ln 2
  [ok] sum + 300/2^20 < 685/1000 < 56/81
  [ok] 685/1000 / (4 ln 2) < 1/4
  spare fraction of ln 2 at least 0.013466
4. Remark 1 without (H68): 1/4 < B(10^800) < 1
  [ok] 81 < 50 10^(1/19) / ln 2 < 82 (19th powers)
  [ok] log2 10 < 10/3: 2^10 > 10^3
  [ok] B(10^800) < 1: 82^380 * 2 * 8003 < 3 * 10^800
  [ok] B(10^800) > 1/4: 324^380 * 2 > 10^800
ALL PASS
```

### check_corrections.py

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/check_corrections.py <the assignment folder>/subject`

```python
#!/usr/bin/env python3
"""Check that each correction of the grade applies mechanically.

Usage: check_corrections.py <subject folder>

For each correction, the old text must occur exactly once in its file of the
frozen extraction. The replaced file is not written; the new text and its
longest line are printed.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True

CORRECTIONS = [
    (
        "C1",
        "_proof.md",
        "    sum of eta_C  <  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),\n",
        "    sum of eta_C  <=  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),\n",
    ),
    (
        "C2",
        "_proof.md",
        "the total and the `1/4`; the table and the remarks of section 9; Lemma\n"
        "4.1 on three positive rational cycles of `T`; and controls that fail\n"
        "when a hypothesis is dropped. It does not rerun the published\n",
        "the total and the `1/4`; the table and the first and third remarks of\n"
        "section 9 (the second, on convergents, is not checked); Lemma 4.1 on\n"
        "three positive rational cycles of `T`; and controls that fail when a\n"
        "hypothesis is dropped. It does not rerun the published\n",
    ),
    (
        "C3",
        "_proof.md",
        "`min(1/4, B(K)) = 1/4`, and the flat clause adds nothing to claim (b).\n",
        "`min(1/4, B(K)) = 1/4`, and under (H68) the flat clause adds nothing\n"
        "to claim (b).\n",
    ),
    (
        "C4",
        "evidence/main.py",
        "Runtime: about 2 s full; under 1 s with --quick, which shortens the lemma\n",
        "Runtime: about 2 s full; about 1 s with --quick, which shortens the lemma\n",
    ),
]


def main() -> int:
    """Check every correction and return the exit status."""
    folder = Path(sys.argv[1])
    bad = 0
    for name, relative, old, new in CORRECTIONS:
        text = (folder / relative).read_text()
        count = text.count(old)
        bad += count != 1
        widest = max(len(line) for line in new.split("\n"))
        print(f"{name} in {relative}: old text occurs {count} time(s); new widest line {widest}")
        for line in text.replace(old, new).split("\n"):
            if line and line in new:
                print(f"    {line}")
    print("ALL APPLY" if bad == 0 else f"{bad} corrections do not apply")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
C1 in _proof.md: old text occurs 1 time(s); new widest line 70
        sum of eta_C  <=  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),
C2 in _proof.md: old text occurs 1 time(s); new widest line 69
    the total and the `1/4`; the table and the first and third remarks of
    section 9 (the second, on convergents, is not checked); Lemma 4.1 on
    three positive rational cycles of `T`; and controls that fail when a
    hypothesis is dropped. It does not rerun the published
C3 in _proof.md: old text occurs 1 time(s); new widest line 68
    `min(1/4, B(K)) = 1/4`, and under (H68) the flat clause adds nothing
    to claim (b).
C4 in evidence/main.py: old text occurs 1 time(s); new widest line 73
    Runtime: about 2 s full; about 1 s with --quick, which shortens the lemma
ALL APPLY
```

### compare_copies.py

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/compare_copies.py <the assignment folder>/report.md <the grader's scratch folder>`

```python
#!/usr/bin/env python3
"""Compare copied programs with the fenced python blocks of a report.

Usage: compare_copies.py <report.md> <folder with the copies>

For each heading "### <name>.py" in the report, the first ```python block
after it is compared byte for byte with <folder>/<name>.py.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True


def blocks(report: str) -> dict[str, str]:
    """Return the first python block under each '### <name>.py' heading."""
    found = {}
    lines = report.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("### ") and line.strip().endswith(".py"):
            name = line[4:].strip()
            j = i + 1
            while lines[j] != "```python":
                j += 1
            k = j + 1
            while lines[k] != "```":
                k += 1
            found[name] = "\n".join(lines[j + 1 : k]) + "\n"
            i = k
        i += 1
    return found


def main() -> int:
    report = Path(sys.argv[1]).read_text()
    folder = Path(sys.argv[2])
    bad = 0
    for name, text in blocks(report).items():
        copy = (folder / name).read_text()
        same = copy == text
        bad += not same
        print(f"{name}: {len(text)} bytes in the report, identical copy: {same}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
review_certificate.py: 9436 bytes in the report, identical copy: True
review_lemmas.py: 5048 bytes in the report, identical copy: True
review_transcendental.py: 8190 bytes in the report, identical copy: True
review_qmodel.py: 6748 bytes in the report, identical copy: True
```

The four copies were then run with the command form above, and each printed exactly the output shown under it in `report.md`, with exit status 0.

### run_timed.py

`extracted_main.py` is a byte copy of `subject/evidence/main.py` in the grader's scratch folder.

Commands:

- `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/run_timed.py <the grader's scratch folder>/extracted_main.py > out_extracted_full.txt`, and the same with `--quick` appended, written to `out_extracted_quick.txt`;
- the frozen evidence command, with standard output saved to `out_frozen_full.txt` and `out_frozen_quick.txt`;
- `cmp` on each pair of files.

```python
#!/usr/bin/env python3
"""Run a Python script in this process, without writing bytecode, and time it.

Usage: run_timed.py <script> [arguments...]

The script runs as __main__ with the given arguments. Its exit status is
passed through, and the time spent inside the script (excluding interpreter
and uv start-up) is printed to stderr.
"""

import runpy
import sys
import time

sys.dont_write_bytecode = True


def main() -> int:
    path = sys.argv[1]
    sys.argv = [path] + sys.argv[2:]
    start = time.perf_counter()
    code = 0
    try:
        runpy.run_path(path, run_name="__main__")
    except SystemExit as exit_:
        code = exit_.code if isinstance(exit_.code, int) else 1
    elapsed = time.perf_counter() - start
    print(f"in-process time: {elapsed:.3f} s, exit status {code}", file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on:

```
in-process time: 1.947 s, exit status 0
in-process time: 0.995 s, exit status 0
full: identical
quick: identical
```

### startup.py

Command: `time nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/startup.py`

```python
"""Do nothing: measures interpreter and uv start-up alone."""
```

Output relied on: 0.029 s in total. The frozen evidence command, timed the same way, took 1.763 s in total in full mode and 1.003 s with `--quick`.
