---
name: theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of claim L13493"
desc: |
  Grade of the refutation-charge review of L13493, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the proof, reruns of the frozen evidence and
  the reviewer's programs, checks by primitives of its own, a ruling from
  the library's card on the one sentence the reviewer could not check,
  and five optional corrections word for word. Grade pass; accepted
  verdict refutation-failed; tier 1 asserted as of 2026-11-29, as a
  theorem conditional on the published theorem, on the conditions it
  lists.
tags: []
sources: []
created: 2026-11-29T11:44:02Z
updated: 2026-11-29T11:44:02Z
---

# Grade of the refutation review of claim L13493

***

## Role and independence

- **Role.** I am a fresh-context grader. I am not the author of claim L13493 and not its reviewer, and I had no part in building either. I was given only this grading assignment. Model: Claude Opus 5.5.
- **What I read.** I read only the review folder:
  - `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md` and `report.md`;
  - `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md`, `subject/evidence/main.py`, `subject/premises/theorem_3_1.md` and `subject/premises/definitions.md`;
  - `grader_only/library_card.md`, the library's card of Evertse and Ferretti (2013) as held at the frozen revision. **I had this card and the reviewer did not.** It was given to me only so that I could rule on finding F8.
- **What I did not open.** I opened no file of the frozen checkout, no other claim, no ledger and no other library page. I ran no git command, used no network and did no web search.
- **Exposure.** An org-wide agent instruction file was shown at session start. It contains workflow and writing rules and nothing about this claim. It governed only how I ran commands.
- **What I ran.** Each run was at `nice -n 19`, one at a time, in the frozen checkout's environment.
  1. The frozen evidence, in full mode and with `--quick`.
  2. A copy of the extracted `subject/evidence/main.py`, run from the grader's scratch folder in both modes. I compared its output with the frozen runs line by line.
  3. The reviewer's four programs. I copied each by hand from its fenced block. My program `compare_copies.py` (below) confirmed that each copy is byte-identical to the block in `report.md`. I ran each one with the arguments the report gives.
  4. My own program `grader_checks.py` (below), which uses arithmetic primitives that neither the author nor the reviewer used.
  5. A modified copy of `main.py` that tests the optional correction C5, plus a copy of that version with a fault injected on purpose.
- **Nothing changed outside the scratch folder.** Nothing was written in the review folder. I checked afterwards for new files and for compiled-cache folders, and found none.

## 1. Assignment check (against `independence.md`)

| Item | Present | Ruling |
| --- | --- | --- |
| 1. Refutation charge | §1, plus a detailed list of attacks | Met. |
| 2. Statement, convention, consumed ledger rows | §2: the `statement:` field, `[map: T]`, "Ledger rows consumed: none", and one published theorem | Met. I read the frozen proof and statement myself. They cite no claim of the corpus: the only links are to the claim's own page and to the library's page for Theorem 3.1. `main.py` imports the repository's test-harness module, which is not a mathematical premise. The list "none, plus Theorem 3.1" is right. |
| 3. Exact subject and extraction cut | §3: four repository-relative paths, frozen 2026-11-29 at 10:26:36Z, with an extraction in `subject/` | Met, with defects D1 to D3 below. |
| 4. Complete checklist and contract | `contract.md`, copied whole, with the repository's addition | Met. |
| 5. Durable home and preservation | §5 | Met. |
| 6. Dependency standing at filing | §6 | Met. |
| 7. Batch or second cycle | §7: single claim, first cycle | Not applicable. |

**Assignment defects.**

- **D1. Premise pages copied whole, not cut to statement and standing.** The cut asks for "the premise statement fields and the premises' standing rows, and nothing else". The two library pages were copied whole. One extra paragraph of `theorem_3_1.md` names L13493 as a consumer, gives its parameters (`R = n+1`, `H* = 1`, `D = 1`, `eps = 1/200`), and says that the proof page checks each hypothesis. This is mild reconciliation-type content.
  - The assignment flags these lines as "not evidence for anything". It places them "at the end" of the page, but they actually sit before the section "Coverage and source reduction". That slip has no effect.
  - **Ruling: immaterial**, by the content test. Every value in that paragraph also appears in the proof's own §8 table, which is in the subject. The report's F2 derives each value from the definitions page and the forms of §5. Nothing in the report could only have come from that paragraph, and the direction of no attack followed it.
- **D2. The source card was not supplied, although one proof sentence relies on it.** §8 of the proof refers to "the library card" and a "qualification" that it records. That card was not in the extraction, so the reviewer could not check the sentence (F8).
  - **Ruling: immaterial to the verdict.** The sentence carries no load, and I resolve it below from the card.
- **D3. No revision identifier.** The assignment names the subject by its paths and freeze time and points to the frozen checkout, citing the repository's convention. Neither the reviewer nor I may open the checkout's files, so neither could compare bytes.
  - **Ruling: immaterial.** I ran a copy of the extracted `main.py` and the checkout's `main.py` in both modes, and their outputs are identical line for line. The identity of the other extracted files with the frozen paths rests on the commissioner's attestation. I state it as a condition in section 7.

**Was anything excluded supplied?** No. The assignment and the hand-off message as described to me contain the charge, rules on reading and running, the command, and standing facts about the premise. They contain no advocacy, no explanation of why the claim is true, and no sibling verdicts. The reviewer disclosed two exposures: the org-wide instruction file and general background knowledge of the subspace-theorem literature. **Both are immaterial.** The first has no mathematical content. For the second, the report's application of the theorem cites only the premise pages.

## 2. Contract check of the report

| Part | Present | Ruling |
| --- | --- | --- |
| Subject block | Role and model, independence facts, frozen paths and date, scope and convention, independent reasoning, code and rerun commands | Met. |
| Independence section | Separation, material read, frozen subject unchanged (stated honestly as not byte-compared), exposures | Met. |
| (a) Restatement | All quantifiers, the three conditions, the clause for k = 1, and the conditionality | Met. |
| (b) Checklist verdicts | All 7 canonical modes, all 12 named patterns, the repository's 2-adic addition, and the two neighbouring disciplines; inapplicable items marked | Met. |
| (c) Weakest steps | Three, re-derived | Met. |
| (d) Strongest attack | Five attacks with the reason each failed | Met. |
| (e) Dependencies | No corpus claim consumed; the one published theorem with its read status; the reading used is stated | Met. |
| Verdict | **refutation-failed**, spelled in full | Met. |
| Code kept with rerun instructions | Four programs in fenced blocks, with commands and outputs | Met. I reran all four and reproduced every printed line and count exactly. |

Two remarks that do not void the report:

- The report's rerun commands quote the checkout's absolute machine path, which begins outside the repository. The commands still work. Wherever the integrator cites them, they should refer to "the frozen checkout".
- In `short_windows_search.py`, a comment says that all anchors after the orbit reaches 1 "cannot obey the gap rule". That is false for consecutive anchors of the cycle {1, 2}: there `2 G = 2 < 3 = 3 d`. The k = 1 result is unaffected. A one-hop window that starts at time 0 and ends in the cycle needs `G_0 = 1`, and that window is inside the program's search range. My separate route finds the same 416,677 windows.

**The report satisfies the whole contract.**

## 3. My own re-derivations and checks

I re-derived every step of `_proof.md` sections 1 to 11. Below are the weakest steps, in my own words.

**(i) Window-dependent exponents become finitely many fixed systems that satisfy Theorem 3.1.**

- Let x = z/g be the primitive window vector, with H = max x_j.
- **Height bounds.** The coordinate sum of x is 2^N times an odd number, so 2^N <= nH. By (W3), log2 n <= N/1000, so log2 H >= (999/1000)N. For the upper bound, H <= sum z = 2^N m_k <= 3^(N+d_0) m_0, by (T4). With (W2) this gives log2 H <= alpha(101/100)N < 2N.
- **Norms.** Because x is primitive, ||x||_2 = ||x||_3 = 1 and ||x||_inf = H.
- **Ratios and their range.** Each ratio of a coordinate form lies in [1/H, 1]. The sum form at place 2 has ratio exactly 2^(-N). So each u lies in [0, 1000/999].
- **The product (M).** The product of all 3n ratios is 2^(-N) times the product of the parts prime to 6, divided by H^n. Those parts are at most m_0 A_0 ... A_(k-1).
  - (T2) gives A_i <= 3^(G_i).
  - (W1) gives 5 sum G < 3N.
  - Hence sum log2 A_i < (3 alpha/5)N < (24/25)N. Also log2 m_0 <= N/100.
  - The margin is then above (3/100)N, which exceeds (1/100) log2 H, because log2 H < 2N. So sum u > n + 1/100.
- **Fixed systems.** Each floor p = floor(600n u) loses less than 1/(600n), so s(tau) > n + 1/200. Rescaling gives exponents f <= 0 that sum to exactly -(n + 1/200), with -f <= u, so r <= H^f.
- **Theorem 3.1, clause by clause** against `premises/theorem_3_1.md` and `definitions.md`:
  - The field is Q, so a_K(v) = 1 and the normalized absolute values are the ordinary ones.
  - The forms have rank n, with determinant 1 at every place, so A_v = 1.
  - H* = H(1, e_j) = H(1, ..., 1) = 1, and D = 1.
  - The union of the forms is {X_0, ..., X_k, X_0 + ... + X_k}, so R = n + 1.
  - eps = 1/200 lies in (0, 1].
  - The Galois maximum collapses, because every sigma fixes a rational x.
  - The cutoff is max{1, n^(200n)}. It holds because log2 H >= N - log2 n >= 1000n + (1000n - 1) log2 n, and this exceeds 200n log2 n by 1000n + (800n - 1) log2 n > 0.
  - The count is C(n) = 10^9 4^n n^14 200^3 ln(600(n+1)) ln(200 ln(3(n+1))).
  - Only the union-and-count conclusion is used. Any proper subspace of Qbar^n contains at most n - 1 vectors that are linearly independent over Q.
  - **Every clause holds.**

**(ii) Bounded variation keeps the count single-exponential.**

- Shifting by g moves every log |L_(j,v)|_v by the same constant, so differences can be taken on z.
- **At inf**, log2 z_j = s_j + alpha t_j + log2 w_j:
  - s is nondecreasing, with range at most N;
  - alpha t is nonincreasing, with range alpha D <= alpha(N + d_0);
  - log2 w_j >= 0, so its variation is at most 2 sum log2 w <= (97/50)N.
  - Total: below (1139/250)N.
- **At 3**, the total is below (889/250)N.
- **At 2**, the sequence is N, S_0 = 0, S_1, ..., S_(k-1), so the total is N + S_(k-1) <= 2N.
- Dividing by log2 H >= 0.999N gives totals below 5. After scaling by 600n and flooring, each row has variation below 7201n - 1 and a first entry in [0, 2400n].
- **Count.** Each row has fewer than e^(16n) possibilities. I re-derived the binomial and factorial chain and every constant (ln 2401 = 7.7836, 1/e = 0.3679, ln 7203 = 8.8822). So there are fewer than e^(48n) profiles.
- **C(n) < e^(50n).** I re-derived the induction:
  - ((n+1)/n)^14 <= (3/2)^14 < 292, since 3^14 = 4782969 < 4784128 = 292 * 2^14;
  - each ratio of logarithms is at most 2;
  - the base is C(2) < 1.18 * 10^23, and ln C(2) = 52.915 by hand.
- **Final count.** #cal T_n < e^(98n), and M <= (n - 1) e^(98n) = k e^(98(k+1)) < e^(1000k), since ln k + 98k + 98 <= 99k + 97 < 1000k.

**(iii) Lemma (I).**

- By (P) and the oddness of the banks, v2 of each prefix sum Y_(r,j) is exactly S_j^(r).
- For a bijection pi with an ascending pair r < s, pi(r) = i < j = pi(s), swapping the two values lowers V by the sum over i <= q < j of (K_q^(s) - K_q^(r)). That sum is nonempty and positive, because hop lengths increase strictly between any earlier and any later member of the sequence.
- So the reversed diagonal is the unique minimizer, and v2(det) = V(pi_0) is finite.
- The argument needs only v2(Y_(r,j)) = S_j^(r). It holds for any odd parts and for windows on different orbits.

**(iv) Section 11 (k = 1).**

- (W1) gives N < (5/2)d_1.
- The step bound gives log2 y_(c_1) <= h + b(d_0 + G_0), with d_0 <= h and G_0 < (3/2)d_1 <= (3/2) log2 y_(c_1).
- So (1 - 3b/2) log2 y_(c_1) < (1 + b)h, and with b < 3/5, log2 y_(c_1) < 16h.
- Hence N < 40h < 100h, because h >= 1, and (W2) fails.

**Computations.**

- **Frozen evidence.** Full mode: 35 of 35 checks pass, exit 0, 6.4 s. Quick mode: 32 of 32, exit 0. The copy of the extracted `main.py` gives identical output in both modes.
- **Reviewer's programs.** All four reproduce every line of the report's outputs, including 551,419 windows, 440 / 240 / 231 chains with 94 and 8 tied minimizers, 416,677 one-hop windows, ln C(2) = 52.915087, and a maximum ln(exact count)/n of 10.5759.
- **My own program `grader_checks.py`** (integer and rational arithmetic only):
  1. The per-place profile count, computed by dynamic programming. It equals the lattice formula and is below 2^(23n) < e^(16n) for n = 2..12.
  2. C(n) < 2^(72n) < e^(50n) for n = 2..10^6, by crude bit-length bounds.
  3. Lemma (I) in a stronger synthetic form: arbitrary odd parts, hop increments mostly at the edge value 1, determinant by the Leibniz sum. 1,320 matrices, no failure. The control, with one hop length equal, breaks the conclusion in 401 of 800 matrices.
  4. Section 11 by run-jumping. The same 416,677 one-hop windows, none with N >= 40h.

## 4. Rulings on the findings

**F1 (the field and the section agree; the section omits the conditionality). Accepted.**

- I compared the two texts clause by clause, and they agree: definitions, the three conditions, the quantifiers over orbits and over the sequence, the bound, and the clause for k = 1.
- The Statement section does not repeat that the proof rests on Theorem 3.1. Correction C1 is optional.

**F2 (Theorem 3.1 is applied exactly as the premise pages state it). Accepted.** My check is in section 3 (i).

**F3 (every admissible window satisfies one fixed system, and the systems are counted correctly). Accepted.** On either reading of "the profiles" in (E), the family cal T_n depends only on n and has fewer than e^(98n) members.

**F4 (every numerical inequality holds). Accepted.** The analytic proofs cover all n, the reviewer's checks reproduce, and my integer route agrees.

**F5 (lemma (I) is correct, and strictness is needed by its argument). Accepted.**

- The tie counts reproduce exactly.
- My synthetic control shows that an equal hop length can also break the conclusion itself, for example through identical rows.

**F6 (section 11 is correct). Accepted.** The analysis is verified, and the exhaustive count is reproduced by a different primitive.

**F7 (section 12 is incomplete about where (W1) and (W2) enter). Accepted as cosmetic.**

- §11 uses (W1) directly.
- (V) and (C) use (W2) through d_0 <= h <= N/100 and log2 m_0 <= N/100.
- Correction C2 is optional.

**F8 (a §8 sentence points outside the reviewer's material). Accepted. Resolved by the grader with the library card, which the reviewer did not have.**

- **What the card supports.** Its status line and its section "Small-parameter qualification" record the qualification on Theorem 2.2 (p. 521) and Proposition 4.4 (pp. 527–528) only. Their single-space wording for small points at a fixed small Q is contradicted, and Theorem 2.2's final numerical simplification on p. 530 is false. The card's coverage table lists Theorem 2.1 and Theorem 3.1 with no qualification, and the card says "No failure of the large-Q theorem is inferred."
  - So the sentence's phrase "the small-height statements on which the library card records a qualification" is accurate.
  - The recorded qualification does not touch Theorem 3.1 as stated, which is the theorem's union-and-count conclusion above the cutoff.
- **What the record also supports.** The premise page records that Section 5 proves Theorem 3.1 by substituting Q = H(x)^(1+eps/n) into Theorem 2.1. At the cutoff H >= n^(n/eps), this gives Q >= n^((n+eps)/eps) = n^(1/delta), which is the large-Q range of Theorem 2.1 that the card cites.
- **What the record does not support.** No page records that Theorem 2.1 is deduced in Section 4 from Theorem 2.3 and Proposition 4.2. No page records that the chain avoids Theorem 2.2 and Proposition 4.4. The card says the long proof of Theorem 2.3 and its dependencies were not verified. That half of the sentence is the author's own, unverified reading of the source's proof.
- **Load.** It carries none. The claim is a theorem conditional on Theorem 3.1 as published, whatever that theorem's proof depends on.
- Correction C3 is optional, but I recommend it.

**F9 (the evidence checks what it says; two legs are weak). Accepted as minor.**

- The B "hop identity" leg defines the toll by subtraction. It therefore reduces to the odd-run fact.
- The C control is true. It shows that equal hops can produce equal, and hence dependent, vectors. It is not a failing input for leg C, but leg C does have failing inputs: the reviewer's "equal" chains break its valuation test in 94 of 240 cases.
- §12 understates the coverage of the evidence.
- Corrections C4 and C5 are optional. No change to the C control is required.

**F10 (no admissible window is known for k >= 2; the claim may be vacuous). Accepted as information.** No change to the subject is needed. Card prose must not suggest that admissible windows with k >= 2 are known.

**F11 (the symbols x and D are reused). Accepted as cosmetic.** No change is required.

**One observation of my own.** §8 numbers the hypotheses one by one as (3.1)–(3.6). The premise page attributes these numbers only as a group. The per-clause numbering cannot be checked from the record. It carries no load.

## 5. Corrections

**The grade depends on none of these corrections.** All are optional. All lie outside the `statement:` field. The old texts are copied from the extraction.

**C1 (F1).** File `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`, Statement section. Apply it to the occurrence in that section.

Old:
```
For `k = 1` no window is admissible, so the claim has content only for
`k >= 2`.
```
New:
```
For `k = 1` no window is admissible, so the claim has content only for
`k >= 2`.

The proof uses Evertse and Ferretti (2013), Theorem 3.1, as published.
The claim is a theorem conditional on that theorem, whose own proof the
library has not verified.
```

**C2 (F7).** File `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`, section 12.

Old:
```
- (W1) enters only through (W1'), the toll budget of (M), (C) and (V).
- (W2) enters through the upper bound of (H) and the margin of (M).
```
New:
```
- (W1) enters through (W1'), the toll budget of (M), (C) and (V), and
  directly in section 11.
- (W2) enters through the upper bound of (H), the margin of (M), the
  budget (C), and `d_0 <= h <= N/100` in (V).
```

**C3 (F8, recommended).** File `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`, section 8, "Standing of the input".

Old:
```
In the source,
Theorem 3.1 is deduced in Section 5 from Theorem 2.1, and Theorem 2.1 in
Section 4 from Theorem 2.3 and Proposition 4.2. That chain does not pass
through Theorem 2.2 or Proposition 4.4, the small-height statements on
which the library card records a qualification.
```
New:
```
In the source,
Theorem 3.1 is proved in Section 5 by a substitution into Theorem 2.1,
the source's count for large Q, as the library page of Theorem 3.1
records. The library card records a qualification on Theorem 2.2 and
Proposition 4.4, the small-height statements, and none on Theorem 2.1 or
Theorem 3.1. Whether the source's proof of Theorem 2.1 uses Theorem 2.2
or Proposition 4.4 has not been checked here or in the library.
```

**C4 (F9).** File `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`, section 12.

Old:
```
Finite checks of sections 2 to 7, 9 and 11 are in `evidence/main.py`;
```
New:
```
Finite checks of sections 1 to 11 are in `evidence/main.py`;
```

**C5 (F9).** File `wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py`, function `window_data`.

Old:
```python
        # the stretch's y-map is y -> (3^o y + A) / 2^g
        toll = (1 << g) * (xs[cs[i + 1]] + 1) - 3**o * (xs[exit_time] + 1)
```
New:
```python
        # the toll by the recursion of section 2: an even value adds 2^s,
        # an odd value multiplies by 3
        toll = 0
        for s, t in enumerate(range(exit_time, cs[i + 1])):
            toll = 3 * toll if xs[t] & 1 else toll + (1 << s)
```
- With this change, "B hop identity" checks (T1) against a toll computed independently by the recursion. The printed labels stay the same.
- I tested it. The changed program's full-mode output is byte-identical to the frozen run: 35 of 35 checks, exit 0.
- With a fault injected into the recursion (even step `+ (1 << s) + 2`), `--quick` prints `[FAIL] B hop identity, on all 100 windows -- 100 windows failed`, while `B toll odd positive` still passes. So the leg now has a failing input.

## 6. Grade and verdict

- **Grade: pass.**
- **Accepted verdict: refutation-failed.**
- The report meets the whole contract. The three assignment defects are immaterial. The reviewer's exposures are immaterial. I re-derived the proof and found no error, no counterexample and no unproved step that it needs.

## 7. Tier

I assert **tier 1** for claim L13493 **as of 2026-11-29**, for the `statement:` field frozen on 2026-11-29 at 10:26:36Z, under these conditions:

1. **The claim is a theorem conditional on the published theorem.** That theorem is Theorem 3.1 of Evertse and Ferretti, *A further improvement of the Quantitative Subspace Theorem*, Annals of Mathematics 177 (2013), as published (journal pp. 523–524, displays (3.1)–(3.10)), applied as the library's premise pages state it.
   - The library holds that theorem at read status "claims checked; proof not verified". Its statement was compared with the print. **Its own proof has not been verified by the library or by this review.**
   - The card must state this condition wherever it records the tier.
2. **The extraction is the frozen text.** The files in `subject/` are the frozen text of the four named paths. This rests on the commissioner's attestation. I verified only that the evidence program behaves identically.
3. **The premise pages are the library's checked text.** `theorem_3_1.md` was last updated at 2026-11-29T09:51:57Z, after the proof page was created at 09:40:00Z. The change it evidently carries is the paragraph naming L13493. The integrator confirms from the history that this edit left the theorem's statement and read status as compared with the print. I could not check this.
4. **Corrections.** The `statement:` field is unchanged. Corrections C1 to C5, if made exactly as given and disclosed on the card, leave this acceptance in force. Any change to the `statement:` field makes a new subject, and this tier does not cover it.
5. **Dependencies.** No corpus claim is consumed, so part (e) places no condition on the ledger. The reading used is the premise pages and the library card as held at the frozen revision.

## Programs the grade relies on

### `compare_copies.py`

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/compare_copies.py <the review folder>/report.md <the grader's scratch folder>`

```python
#!/usr/bin/env python3
"""Compare the grader's copies of the reviewer's programs with report.md.

Each program in report.md is the fenced python block that follows a heading
"### `name.py`". The copy in this folder must equal that block exactly
(the block's text plus one trailing newline).

Usage: python compare_copies.py <report.md> <folder>
"""

import re
import sys
from pathlib import Path


def main() -> int:
    report = Path(sys.argv[1]).read_text()
    folder = Path(sys.argv[2])
    pattern = re.compile(r"^### `([a-z_]+\.py)`\n.*?^```python\n(.*?)^```$", re.S | re.M)
    blocks = pattern.findall(report)
    bad = 0
    for name, body in blocks:
        copy = (folder / name).read_text()
        same = copy == body
        bad += not same
        print(f"{name}: {len(body.splitlines())} lines in the report; copy identical: {same}")
    print(f"{len(blocks)} programs compared; mismatches: {bad}")
    return 1 if bad or len(blocks) != 4 else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):
```
certified_numerics.py: 242 lines in the report; copy identical: True
windows_forward.py: 291 lines in the report; copy identical: True
chains_independence.py: 213 lines in the report; copy identical: True
short_windows_search.py: 82 lines in the report; copy identical: True
4 programs compared; mismatches: 0
```

### `grader_checks.py`

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/grader_checks.py 1000001`

```python
#!/usr/bin/env python3
"""Grader's own checks for claim L13493, by primitives the author and the
reviewer did not use. Integer and rational arithmetic only; no logarithm
is evaluated except as a bit length.

1. (G2) per-place profile count, by dynamic programming with cumulative
   sums over the variation budget (not by a binomial formula), for
   n = 2..12, and compared with 2^(23n), where e^16 > 2^23 is certified
   by integers.
2. (3.10) count C(n) < e^(50n) for n = 2..1000000 through crude integer
   upper bounds (ln x <= log2 x < bit length of x, and a product of
   positive integers is below 2 to the sum of their bit lengths) and
   2^(72n), where e^50 > 2^72 is certified by integers.
3. Lemma (I) in a stronger, synthetic form: any matrix Y with
   v2(Y[r][j]) = S^(r)_j, where S^(r)_j = K^(r)_0 + ... + K^(r)_(j-1) and
   every K^(r)_q < K^(s)_q for r < s, has det Y != 0 with v2(det Y) equal
   to the reverse-diagonal sum. Odd parts are arbitrary (random, or all
   1); hop increments are mostly 1, the edge of strictness. The
   determinant is the Leibniz sum over all permutations. Control: with
   one hop length equal, some matrix breaks the conclusion.
4. Section 11 by run-jumping: for every odd y <= Y, the anchors of the
   orbit of y are found by the closed form of an odd run
   (x -> 3^d m - 1) and halving, and every one-hop window with c_0 = 0
   obeying 2 G_0 < 3 d_1 is checked exactly for 2^N < (y + 1)^40, which
   is N < 40 h. Control: the same test with exponent 2 fails somewhere.

Usage: python grader_checks.py [Y]
"""

import itertools
import random
import sys
from fractions import Fraction
from math import comb, factorial


def v2(a: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    a = abs(a)
    return (a & -a).bit_length() - 1


def e_lower(terms: int = 20) -> Fraction:
    """Return a rational lower bound for e (Taylor partial sum)."""
    return sum((Fraction(1, factorial(j)) for j in range(terms)), Fraction(0))


def l1_count_dp(k: int, radius: int) -> int:
    """Count integer vectors in Z^k with sum |delta_j| <= radius, by DP.

    f[v] is the number of vectors of the current length with sum |.| <= v;
    one more coordinate t gives f'(v) = f(v) + 2 sum_(t=1..v) f(v - t).
    """
    f = [1] * (radius + 1)
    for _ in range(k):
        cum, total = [0] * (radius + 1), 0
        for v in range(radius + 1):
            total += f[v]
            cum[v] = total
        f = [f[v] + (2 * cum[v - 1] if v else 0) for v in range(radius + 1)]
    return f[radius]


def leibniz_det(y: list[list[int]]) -> int:
    """Return the determinant as the signed sum over all permutations."""
    n = len(y)
    total = 0
    for perm in itertools.permutations(range(n)):
        sign = 1
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    sign = -sign
        term = sign
        for r in range(n):
            term *= y[r][perm[r]]
        total += term
    return total


def check_profile_count(fails: list) -> None:
    """Part 1: the per-place profile count against e^(16n)."""
    e_lo = e_lower()
    # e^16 > 2^23 because (lower bound of e)^16 > 2^23
    certified = e_lo**16 > 2**23
    worst = Fraction(0)
    ok = certified
    for n in range(2, 13):
        k, radius = n - 1, 7201 * n
        dp = l1_count_dp(k, radius)
        formula = sum(2**j * comb(k, j) * comb(radius, j) for j in range(k + 1))
        count = (2400 * n + 1) * dp
        ok &= dp == formula and count < 2 ** (23 * n)
        worst = max(worst, Fraction(count.bit_length(), n))
    print(f"1. e^16 > 2^23 certified: {certified}; per-place count by DP equals the"
          f" lattice formula and is < 2^(23n) < e^(16n), n = 2..12: {ok};"
          f" max bit length / n = {float(worst):.3f}", flush=True)
    if not ok:
        fails.append("profile count")


def check_theorem_count(fails: list, top: int) -> None:
    """Part 2: C(n) < e^(50n) through integer upper bounds."""
    certified = e_lower() ** 50 > 2**72
    bad, worst = 0, Fraction(0)
    for n in range(2, top + 1):
        b1 = (600 * (n + 1)).bit_length()            # > log2(600(n+1)) >= ln(600(n+1))
        b2 = (200 * (3 * (n + 1)).bit_length()).bit_length()  # > ln(200 ln(3(n+1)))
        # each factor a satisfies a < 2^(a.bit_length()), so
        # C(n) < 10^9 4^n n^14 200^3 b1 b2 < 2^bits
        bits = ((10**9).bit_length() + (2 * n + 1) + 14 * n.bit_length()
                + (200**3).bit_length() + b1.bit_length() + b2.bit_length())
        bad += not bits <= 72 * n
        worst = max(worst, Fraction(bits, n))
    ok = certified and bad == 0
    print(f"2. e^50 > 2^72 certified: {certified}; integer upper bound of C(n) < 2^(72n),"
          f" n = 2..{top}: {bad == 0}; max bound exponent / n = {float(worst):.3f}", flush=True)
    if not ok:
        fails.append("theorem count")


def random_chain_matrix(rng: random.Random, n: int, mode: str, unit: bool) -> tuple:
    """Return (Y, S) for n synthetic windows of k = n - 1 hops."""
    k = n - 1
    rows_k = [[rng.choice((1, 1, 1, 2, 5)) for _ in range(k)]]
    for _ in range(1, n):
        rows_k.append([kk + rng.choice((1, 1, 1, 2, 3)) for kk in rows_k[-1]])
    if mode == "equal":
        r, q = rng.randint(1, n - 1), rng.randint(0, k - 1)
        rows_k[r][q] = rows_k[r - 1][q]
    s_rows = [[sum(row[:j]) for j in range(n)] for row in rows_k]
    y = [[(1 << s) * (1 if unit else 2 * rng.randint(0, 2**12) + 1) for s in srow]
         for srow in s_rows]
    return y, s_rows


def check_independence(fails: list) -> None:
    """Part 3: lemma (I) on synthetic matrices, with a control."""
    rng = random.Random(29112026)
    tried = bad = 0
    for n in range(2, 7):
        for t in range(300 if n < 6 else 120):
            y, s_rows = random_chain_matrix(rng, n, "strict", unit=t % 3 == 0)
            det = leibniz_det(y)
            expect = sum(s_rows[r][n - 1 - r] for r in range(n))
            tried += 1
            bad += not (det != 0 and v2(det) == expect)
    broken = 0
    for n in range(2, 6):
        for t in range(200):
            y, s_rows = random_chain_matrix(rng, n, "equal", unit=t % 2 == 0)
            det = leibniz_det(y)
            expect = sum(s_rows[r][n - 1 - r] for r in range(n))
            broken += det == 0 or v2(det) != expect
    ok = bad == 0 and broken > 0
    print(f"3. strict increase: {tried} synthetic matrices, n = 2..6, det != 0 and"
          f" v2(det) = reverse-diagonal sum: failures {bad};"
          f" control with one equal hop length breaks it in {broken} of 800", flush=True)
    if not ok:
        fails.append("independence")


def check_one_hop(fails: list, top: int) -> None:
    """Part 4: no one-hop window obeying the gap rule has N >= 40 h."""
    windows = violations = 0
    control = False
    for y in range(1, top + 1, 2):
        # anchors (time, depth) of the orbit of y, by run-jumping, until the value 1
        anchors, time, x = [], 0, y
        while True:
            d = v2(x + 1)
            anchors.append((time, d))
            if x == 1:
                break
            x = 3**d * ((x + 1) >> d) - 1   # the closed form of the odd run
            time += d
            while x % 2 == 0:
                x //= 2
                time += 1
        # the next anchor of the cycle {1, 2}; later ones have d_1 = 1 and
        # G_0 >= 3, so they break the gap rule
        anchors.append((time + 2, 1))
        d0 = anchors[0][1]
        bound40, bound2 = (y + 1) ** 40, (y + 1) ** 2
        for c1, d1 in anchors[1:]:
            g = c1 - d0
            if 2 * g < 3 * d1:
                windows += 1
                n_tot = g + d1
                violations += not (1 << n_tot) < bound40
                control |= (1 << n_tot) >= bound2
    ok = windows > 0 and violations == 0 and control
    print(f"4. odd y <= {top}: {windows} one-hop windows with c_0 = 0 obeying the gap"
          f" rule; violations of N < 40 h: {violations}; control (N >= 2 h occurs): {control}")
    if not ok:
        fails.append("one hop")


def main() -> int:
    """Run every check and return the exit status."""
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 200001
    fails: list = []
    check_profile_count(fails)
    check_theorem_count(fails, 10**6)
    check_independence(fails)
    check_one_hop(fails, top)
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 3.5 s):
```
1. e^16 > 2^23 certified: True; per-place count by DP equals the lattice formula and is < 2^(23n) < e^(16n), n = 2..12: True; max bit length / n = 15.100
2. e^50 > 2^72 certified: True; integer upper bound of C(n) < 2^(72n), n = 2..1000000: True; max bound exponent / n = 47.000
3. strict increase: 1320 synthetic matrices, n = 2..6, det != 0 and v2(det) = reverse-diagonal sum: failures 0; control with one equal hop length breaks it in 401 of 800
4. odd y <= 1000001: 416677 one-hop windows with c_0 = 0 obeying the gap rule; violations of N < 40 h: 0; control (N >= 2 h occurs): True
ALL PASS
```

**Why these routes are independent.**

- The profile count is computed by dynamic programming, where the reviewer used a closed lattice formula and the author used a binomial bound.
- The bound on C(n) uses integer bit lengths, where the author used ball arithmetic and the reviewer used fixed-point atanh enclosures.
- The determinant is a Leibniz sum on synthetic matrices with adversarial odd parts, where the author used Bareiss elimination and the reviewer used fraction elimination, both on orbit windows.
- Section 11 is checked by jumping whole odd runs through their closed form, where the others stepped the map one value at a time.
- These checks support the grade but do not carry it. The grade rests on the re-derivation in section 3.
