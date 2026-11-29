---
name: theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of L13484, cycle 1"
desc: |
  Grade of the refutation-charge review of L13484, by a separately started
  fresh-context grader (Claude Opus 5.5): assignment and contract checks, a
  re-derivation of every step with rigidity by a third route, reruns of the
  frozen evidence and the reviewer's programs, the grader's own checks,
  rulings on the seven findings and one of its own, with eight required
  corrections and one optional, word for word. Grade pass; accepted verdict
  refutation-failed; tier 1 asserted as of 2026-11-29 on the conditions it
  lists.
tags: []
sources: []
created: 2026-11-29T08:20:00Z
updated: 2026-11-29T08:20:00Z
---

# Grade of the refutation review of L13484, cycle 1

***

Date of grade: 2026-11-29.

- **Grade:** pass.
- **Accepted verdict:** **refutation-failed**.
- **Tier:** I assert tier 1 for L13484 as of 2026-11-29, on the conditions in section 8. The grade and the verdict do not depend on any correction. The tier depends on corrections R1 to R8 in section 7.

## 1. Grader, independence, and what was read and run

- **Role.** I am a fresh-context grader. I am not the author and not the reviewer, and I was given only the grading assignment and the message that handed it to me. Model: Claude Opus 5.5. I had no part in building the claim, its proof, its evidence, the review assignment or the report.
- **Read.** I read these in full: `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`. I listed the review folder and `subject/` and read nothing else. I opened no file in the frozen checkout and read no other claim, review or repository file.
- **Ran.** Every run used the frozen checkout's interpreter under `nice -n 19`, one run at a time:
  - the frozen evidence, in full mode and with `--quick`, with the frozen checkout as working directory;
  - the reviewer's two programs, copied unchanged from the report's fenced blocks by `extract_programs.py`;
  - my own programs `grader_frozen_testbed.py` (full and `--quick`), `grader_short_denominators.py` and `grader_checker_exit.py`;
  - the extracted `main.py`, copied into the grader's scratch folder beside a stand-in helper `extracted_run/tools.py`, in full mode and with `--quick`.
- **One disclosure about running.** `grader_checker_exit.py` imports the evidence's helper module through the frozen checkout's interpreter and observes what it returns. I did not read the module's source. The hand-off permits running programs with that interpreter, and running the evidence imports the same module, so I count this as running, not opening.
- **Exposure.** The session showed me, without my asking, the organization's general agent-instruction file (conventions for code, git and writing). It says nothing about this claim's mathematics, and I did not use it for the grade. I did no web search and had no contact with the author or the reviewer.

## 2. The assignment checked against `independence.md`

| Item | Required | Finding |
|---|---|---|
| 1 | A refutation charge | Present (assignment §1), with a list of the attack surfaces. |
| 2 | Statement, convention, consumed ledger rows | Present (§2). The list "none" is correct; see below. |
| 3 | Exact subject: paths, freeze date, extraction to the cut | Present (§3), with remarks D1 to D3. |
| 4 | Complete checklist and report contract | Present (`contract.md`, declared to be a whole copy). |
| 5 | Verification home and instructions to preserve the work | Present (§5). |
| 6 | Dependency standing at verdict filing | Present (§6). |
| 7 | Batch or second-cycle material | Not applicable: a single claim in its first cycle, stated in §7. |

**Consumed ledger rows.** I read the frozen bytes for citations. The proof says it uses no other claim and no published result. Its only links, and the evidence page's only links, point to the claim itself and to its own proof. No consequence sentence and no schedule sentence cites a claim. The proof does use some standard facts: the completeness of `Q_2`, the ultrametric inequality, the unique extension of `v2` to finite extensions of `Q_2`, unique factorization in `Q[Y]` and `Q_2[Y]`, and the pigeonhole principle. These are textbook facts, not ledger rows. "None" is right.

**D1. No revision identifier.** The assignment names the paths and the freeze time, but no pinned revision. Item 3 requires one for a private commission. **Ruling: immaterial.** The subject is the extraction, and the reviewer read only that. I ran the extracted `main.py` beside a stand-in helper, and the frozen checkout's `main.py`, in both modes. Every output line was identical. So the checkout's evidence computes exactly what the extracted evidence computes.

**D2. One required input is not listed.** `main.py` imports `Checker` and `evidence_parser` from the repository's helper module `tools`. That module is neither listed nor extracted, and the reviewer disclosed that it could not audit how the exit status is set. **Ruling: immaterial.**

- The verdict does not rest on the evidence.
- The stand-in run shows the helper changes no check's outcome or count.
- `grader_checker_exit.py` shows the helper returns 0 after passing checks and 1 after a failing check. So "Exit status 0 means every check passed" holds.

**D3. The cut.** The extraction carries the card's Statement section. That section includes the "Size of the bound" paragraph, which is a consequence paragraph rather than a conventions or scope paragraph. **Ruling: admissible.**

- It is mathematical text of the claim page.
- The checklist makes it a claim surface.
- It carries no standing, tier, history, roadmap or advocacy.
- The reviewer attacked it (F2).

The proof opens with the words "author-recorded proof". These describe the proof's status, but they belong to the proof file, which travels whole, and they can only reinforce the charge. The evidence carries no `evidence/verify/` material and no sentence about an earlier review. There are no premises to extract.

**Item 4.** I could not compare `contract.md` with its source page, because that page is outside my read set. It contains:

- the report contract;
- the rules for independent routes;
- the grading rules with the verdict words;
- the seven canonical failure modes and all twelve named patterns;
- the repository's addition.

It refers to, but does not supply, the home pages of the two neighbouring disciplines and the tier law. Item 4 does not require them. This does not matter here: the review makes no statistical inference, and the reviewer audited coverage directly.

**Exclusions.** The assignment's list of attacks names surfaces of the frozen proof. It gives no reason why the claim should be true and carries no author material; it widens the charge rather than narrowing it. As described to me, the hand-off message carried no mathematics. It named the frozen checkout's path, whose folder name names only the topic. Nothing excluded was supplied.

**Overall ruling: the assignment is valid.** D1 to D3 do not affect the review.

## 3. The report checked against the contract

| Contract part | Finding |
|---|---|
| Subject block | Present: role, independence facts, model, repository-relative paths, freeze time, scope, convention, independent reasoning, code location and rerun instructions. |
| Independence section | Present: separation from the author, allowed material and what was read, what was run, exposure, and whether the frozen subject stayed unchanged. |
| (a) Restatement | Present. Quantifiers, scope conditions and the convention are kept. The note "vacuous when M <= 2" is correct. |
| (b) Checklist verdicts | Present. There is a verdict for every canonical mode (seven plus the repository's addition), for all twelve named patterns and for both neighbouring disciplines. Inapplicable items are marked. |
| (c) Weakest steps | Present: rigidity, the passage from the 2-adic identity to the integer `I_0`, and the floor with the no-carry step. |
| (d) Strongest attack | Present: both ways `I_0` could vanish, each with the reason it fails. |
| (e) Dependencies | Present. Reading used: the frozen text; no premises. |
| Attacks exhibited | All ten commissioned surfaces are attacked, each with its outcome. |
| Code retained | Two programs in fenced blocks, with rerun commands and the outputs relied on. I reran both; the outputs are identical. |
| Verdict words | Spelled in full throughout. |

No part is missing, so the report is not void. I found no false statement in the report. Its measured run times differ from mine, which does not matter.

**Exposure ruling (reviewer).** The reviewer disclosed that the organization's general agent-instruction file was shown to it. I apply the content test:

- Nothing in the report could only have come from that file. The file contains no mathematics and nothing about this claim.
- Every attack follows the assignment's list, the contract's named patterns or the subject itself.
- The strength of the charge comes from the assignment.

**Ruling: immaterial.** The checkout path in the hand-off message is also immaterial. My own exposure to the same file is immaterial for the same reasons.

## 4. My own re-derivations

**4.1 From the integers to `Q_2` and back.**

- Under T, an odd `x = 2^t a - 1` with `a` odd satisfies `T^s(x) = 3^s 2^(t-s) a - 1` for `s <= t`. So its odd run has length exactly `t`, and a circuit start with k odd steps has `t = k`.
- After the k odd steps the value is `3^k a_i - 1`. Then `l + zeta_i` halvings reach the next start, so `2^(l+zeta_i) x_(i+1) = 3^k a_i - 1`. Multiplying by `2^k` and using `2^k a_i = x_i + 1` gives (R): `2^(lam+zeta_i) x_(i+1) = 3^k x_i + c`.
- Solving (R) for `x_i` and iterating N times gives `x_0 = -(c/3^k) sum_{j<N} 2^(z_j) Y_0^j + 2^(z_N) Y_0^N x_N`. The remainder has valuation at least `lam N`, because `x_N` is an integer, so (S) holds in `Q_2`. Integrality of `x_N` is enough here; finiteness of the cycle is not needed.
- The identity `Q F = P + Y^(3r+1) G` holds in `Z[[Y]]`. Evaluation at a point of `2 Z_2` is a ring homomorphism on `Z_2[[Y]]`, and `v2(Y_0) = lam >= 3`. This gives (V).
- For `i <= 2r`, `3^(2rk) Y_0^i = 3^((2r-i)k) 2^(lam i)` is an integer. So `I_0` is an integer because `x_0` is one.
- `Q` embeds in `Q_2`, and `v2` on `Q_2` restricts to `v2` on `Q`. So "`I_0 != 0`" and the valuation of `I_0` carry back to the integers exactly.

**4.2 The size bound, the floor and no carry.**

- `g_n = 2^(z_(n+r+1)) gamma_n`, because `z` is nondecreasing and `3r+1+n-i >= n+r+1` for `i <= 2r`. Each exponent difference counts the long gaps among `2r - i` consecutive circuits, which gives (G).
- Term n of `G(Y_0)` has valuation `lam n + z_(n+r+1) + v2(gamma_n) >= z_(r+1)`. With `c` and 3 odd, this gives (F) whenever `I_0 != 0`.
- Let `n0` be the first index with `gamma_(n0) != 0`, and suppose `|gamma_(n0)| < 2^lam`. Then term `n0` has valuation at most `lam(n0+1) + z_(n0+r+1) - 1`. Every later term has valuation at least `lam(n0+1) + z_(n0+r+1)`. The least valuation is attained only once, so `G(Y_0) != 0`.
- The size bound (A) uses the real value `Y_0 = 2^(-eps)`, which lies in (0, 1). Then `|Q(Y_0)| <= |q|_1` and `|p_n| <= |q|_1 2^(z_(2r))`. With `x_0 > 0`, `0 < c < 3^k` and `q != 0`, the bound is strict.
- The two bounds point the right way and compose: `2^floor <= 2^(v2 I_0) <= |I_0| < left side`.

**4.3 Rigidity, by a route different from both the author's and the reviewer's.**

- If every `gamma_n = 0`, then `Q F = P`. Write `F = A/B` with `B = 1 - 2^(m1) Y^m` and `deg A < m`, and reduce it to `U/D` in lowest terms, so that `D` divides `B`.
- Every coefficient of F is positive, so F is not a polynomial and `deg D >= 1`.
- `Q U = P D` holds in `Q[Y]` and `gcd(U, D) = 1`, so `D` divides `Q`. Since `Q != 0`, `deg D <= 2r`.
- The 2-adic Newton polygon of `B` is a single segment from `(0, 0)` to `(m, m1)`. The polygon of a product is made of its factors' segments, so every `Q_2`-factor of `B` of degree `d` has a one-segment polygon of slope `m1/m` with integer endpoints. Hence `d m1/m` is an integer and `m/gcd(m, m1)` divides `d`.
- `D`'s `Q_2`-factors are factors of `B`. So `deg D` is a positive multiple of `M = m/gcd(m, m1)`, and `2r >= M`.
- This agrees with the author's product-of-roots argument and with the reviewer's ramification argument.
- `grader_short_denominators.py` confirms that the degree is a positive multiple of `M` on all 32474 primitive words of period 2 to 14. It uses its own exact Euclidean algorithm, a fourth primitive besides flint's gcd, sympy's gcd and the Hankel rank.

**4.4 The pigeonhole lemma and claim (ii).**

- The lemma's counting is correct: `(H+1)^N > (NB)^R (H+1)^R >= (NBH+1)^R`.
- Divide equation n by `2^(z_(n-2r))`. Its coefficients then lie in `[1, 4^r]`, with `R = r`, `N = 2r+1` and `B = 4^r`. So `H <= (NB)^(r/(r+1)) < NB`. This gives `|q|_1 < (2r+1)^2 4^r`, and then `Gamma(q) < (2r+1)^2 16^r <= 2^lam` by (G).
- The least element of a positive cycle is odd, because `x/2 < x`. Its predecessor is even, because `(3y+1)/2 > y`. So the least element is a circuit start.
- Apply (i) at `x_min`, with `2^(z_(2r)) <= 4^r` and `z_(r+1) >= 0`. This gives `(x_min + (2r+1)4^r) 3^((2r+1)k) (2r+1)^2 4^r > 2^(lam(3r+1))`.
- Taking `log2` with `3^k = 2^(lam+eps)` gives exactly `(lam - 2 - 2eps) r - eps - 2 log2(2r+1)`. This integer form is equivalent to the logarithmic form.
- Boundaries: `r = 1` needs `lam >= 8`, so (ii) is vacuous for `k <= 5`. Equality in the condition is impossible, because `(2r+1)^2` is an odd factor above 1. When `M <= 2`, no r is admissible.

**4.5 An extra attack.** I asked whether `m` could differ from the period of the gap word. The parity sequence determines a point uniquely, since the parity map is injective on `Z_2`. So the cycle's least period equals the least period of its parity word. In any case `M` is unchanged when `(m, m1)` is replaced by a multiple. No gap.

**Conclusion.** Every step holds. I found no counterexample, no unproved step on which the proof rests, and no checklist failure in the `statement:` field or the proof of (i) and (ii).

## 5. Reruns and my own checks

| Run | Result |
|---|---|
| Frozen evidence, full mode | Exit 0, 14 of 14 checks, identical line for line to the report's quoted output (about 10.6 s). |
| Frozen evidence, `--quick` | Exit 0, identical line for line (about 2.1 s). |
| Extracted `main.py` with the stand-in helper, full and `--quick` | Identical line for line to the two frozen-checkout runs. |
| `l13484_chain_independent.py` | Exit 0, identical to the report's output (about 18 s). |
| `l13484_census_rigidity.py` | Exit 0, identical to the report's output (about 68 s). |
| `grader_frozen_testbed.py`, full and `--quick` | Exit 0; outputs in section 9. |
| `grader_short_denominators.py` | Exit 0; output in section 9. |
| `grader_checker_exit.py` | Exit 0: returns 0 after passing checks and 1 after a failing check. |

## 6. Ruling on each finding

Every correction below lies outside the `statement:` field.

**F1, the claim-form checks are decoration. Accepted.**

- The reviewer showed this on its own test cycles. I checked it on the frozen evidence's own test cycles, with the frozen sampling code and seed.
- Check 1, full run: all 16661 "claim (i)" cases hold by the d-term alone, and also by the `x_0`-term alone. The `--quick` run gives the same for all 2190 cases.
- Check 2: all 51146 cases (2439 in `--quick`) hold by the d-term alone, and also by the `x_min`-term alone.
- These two checks compute the inequality directly from `x_0`, d and q, not from `I_0`. On these inputs they hold by size alone, so they would pass even if every earlier step were wrong. This is an instance of the named pattern "a harness leg with no failing input is decoration".
- It does not touch the proof or the statement.
- Corrections: R5 and the last part of R4, both required. Replacing the two checks is optional (O2).
- The reviewer's leg E ("holds anyway in 76 of 76") is decided by the d-term in the same way. It therefore says nothing about the shortcut map, and F5 does not need it.

**F2, the "Size" paragraphs omit the second hypothesis. Accepted.**

- I verified the logic: the right side of (ii) is below `lam r`, and `2r < M` gives a right side below `lam M / 2`.
- This is an instance of the named pattern "carry hypotheses actually used".
- Corrections: R1 and R2, required.

**F3, two inaccurate sentences in Section 10. Accepted.**

- "The sign of the cycle is used only in the size bound" is false. Positivity is also used to make the least element a circuit start. In a negative cycle an even `x` has `x/2 > x`, so the least element need not be odd.
- "Integrality enters once" omits that `I_0` is an integer only because `x_0` is one. For a rational cycle with odd denominator d, only `d I_0` need be an integer.
- Correction: R3, required. It replaces the whole paragraph.

**F4, the proof's last sentence overstates the evidence. Accepted.**

- The evidence never iterates the map: circuit starts come from a formula, and check 2 takes the minimum over circuit starts only.
- It never evaluates the series 2-adically; the seed identity is checked only in closed rational form.
- It checks that a basis found by lattice reduction contains a vector within `(2r+1) 4^r`, not the pigeonhole lemma itself.
- Its claim-form checks are decided by size alone (F1).
- Correction: R4, required.

**F5, check 3's "so the factor gcd(m, m1) in the claim is needed" is overstated. Accepted.**

- Check 3 shows only that the proved lower bound `deg D >= M` cannot be raised to `deg D >= m`.
- `grader_short_denominators.py` confirms the 136 words, in 12 necklaces. For each of the 12, some level r has `deg D <= 2r < m`, and a multiple of D gives a nonzero q in `Lam_r` with every `gamma_n = 0`. So the rigidity step could not be stated with m instead of M for any of the 136 words.
- Nothing shows that claim (i) or claim (ii) would fail with m.
- Correction: R6, required.

**F6, check 4's description does not match its code. Accepted.**

- The code counts `I_0 = 0` or `v2(I_0)` different from the first-term valuation. The description says "above".
- On the frozen control itself the 90 deviations are 53 above, 37 below and 0 with `I_0 = 0`. In `--quick` the 22 deviations are 18 above, 4 below and 0 zero.
- This is an instance of the named pattern "reproducibility notes are claims".
- Correction: R7, on the evidence page and in the `main.py` docstring, required.

**F7, the counts include every rotation of a word. Accepted as accurate; the correction is optional.**

- By the Möbius formula there are 2536 binary Lyndon words of length 2 to 14, giving 32474 words with rotations, and 1964 words for lengths 2 to 10.
- The reviewer's leg C, which I reran, gives 4296 cycle cases behind the 51146 word cases.
- The wording "every primitive gap word" is literally accurate, so this is no failure mode.
- Correction: O1, optional.

**G1, a grader's finding. Item 1 of the evidence page and the `main.py` docstring say "two circuit starts each".**

- The code checks the set `{least start, start m // 2}`, which is one start when the two coincide.
- Full run: 450 words, 861 (word, start) pairs, and 39 words checked from one start. `--quick`: 120 words, 228 pairs, and 12 words from one start.
- This is a coverage statement that does not match the code, an instance of "reproducibility notes are claims". It does not touch the proof.
- Correction: R8, required.

## 7. Corrections, word for word

Each old text is quoted from the frozen extraction, which is the reviewed text. Each new text replaces its old text exactly. All of them lie outside the `statement:` field. R1 to R8 are **required** for the tier. O1 and O2 are **optional**.

**R1 (F2).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_index.md`, in the Statement section. Outside the `statement:` field.

Old:
```text
**Size of the bound.** The condition `(2r+1)^2 16^r <= 2^lam` allows r
up to `lam/4 - O(log lam)`. With such r the right side of (ii) is
`lam^2 / 4 - O(lam log lam)`, quadratic in k.
```
New:
```text
**Size of the bound.** The condition `(2r+1)^2 16^r <= 2^lam` allows r
up to `lam/4 - O(log lam)`. With such r the right side of (ii) is
`lam^2 / 4 - O(lam log lam)`, quadratic in k. Claim (ii) also requires
`2r < m / gcd(m, m1)`, so its right side is below
`lam m / (2 gcd(m, m1))`: only cycles with `m / gcd(m, m1) > 2r` for r
near `lam/4` reach the quadratic size, and a cycle with
`m / gcd(m, m1) <= 2` gets no bound from claim (ii).
```

**R2 (F2).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof.md`, Section 9.

Old:
```text
*Size.* `(2r+1)^2 16^r <= 2^lam` holds when
`4r + 2 log2(2r+1) <= lam`, so for r up to `lam/4 - O(log lam)`, and
then the right side is `lam^2 / 4 - O(lam log lam)`.
```
New:
```text
*Size.* `(2r+1)^2 16^r <= 2^lam` holds when
`4r + 2 log2(2r+1) <= lam`, so for r up to `lam/4 - O(log lam)`, and
then the right side is `lam^2 / 4 - O(lam log lam)`. Claim (ii) also
requires `2r < m / gcd(m, m1)`, so its right side is below
`lam m / (2 gcd(m, m1))`, and only cycles with `m / gcd(m, m1) > 2r`
for such r reach this size.
```

**R3 (F3).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof.md`, Section 10.

Old:
```text
*What is used.* Integrality enters once: a nonzero integer is at least
the power of two dividing it. Periodicity enters once, in the rigidity
step. The sign of the cycle is used only in the size bound.
```
New:
```text
*What is used.* Integrality enters once: `x_0` is an integer, so `I_0`
is an integer, and a nonzero integer is at least the power of two
dividing it. Periodicity enters once, in the rigidity step. The sign of
the cycle is used in the size bound and in the step of Section 1 that
makes the least element a circuit start.
```

**R4 (F4, F1).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof.md`, Section 10, the last sentence.

Old:
```text
Integer cycles of these maps with the same circuit structure exist, and
the evidence checks every step, and this form of the claim, on them.
```
New:
```text
Integer cycles of these maps with the same circuit structure exist. On
sampled cycles of them the evidence checks the seed identity in its
closed rational form, the integrality of `I_0` and of the `gamma_n`,
the bounds (G) and (A), the valuation floor (F), the no-carry step (N)
and the rigidity step (Rg), and that some kernel vector found by
lattice reduction meets the bound of Section 8. It does not check the
2-adic convergence of Section 2, the step of Section 1 that makes the
least element a circuit start, or the pigeonhole lemma itself. It also
checks this form of claims (i) and (ii), but on the cycles checked the
term with the factor d alone makes each inequality hold, so those two
checks cannot detect an error in the steps they rest on.
```

**R5 (F1).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index.md`, the Scope paragraph.

Old:
```text
**Scope.** These are finite checks of the steps of a proof that holds
for all run lengths and all cycle lengths. They do not prove the claim.
The lattice reduction finds kernel vectors to test; the proof's short
vector comes from the pigeonhole lemma, not from the reduction.
```
New:
```text
**Scope.** These are finite checks of the steps of a proof that holds
for all run lengths and all cycle lengths. They do not prove the claim.
The lattice reduction finds kernel vectors to test; the proof's short
vector comes from the pigeonhole lemma, not from the reduction. On the
cycles checked, each inequality checked as claim (i) in item 1 or as
claim (ii) in item 2 holds by the term with the factor d alone, and
also by the term with `x_0` or `x_min` alone. Those two checks are
consistency checks: they cannot detect an error in the steps of the
proof, which the other checks test.
```

**R6 (F5).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index.md`, item 3.

Old:
```text
   `m / gcd(m, m1)`. In 136 of them the degree is below m, so the factor
   `gcd(m, m1)` in the claim is needed.
```
New:
```text
   `m / gcd(m, m1)`. In 136 of them the degree is below m, so the lower
   bound `m / gcd(m, m1)` that the rigidity step proves for this degree
   cannot be raised to m. This does not show that the claim would fail
   with m in place of `m / gcd(m, m1)`.
```

**R7 (F6), part a.** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index.md`, item 4.

Old:
```text
4. A control: among kernel vectors with `Gamma(q) >= 2^lam` some
   evaluations have `v2(I_0)` above the valuation of their first
   nonzero term. So the hypothesis `Gamma(q) < 2^lam` is used, and the
   no-carry check is not vacuous.
```
New:
```text
4. A control: among kernel vectors with `Gamma(q) >= 2^lam` some
   evaluations have `I_0 = 0` or `v2(I_0)` different from the valuation
   of their first nonzero term. So the hypothesis `Gamma(q) < 2^lam` is
   used, and the no-carry check is not vacuous.
```

**R7 (F6), part b.** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py`, the module docstring. This changes only the docstring. The docstring's first line, which the program uses as its parser description, is unchanged. The program must still print exactly the 14 check lines it prints now.

Old:
```text
4. Control: the no-carry hypothesis is needed. Among vectors with
   Gamma(q) >= 2^lam, some evaluation has v2(I_0) above the valuation of
   its first nonzero term.
```
New:
```text
4. Control: the no-carry hypothesis is needed. Among vectors with
   Gamma(q) >= 2^lam, some evaluation has I_0 = 0 or v2(I_0) different
   from the valuation of its first nonzero term.
```

**R8 (G1), part a.** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index.md`, item 1.

Old:
```text
1. The chain of the proof, on sampled gap words (run lengths up to 32,
   periods up to 30, drawn with a fixed seed), from two circuit starts
   each, at levels 1 to 10, for every vector of a reduced basis of the
```
New:
```text
1. The chain of the proof, on sampled gap words (run lengths up to 32,
   periods up to 30, drawn with a fixed seed), from the least circuit
   start and the start of index m // 2 (one start when they coincide),
   at levels 1 to 10, for every vector of a reduced basis of the
```

**R8 (G1), part b.** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py`, the module docstring. This changes only the docstring, and the output must be unchanged.

Old:
```text
1. Kernel-vector chain, on sampled gap words (run lengths k up to 32,
   periods m up to 30), two circuit starts each, levels r = 1..10, and
```
New:
```text
1. Kernel-vector chain, on sampled gap words (run lengths k up to 32,
   periods m up to 30), from the least circuit start and the start of
   index m // 2 (one start when they coincide), levels r = 1..10, and
```

**O1 (F7, optional).** File `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index.md`.

Item 2. Old:
```text
   for run lengths 6 to 9 and every level the claim allows (51146
   cases).
```
New:
```text
   for run lengths 6 to 9 and every level the claim allows (51146
   cases; the rotations of a word give the same case, and up to
   rotation there are 4296).
```
Item 3. Old:
```text
   2 to 14 (32474 words): the reduced denominator of
```
New:
```text
   2 to 14 (32474 words, 2536 up to rotation): the reduced denominator of
```

**O2 (F1, optional).** Either delete the two claim-form checks from `main.py`, or keep them and also print, for each, the least margin in bits of the `x_0` (or `x_min`) term alone and of the d-term alone over the right side. This is not needed once R5 is applied.

## 8. Grade, verdict and tier

- **Grade: pass.** The assignment is valid (section 2), the report meets the whole contract (section 3), and the exposure is immaterial.
- **Accepted verdict: refutation-failed.** The statement of L13484 and its proof survive every commissioned attack and my own re-derivation. Findings F1 to F7 and G1 concern descriptive text and evidence text outside the `statement:` field. None of them defeats a step of the proof.

**Tier 1 for L13484, asserted as of 2026-11-29, on these conditions.** Under `independence.md`, this pass on a whole-claim review under a refutation charge, with the verdict refutation-failed, is itself the acceptance.

- **C1.** The `statement:` field stays exactly as frozen on 2026-11-29 at 07:20:36Z. Any change to it makes a new subject, which this grade does not cover.
- **C2.** R1 to R8 are applied word for word, in the change that records the tier or before it. The card discloses them as the places where its current text differs from the reviewed text. All of them lie outside the `statement:` field, so the acceptance stays in force.
- **C3.** The following are filed under `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/`:
  - the report and this grade, unchanged;
  - the reviewer's two programs, byte for byte as in the report's fenced blocks;
  - the grader's programs of section 9.

  The stand-in helper goes in its own subfolder, `extracted_run/`, so that it cannot shadow the repository helper that `grader_checker_exit.py` imports.

- **C4.** The record's index page and the card's Standing paragraph state the exposure and the ruling: the reviewer and the grader were each shown the organization's general agent-instruction file, which carries no mathematics, and the grader ruled the exposure immaterial.
- **C5.** The proof consumes no ledger row, which I checked, so the tier depends on no other claim's standing.
- **C6.** The tier law's other requirements, which I was not given, are met at integration, including its clean-checkout gate on the evidence. Any card sentence that describes this review or this grade must match them; I was not given the card's standing text, so the integrator checks this.

## 9. Programs the grade relies on

As run for this grade, each program ran with `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/<file>`. Once the programs are filed under C3, each reruns from the repository root as shown with its file.

### extract_programs.py

Rerun: `uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/extract_programs.py <report.md> <output folder>`

```python
"""Copy the reviewer's two programs out of the report's fenced python blocks."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
out_dir = Path(sys.argv[2])
names = ["l13484_chain_independent.py", "l13484_census_rigidity.py"]
blocks = []
lines = report.split("\n")
i = 0
while i < len(lines):
    if lines[i].strip() == "```python":
        j = i + 1
        while lines[j].strip() != "```":
            j += 1
        blocks.append("\n".join(lines[i + 1 : j]) + "\n")
        i = j
    i += 1
assert len(blocks) == 2, len(blocks)
for name, body in zip(names, blocks):
    (out_dir / name).write_text(body)
    print(name, len(body.splitlines()), "lines")
```

Output relied on:
```
l13484_chain_independent.py 382 lines
l13484_census_rigidity.py 300 lines
```

### grader_frozen_testbed.py

Rerun: `uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grader_frozen_testbed.py`, and again with `--quick`.

```python
#!/usr/bin/env python3
"""Grader's measurements on the frozen evidence's own testbed (L13484).

The frozen evidence's check 1 draws its gap words with a fixed seed. This
program redraws exactly the same words with the frozen sampling code
(params, v2, is_primitive, cycle_points, kernel_basis and sample_word are
copied from the extracted evidence/main.py with only their docstrings and
comments removed) and measures what the review's findings assert about
that evidence:

  G1. how many circuit starts each sampled word is checked from (the
      evidence says "two circuit starts each");
  F1. in how many "claim (i)" cases of check 1 the additive d-term alone,
      and the x_0-term alone, exceeds the right side 2^(lam(3r+1)+z(r+1));
      and the same for the "claim (ii) in exact form" cases of check 2,
      on the frozen census with the frozen cycle generator;
  F6. how the control's deviating evaluations split into v2(I_0) above the
      first-term valuation, below it, and I_0 = 0.

It also recounts, by the Moebius formula for binary Lyndon words, the
necklace and word counts of checks 2 and 3 (F7). All arithmetic is exact.
With --quick it measures the testbed of the frozen evidence's --quick run
instead. Exit status 0 means every recomputed total equals the frozen
evidence's in the same mode.
"""

import random
import sys
from fractions import Fraction
from math import gcd

from flint import fmpz_mat

FULL_K = (2, 3, 4, 8, 12, 16, 20, 24, 32)
FULL_M = (9, 10, 14, 21, 30)
QUICK_K = (2, 4, 8, 16)
QUICK_M = (9, 10, 14)
WORDS = 10
MAX_R = 10
SEED = 13484


# --- copied from the extracted evidence/main.py, docstrings removed --------
def params(k: int) -> tuple[int, int]:
    lam = (3**k).bit_length() - 1
    return lam, lam - k


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def is_primitive(word: list[int]) -> bool:
    m = len(word)
    return not any(
        (m % d == 0) and (word == word[d:] + word[:d]) for d in range(1, m)
    )


def cycle_points(k: int, word: list[int]) -> tuple[list[int], int] | None:
    lam, l = params(k)
    m = len(word)
    betas = []
    total = 0
    for start in range(m):
        beta, exponent = 0, 0
        for i in range(m):
            gap = l + word[(start + i) % m]
            beta = 3**k * beta + ((1 << gap) - 1) * (1 << exponent)
            exponent += k + gap
        betas.append(beta)
        total = exponent
    delta = (1 << total) - 3 ** (k * m)
    if delta <= 0:
        return None
    common = delta
    for beta in betas:
        common = gcd(common, beta)
    d = delta // common
    return [((beta // common) << k) - d for beta in betas], d


def kernel_basis(rows: list[list[int]], n: int) -> list[list[int]]:
    r = len(rows)
    bits = max(abs(entry) for row in rows for entry in row).bit_length()
    weight = 1 << (bits * (r + 1) + 4 * n + 64)
    lattice = [[0] * (n + r) for _ in range(n)]
    for i in range(n):
        lattice[i][i] = 1
        for j in range(r):
            lattice[i][n + j] = weight * rows[j][i]
    basis = []
    for row in fmpz_mat(lattice).lll().tolist():
        row = [int(entry) for entry in row]
        if all(entry == 0 for entry in row[n:]) and any(row[:n]):
            basis.append(row[:n])
    return basis


def sample_word(k: int, m: int, trial: int, rng: random.Random) -> list[int]:
    while True:
        if trial % 2 == 0:
            lam, _ = params(k)
            least = next(
                m1 for m1 in range(m + 1) if (1 << (m * lam + m1)) > 3 ** (k * m)
            )
            m1 = min(m - 1, least + rng.randint(0, 2))
            word = [1] * m1 + [0] * (m - m1)
            rng.shuffle(word)
        else:
            word = [rng.randint(0, 1) for _ in range(m)]
        if is_primitive(word) and (0 < sum(word) < m) and cycle_points(k, word):
            return word
# --------------------------------------------------------------------------


def lyndon_count(n: int) -> int:
    """Number of binary Lyndon words of length n (Moebius formula)."""
    def mobius(x: int) -> int:
        result, p = 1, 2
        while p * p <= x:
            if x % p == 0:
                x //= p
                if x % p == 0:
                    return 0
                result = -result
            p += 1
        return -result if x > 1 else result
    total = sum(mobius(e) * 2 ** (n // e) for e in range(1, n + 1) if n % e == 0)
    assert total % n == 0
    return total // n


def main() -> int:
    quick = "--quick" in sys.argv[1:]
    ks, ms = (QUICK_K, QUICK_M) if quick else (FULL_K, FULL_M)
    census_ks, census_ms = (range(6, 8), range(3, 11)) if quick else (range(6, 10), range(3, 14))
    print("mode:", "--quick" if quick else "full")
    rng = random.Random(SEED)
    words = one_start = starts_total = 0
    claim_i = dterm_alone = xterm_alone = 0
    control = {"above": 0, "below": 0, "zero": 0}
    no_carry = rigidity = 0
    for k in ks:
        lam, _ = params(k)
        p3 = 3**k
        c = p3 - 2**k
        y0 = Fraction(1 << lam, p3)
        ypow = [y0**i for i in range(max(max(ms), 2 * MAX_R) + 1)]
        for m in ms:
            for trial in range(WORDS):
                word = sample_word(k, m, trial, rng)
                xs, d = cycle_points(k, word)
                m1 = sum(word)
                g = gcd(m, m1)
                starts = sorted({min(range(m), key=lambda t: xs[t]), m // 2})
                words += 1
                starts_total += len(starts)
                one_start += len(starts) == 1
                for start in starts:
                    x0 = xs[start]
                    zeta = [word[(start + i) % m] for i in range(m)]
                    prefix = [0]
                    for letter in zeta:
                        prefix.append(prefix[-1] + letter)

                    def z(j: int, prefix: list[int] = prefix) -> int:
                        return (j // m) * m1 + prefix[j % m]

                    for r in range(1, MAX_R + 1):
                        n = 2 * r + 1
                        rows = [
                            [1 << (z(nn - i) - z(nn - 2 * r)) for i in range(n)]
                            for nn in range(2 * r + 1, 3 * r + 1)
                        ]
                        for q in kernel_basis(rows, n):
                            norm = sum(abs(e) for e in q)
                            p = [
                                sum(q[i] << z(nn - i) for i in range(nn + 1))
                                for nn in range(n)
                            ]
                            q_at = sum(q[i] * ypow[i] for i in range(n))
                            p_at = sum(p[i] * ypow[i] for i in range(n))
                            i0 = p3 ** (2 * r) * (p3 * x0 * q_at + d * c * p_at)
                            assert i0.denominator == 1
                            i0 = i0.numerator
                            top = 3 * r + 1
                            gs = [
                                sum(q[i] << z(top + nn - i) for i in range(n))
                                for nn in range(m)
                            ]
                            gamma = [gs[nn] >> z(nn + r + 1) for nn in range(m)]
                            big_gamma = max(abs(e) for e in gamma)
                            floor = lam * top + z(r + 1)
                            if not any(gamma):
                                rigidity += 1
                                continue
                            first = next(nn for nn in range(m) if gamma[nn])
                            predicted = (
                                lam * top + lam * first + z(first + r + 1)
                                + v2(gamma[first])
                            )
                            if big_gamma < (1 << lam):
                                no_carry += 1
                                if 2 * r * g < m:
                                    claim_i += 1
                                    factor = p3**n * norm
                                    dterm = factor * d * n * (1 << z(2 * r))
                                    dterm_alone += dterm > (1 << floor)
                                    xterm_alone += factor * x0 > (1 << floor)
                            elif i0 == 0:
                                control["zero"] += 1
                            elif v2(i0) > predicted:
                                control["above"] += 1
                            elif v2(i0) < predicted:
                                control["below"] += 1
    print(f"G1: {words} sampled words, {starts_total} (word, start) pairs, "
          f"{one_start} words checked from one start only")
    print(f"F1: claim (i) cases {claim_i}; decided by the d-term alone {dterm_alone}; "
          f"by the x_0-term alone {xterm_alone}")
    print(f"F6: control deviations {sum(control.values())}: above {control['above']}, "
          f"below {control['below']}, I_0 = 0 {control['zero']}")
    print(f"    (no-carry cases {no_carry}, all-gamma-zero cases {rigidity})")
    # F1 for check 2: the frozen census, with the frozen cycle generator
    census = census_dterm = census_xterm = 0
    for k in census_ks:
        lam, _ = params(k)
        for m in census_ms:
            for code in range(1, (1 << m) - 1):
                word = [(code >> i) & 1 for i in range(m)]
                if not is_primitive(word):
                    continue
                points = cycle_points(k, word)
                if points is None:
                    continue
                xs, d = points
                g = gcd(m, sum(word))
                r = 1
                while (2 * r + 1) ** 2 * 16**r <= (1 << lam):
                    if 2 * r * g < m:
                        n = 2 * r + 1
                        factor = 3 ** (n * k) * n**2 * 4**r
                        right = 1 << (lam * (3 * r + 1))
                        census += 1
                        census_dterm += d * n * 4**r * factor > right
                        census_xterm += min(xs) * factor > right
                    r += 1
    print(f"F1: check 2 cases {census}; decided by the d-term alone {census_dterm}; "
          f"by the x_min-term alone {census_xterm}")
    lyndon = {n: lyndon_count(n) for n in range(2, 15)}
    necklaces = sum(lyndon.values())
    word_total = sum(n * lyndon[n] for n in lyndon)
    quick_words = sum(n * lyndon[n] for n in range(2, 11))
    print(f"F7: binary Lyndon words of length 2..14: {necklaces}; "
          f"with rotations {word_total}; length 2..10 with rotations {quick_words}")
    # totals the frozen run of the same mode printed
    if quick:
        frozen = (228, 2190, 7898, 3827, 22, 2439)
    else:
        frozen = (861, 16661, 36947, 8700, 90, 51146)
    expected = (starts_total == frozen[0], claim_i == frozen[1], no_carry == frozen[2],
                rigidity == frozen[3], sum(control.values()) == frozen[4],
                census == frozen[5], word_total == 32474, quick_words == 1964)
    print("totals equal the frozen evidence's:", all(expected), expected)
    return 0 if all(expected) else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on, full mode (exit 0, about 10 s):
```
mode: full
G1: 450 sampled words, 861 (word, start) pairs, 39 words checked from one start only
F1: claim (i) cases 16661; decided by the d-term alone 16661; by the x_0-term alone 16661
F6: control deviations 90: above 53, below 37, I_0 = 0 0
    (no-carry cases 36947, all-gamma-zero cases 8700)
F1: check 2 cases 51146; decided by the d-term alone 51146; by the x_min-term alone 51146
F7: binary Lyndon words of length 2..14: 2536; with rotations 32474; length 2..10 with rotations 1964
totals equal the frozen evidence's: True (True, True, True, True, True, True, True, True)
```
Output relied on, `--quick` (exit 0):
```
mode: --quick
G1: 120 sampled words, 228 (word, start) pairs, 12 words checked from one start only
F1: claim (i) cases 2190; decided by the d-term alone 2190; by the x_0-term alone 2190
F6: control deviations 22: above 18, below 4, I_0 = 0 0
    (no-carry cases 7898, all-gamma-zero cases 3827)
F1: check 2 cases 2439; decided by the d-term alone 2439; by the x_min-term alone 2439
F7: binary Lyndon words of length 2..14: 2536; with rotations 32474; length 2..10 with rotations 1964
totals equal the frozen evidence's: True (True, True, True, True, True, True, True, True)
```

### grader_short_denominators.py

Rerun: `uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grader_short_denominators.py`

```python
#!/usr/bin/env python3
"""Grader's check of the words whose reduced denominator is shorter than m.

For every primitive gap word of period 2..14 this computes the reduced
denominator D of F = A / (1 - 2^m1 Y^m), A = sum_{j<m} 2^z_j Y^j, by its own
Euclidean algorithm over exact Fractions (not flint, not sympy, not a Hankel
rank). For each word with deg D < m it records m, m1, M = m / gcd(m, m1),
deg D, and whether some level r has deg D <= 2r < m. Only at such a level
does a nonzero q in Lam_r with every gamma_n(q) = 0 and 2r < m exist (q is a
multiple of D, so 2r >= deg D), which is what makes the rigidity step fail
with m in place of M. For each such word and level it builds q from D and
checks q in Lam_r and gamma_n(q) = 0 for one full period. Exit status 0
means every check held and the totals equal the frozen evidence's.
"""

import sys
from fractions import Fraction
from math import gcd


def trim(p: list[Fraction]) -> list[Fraction]:
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def poly_mod(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = trim(a[:])
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        shift = len(a) - len(b)
        for i, c in enumerate(b):
            a[shift + i] -= f * c
        a = trim(a)
    return a


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a, b = trim(a), trim(b)
    while b:
        a, b = b, poly_mod(a, b)
    return [c / a[-1] for c in a]


def poly_div(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = trim(a[:])
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        shift = len(a) - len(b)
        q[shift] = f
        for i, c in enumerate(b):
            a[shift + i] -= f * c
        a = trim(a)
    assert not a
    return q


def is_primitive(word: list[int]) -> bool:
    m = len(word)
    return not any(m % d == 0 and word == word[d:] + word[:d] for d in range(1, m))


def main() -> int:
    words = short_words = 0
    necklaces = {}
    fails = 0
    for m in range(2, 15):
        for code in range(1, (1 << m) - 1):
            word = [(code >> i) & 1 for i in range(m)]
            if not is_primitive(word):
                continue
            words += 1
            m1 = sum(word)
            pre = [0]
            for b in word:
                pre.append(pre[-1] + b)
            a_poly = [Fraction(1 << pre[j]) for j in range(m)]
            b_poly = [Fraction(1)] + [Fraction(0)] * (m - 1) + [Fraction(-(1 << m1))]
            g = poly_gcd(a_poly, b_poly)
            d_poly = poly_div(b_poly, g)
            deg_d = len(d_poly) - 1
            big_m = m // gcd(m, m1)
            if deg_d < 1 or deg_d % big_m:
                fails += 1
            if deg_d >= m:
                continue
            short_words += 1
            key = min(tuple(word[s:] + word[:s]) for s in range(m))
            levels = [r for r in range(1, m) if deg_d <= 2 * r < m]
            necklaces[key] = (m, m1, big_m, deg_d, levels)

            def z(j: int) -> int:
                return (j // m) * m1 + pre[j % m]

            den = 1
            for c in d_poly:
                den = den * c.denominator // gcd(den, c.denominator)
            base = [int(c * den) for c in d_poly]
            for r in levels:
                n = 2 * r + 1
                q = base + [0] * (n - len(base))
                in_lam = all(
                    sum(q[i] << z(nn - i) for i in range(n)) == 0
                    for nn in range(2 * r + 1, 3 * r + 1)
                )
                all_zero = all(
                    sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) == 0
                    for nn in range(m)
                )
                fails += not (in_lam and all_zero)
    print(f"{words} primitive words of period 2..14; {short_words} with deg D < m, "
          f"in {len(necklaces)} necklaces")
    for key, (m, m1, big_m, deg_d, levels) in sorted(necklaces.items(),
                                                     key=lambda t: (len(t[0]), t[0])):
        word = "".join(map(str, key))
        print(f"  {word}: m={m} m1={m1} M={big_m} deg D={deg_d} "
              f"levels r with deg D <= 2r < m: {levels if levels else 'none'}")
    no_level = sum(1 for v in necklaces.values() if not v[4])
    print(f"necklaces with no level r such that deg D <= 2r < m: {no_level}")
    print(f"rigidity degree and kernel-vector failures: {fails}")
    ok = fails == 0 and words == 32474 and short_words == 136
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 3 s):
```
32474 primitive words of period 2..14; 136 with deg D < m, in 12 necklaces
  00010111: m=8 m1=4 M=2 deg D=6 levels r with deg D <= 2r < m: [3]
  00101101: m=8 m1=4 M=2 deg D=6 levels r with deg D <= 2r < m: [3]
  000010011001: m=12 m1=4 M=3 deg D=9 levels r with deg D <= 2r < m: [5]
  000011001111: m=12 m1=6 M=2 deg D=10 levels r with deg D <= 2r < m: [5]
  000100101001: m=12 m1=4 M=3 deg D=9 levels r with deg D <= 2r < m: [5]
  000101101101: m=12 m1=6 M=2 deg D=10 levels r with deg D <= 2r < m: [5]
  001001011101: m=12 m1=6 M=2 deg D=10 levels r with deg D <= 2r < m: [5]
  001010101101: m=12 m1=6 M=2 deg D=10 levels r with deg D <= 2r < m: [5]
  001010110101: m=12 m1=6 M=2 deg D=8 levels r with deg D <= 2r < m: [4, 5]
  001011010101: m=12 m1=6 M=2 deg D=10 levels r with deg D <= 2r < m: [5]
  001101111011: m=12 m1=8 M=3 deg D=9 levels r with deg D <= 2r < m: [5]
  010110111011: m=12 m1=8 M=3 deg D=9 levels r with deg D <= 2r < m: [5]
necklaces with no level r such that deg D <= 2r < m: 0
rigidity degree and kernel-vector failures: 0
```

### extracted_run/tools.py

This stand-in helper sits alone in the subfolder `extracted_run/`. To rerun: copy `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py` into that subfolder. Then run `uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/extracted_run/main.py`, with and without `--quick`, and compare the output with the frozen evidence's.

```python
"""Grader's stand-in for the repository helper the evidence imports.

It lets the extracted evidence/main.py run without any repository code, so
that its check lines can be compared with those of the frozen checkout.
"""

import argparse


class Checker:
    def __init__(self) -> None:
        self.failed = 0
        self.total = 0

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        self.total += 1
        if ok:
            print(f"  [ok] {name}")
        else:
            self.failed += 1
            print(f"  [FAIL] {name}: {detail}")

    def finish(self) -> int:
        if self.failed:
            print(f"{self.failed} OF {self.total} CHECKS FAILED")
            return 1
        print(f"ALL CHECKS PASS ({self.total} checks)")
        return 0


def evidence_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--quick", action="store_true")
    return parser
```

Output relied on: in full mode and with `--quick`, the extracted `main.py` printed, line for line, the same 14 check lines and the same summary line as the frozen checkout's `main.py`. That output is quoted in full in the report's section "Frozen evidence, rerun verbatim". Exit status was 0 in both modes.

### grader_checker_exit.py

Rerun: `uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grader_checker_exit.py`. It must not share a folder with the stand-in helper.

```python
#!/usr/bin/env python3
"""Behavioural test of the helper the frozen evidence imports.

The evidence page says "Exit status 0 means every check passed." The
helper's source is outside the read set, so this program does not read it:
it imports Checker from the frozen checkout's interpreter and observes what
finish() returns after all-passing checks and after one failing check.
"""

import sys

from tools import Checker

passing = Checker()
passing.check("grader probe: true", True, "")
status_pass = passing.finish()

failing = Checker()
failing.check("grader probe: true", True, "")
failing.check("grader probe: false", False, "deliberate failure")
status_fail = failing.finish()

print(f"finish() after all-passing checks: {status_pass}")
print(f"finish() after one failing check: {status_fail}")
sys.exit(0 if (status_pass == 0 and status_fail != 0) else 1)
```

Output relied on (exit 0). The first five lines are printed by the repository helper itself:
```
  [ok] grader probe: true
ALL CHECKS PASS (1 check)
  [ok] grader probe: true
  [FAIL] grader probe: false -- deliberate failure
FAILURES (1 of 2 checks): grader probe: false
finish() after all-passing checks: 0
finish() after one failing check: 1
```
