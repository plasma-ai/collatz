---
name: theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/grade
title: "Grade: refutation review of claim L13549 (common-total modular bridge)"
desc: |
  Grade of the refutation-charge review of L13549, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the three weakest steps, reruns of the
  frozen evidence and of the reviewer's three programs, the conductor
  certificate recomputed in exact rational arithmetic, a check of the
  construction at small parameters by a third route, rulings on six
  findings, and nine corrections word for word, none of them in the
  statement field and none required. It names three defects of the
  assignment, one of them an exposure, and rules each immaterial or
  carries it as a condition. Grade pass; accepted verdict
  refutation-failed; tier 1 asserted as of 2026-12-03 for the implication
  from Vandehey's Theorem 5.1 to the statement, on the six conditions it
  lists.
tags: []
sources: []
created: 2026-12-03T03:33:14Z
updated: 2026-12-03T03:33:14Z
---

# Grade: refutation review of claim L13549 (common-total modular bridge)

***

## Summary

- **Grade: pass.**
- **Accepted verdict: refutation-failed.**
- **Tier: tier 1, asserted as of 2026-12-03 (UTC).** It covers only the implication from Vandehey's Theorem 5.1, as the library page states it, to the frozen statement. The conditions are listed under "Tier assertion".
- **Corrections.** No correction to the reviewed text is needed for this grade. Every correction given below is optional, and none touches the `statement:` field.
- **Required record item.** Text outside the extraction cut reached the reviewer: the premise page's "Corpus use" lines. I rule that exposure immaterial. The card's Standing paragraph and the filed record's index page must state the exposure and this ruling.

## Grader and independence

- **Role.** I am a fresh-context grader. I am not the author of the claim, not its reviewer, and I had no part in building the claim, its proof, its evidence or the review. I was given only the grading assignment and the folder that holds it. Model: Claude Opus 5.5.
- **What I read.** I read these files in full:
  - `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md` and `report.md`;
  - `handoff_reviewer.md.txt`;
  - `subject/statement.md`, `subject/s09_common_total_routing.md`, `subject/route_index_extract.md` and `subject/premises/vandehey_theorem_5_1.md`;
  - `subject/evidence/_index.md` and `subject/evidence/main.py`;
  - `subject/evidence/util/certify_korobov_routing.py`, `certify_korobov_bridge_audit.py` and `require.py`.
- **What I did not open.** I listed the folder's file names. I did not open the other `util/` modules, the C++ kernels, `assets/`, or the grader's own hand-off file. I opened no file in the frozen checkout and no file outside this folder, and I did not search the web.
- **What I ran.** Each run was under `nice -n 19`, one at a time:
  - the frozen evidence, with and without `--quick`, in the frozen checkout;
  - the reviewer's three programs, copied unchanged from `report.md` into the grader's scratch folder;
  - two programs of my own, given in full at the end.

  As designed, `main.py` rewrote its kernel outputs under the evidence folder's `output/` directory. I opened none of them. I changed nothing else outside the grader's scratch folder.

## 1. Assignment check against `independence.md`

**The required items**

| Item | Finding |
|---|---|
| 1. Refutation charge | Present (section 1), with the right wording. It adds a long list of commissioned attacks. |
| 2. Statement, convention, ledger rows | The statement is in `subject/statement.md`, and the convention `[map: C and Syracuse S]` is stated in full. The assignment lists the ledger rows as **none** and names one published result. I derived the list again from the frozen text. The `statement:` field, the Statement section and the proof page link only to the library page and to the route index. No claim of the corpus is named in a statement, consequence or schedule sentence. **The list is correct.** |
| 3. Exact subject and cut | Paths and freeze time are given, and the extraction path is `subject/`. Defects D1 to D3 are below. The evidence travels whole. It contains no `evidence/verify/` folder and no sentence recounting an earlier review. The card's standing, tier and roadmap are excluded, as they should be. The assignment names the freeze time and paths, not a revision, under the repository's stated convention. The hand-off gives a frozen checkout whose tracked text is said to be unchanged. My reruns print exactly the figures that the extraction quotes. |
| 4. Contract and checklist | `contract.md` holds the report contract, the checklist with all named patterns, and the repository's addition, copied whole. The linked pages (the tier law, the evidence contract, the page on approach vetting) are not supplied. Item 4 does not require them. |
| 5. Verification home | Named, with instructions to keep the report and code. |
| 6. Dependency standing | No claim is consumed. The premise's library standing ("claims checked") is given. |
| 7. Batch and cycle | A single claim in its first cycle, so no disjoint reproduction leg is required. |

**Defects**

- **D1. The premise page was supplied whole, including its "Corpus use" section. This is outside the cut and is an exposure.**
  - Item 3 lets "the premise statement fields and the premises' standing rows, and nothing else" travel.
  - The "Corpus use" section is neither. It says that "the recursions and the values Q = 3, M = 3 and s = 1 that the route's page quotes agree with the statement above". It also says that the number of labels "is at most a third of the period of 2" at every conductor used.
  - That is reconciliation and verification content about the exact application the reviewer was charged to attack. The assignment told the reviewer that these lines "are not evidence for anything". That warning does not take them out of the reviewer's context.
  - The report's list of files read discloses that the whole page was read. It did not classify these lines as excluded.

  **Materiality ruling: immaterial.** I applied the content test of `independence.md`:

  - *Could anything in the report only have come from these lines?* No. The report's table in part (e) derives each match from the premise's Statement section, which is inside the cut. It checks ord₃(2) = 2, 15 = 3·5, and each recursion term by term. The one echo is "L ≤ period/3". That is a one-line consequence of ord(2 mod 3^c) = 2·3^(c−1), which the report proves in C1 and checks by computation. It is also irrelevant, because the premise has no period restriction.
  - *Did the direction of an attack follow these lines?* No. The assignment itself commissioned the hypothesis-by-hypothesis check and the check of summation length against the period.
  - *Was the charge weakened?* No. The reviewer recomputed the true coefficients and probed the premise transcription at small moduli.
  - I also compared the transcription myself (section 3).
- **D2. I could not confirm that nothing from the card's statement was cut.** Item 3 sends "the `statement:` field with its Conventions and Scope paragraphs". The extraction carries the field and the "Statement section only". The field defines every symbol and gives the convention tag, so I see no missing scope. I cannot see whether the card has a separate Conventions or Scope paragraph. This becomes a condition for the integrator (T4 below).
- **D3. A code input of the evidence is not in the subject.** `main.py` imports `Checker` and `evidence_parser` from the repository's `tools` package. That package is outside the subject. The clause (f) certificates do not use it, and they raise on failure. The reviewer and I checked clause (f)'s content with code of our own. **Immaterial.**
- **The route index extract.** It is context, not advocacy. It supplies the route's conventions ("all unsubscripted logarithms are natural"; "a point reaches itself in zero steps"), which the proof page uses. Its Theorems 1.1 and 1.2 are downstream results. **Within the cut; immaterial.**
- **The hand-off message** is operational only: the folder, the checkout, the commands and the machine rules. It carries no mathematical content. The reviewer's folder held only the allowed files. The two concurrent reviews shared the checkout for running programs only, and nothing shows that their material reached this reviewer.

## 2. Contract check of the report

- **Subject block.** Present. It gives the role and model, the paths and freeze time, the scope (the condition on Vandehey), the convention, and the location of the reasoning and code.
- **Independence section.** Present. It covers separation, the files read and run, frozen-subject integrity (with an honest note that no byte comparison was possible), and exposure. Its "Excluded exposure: none" is resolved by my ruling on D1.
- **Parts (a) to (e).** All present under identifiable headings.
  - (a) is a faithful restatement with every quantifier, the composition order, and the convention.
  - (b) gives a verdict for all seven canonical modes, the repository's addition, all twelve named patterns and both disciplines. Inapplicable items are marked.
  - (c) re-derives three weakest steps: C1, C2 and C3.
  - (d) gives the strongest attack, with witnesses.
  - (e) covers dependencies, with the reading used.
- **Attacks.** Each of the 22 commissioned attack directions is carried out and answered.
- **Code.** Three programs are given in full with commands and outputs, plus a rerun line for after filing. The certificate check uses rigorous interval arithmetic. Floating point appears only in checks with exact counterparts and in a probe that can only falsify.
- **Verdict.** Written in full: **refutation-failed**.

**The report meets the contract. It is not void.**

## 3. My own re-derivations and checks

**W1. The Fourier cancellation (proof §9.1 and the start of §9.4).**

- Modulo 3^H put λ = 9·2^(−A). After N blocks from z, the value is λ^N z + Σ_j λ^(N−j)·2^(−A)·(2^(a_j)+3).
- For a frequency u of conductor h, independence gives the transform as a phase e(uλ^N z/3^H) times N factors.
- The frequency of factor j has 3-adic valuation v₃(u) + 2(N−j). So its conductor is h − 2(N−j), and a factor of conductor ≤ 0 equals 1.
- Take a factor of conductor c with unit frequency v′. It equals the phase e(3v′/3^c) times L^(−1)·Σ_a e(v′2^a/3^c).
  - At c = 1 the phase is 1 and the sum gives −1/2.
  - For 2 ≤ c ≤ b+2, ord(2 mod 3^c) = 2·3^(c−1) divides L. The sum is then a multiple of a Ramanujan sum modulo 3^c, which is 0.
  - So the added 3 is harmless.
- Every conductor h in [2, 2N+b] meets a zero factor:
  - if h ≤ b+2, its own factor is zero;
  - otherwise the chain h, h−2, … ends at h − 2(N−1) ≤ b+2, so it passes through b+1 or b+2. Both lie in [2, b+2] exactly because b ≥ 1. This covers both parities.
- At conductor 1, v₃(uλ^N) ≥ H − 1 + 2N ≥ H, so the phase is 1. The transform is −1/2, equal to that of the uniform law on units. At conductors ≥ 2 the uniform law's transform is 0.
- The start z matters only through a translate. The law from z is the law from z′ shifted by λ^N(z − z′), a multiple of 9^N, and that shift maps units to units. So the least count over units does not depend on z.
- The count in clause (a) does not depend on the composition order, because reversing words is a bijection of the word set.
- *Aside, not part of the tier.* For q ≤ 327500 we have H ≤ 2N + b. The law is then exactly uniform, and (a) and (b) hold without the import. Asserting that would be a new claim.

**W2. The import and the certificate (§9.2 and §9.3).**

*The transcription.* I compared the premise page's statement with display (42) and the recursions of §9.2, line by line:

- b = 2 and P = {3}, so s = 1 and Q = 3. ord₃(2) = 2, and 3 divides 2⁴ − 1 = 15 exactly once, so M = 3.
- C_{P,α} = 1/(1 − 3^(−α)).
- α_k, γ_k and ν_k are identical. A₀ = 1 and B₀ = M = 3.
- 2^(s+2)·Q = 24, 2Q = 6 and 2AM = 6A.
- B_k² = 2^(1+α)·B·3^(1+α)·C(1−α).
- The sum runs over 1 ≤ n ≤ N with no period restriction. The hypotheses gcd(a, m) = 1 and m a power of 3 are both met.
- **The proof applies the theorem exactly as the page states it.**

*The bound on each factor.* For h > 2N+b, every factor conductor c lies in [b+3, H]. Apply (42) with m = 3^c, T = L and the unit frequency, then divide by L. The rounding directions are all safe:

- γ_k − 1 < 0 multiplies the lower bound ℓ ≤ log L;
- ν_k − 1 ≥ 0 multiplies the upper bound u ≥ log L;
- u₃ is used in the increasing term and ℓ₃ in the decreasing term;
- log A_k ≤ (k+5)·log 2 and log B_k ≤ 4·log 2 by Lemma 9.3, with log A₀ = 0 and log B₀ = log 3.

Solving each inequality for c gives exactly the ceiling and floor of (43). Since 1 + H_*·u₃ < (8/3)^16 < e^16, each term with its log factor is at most e^(−20), and 2e^(−20) < e^(−19).

*Lemma 9.3.* I re-derived k = 1, k = 2 and the induction for k ≥ 3. Every elementary bound it uses holds. My program checks each one exactly, including those the frozen certificate does not code.

*Computation.* My exact-rational program:

- recomputes all 13 intervals from formula (43) and finds them equal to the printed ones;
- confirms that their union covers 327503 to 4055466;
- bounds the true factor on every interval, with the true coefficients and the true log factor, by at most 2.5692·10^(−9) < e^(−19) ≈ 5.6028·10^(−9);
- does the same with a base-2 logarithm in the factor (1 + log m), with a largest bound of 2.5718·10^(−9).

The base-2 run confirms finding F5.

**W3. Inversion and integers (§9.4).**

- *Clause (a).* Fourier inversion on Z/3^H gives |μ(r) − u_H(r)| ≤ 3^(−H)·Σ|μ̂| over characters of conductor above 2N+b, which is less than e^(−19N). At a unit, u_H(r) = 3/(2·3^H). Since H·log 3 − 19N ≤ H_*·u₃ − 19N = −110617.35, we get e^(−19N) < 3^(−H)/e < 3^(−H)/2. Hence μ(r) > 3^(−H), and the count exceeds L^N·3^(−H).
- *The integer end point.* Take z a unit lift ỹ of y and r = x mod 3^H, a unit because 3 ∤ x. F_w(Y) = (9^N·Y + c_w)/2^K with c_w an integer. So F_w(ỹ) ≡ x gives (2^K·x − c_w)/9^N = ỹ + 3^q·t, an integer congruent to y modulo 3^q.
- *The valuations.* The inverse applies I_(A−a_N), I_(a_N), …, I_(A−a_1), I_(a_1). That is 2N valuations in [1, L] with sum NA = K.
- *Integrality of every step.* 3^d·x_d = 2^K·x − Σ_i 3^(i−1)·2^(e_(i+1)+…+e_d). Reducing modulo 3 gives 2^(e_1)·x ≡ 1, so x₁ is an integer. Repeat from x₁.
- *Positive, odd and prime to 3.* Each x_i is positive and odd because x_(i−1) ≥ 1 and e ≥ 1. It is prime to 3 for i < d because the next step is integral, and x_d is prime to 3 by its residue.
- *Forward counts.* 3x_i + 1 = 2^(e_i)·x_(i−1). So one 3n + 1 step and e_i halvings lead back to x_(i−1). In total C^(K+d)(x_d) = x, for odd or even x.
- *Syracuse steps.* v₂(3x_i + 1) = e_i for i ≥ 2, and e₁ + v₂(x) for i = 1. So S^d(x_d) is the odd part of x.
- *The bound on K.* K = 1440000·3^327500 + 240000 < 3^327513.
- *F3's cases.* I re-checked the reviewer's arguments for x ∈ {1, 2, 4}. They are correct.

**Small parameters.**

- My dynamic-programming program confirms the construction end to end for nine small values of (b, N, q) with q ≤ b, which are exactly the cases where H ≤ 2N + b. These include H = 2N + b at both parities.
- It checks: exact uniformity of the law on units; the translate property for many unit starts; clause (a)'s count; and every pair (x, y) for 14 roots, odd and even. For each pair it builds the closed-form end point, splits it into 2N legal steps, and checks the C and S counts. No early arrival appears.
- The b = 0 control loses uniformity at 3³, as F1 predicts.
- These checks show the parameter-independent algebra. They show nothing about the decay at the stated parameters, which rests on (42) and the certificate.

**Reruns.**

- The frozen evidence prints `ALL CHECKS PASS (15 checks)` on the default run and `(14 checks)` with `--quick`. Every figure matches the report and the proof page: coverage through 4055466, margin 2212347/20, and the 13 intervals.
- The reviewer's three programs print output identical to the outputs in the report.

**Grader observations.**

- **G1. Two checks in the frozen certificate can never fail.** In `certify_korobov_routing.py`, the two `require` lines that re-check the endpoints restate the floor and the ceiling that define those endpoints. These lines are not legs the verdict rides on. The reviewer's "Pass" for the decoration pattern concerns `main.py`'s legs, and I agree with it at that level. The substance of these endpoints is checked by W2 and by two independent programs.
- **G2. Two consumers are stated without the condition (a flag, not part of this grade).** The route index's Theorems 1.1 and 1.2 consume Theorem 9.1 but are stated without the condition on Vandehey's theorem, although "How the argument runs" says "Conditional on Vandehey's Theorem 5.1". Their own reviews should check this.

## 4. Rulings on the findings

All old texts below are quoted from the frozen extraction. The integrator applies each change to the same text in the named repository file. **No correction is required for this grade.**

**F1. The step "every character with 2 ≤ h ≤ 2N+b has a zero factor" needs b ≥ 1, which the page leaves unstated.**

- **Ruling: accepted, no defect at the stated parameters.** W1 confirms the reason, and my b = 0 control reproduces the witness.
- **Correction: optional.** It is outside the `statement:` field. File: `wiki/research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing.md`, §9.1.

Old:
```
The phase arising from the added three does not affect the zero. Every character
with $2\le h\le2N+b$ therefore has a zero factor. At conductor one the full
```
New:
```
The phase arising from the added three does not affect the zero. Every character
with $2\le h\le2N+b$ therefore has a zero factor: if $h\le b+2$ its own factor
vanishes, and otherwise its factor conductors fall by twos to at most $b+2$, so
one of them is $b+1$ or $b+2$; both lie in $[2,b+2]$ because $b\ge1$. At
conductor one the full
```

**F2. Theorem 9.1 on the proof page does not state its condition.**

- **Ruling: accepted.** The claim's `statement:` field and Statement section carry the condition, so the claim itself is not presented as unconditional. Theorem 9.1 as worded is.
- **Correction: recommended, but the grade does not depend on it,** because tier 1 attaches to the card's statement. It should be made before anything cites Theorem 9.1 directly. It is outside the `statement:` field. Same file as F1, Theorem 9.1.

Old:
```
For every integer $1\le q\le3570000$, every positive odd integer $x$ prime to
```
New:
```
Assume Vandehey's Theorem 5.1 for base two and moduli $3^h$, as imported in
Section 9.2 (claims checked; proof not verified). For every integer
$1\le q\le3570000$, every positive odd integer $x$ prime to
```

**F3. The meaning of "reaches x in exactly K + d steps".**

- **Ruling: accepted as a reading note, no defect.**
  - What is proved is C^(K+d)(x_d) = x. The route's conventions read "reaches" as iterate equality.
  - Under a first-arrival reading, the claim also holds for x on no cycle and for x ∈ {1, 2, 4}. It is unproved for x on a hypothetical nontrivial cycle.
  - The tier covers the literal reading only (see the tier section).
- **No correction is required.** Do not edit the `statement:` field for this. Doing so would make a new subject.
- **Optional clarification,** outside the field. File: `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`, Statement section, clause (b).

Old:
```
  odd and prime to 3, and $x_d\equiv y\pmod{3^q}$. The orbit of $x_d$
  under $C$ reaches $x$ in exactly $K+d$ steps, and $S^d(x_d)$ is the
  odd part of $x$.
```
New:
```
  odd and prime to 3, and $x_d\equiv y\pmod{3^q}$. The orbit of $x_d$
  under $C$ reaches $x$ in exactly $K+d$ steps, that is
  $C^{K+d}(x_d)=x$, and $S^d(x_d)$ is the odd part of $x$.
```

**F4. The evidence notes overstate.**

- **Ruling: accepted, minor.**
  - The two clause (f) modules both import `util.require`, and they evaluate the same closed-form bounds.
  - The second module is slightly more conservative at k = 0: it uses log 32 and log 16 where the first uses 0 and log 3. It is still a second implementation, not a second route.
  - Several elementary bounds are argued in the text but not coded: C(1/2) < 3, C(1+α) < 3, C(t) < 1 + 1/t, 6^(3/2)·C(1/2) < 54, and e > 8/3. My program checks every one of them exactly.
  - F4(iii) needs no change; see D3.
- **Corrections: all optional, all outside the `statement:` field.** The texts below are in the files named:
  1. `…/entropy_route/evidence/_index.md`.
     Old:
     ```
     - (f) the conductor intervals of Theorem 9.1 through 4055466 with Fourier
       margin 2212347/20, by two computations that share no code (Section 9);
     ```
     New:
     ```
     - (f) the conductor intervals of Theorem 9.1 through 4055466 with Fourier
       margin 2212347/20, by two implementations of the same closed-form bounds
       that share only `util/require.py` (Section 9);
     ```
  2. `…/entropy_route/evidence/main.py`, docstring.
     Old:
     ```
     (f) Section 9. The conductor intervals of Theorem 9.1 cover every conductor
         from 327503 through 4055466, with Fourier margin 2212347/20, by two
         computations that share no code.
     ```
     New:
     ```
     (f) Section 9. The conductor intervals of Theorem 9.1 cover every conductor
         from 327503 through 4055466, with Fourier margin 2212347/20, by two
         implementations of the same closed-form bounds that share only require.
     ```
  3. `…/entropy_route/evidence/util/certify_korobov_bridge_audit.py`, docstring.
     Old:
     ```
     This recomputes the conductor intervals with code of its own; it shares
     none with certify_korobov_routing.py. All acceptance decisions are exact.
     ```
     New:
     ```
     This recomputes the conductor intervals with code of its own; it shares
     only util.require with certify_korobov_routing.py and uses the same
     closed-form bounds, so it is a second implementation, not a second route.
     All acceptance decisions are exact.
     ```
  4. `…/entropy_route/s09_common_total_routing.md`, the "Input" paragraph.
     Old:
     ```
     `certify_korobov_routing.py` checks every scalar inequality using rational
     arithmetic.
     ```
     New:
     ```
     `certify_korobov_routing.py` checks in rational arithmetic the scalar
     inequalities to which Sections 9.2 to 9.4 reduce; the elementary bounds on
     $C(t)$ and on $\mathrm e$ that the text states are not coded.
     ```
  5. The same file, proof of Lemma 9.3.
     Old:
     ```
     $\mathcal B_k^2<(945/64)\mathcal B_{k-1} <16\mathcal B_{k-1}$. At $k=1$, the
     cruder bound $\mathcal B_1^2<54\mathcal B_0=162<16^2$ starts the induction.
     ```
     New:
     ```
     $\mathcal B_k^2<(945/64)\mathcal B_{k-1} <16\mathcal B_{k-1}$. At $k=1$,
     $\mathcal B_1^2=6^{3/2}C(1/2)\mathcal B_0$ with $6^{3/2}<18$ and $C(1/2)<3$, so
     the cruder bound $\mathcal B_1^2<54\mathcal B_0=162<16^2$ starts the induction.
     ```

**F5. The premise page does not name the base of the logarithm.**

- **Ruling: accepted, no defect.**
  - The route's conventions make the proof's logarithm natural.
  - The author's envelope holds for every base β ≥ 2: 1 + H_*·log₂3 < e^16.
  - My program shows the true factor stays below e^(−19) on every interval with a base-2 logarithm.
- **No correction required.** When the library page is next checked against the print, it should name the base.

**F6. What the small-parameter check shows.**

- **Ruling: accepted as a scope note.** My own small-parameter program has the same scope.

**G1 (mine). The two certificate lines that cannot fail.**

- **Correction: optional.** It is outside the `statement:` field.
- File: `…/entropy_route/evidence/util/certify_korobov_routing.py`. Delete these two lines:
  ```
          require(logA+alpha*upper*U3+(gamma-1)*loL <= -threshold)
          require(logB-alpha*lower*L3+(nu-1)*hiL <= -threshold)
  ```
- Alternatively, replace them with a check that can fail. Such a check must bound both normalized terms of (42) at each interval end, with coefficients enclosed independently of Lemma 9.3 and with the true log factor. It must print the largest bound against e^(−19), as part 2 of my program does.

## 5. Grade and accepted verdict

**Pass.** The assignment's defects are D1, which is immaterial by the ruling above, and D2 and D3, which are immaterial or carried as conditions. The report meets the whole contract. Its mathematics survives my own re-derivation and two independent computations. **Accepted verdict: refutation-failed.**

## 6. Tier assertion

**Tier 1 for claim L13549, as of 2026-12-03 (UTC).** The subject was frozen on 2026-12-03 at 02:44:42Z.

**What the tier covers.** The implication from the hypothesis to the statement. The hypothesis is Theorem 5.1 of J. Vandehey (arXiv:1606.07911v1), as the library page states it, for base 2 and moduli 3^h. The statement covers every q with 1 ≤ q ≤ 3570000:

- clause (a), for every unit z and every unit r modulo 3^H;
- clause (b), for every positive x prime to 3, odd or even, and every unit y modulo 3^q: valuations in [1, L] with sum K, and x₁, …, x_d positive, odd and prime to 3 with x_d ≡ y;
- C^(K+d)(x_d) = x, and S^d(x_d) equal to the odd part of x;
- K < 3^327513.

**What it does not cover.**

- **Vandehey's theorem itself.** Its proof is not verified anywhere in the corpus. The tier gives the hypothesis no standing, and the conclusions are not available unconditionally. A consumer must carry the hypothesis explicitly, and its own statement and standing must show it.
- **The fidelity of the library page to the paper.** Its read status is "claims checked". Neither the reviewer nor I saw the print.
- **A first-arrival reading** of "reaches x in exactly K + d steps", for x on a hypothetical nontrivial cycle.
- **Text on the proof page beyond the statement:**
  - Theorem 9.1's tower inequality and Corollary 9.2's total valuation K + v₂(x). Both are true and both were checked here, but neither is part of the statement.
  - Theorem 9.1 as worded without its condition (F2).
- **The route's other results:** Theorems 1.1 and 1.2, and evidence clauses other than (f).
- **The observation that q ≤ 327500 needs no import.**

**Conditions.**

- **T1. The statement is unchanged.** The `statement:` field stays byte-identical to the frozen text. Any change to it makes a new subject with no tier.
- **T2. The library page matches the paper.** The statement names the paper's theorem, and the review checked the implication from the library page's statement. If a check against the print finds a difference in anything the proof uses, this assertion lapses for the statement as worded, and the claim needs a fresh review. "Anything the proof uses" means:
  - the hypotheses;
  - M, Q or s;
  - A₀ or B₀;
  - α_k, γ_k or ν_k;
  - the recursions for A_k and B_k;
  - the range of summation;
  - the factor (1 + log m)^(2^(−k)), where any base ≥ 2 suffices.
- **T3. The exposure is recorded.** The card's Standing paragraph and the filed record's index page state that the premise page's "Corpus use" lines reached the reviewer, and that this grade ruled the exposure immaterial.
- **T4. The extraction was complete.** The integrator confirms two things: that the card has no Conventions or Scope paragraph beyond the extracted Statement section that would change the statement (D2), and that the card declares no dependency on a ledger claim. If either fails, this assertion does not hold until a grader rules on it.
- **T5. The tier law's own checks pass.** The tier law is not in this folder, so the integrator applies its other conditions, including the clean-checkout gate that `independence.md` names.
- **T6. Optional corrections, if made, are made exactly.** Any optional correction above that is made is made exactly as given and disclosed on the card as the place where the current text differs from the reviewed text. Leaving any of them unmade does not affect this grade.

**Record content to quote.** The card records the reviewer and the grader by role and model: a fresh-context reviewer and a fresh-context grader, both Claude Opus 5.5. It quotes this:

> First-cycle refutation review of the frozen subject (2026-12-03 02:44:42Z): verdict refutation-failed; grade pass; tier 1 for the implication from Vandehey's Theorem 5.1 (arXiv:1606.07911v1; base 2, moduli 3^h), whose proof is not verified in the corpus.

The integrator checks the card's sentences about these rulings against this grade and the report.

## Programs this grade relies on

**Commands.** Run the frozen evidence from the frozen checkout's root, with and without `--quick`:

```
nice -n 19 uv run --no-sync python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py
```

Run each grader program with the frozen checkout's interpreter. Both programs use only the standard library:

```
nice -n 19 <frozen checkout>/.venv/bin/python -I <grader's scratch folder>/<program>
```

After filing beside this grade, from the repository root:

```
nice -n 19 uv run --no-sync python -I wiki/theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/<program>
```

File `grader_conductor_exact.py`

```python
"""Grader's exact check of the conductor certificate of claim L13549 (Section 9.3 and (45)).

Route: integers and Fractions only. No floating point takes part in any
decision (floats appear only in printed figures) and no third-party package is
used. log 2 = 2 atanh(1/3) and log 3 = log 2 + 2 atanh(1/5); exp, log and sqrt
of rationals are enclosed by series with explicit remainders; every enclosure
is rounded outward to a multiple of 2^-PREC.

What it checks, given the imported bound (42) as the premise page states it:
1. The intervals J_k of (43), recomputed from the page's formula, equal the
   printed ones, and their union covers every conductor b+3 .. H_*.
2. On each J_k, the true bound of (42) divided by L, with the true
   coefficients A_k, B_k of the premise's recursion and the true logarithmic
   factor, is below e^-19. The increasing term is evaluated at the right end;
   the decreasing term at the left end, after an exact check that it does
   decrease there. Done for a natural logarithm and for a base-2 logarithm in
   the factor (1 + log m)^(2^-k).
3. Every elementary inequality behind Lemma 9.3 and (44), including those the
   frozen certificate does not code; the margin behind (45); K and K < 3^327513.
"""
from fractions import Fraction as F
from math import isqrt

PREC = 320
ONE = 1 << PREC


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')
    print(f'ok  {label}')


def down(x):
    """Largest multiple of 2^-PREC that is at most x."""
    return F((x.numerator << PREC) // x.denominator, ONE)


def up(x):
    """Least multiple of 2^-PREC that is at least x."""
    return F(-(((-x.numerator) << PREC) // x.denominator), ONE)


def atanh_enclosure(z, terms=90):
    """Bounds for atanh(z) = sum z^(2j+1)/(2j+1), 0 <= z <= 1/3."""
    if not (0 <= z <= F(1, 3)):
        raise SystemExit('FAIL: atanh argument out of range')
    lo = hi = F(0)
    p_lo, p_hi, z2_lo, z2_hi = down(z), up(z), down(z * z), up(z * z)
    for j in range(terms):
        lo += down(p_lo / (2 * j + 1))
        hi += up(p_hi / (2 * j + 1))
        p_lo, p_hi = down(p_lo * z2_lo), up(p_hi * z2_hi)
    hi += up(p_hi / ((2 * terms + 1) * (1 - z2_hi)))
    return lo, hi


LOG2 = tuple(2 * v for v in atanh_enclosure(F(1, 3)))
_half = atanh_enclosure(F(1, 5))
LOG3 = (LOG2[0] + 2 * _half[0], LOG2[1] + 2 * _half[1])


def log_enclosure(x):
    """Bounds for log x, x a positive rational."""
    j = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / F(2) ** j
    while y >= 2:
        y, j = y / 2, j + 1
    while y < 1:
        y, j = y * 2, j - 1
    a_lo, a_hi = atanh_enclosure((y - 1) / (y + 1))
    if j >= 0:
        return down(j * LOG2[0] + 2 * a_lo), up(j * LOG2[1] + 2 * a_hi)
    return down(j * LOG2[1] + 2 * a_lo), up(j * LOG2[0] + 2 * a_hi)


def exp_enclosure(x, terms=60):
    """Bounds for exp(x), x >= 0 rational: Taylor series at x/2^s <= 1/2, then s squarings."""
    s = 0
    while x > F(1, 2) * 2 ** s:
        s += 1
    y_lo, y_hi = down(x / 2 ** s), up(x / 2 ** s)
    t_lo = t_hi = F(1)
    lo = hi = F(0)
    for j in range(terms):
        lo, hi = lo + t_lo, hi + t_hi
        t_lo, t_hi = down(t_lo * y_lo / (j + 1)), up(t_hi * y_hi / (j + 1))
    hi += 2 * t_hi  # remainder <= t_n / (1 - y/(n+1)) <= 2 t_n
    for _ in range(s):
        lo, hi = down(lo * lo), up(hi * hi)
    return lo, hi


def exp_bounds(x):
    """Bounds for exp(x), x any rational."""
    if x >= 0:
        return exp_enclosure(x)
    lo, hi = exp_enclosure(-x)
    return down(1 / hi), up(1 / lo)


def sqrt_up(x):
    return F(isqrt(-((-x.numerator << (2 * PREC)) // x.denominator)) + 1, ONE)


def c_upper(t):
    """Upper bound for C(t) = 1/(1 - 3^-t), t > 0 rational."""
    power_hi = exp_bounds(-t * LOG3[0])[1]
    return up(1 / (1 - power_hi))


# Parameters of the claim.
B_PAR, N_BLOCKS, Q_MAX = 327500, 240000, 3570000
H_STAR = Q_MAX + 2 * N_BLOCKS
L_LABELS = 2 * 3 ** (B_PAR + 1)
K_TOTAL = N_BLOCKS * (L_LABELS + 1)
LOGL = (LOG2[0] + (B_PAR + 1) * LOG3[0], LOG2[1] + (B_PAR + 1) * LOG3[1])
PRINTED = [(68, 654937), (169, 982328), (164093, 1309637), (398358, 1625058),
           (672331, 1938518), (969869, 2253588), (1282114, 2570114),
           (1604779, 2885830), (1937210, 3196363), (2282784, 3493658),
           (2651003, 3762108), (3062462, 3970484), (3559259, 4055466)]

# The page's rational brackets for log 2 and log 3.
l2, u2, l3, u3 = F(693147, 10**6), F(693148, 10**6), F(1098612, 10**6), F(1098613, 10**6)
check(l2 < LOG2[0] and LOG2[1] < u2, 'the page brackets 0.693147 < log 2 < 0.693148 hold')
check(l3 < LOG3[0] and LOG3[1] < u3, 'the page brackets 1.098612 < log 3 < 1.098613 hold')

# Exponents, transcribed from the premise page's recursion.
alphas, gammas, nus = [], [], []
gamma, nu = F(0), F(1)
for k in range(13):
    alpha = F(1, 2 ** (k + 2) - 2)
    alphas.append(alpha); gammas.append(gamma); nus.append(nu)
    gamma, nu = ((1 + gamma + alpha * nu) / (2 * (1 + alpha)),
                 (1 + nu) / 2 + (1 + gamma - nu) * alpha / (2 * (1 + alpha)))
check(all(g < 1 for g in gammas) and all(v >= 1 for v in nus), 'gamma_k < 1 and nu_k >= 1 for k = 0..12')

# Elementary inequalities behind Lemma 9.3 that the page states.
check(exp_bounds(F(1))[0] > F(8, 3), 'e > 8/3')
check(c_upper(F(1, 2)) < 3 and c_upper(F(3, 2)) < 3, 'C(1/2) < 3 and C(3/2) < 3')
check(c_upper(F(1, 6)) < 7, 'C(1/6) < 7, used for A_2')
check(all(c_upper(alphas[k - 1]) < 2 ** (k + 1) for k in range(3, 13)), 'C(alpha_(k-1)) < 2^(k+1) for k = 3..12')
check(all(c_upper(1 + a) < 3 for a in alphas), 'C(1 + alpha_k) < 3 for k = 0..12')
check(exp_bounds(F(3, 2) * (LOG2[1] + LOG3[1]))[1] * c_upper(F(1, 2)) < 54, '6^(3/2) C(1/2) < 54, so B_1^2 < 54 B_0')
for k in range(2, 13):
    a = alphas[k - 1]
    check(exp_bounds((1 + a) * LOG2[1])[1] < F(9, 4) and exp_bounds(a * LOG3[1])[1] < F(5, 4)
          and c_upper(1 - a) < F(7, 4), f'k={k}: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4')

# True coefficients of the premise's recursion, Q = M = 3, s = 1, as upper bounds.
A_hi, B_hi = [F(1)], [F(3)]
for k in range(1, 13):
    a = alphas[k - 1]
    a_sq = 24 * (A_hi[-1] + B_hi[-1]) * c_upper(a) + 6 + 6 * A_hi[-1] * c_upper(1 + a)
    b_sq = exp_bounds((1 + a) * LOG2[1])[1] * B_hi[-1] * exp_bounds((1 + a) * LOG3[1])[1] * c_upper(1 - a)
    A_hi.append(sqrt_up(a_sq))
    B_hi.append(sqrt_up(b_sq))
check(all(A_hi[k] < 2 ** (k + 5) and B_hi[k] < 16 for k in range(1, 13)),
      'Lemma 9.3 at the true coefficients: A_k < 2^(k+5) and B_k < 16 for k = 1..12')

# 1. The intervals J_k from formula (43) of the page.
ell, uu = l2 + (B_PAR + 1) * l3, u2 + (B_PAR + 1) * u3
recomputed = []
for k in range(13):
    a_k = F(0) if k == 0 else (k + 5) * u2
    c_k = u3 if k == 0 else 4 * u2
    t_k = 20 + F(16, 2 ** k)
    low = (c_k + (nus[k] - 1) * uu + t_k) / (alphas[k] * l3)
    high = ((1 - gammas[k]) * ell - a_k - t_k) / (alphas[k] * u3)
    recomputed.append((-((-low.numerator) // low.denominator), high.numerator // high.denominator))
check(recomputed == PRINTED, 'formula (43) gives exactly the 13 printed intervals')
reach = B_PAR + 2
for low, high in sorted(PRINTED):
    if low <= reach + 1:
        reach = max(reach, high)
check(reach == 4055466 and reach >= H_STAR, f'the intervals cover every conductor {B_PAR + 3}..{reach}, beyond H_* = {H_STAR}')
check(log_enclosure(1 + H_STAR * LOG3[1])[1] < 16, 'log(1 + h log 3) < 16 for h <= H_*')
check(1 + H_STAR * LOG3[1] / LOG2[0] < exp_bounds(F(16))[0], 'log(1 + h log_2 3) < 16 for h <= H_*, so (44) holds for a base-2 log too')

# 2. The true bound on each J_k, for two readings of the logarithm in (1 + log m).
LOGBASE = {'natural': (F(1), F(1)), 'base 2': (1 / LOG2[1], 1 / LOG2[0])}
E19 = exp_bounds(F(-19))[0]
for base, (scale_lo, scale_hi) in LOGBASE.items():
    worst = F(0)
    for k, (low, high) in enumerate(PRINTED):
        log_a = F(0) if k == 0 else log_enclosure(A_hi[k])[1]
        log_b = LOG3[1] if k == 0 else log_enclosure(B_hi[k])[1]
        # The decreasing term decreases on [low, oo): alpha_k log3 (1 + h c) > 2^-k c, c = log_base(3) scale.
        check(alphas[k] * LOG3[0] * (1 + low * LOG3[0] * scale_lo) > F(1, 2 ** k) * LOG3[1] * scale_hi,
              f'{base}, k={k}: the decreasing term decreases from h = {low}')
        factor_hi = log_enclosure(1 + high * LOG3[1] * scale_hi)[1]
        factor_lo = log_enclosure(1 + low * LOG3[1] * scale_hi)[1]
        term_up = log_a + alphas[k] * high * LOG3[1] + (gammas[k] - 1) * LOGL[0] + F(1, 2 ** k) * factor_hi
        term_down = log_b - alphas[k] * low * LOG3[0] + (nus[k] - 1) * LOGL[1] + F(1, 2 ** k) * factor_lo
        total = exp_bounds(term_up)[1] + exp_bounds(term_down)[1]
        worst = max(worst, total)
        check(total < E19, f'{base}, k={k}: on [{low}, {high}] the factor is at most {float(total):.4e} < e^-19')
    print(f'    {base}: largest bound {float(worst):.4e}, e^-19 = {float(E19):.4e}')

# 3. The Fourier margin behind (45), K, and its comparison.
margin = 19 * N_BLOCKS - H_STAR * LOG3[1]
check(margin > 1, f'19N - H_* log 3 > {float(margin):.2f} > 1, so 3^H e^(-19N) < 1/e for every H <= H_*')
check(exp_bounds(F(1))[0] > 2, 'e > 2, so 1/e < 1/2 and every unit atom of (45) exceeds (3/2 - 1/2) 3^-H')
check(19 * N_BLOCKS - H_STAR * u3 == F(2212347, 20), 'the page margin 19N - H_* u_3 equals 2212347/20')
check(K_TOTAL == 1440000 * 3 ** 327500 + 240000 and K_TOTAL < 3 ** 327513, 'K = 1440000 3^327500 + 240000 < 3^327513')
print('ALL GRADER CHECKS PASS')
```

Output relied on:

```
ok  the page brackets 0.693147 < log 2 < 0.693148 hold
ok  the page brackets 1.098612 < log 3 < 1.098613 hold
ok  gamma_k < 1 and nu_k >= 1 for k = 0..12
ok  e > 8/3
ok  C(1/2) < 3 and C(3/2) < 3
ok  C(1/6) < 7, used for A_2
ok  C(alpha_(k-1)) < 2^(k+1) for k = 3..12
ok  C(1 + alpha_k) < 3 for k = 0..12
ok  6^(3/2) C(1/2) < 54, so B_1^2 < 54 B_0
ok  k=2: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=3: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=4: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=5: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=6: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=7: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=8: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=9: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=10: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=11: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  k=12: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4
ok  Lemma 9.3 at the true coefficients: A_k < 2^(k+5) and B_k < 16 for k = 1..12
ok  formula (43) gives exactly the 13 printed intervals
ok  the intervals cover every conductor 327503..4055466, beyond H_* = 4050000
ok  log(1 + h log 3) < 16 for h <= H_*
ok  log(1 + h log_2 3) < 16 for h <= H_*, so (44) holds for a base-2 log too
ok  natural, k=0: the decreasing term decreases from h = 68
ok  natural, k=0: on [68, 654937] the factor is at most 1.1211e-10 < e^-19
ok  natural, k=1: the decreasing term decreases from h = 169
ok  natural, k=1: on [169, 982328] the factor is at most 1.4331e-10 < e^-19
ok  natural, k=2: the decreasing term decreases from h = 164093
ok  natural, k=2: on [164093, 1309637] the factor is at most 1.0733e-09 < e^-19
ok  natural, k=3: the decreasing term decreases from h = 398358
ok  natural, k=3: on [398358, 1625058] the factor is at most 1.9197e-09 < e^-19
ok  natural, k=4: the decreasing term decreases from h = 672331
ok  natural, k=4: on [672331, 1938518] the factor is at most 2.3199e-09 < e^-19
ok  natural, k=5: the decreasing term decreases from h = 969869
ok  natural, k=5: on [969869, 2253588] the factor is at most 2.4853e-09 < e^-19
ok  natural, k=6: the decreasing term decreases from h = 1282114
ok  natural, k=6: on [1282114, 2570114] the factor is at most 2.5411e-09 < e^-19
ok  natural, k=7: the decreasing term decreases from h = 1604779
ok  natural, k=7: on [1604779, 2885830] the factor is at most 2.5634e-09 < e^-19
ok  natural, k=8: the decreasing term decreases from h = 1937210
ok  natural, k=8: on [1937210, 3196363] the factor is at most 2.5681e-09 < e^-19
ok  natural, k=9: the decreasing term decreases from h = 2282784
ok  natural, k=9: on [2282784, 3493658] the factor is at most 2.5692e-09 < e^-19
ok  natural, k=10: the decreasing term decreases from h = 2651003
ok  natural, k=10: on [2651003, 3762108] the factor is at most 2.5689e-09 < e^-19
ok  natural, k=11: the decreasing term decreases from h = 3062462
ok  natural, k=11: on [3062462, 3970484] the factor is at most 2.5682e-09 < e^-19
ok  natural, k=12: the decreasing term decreases from h = 3559259
ok  natural, k=12: on [3559259, 4055466] the factor is at most 2.5676e-09 < e^-19
    natural: largest bound 2.5692e-09, e^-19 = 5.6028e-09
ok  base 2, k=0: the decreasing term decreases from h = 68
ok  base 2, k=0: on [68, 654937] the factor is at most 1.6173e-10 < e^-19
ok  base 2, k=1: the decreasing term decreases from h = 169
ok  base 2, k=1: on [169, 982328] the factor is at most 1.7213e-10 < e^-19
ok  base 2, k=2: the decreasing term decreases from h = 164093
ok  base 2, k=2: on [164093, 1309637] the factor is at most 1.1763e-09 < e^-19
ok  base 2, k=3: the decreasing term decreases from h = 398358
ok  base 2, k=3: on [398358, 1625058] the factor is at most 2.0097e-09 < e^-19
ok  base 2, k=4: the decreasing term decreases from h = 672331
ok  base 2, k=4: on [672331, 1938518] the factor is at most 2.3736e-09 < e^-19
ok  base 2, k=5: the decreasing term decreases from h = 969869
ok  base 2, k=5: on [969869, 2253588] the factor is at most 2.5140e-09 < e^-19
ok  base 2, k=6: the decreasing term decreases from h = 1282114
ok  base 2, k=6: on [1282114, 2570114] the factor is at most 2.5557e-09 < e^-19
ok  base 2, k=7: the decreasing term decreases from h = 1604779
ok  base 2, k=7: on [1604779, 2885830] the factor is at most 2.5707e-09 < e^-19
ok  base 2, k=8: the decreasing term decreases from h = 1937210
ok  base 2, k=8: on [1937210, 3196363] the factor is at most 2.5718e-09 < e^-19
ok  base 2, k=9: the decreasing term decreases from h = 2282784
ok  base 2, k=9: on [2282784, 3493658] the factor is at most 2.5710e-09 < e^-19
ok  base 2, k=10: the decreasing term decreases from h = 2651003
ok  base 2, k=10: on [2651003, 3762108] the factor is at most 2.5699e-09 < e^-19
ok  base 2, k=11: the decreasing term decreases from h = 3062462
ok  base 2, k=11: on [3062462, 3970484] the factor is at most 2.5687e-09 < e^-19
ok  base 2, k=12: the decreasing term decreases from h = 3559259
ok  base 2, k=12: on [3559259, 4055466] the factor is at most 2.5678e-09 < e^-19
    base 2: largest bound 2.5718e-09, e^-19 = 5.6028e-09
ok  19N - H_* log 3 > 110620.23 > 1, so 3^H e^(-19N) < 1/e for every H <= H_*
ok  e > 2, so 1/e < 1/2 and every unit atom of (45) exceeds (3/2 - 1/2) 3^-H
ok  the page margin 19N - H_* u_3 equals 2212347/20
ok  K = 1440000 3^327500 + 240000 < 3^327513
ALL GRADER CHECKS PASS
```

File `grader_small_bridge_dp.py`

```python
"""Grader's small-parameter check of the construction of claim L13549.

The stated (b, N, q) are replaced by small ones, with L = 2*3^(b+1),
A = L + 1, d = 2N, K = N*A and H = q + d. The route differs from the
reviewer's word enumeration and backward search:
- the law of F_(a_N) o ... o F_(a_1)(z) mod 3^H is a vector of counts per
  residue, built block by block (no word lists);
- every unit start z is compared with z = 1 through the exact translate
  F_w(z) = F_w(1) + (9/2^A)^N (z - 1), which preserves units;
- a witness word is recovered by one predecessor pointer per residue;
- the integer path comes from the closed form G_w(x) = (2^K x - c_w)/9^N,
  c_w = sum_j 9^(N-j) 2^(A(j-1)) (2^(a_j) + 3), and is only then split into
  its 2N inverse steps, each checked in exact arithmetic.
Cases with q <= b have H <= 2N + b, so the law must be exactly uniform on
units and clause (a) and every pair (x, y) of clause (b) must succeed.
"""
from fractions import Fraction as F


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')


def units(h):
    return [r for r in range(3 ** h) if r % 3]


def forward_law(b, n_blocks, big_h, start, keep_pointers=False):
    """Counts per residue after N blocks, and one predecessor (residue, label) per residue and layer if asked."""
    L = 2 * 3 ** (b + 1)
    m = 3 ** big_h
    inv = pow(2, -(L + 1), m)
    nine = 9 * inv % m
    shift = [None] + [(pow(2, a, m) + 3) * inv % m for a in range(1, L + 1)]
    counts = [0] * m
    counts[start % m] = 1
    pointers = []
    for _ in range(n_blocks):
        nxt, pointer = [0] * m, {}
        for r in range(m):
            c = counts[r]
            if c:
                base = nine * r % m
                for a in range(1, L + 1):
                    key = (base + shift[a]) % m
                    nxt[key] += c
                    if keep_pointers:
                        pointer.setdefault(key, (r, a))
        counts = nxt
        pointers.append(pointer)
    return counts, pointers


def word_to(pointers, target):
    """A word (a_1..a_N) ending at target, from the predecessor pointers."""
    word = []
    for pointer in reversed(pointers):
        target, a = pointer[target]
        word.append(a)
    return tuple(reversed(word))


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def v2(n):
    return (n & -n).bit_length() - 1


CASES = [(1, 1, 1), (1, 2, 1), (1, 3, 1), (2, 1, 1), (2, 1, 2), (2, 2, 1), (2, 2, 2), (2, 3, 2), (3, 2, 3)]
ROOTS = [1, 2, 4, 5, 7, 8, 16, 20, 44, 64, 256, 1000, 3 ** 15 + 1, 2 ** 31 * 5]

print(f'{"b":>2} {"N":>2} {"q":>2} {"H":>2} {"uniform to":>10} {"min count":>9} {"L^N/3^H":>9} '
      f'{"starts":>6} {"pairs":>5} {"paths":>5} {"early":>5}')
for b, n_blocks, q in CASES:
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d, K, big_h = 2 * n_blocks, n_blocks * A, q + 2 * n_blocks
    m = 3 ** big_h
    check(big_h <= 2 * n_blocks + b, 'case has H <= 2N + b')
    counts, pointers = forward_law(b, n_blocks, big_h, 1, keep_pointers=True)
    check(sum(counts) == L ** n_blocks and all(counts[r] == 0 for r in range(0, m, 3)), 'law has mass L^N on units')
    # Every unit start: its law is the translate of the law from 1 by lam^N (z - 1).
    lam_n = pow(9 * pow(2, -A, m), n_blocks, m)
    starts = units(big_h) if big_h <= 5 else units(big_h)[::97] + [m - 1]
    for z in starts:
        other, _ = forward_law(b, n_blocks, big_h, z)
        check(all(other[(r + lam_n * (z - 1)) % m] == counts[r] for r in range(m)), f'translate at z={z}')
    # Uniform on units modulo 3^c for every c <= H (here H <= 2N + b).
    reach = 0
    for c in range(1, big_h + 1):
        projected = [0] * 3 ** c
        for r in range(m):
            projected[r % 3 ** c] += counts[r]
        if len({projected[r] for r in units(c)}) == 1:
            reach = c
    check(reach == big_h, 'law uniform on units mod 3^H')
    least = min(counts[r] for r in units(big_h))
    check(least * 3 ** big_h > L ** n_blocks, 'clause (a) count exceeds L^N 3^-H')
    # Clause (b) for every root x and every unit y mod 3^q.
    pairs = paths = early = 0
    for x in ROOTS:
        for y in units(q):
            lift = y + 3 ** q * ((x * 7 + y) % 3 ** (big_h - q))  # a unit lift of y mod 3^H
            target = (x - lam_n * (lift - 1)) % m  # F_w(lift) = x  iff  F_w(1) = target
            pairs += 1
            word = word_to(pointers, target)
            c_w = sum(9 ** (n_blocks - j) * 2 ** (A * (j - 1)) * (2 ** word[j - 1] + 3) for j in range(1, n_blocks + 1))
            end = F(2 ** K * x - c_w, 9 ** n_blocks)
            check(end.denominator == 1 and end.numerator % 3 ** q == y, f'closed-form end point at x={x}, y={y}')
            valuations = [e for a in reversed(word) for e in (A - a, a)]
            check(len(valuations) == d and sum(valuations) == K and min(valuations) >= 1 and max(valuations) <= L,
                  'valuations in [1, L] with sum K')
            state = F(x)
            for e in valuations:
                state = (2 ** e * state - 1) / 3
                check(state.denominator == 1 and state > 0 and state.numerator % 2 == 1 and state.numerator % 3 != 0,
                      f'inverse state is a positive odd integer prime to 3, x={x}, y={y}')
            check(state == end, 'the inverse steps reproduce the closed form')
            paths += 1
            # Forward: C reaches x after exactly K + d steps; record any earlier visit to x.
            n, first = end.numerator, None
            for t in range(1, K + d + 1):
                n = collatz(n)
                if n == x and first is None:
                    first = t
            check(n == x, 'C^(K+d)(x_d) = x')
            early += first != K + d
            s = end.numerator
            for _ in range(d):
                s = 3 * s + 1
                s >>= v2(s)
            check(s == x >> v2(x), 'S^d(x_d) is the odd part of x')
    check(paths == pairs, 'every pair (x, y) has a legal path')
    print(f'{b:>2} {n_blocks:>2} {q:>2} {big_h:>2} {reach:>10} {least:>9} {L ** n_blocks / 3 ** big_h:>9.3f} '
          f'{len(starts):>6} {pairs:>5} {paths:>5} {early:>5}')

# Control for the unstated hypothesis b >= 1 (finding F1): at b = 0 odd conductors meet no zero factor.
counts, _ = forward_law(0, 2, 5, 1)
reach = 0
for c in range(1, 6):
    projected = [0] * 3 ** c
    for r in range(3 ** 5):
        projected[r % 3 ** c] += counts[r]
    if len({projected[r] for r in units(c)}) == 1:
        reach = c
    else:
        break
check(reach == 2, 'b = 0, N = 2: uniform only through 3^2 although 2N + b = 4')
print('ok  control b = 0, N = 2, H = 5: the law is uniform on units mod 3^2 but not mod 3^3, though 2N + b = 4')
print('ALL GRADER CHECKS PASS')
```

Output relied on:

```
 b  N  q  H uniform to min count   L^N/3^H starts pairs paths early
 1  1  1  3          3         1     0.667     18    28    28     0
 1  2  1  5          5         2     1.333    162    28    28     0
 1  3  1  7          7         4     2.667     17    28    28     0
 2  1  1  3          3         3     2.000     18    28    28     0
 2  1  2  4          4         1     0.667     54    84    84     0
 2  2  1  5          5        18    12.000    162    28    28     0
 2  2  2  6          6         6     4.000      7    84    84     0
 2  3  2  8          8        36    24.000     47    84    84     0
 3  2  3  7          7        18    12.000     17   252   252     0
ok  control b = 0, N = 2, H = 5: the law is uniform on units mod 3^2 but not mod 3^3, though 2N + b = 4
ALL GRADER CHECKS PASS
```
