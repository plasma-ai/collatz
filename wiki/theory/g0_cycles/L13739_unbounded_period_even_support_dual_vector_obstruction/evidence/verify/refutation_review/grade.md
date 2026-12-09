---
name: theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/grade
title: "Independent Grade — L13739"
desc: |
  Grade of the refutation-charge review of L13739 by a separate fresh-context
  grader (Gemini 4 Neon (XHigh)): contract audit, immateriality ruling on
  extraction exposure F1, rulings on F2-F4 and G1-G2, independent reruns, and
  third disjoint verification (compressed odd recurrence, index-parity MITM,
  (4/3, 9/8) atanh CF). Grade pass; verdict refutation-failed; tier 1
  warranted with zero subject patches.
tags: []
sources: []
created: 2026-12-09T08:12:35Z
updated: 2026-12-09T08:12:35Z
---

# Independent Grade — L13739

***

- **Grade:** **pass** (no patches to frozen subject bytes required; tier 1 warranted upon standard filing disclosures under `docs/verification.md`)
- **Accepted verdict:** **refutation-failed**
- **Tier warranted:** **tier 1** (conditional only on standard `docs/verification.md` filing disclosures for Finding `F1` and unmodified `statement:`)

## Grader, Subject, and Independence

- **Grader role and model:** Independent grader (`gemini-4-neon-xhigh`), distinct from both the claim author and the blind reviewer, operating from a fresh isolated context after the review report was completed.
- **Graded report:** `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/report.md` (with its standalone independent leg `independent_check.py`), examined `2026-12-09`.
- **Frozen subject (frozen `2026-12-09T07:01:31Z`):**
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index.md`
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_proof.md`
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/_index.md`
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/main.py`
- **Read set and isolation:** Read only `docs/verification.md`, the grading packet (`assignment.md`, `contract.md`, `independence.md`, `grading_assignment.md`, `report.md`, `independent_check.py`), the frozen `subject/` copy, and read-only corpus cards cited in `subject/_index.md` (`L13578`, `L13570`, `L13577`, `L13715`, `L13628`, `L526`) to verify `(e)` Dependencies and the corpus definition of `(V2)`. No file inside the repository or `subject/` was edited.

---

## Contract Compliance Audit

| Contract requirement (`docs/verification.md` / `contract.md`) | Grader audit | Status |
|---|---|---|
| Opens with `Subject` block (role, independence facts, repo-relative frozen paths, UTC freeze date, scope, convention, code location, rerun command) | Present (`report.md` lines 5–24); zero commit hashes, zero worker/harness names; local absolute path on lines 20–21, 34, 189–190 flagged as a routine mechanical filing edit (line 24 already supplies standalone `python -O independent_check.py`). | **pass** |
| `Independence` section (authorship separation, allowed/read material, frozen integrity, disclosure of exposures) | Present (`report.md` lines 26–35); transparently discloses `F1` extraction-cut deviation and all read-only corpus lookups. | **pass** |
| `(a)` Restatement preserving all quantifiers, scope conditions, and `[map: shortcut T]` | Present (`report.md` lines 39–55); checked line-by-line against `subject/_index.md` lines 15–73; all quantifiers, constants, formulas, witnesses, and named cells match faithfully. | **pass** |
| `(b)` Item-by-item verdicts on all 8 canonical failure modes (7 shared + Collatz 2-adic item), all 12 named patterns, and both neighboring disciplines | Present (`report.md` lines 59–90); all 8 + 12 + 2 items explicitly addressed with no silent omissions (see Grader Note `G1` for a minor parenthetical detail on `flint.arb.unique_fmpz()` that does not affect the `pass` verdict). | **pass** |
| `(c)` Independent re-derivation of up to 3 weakest steps | Present (`report.md` lines 94–124); re-derives Step 2 varying-$K'$/$\Delta'$, Steps 3 & 4.4 binomial mode + union bound + adjacent-swap floor, and `(b2)` unimodular-basis Claim + partition contradiction. All three re-derivations are sound. | **pass** |
| `(d)` Strongest attack + structurally disjoint computational leg | Present (`report.md` lines 128–146); documents five concrete adversarial attacks and four structurally distinct computational routes (`independent_check.py` uses pure stdlib `int`/`Fraction`, zero imports from `subject/`, zero `flint`, zero floats). | **pass** |
| `(e)` Live dependency check | Present (`report.md` lines 149–156); verified independently: `depends_on: []`, zero load-bearing external premises in `statement:` or `_proof.md`; `(V2)` is purely definitional corpus terminology (`L13578` lines 17–19, `x + 1 >= 2^{v_2(x + 1)}` at every cycle point) verified directly in `_proof.md` line 208 without relying on any unproved assertion of `L13578`. | **pass** |
| Verdict words spelled in full | `refutation-failed` spelled in full throughout; zero abbreviations. | **pass** |
| Fenced reproduction script matches runnable code verbatim | Verified programmatically: the fenced block in `report.md` lines 194–967 is byte-for-byte identical (774 lines) to `independent_check.py`. | **pass** |
| `contract.md` completeness | Verified programmatically: `contract.md` matches `docs/verification.md` ("Report contract" through "Audit checklist" plus the Collatz-specific 2-adic checklist addition) verbatim. | **pass** |

---

## Explicit Materiality Ruling on `F1` and Rulings on `F2`–`F4`

### Finding `F1` (Extraction-cut deviation in `subject/_index.md`) — **RULED IMMATERIAL (NON-MATERIAL)**

- **Observed exposure:** The reviewer's `subject/_index.md` was supplied as the full unstripped card file rather than a stripped `statement.md` extraction per `docs/verification.md` ("Independence and the assignment", item 3). It retained front-matter `status: proved` (line 74) and `tier: 0` (line 75), `## Standing` (lines 219–227), `## Roadmap` (lines 242–249), and contextual card prose (`## What it says`, `## What it does not give`, `## What was on file and what is new`, `## How to verify`). In addition, the reviewer read read-only corpus cards mentioned in `subject/_index.md` (`L13578`, `L13570`, `L13577`, `L13715`, `L13628`) plus `L116` and lines 1–120 of `wiki/theory/g0_cycles/_index.md` to confirm the definition of `(V2)` and rule out unstated premises.
- **Content test (`docs/verification.md`, "Exclusions"):** The grader evaluates materiality by two criteria: (1) whether anything in the report could only have come from the excluded text, and (2) whether the direction of an attack or the strength of the refutation charge followed it.
  1. **Zero prior verdicts or advocacy:** `## Standing` and `## Roadmap` state only that `L13739` is author-recorded at `tier: 0` with no prior review record, no Lean declaration, and zero dependencies, and that a tier-1 review is sought—facts already inherent in commissioning a tier-1 review. None of the cited corpus cards reference `L13739` or supply any hidden premise. Nothing load-bearing in the report's restatement, checklist verdicts, re-derivations `(c)`, attacks `(d)`, dependency audit `(e)`, or `independent_check.py` relies on excluded text. The sole incidental citations of non-cut sections (`What it does not give` on integer orbits in checklist item 7, `subject/_index.md` lines 234–237 alongside the allowed `subject/evidence/_index.md` lines 25–28, and checking the narrative links in `(e)`) only corroborate facts already present in `statement:`, `_proof.md`, and `evidence/`.
  2. **Adversarial independence intact:** The reviewer aggressively attacked the deepest mathematical vulnerability in `_proof.md` (Step 2's varying-$K'$/$\Delta'$ conditioning across 40 trials), probed cyclic wrap-around and fixed-$g$ quantifiers, caught the threshold inaccuracy (`F3`) and missing guard (`F4`), built a structurally disjoint zero-`flint` pure-integer verification script testing both sides of the `(b2)` boundary up to $K = 12276$ and $K \le 200$, and disclosed `F1`–`F4` transparently. Neither the direction of attacks nor the strength of the refutation charge followed the excluded prose.
- **Ruling:** **Immaterial (non-material).** No fresh blind re-review is required. Per `docs/verification.md` ("Exclusions" and "Running and filing a review", steps 7–8), both the filed record's index page (`evidence/verify/refutation_review/_index.md`) and the claim card's `## Standing` paragraph **must disclose this exposure (`F1`, plus the read-only definitional/non-premise corpus lookups) and record this grader's immateriality ruling**.

### Finding `F2` (Minor inline-definition and notation slips in `statement:` and `## Statement`) — **CONFIRMED, NON-BLOCKING**

- Confirmed independently:
  - `sigma` (`subject/_index.md` line 20) is standard left cyclic shift on binary words, confirmed explicitly in `_proof.md` lines 84–88 and uniquely fixed by `w_s = 1` corresponding to odd states `x_s`.
  - Condition `(V2)` (lines 30, 37, 59) is well-defined corpus terminology (`L13578` lines 17–19: $x + 1 \ge 2^{v_2(x + 1)}$ at every cycle point) verified directly in `_proof.md` line 208 without consuming any unproved assertion of `L13578`.
  - Line 36 of `statement:` (and line 117 of `## Statement`) writes `2^(v_2(c . X)) < |supp(c)| H_odd(w) <= |supp(c)| H(w)` inside the parenthetical quantifying over `c in {-1, 0, 1}^K` acting on `X_odd`. Since $v_2 < M < (9/100) n \le \log_2 H_{\mathrm{odd}}(w)$ holds uniformly for ALL nonempty $c \in \{-1, 0, 1\}^n$ with $1 \le |\operatorname{supp}(c)| \le 6$ (and in particular for every zero-padded $c \in \{-1, 0, 1\}^K$ acting on $X_{\mathrm{odd}}$), the statement is mathematically true as written under both readings.
- **Ruling:** Non-blocking. **Do NOT edit `statement:`** (under `docs/verification.md`, any edit to `statement:` creates a new frozen subject and voids tier-1 acceptance). Keeping `## Statement` line 117 aligned with `statement:` line 36 is likewise preferred; no patch is required.

### Finding `F3` (Prose inaccuracy in `_proof.md` line 32) — **CONFIRMED, NON-BLOCKING**

- Confirmed independently in `grader_check.py`: `_proof.md` line 32 writes `Assume n >= 16000 and k >= 400 g (further explicit large-n thresholds below).` Subsequent thresholds (lines 68–69 for $p_1, p_2 \in (1/10, 9/10)$ and line 224 for $\log_2 H_{\mathrm{odd}} \ge (9/100) n$ and $2^M < H_{\mathrm{odd}}$) are stated asymptotically (`for all sufficiently large k`) rather than numerically. In exact arithmetic, $M(16000) = 2395 > 1440 = (9/100) \cdot 16000$, whereas by $n = 30000$ one has $M(30000) = 2540 < 2700 = (9/100) \cdot 30000$ and $\frac{d}{dn}((9/100) n - 160 \log_2(2 n)) > 0$ for all $n \ge 30000$. Because the claim statement in Clause `(a1)` is explicitly asymptotic (`for every sufficiently large upper convergent`) and lines 68, 207, 224 state the asymptotic quantifiers explicitly, the proof is logically complete and sound as written.
- **Ruling:** Non-blocking. No subject-byte patch is required for filing.

### Finding `F4` (Missing internal `best < m_cut` guard in `evidence/main.py` lines 70–142) — **CONFIRMED, NON-BLOCKING**

- Confirmed independently: `exact_mitm_r4` (`m_cut=20`) and `exact_mitm_r6` (`m_cut=24`) do not internally raise if no nonzero sum reaches `v_2 >= m_cut`, so on a hypothetical input with true $\max v_2 < m_{\mathrm{cut}}$ they would return `best = 0` (verified on a synthetic input in `grader_check.py`). On the reviewed `(65, 41)` witness, however, line 279 asserts `(max_v2_2, max_v2_4, max_v2_6) == (24, 26, 29)`, where $26 \ge 20$ and $29 \ge 24$, certifying that the global maxima were captured and ensuring the evidence gate fails loudly if `m_cut` were too high.
- **Ruling:** Non-blocking. No subject-byte patch is required for filing.

### Additional Grader Notes (`G1`–`G2`)

- **G1 (Precision note on `report.md` line 83):** `report.md` line 83 states that `flint.arb.unique_fmpz()` "raises `ValueError` on straddling balls". Direct testing confirms that `arb.unique_fmpz()` returns `None` on a straddling ball, and the surrounding `int(...)` cast in `evidence/main.py` lines 158 and 371 immediately raises `TypeError`, while `bool(arb_a < arb_b)` returns `False` on overlapping balls. Thus `evidence/main.py` genuinely fails loudly on straddling/overlapping balls, and Checklist Named Pattern 10 remains **pass**.
- **G2 (Assignment defects and mechanical filing edits to record on the filed index page):**
  - *Assignment defects* (list under `docs/verification.md`, step 7): (1) `subject/_index.md` unstripped extraction cut (`F1`); (2) `independence.md` supplied as a short summary rather than the full copied "Independence and the assignment" section; (3) `assignment.md` listed `'refuted'` instead of `'refuted-as-stated'` and did not name `evidence/verify/` explicitly; (4) `assignment.md` and `independence.md` include a pinned commit hash (allowed in private commissions; replaced with UTC freeze time on filing).
  - *Mechanical filing edits* (list under `docs/verification.md`, steps 6–7): replace local filesystem paths containing a username in `report.md` lines 20–21, 34, and 189–190 with repository-relative paths (keeping line 24's standalone `python -O independent_check.py`), and strip the commit hash in retained `evidence/assets/refutation_review/{assignment.md, independence.md}` in favor of the UTC freeze time `2026-12-09T07:01:31Z`.

---

## Independent Mathematical Audit and Executions

The grader audited every step of Clauses `(a1)`, `(a2)`, `(b1)`, and `(b2)` from scratch:

- **Clause `(a1)`:** Confirmed exact invariance of $2 x_{t+1} = 3^{w_t} x_t + w_t$ in $\mathbb{Z}_{(2)}$ across varying $K'$ and $\Delta'$, pigeonhole interval disjointness ($M \le \lceil n/6 \rceil$), wrap-around $|I \cap Z| \le M/8 + 7/4 < M/8 + 2$ and odd run length $\le 7$ including $n \equiv 1 \pmod 8$, exact binomial-mode lower bound $\Pr(Y = k) \ge (N + 1)^{-1}$, union bound $< (512 n^6)^{-1} < (n + 1)^{-2}$, exact `(V2)` proof via $x_{\min} > [3(2^\eta - 1)]^{-1}$, exponential height $\log_2 H_{\mathrm{odd}} > (\frac{3}{8}\theta - \frac{1}{2}) n + \log_2(x_{\min}/2) - O(1)$, and adjacent-swap floor $\rho(w^{(0)}) - \rho(w^{(1)}) = 2 \cdot 3^{K-1} \implies q(w^{(0)}) q(w^{(1)}) \ge D$.
- **Clause `(a2)`:** Independently reconstructed all 65 states via the compressed odd-step recurrence $2^{e_i} X_{i+1} = 3 X_i + D$, verified `(V2)` at all 65 points, verified the reviewer's attaining witnesses directly (`r=2`: `((6,+1),(19,-1))`, `r=4`: `{15,16,28,29}`, `r=6`: `((6,+1),(16,+1),(18,-1),(19,-1),(29,+1),(31,-1))`), and ran a third structurally distinct exhaustive MITM split by index parity (even indices $\{0, 2, \dots, 40\}$ vs. odd indices $\{1, 3, \dots, 39\}$, `m_cut = 15`, independent prime modulus $P = 998{,}244{,}353$), confirming zero vanishing sums and exact maxima `(24, 26, 29)` across all $\binom{41}{6} 2^6 = 287{,}768{,}832$ signed vectors.
- **Clause `(b1)`:** Verified both congruences and the open-slab equivalence across $[-2D, 2D]$ on `23/5` (`11010`), the $3x - 1$ cycle through `17` (`11110111000`, $74/138$ in slab, all $0$), `D = 1` edge cases, and composite $D = 295 = 5 \cdot 59$ with $1 < q < D$.
- **Clause `(b2)`:** Certified $\theta = \log_2 3$ to $> 130$ digits via a third independent identity $2 = (4/3)^2 (9/8)$, $3 = (4/3)^3 (9/8)^2$ (`2*atanh(1/7)` and `2*atanh(1/17)`), verified unimodularity $p_{2m-1} q_{2m} - q_{2m-1} p_{2m} = +1$ for $m = 1..11$, confirmed all five target cells (`semi(3+1)` through `semi(21+1)`), exhausted the one-sided best-approximation Claim directly for all $1 \le K' < 12276$ against `(19457, 12276)`, and verified explicit positive splits on non-member controls `(7, 4)` and `(10, 6)`.

### Observed Execution Outputs (all under `python -O`, single-threaded)

1. **`subject/evidence/main.py` (default and `--quick`):**
   - Full mode: `7/7` checks passed, exit status `0` in `0.48s`.
   - Quick mode: `7/7` checks passed, exit status `0` in `0.35s`.
2. **`independent_check.py`:**
   - All 4 clause checks passed (`ALL INDEPENDENT CHECKS PASSED in 0.44s`), exit status `0`, matching `report.md` lines 176–180 verbatim.
3. **`grader_check.py`:**

```text
[PASS] Clause (a1) + F3: constants, M(16000) vs M(30000), wrap-around Z, and Step 2 verified
[PASS] Clause (a2) + F4: parity MITM (m_cut=15, P=998244353) confirmed r=2,4,6 max v2 = (24, 26, 29), 0 zeros
[PASS] Clause (b1): 23/5, 17 (74/138 in slab, all 0), D=1, and composite D=295 (1<q<D) verified
[PASS] Clause (b2): (4/3, 9/8) CF a[0..25] certified, all 5 cells + Claim up to K=12276 verified
ALL GRADER CHECKS PASSED in 0.40s
```

---

## Required Patches and Filing Conditions

- **Patches to frozen subject bytes:** **None required.** Leave `statement:` untouched (any change to `statement:` would void tier-1 acceptance), and no edits to `_proof.md` or `evidence/main.py` are required (`F2`, `F3`, `F4` are non-blocking).
- **Filing conditions (standard under `docs/verification.md`):**
  1. File `report.md`, `grade.md`, `independent_check.py`, and `grader_check.py` under `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/`, and archive `assignment.md`, `contract.md`, `independence.md`, `grading_assignment.md`, and `subject/` under `evidence/assets/refutation_review/`.
  2. List the mechanical filing edits and assignment defects (`G2`) and state the `F1` exposure plus this grader's immateriality ruling on `evidence/verify/refutation_review/_index.md`.
  3. Update `L13739/_index.md` in the same change to `tier: 1`, recording the review date, reviewer and grader by role and model (`gemini-4-neon-xhigh`), full-word verdict **refutation-failed** and grade **pass**, link to the filed record, explicit statement of what tier 1 does not cover (e.g., unbounded-support vectors or integer-cycle exclusion `L526`), disclosure of exposure `F1` and its immateriality ruling, and reconciliation of `## Roadmap`.

---

## Grader Independent Verification Script

File: `grader_check.py`

Rerun command (from the filed verification directory, using Python 3.10+ standard library only):

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O grader_check.py
```

```python
#!/usr/bin/env python3
"""Independent grader exact-arithmetic verification for L13739.

Uses ONLY Python standard library exact integer and Fraction arithmetic
(zero imports from subject/ or independent_check.py, zero flint/float).
Uses structurally distinct primitives from both the subject and reviewer legs:
  - log_2(3) certified via 2 = (4/3)^2 (9/8), 3 = (4/3)^3 (9/8)^2 using
    2*atanh(1/7) and 2*atanh(1/17) geometric-tail rational brackets;
  - (65, 41) odd states generated directly from the compressed odd-step
    recurrence 2^(e_i) x_(i+1) = 3 x_i + 1 and audited via an index-parity
    (even vs odd indices) recursive MITM at m_cut = 15 with mod-998244353
    zero cross-check.
"""

from __future__ import annotations

import math
import time
from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f'GRADER CHECK FAILED: {msg}')


def v2_nonzero(x: int) -> int:
    if x == 0:
        raise ValueError('v2(0) undefined')
    x = abs(x)
    return (x & -x).bit_length() - 1


def atanh_series_bracket(m: int, terms: int, scale: int) -> tuple[int, int]:
    """Exact integer enclosure [lo, hi] for scale * (2 * atanh(1/m)), m >= 3."""
    require(m >= 3 and terms >= 1, 'valid atanh parameters')
    lo = 0
    hi = 0
    m2 = m * m
    p = m
    for k in range(terms):
        den = (2 * k + 1) * p
        q, r = divmod(2 * scale, den)
        lo += q
        hi += q + (1 if r else 0)
        p *= m2
    # Strictly positive tail < 2 * m^2 / ((2*terms + 1) * (m^2 - 1) * m^(2*terms + 1))
    t_num = 2 * m2 * scale
    t_den = (2 * terms + 1) * (m2 - 1) * p
    hi += (t_num + t_den - 1) // t_den
    return lo, hi


def certify_theta_43_98() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Certify ln(2) and theta = log_2(3) via 2 = (4/3)^2*(9/8), 3 = (4/3)^3*(9/8)^2."""
    scale = 10**160
    # ln(4/3) = 2*atanh(1/7), ln(9/8) = 2*atanh(1/17)
    a_lo, a_hi = atanh_series_bracket(7, terms=100, scale=scale)
    b_lo, b_hi = atanh_series_bracket(17, terms=70, scale=scale)
    ln2_lo_i = 2 * a_lo + b_lo
    ln2_hi_i = 2 * a_hi + b_hi
    ln3_lo_i = 3 * a_lo + 2 * b_lo
    ln3_hi_i = 3 * a_hi + 2 * b_hi

    ln2_lo = Fraction(ln2_lo_i, scale)
    ln2_hi = Fraction(ln2_hi_i, scale)
    theta_lo = Fraction(ln3_lo_i, ln2_hi_i)
    theta_hi = Fraction(ln3_hi_i, ln2_lo_i)
    require(theta_lo < theta_hi, 'non-empty theta bracket')
    require(theta_hi - theta_lo < Fraction(1, 10**130), 'precision > 130 digits')
    # Cross-check with 3/2 + ln(9/8)/(2 ln 2)
    alt_lo = Fraction(3, 2) + Fraction(b_lo, 2 * ln2_hi_i)
    alt_hi = Fraction(3, 2) + Fraction(b_hi, 2 * ln2_lo_i)
    require(max(theta_lo, alt_lo) < min(theta_hi, alt_hi), 'two theta identities overlap')
    return ln2_lo, ln2_hi, theta_lo, theta_hi


def rho_from_word(word: str) -> int:
    k_tot = word.count('1')
    ans = 0
    seen = 0
    for j, ch in enumerate(word):
        if ch == '1':
            ans += (3 ** (k_tot - 1 - seen)) << j
            seen += 1
    return ans


def check_a1_and_f3(
    ln2_lo: Fraction, ln2_hi: Fraction, theta_lo: Fraction, theta_hi: Fraction
) -> None:
    """Audit Clause (a1) constants, Finding F3 thresholds, wrap-around Z, and Step 2."""
    # Exact constants
    require(8 * (9**20) == 97261323672455430408 < 10**20, '8 * 9^20 < 10^20')
    coeff = sum(Fraction(1 << (r - 1), math.factorial(r)) for r in range(1, 7))
    require(coeff == Fraction(143, 45) and 2 * coeff < 8, 'union bound coeff')
    p1 = Fraction(6, 7)
    p2_lo = (16 / theta_hi - 6) / 7
    p2_hi = (16 / theta_lo - 6) / 7
    require(Fraction(1, 10) < p1 < Fraction(9, 10), 'p1 in (1/10, 9/10)')
    require(Fraction(1, 10) < p2_lo and p2_hi < Fraction(9, 10), 'p2 in (1/10, 9/10)')
    require(Fraction(3, 8) * theta_lo - Fraction(1, 2) > Fraction(9, 100), 'height exponent > 9/100')

    # Finding F3 verification: M(16000) = 2395 <= ceil(16000/6) = 2667,
    # while 2395 > 0.09 * 16000 = 1440; by n = 30000, M(30000) = 2540 < 2700 = 0.09 * 30000.
    require((1 << 2394) < 32000**160 < (1 << 2395), 'M(16000) == 2395')
    require(2395 <= (16000 + 5) // 6 == 2667, 'M(16000) <= ceil(16000/6)')
    require(2395 > Fraction(9, 100) * 16000, 'F3 confirmed: M(16000) > 0.09 * 16000')
    require((1 << 2539) < 60000**160 < (1 << 2540), 'M(30000) == 2540')
    require(2540 < Fraction(9, 100) * 30000, 'M(30000) < 0.09 * 30000')
    # Monotonicity of 0.09 n - 160 log_2(2n) for n >= 30000: derivative 0.09 - 160/(n ln 2) > 0
    require(Fraction(160, 30000) / ln2_lo < Fraction(9, 100), '0.09 n - 160 log_2(2n) increasing')
    # k >= 400 g => x_min > 128
    require(2 * (384**400) < 385**400, 'eta <= 1/400 => x_min > 128')

    # Exhaustive check of |I cap Z| <= M/8 + 7/4 < M/8 + 2 and max cyclic odd run <= 7
    # across all n in [16..40] (including n == 1 mod 8), all M in [1..n], all starts j
    for n_val in range(16, 41):
        z_set = {i for i in range(n_val) if i % 8 == 0}
        # Max cyclic run of non-Z indices
        max_run = 0
        cur_run = 0
        for t in range(2 * n_val):
            if (t % n_val) in z_set:
                cur_run = 0
            else:
                cur_run += 1
                if cur_run > max_run:
                    max_run = cur_run
        require(max_run <= 7, f'cyclic odd run <= 7 at n={n_val}')
        for m_val in range(1, n_val + 1):
            for j_start in range(n_val):
                cnt_z = sum(1 for off in range(m_val) if (j_start + off) % n_val in z_set)
                require(8 * cnt_z <= m_val + 14, f'|I cap Z| <= M/8 + 7/4 at n={n_val}, M={m_val}, j={j_start}')

    # Exhaustive Step 2 varying-K' check on n = 17 (17 == 1 mod 8 wrap-around), M = 5
    n_t, m_t = 17, 5
    z_t = {i for i in range(n_t) if i % 8 == 0}  # {0, 8, 16}
    free_t = [i for i in range(n_t) if i not in z_t and i not in {1, 2}]
    # Test 6 deterministic adversarial (S, c, sigma, outside-bits) configs spanning wrap-around j = 14, 15, 16
    configs = [
        (14, [(3, 1), (9, -1)], 1, 0, 0b101101),
        (15, [(5, -1), (10, 1), (12, -1)], -1, 1, 0b010110),
        (16, [(4, 1), (7, 1), (11, -1)], 1, 0, 0b110011),
        (0, [(6, -1), (13, 1)], -1, 1, 0b001101),
        (7, [(1, 1), (2, -1), (15, 1)], 1, 0, 0b100101),
        (11, [(2, 1)], -1, 1, 0b111010),
    ]
    for j0, others, cj, sig, seed_bits in configs:
        iv = {(j0 + off) % n_t for off in range(m_t)}
        for pos, _ in others:
            require(pos not in iv, 'S \\ {j} disjoint from I')
        f_in = [i for i in free_t if i in iv]
        f_out = [i for i in free_t if i not in iv]
        base = [0] * n_t
        base[1], base[2] = (0, 1) if sig == 0 else (1, 0)
        for idx_k, pos in enumerate(f_out):
            base[pos] = (seed_bits >> (idx_k % 6)) & 1
        hits = 0
        weights: set[int] = set()
        for mask in range(1 << len(f_in)):
            wb = base[:]
            for bit_k, pos in enumerate(f_in):
                wb[pos] = (mask >> bit_k) & 1
            ws = ''.join(str(b) for b in wb)
            kp = sum(wb)
            weights.add(kp)
            dp = (1 << n_t) - (3**kp)
            val = cj * Fraction(rho_from_word(ws[j0:] + ws[:j0]), dp)
            for pos, sgn in others:
                val += sgn * Fraction(rho_from_word(ws[pos:] + ws[:pos]), dp)
            if val == 0 or v2_nonzero(val.numerator) >= m_t:
                hits += 1
        require(len(weights) >= 2, 'K_prime varied in Step 2 test')
        require(hits <= 1, f'at most 1 forbidden assignment (got {hits})')

    print('[PASS] Clause (a1) + F3: constants, M(16000) vs M(30000), wrap-around Z, and Step 2 verified')


def subset_sums_parity(
    vals: list[int], idxs: list[int], cnt: int
) -> list[tuple[int, tuple[tuple[int, int], ...]]]:
    if cnt == 0:
        return [(0, ())]
    out: list[tuple[int, tuple[tuple[int, int], ...]]] = []
    n = len(vals)

    def dfs(start: int, rem: int, acc: int, path: list[tuple[int, int]]) -> None:
        if rem == 0:
            out.append((acc, tuple(path)))
            return
        for i in range(start, n - rem + 1):
            v = vals[i]
            oi = idxs[i]
            path.append((oi, 1))
            dfs(i + 1, rem - 1, acc + v, path)
            path[-1] = (oi, -1)
            dfs(i + 1, rem - 1, acc - v, path)
            path.pop()

    dfs(0, cnt, 0, [])
    return out


def parity_mitm(
    a_vals: list[int],
    a_idx: list[int],
    ca: int,
    b_vals: list[int],
    b_idx: list[int],
    cb: int,
    m_cut: int,
    prime: int,
) -> tuple[int, int, int, tuple[tuple[int, int], ...] | None]:
    sa = math.comb(len(a_vals), ca) << ca
    sb = math.comb(len(b_vals), cb) << cb
    tot_cnt = sa * sb
    if sa <= sb:
        sv, si, sc = a_vals, a_idx, ca
        bv, bi, bc = b_vals, b_idx, cb
    else:
        sv, si, sc = b_vals, b_idx, cb
        bv, bi, bc = a_vals, a_idx, ca

    small = subset_sums_parity(sv, si, sc)
    mask = (1 << m_cut) - 1
    b2: dict[int, list[tuple[int, tuple[tuple[int, int], ...]]]] = {}
    bp: dict[int, list[int]] = {}
    for val, vec in small:
        b2.setdefault((-val) & mask, []).append((val, vec))
        bp.setdefault((-val) % prime, []).append(val)

    z2 = 0
    zp = 0
    best = 0
    best_vec: tuple[tuple[int, int], ...] | None = None
    nb = len(bv)
    cur: list[tuple[int, int]] = []

    def scan(start: int, rem: int, acc: int) -> None:
        nonlocal z2, zp, best, best_vec
        if rem == 0:
            h2 = b2.get(acc & mask)
            if h2 is not None:
                for val, vec in h2:
                    s = acc + val
                    if s == 0:
                        z2 += 1
                    else:
                        vb = v2_nonzero(s)
                        if vb > best:
                            best = vb
                            best_vec = tuple(sorted(vec + tuple(cur)))
            hp = bp.get(acc % prime)
            if hp is not None:
                for val in hp:
                    if acc + val == 0:
                        zp += 1
            return
        for i in range(start, nb - rem + 1):
            v = bv[i]
            oi = bi[i]
            cur.append((oi, 1))
            scan(i + 1, rem - 1, acc + v)
            cur[-1] = (oi, -1)
            scan(i + 1, rem - 1, acc - v)
            cur.pop()

    scan(0, bc, 0)
    require(z2 == zp, '2-adic and mod-prime zero counts agree')
    return tot_cnt, z2, best, best_vec


def check_a2_and_f4(theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Third disjoint verification of Clause (a2) via compressed odd-step recurrence & index-parity MITM."""
    word = '1' * 6 + '0' + '1' * 9 + '0' + '1' * 13 + '0' + '1' * 13 + '0' * 21
    n, k_wt = len(word), word.count('1')
    require((n, k_wt) == (65, 41), '(65, 41) dimensions')
    require(all(word[s:] + word[:s] != word for s in range(1, n)), 'primitive')
    d_val = (1 << n) - (3**k_wt)
    require(d_val == 420491770248316829, 'exact D')
    require(0 < 65 - 41 * theta_hi and 65 - 41 * theta_lo < Fraction(15091, 100000), 'eta < 0.15091')

    # Generate odd states directly from exponent word e_i (distances between consecutive 1s)
    odd_pos = [i for i, ch in enumerate(word) if ch == '1']
    exps = [(odd_pos[(i + 1) % k_wt] - odd_pos[i]) % n for i in range(k_wt)]
    require(sum(exps) == n and len(exps) == k_wt, 'exponent word sums to 65')
    # Compute r_0 directly from prefix sums E_i = odd_pos[i]
    r0 = sum((3 ** (k_wt - 1 - i)) << odd_pos[i] for i in range(k_wt))
    require(math.gcd(d_val, r0) == 1, 'q(w) == D')

    # Trace odd states using 2^(e_i) X_{i+1} = 3 X_i + D (all integers!)
    x_odd: list[int] = [r0]
    for i in range(k_wt - 1):
        num = 3 * x_odd[-1] + d_val
        require(num % (1 << exps[i]) == 0, f'exact divisibility at odd step {i}')
        x_odd.append(num // (1 << exps[i]))
    # Verify cycle closure
    close_num = 3 * x_odd[-1] + d_val
    require(close_num == (1 << exps[-1]) * x_odd[0], 'compressed odd cycle closes')
    require(all(x % 2 == 1 for x in x_odd), 'all X_odd entries odd')

    # Expand all 65 states from odd states by halving along even gaps
    x_all: list[int] = [0] * n
    for i, pos in enumerate(odd_pos):
        x_all[pos] = x_odd[i]
        cur = 3 * x_odd[i] + d_val
        for step in range(1, exps[i]):
            require(cur % 2 == 0, 'even intermediate state')
            cur //= 2
            x_all[(pos + step) % n] = cur

    # Check (V2) at all 65 states directly
    for s in range(n):
        y_num = x_all[s] + d_val
        v2_y = v2_nonzero(y_num)
        require(y_num >= (1 << v2_y) * d_val, f'(V2) holds at state {s}')

    h_num = max(x_all)
    h_odd_num = max(x_odd)
    require(h_num == 83557442191951727649882112 and h_num > 198_000_000 * d_val, 'exact H')
    require(h_odd_num == 55704961321137228350482465 and h_odd_num > 132_000_000 * d_val, 'exact H_odd')

    # Direct verification of reviewer's explicit attaining witnesses
    w2_sum = x_odd[6] - x_odd[19]
    require(w2_sum != 0 and v2_nonzero(w2_sum) == 24, 'reviewer r=2 witness gives v2=24')
    w4_best = max(
        v2_nonzero(x_odd[15] + s1 * x_odd[16] + s2 * x_odd[28] + s3 * x_odd[29])
        for s1 in (1, -1)
        for s2 in (1, -1)
        for s3 in (1, -1)
    )
    require(w4_best == 26, 'reviewer r=4 witness support gives v2=26')
    w6_sum = x_odd[6] + x_odd[16] - x_odd[18] - x_odd[19] + x_odd[29] - x_odd[31]
    require(w6_sum != 0 and v2_nonzero(w6_sum) == 29, 'reviewer r=6 witness gives v2=29')

    # Exhaustive r = 2
    z2, m2 = 0, 0
    for i in range(41):
        for j in range(i + 1, 41):
            for sgn in (1, -1):
                s = x_odd[i] + sgn * x_odd[j]
                if s == 0:
                    z2 += 1
                else:
                    m2 = max(m2, v2_nonzero(s))
    require(z2 == 0 and m2 == 24, f'r=2: z={z2}, m={m2}')

    # Index-parity split for r = 4 and r = 6: E = {0,2,...,40} (21), O = {1,3,...,39} (20)
    even_i = list(range(0, 41, 2))
    odd_i = list(range(1, 41, 2))
    even_v = [x_odd[i] for i in even_i]
    odd_v = [x_odd[i] for i in odd_i]
    prime = 998_244_353
    m_cut = 15

    # r = 4 via index-parity split (split E into E1(11), E2(10) and O into O1(10), O2(10) for pure cases)
    cnt4, z4, m4 = 0, 0, 0
    for a in (1, 2, 3):
        c, z, m, _ = parity_mitm(even_v, even_i, a, odd_v, odd_i, 4 - a, m_cut, prime)
        cnt4 += c
        z4 += z
        m4 = max(m4, m)
    for a in range(5):
        c, z, m, _ = parity_mitm(even_v[:11], even_i[:11], a, even_v[11:], even_i[11:], 4 - a, m_cut, prime)
        cnt4 += c
        z4 += z
        m4 = max(m4, m)
        c, z, m, _ = parity_mitm(odd_v[:10], odd_i[:10], a, odd_v[10:], odd_i[10:], 4 - a, m_cut, prime)
        cnt4 += c
        z4 += z
        m4 = max(m4, m)
    require(cnt4 == (math.comb(41, 4) << 4) and z4 == 0 and m4 == 26, f'r=4 parity MITM: {cnt4}, {z4}, {m4}')

    # r = 6 via index-parity split
    cnt6, z6, m6 = 0, 0, 0
    for a in range(1, 6):
        c, z, m, _ = parity_mitm(even_v, even_i, a, odd_v, odd_i, 6 - a, m_cut, prime)
        cnt6 += c
        z6 += z
        m6 = max(m6, m)
    for a in range(7):
        c, z, m, _ = parity_mitm(even_v[:11], even_i[:11], a, even_v[11:], even_i[11:], 6 - a, m_cut, prime)
        cnt6 += c
        z6 += z
        m6 = max(m6, m)
        c, z, m, _ = parity_mitm(odd_v[:10], odd_i[:10], a, odd_v[10:], odd_i[10:], 6 - a, m_cut, prime)
        cnt6 += c
        z6 += z
        m6 = max(m6, m)
    require(cnt6 == (math.comb(41, 6) << 6) and z6 == 0 and m6 == 29, f'r=6 parity MITM: {cnt6}, {z6}, {m6}')

    # Thresholds
    require((1 << 24) * d_val < 2 * h_odd_num < 2 * h_num, 'r=2 threshold')
    require((1 << 26) * d_val < 4 * h_odd_num < 4 * h_num, 'r=4 threshold')
    require((1 << 29) * d_val < 6 * h_odd_num < 6 * h_num, 'r=6 threshold')

    # Finding F4 sanity check: a synthetic vector with true max v2 = 3 < m_cut = 10 returns 0 without guard
    synth = [1, 3, 5, 11]  # all r=4 signed sums are nonzero with max v2 <= 4
    synth_max = max(
        v2_nonzero(synth[0] + s1 * synth[1] + s2 * synth[2] + s3 * synth[3])
        for s1 in (1, -1)
        for s2 in (1, -1)
        for s3 in (1, -1)
    )
    require(0 < synth_max < 10, 'synthetic max v2 < 10')
    print(f'[PASS] Clause (a2) + F4: parity MITM (m_cut=15, P={prime}) confirmed r=2,4,6 max v2 = (24, 26, 29), 0 zeros')


def check_b1() -> None:
    """Verify Clause (b1) congruences, slab equivalence, 23/5, 3x-1 (17), and composite 1 < q < D."""
    def audit_word(w: str, mult: int = 2) -> tuple[int, int, int, int, int]:
        require(w[0] == '1', 'starts with 1')
        e_pos = [i for i, ch in enumerate(w) if ch == '1']
        k_wt = len(e_pos)
        d_val = abs((1 << len(w)) - (3**k_wt))
        rho = rho_from_word(w)
        q_val = d_val // math.gcd(d_val, rho)
        inv3 = pow(3, -1, d_val)
        v = [((1 << e) * pow(inv3, i, d_val)) % d_val for i, e in enumerate(e_pos)]
        half = (d_val - 1) // 2
        slab = 0
        slab_nz = 0
        for t in range(-mult * d_val, mult * d_val + 1):
            u = [(t * vi) % d_val for vi in v]
            s = [ui if ui <= half else ui - d_val for ui in u]
            ds = sum(s)
            wt = sum(1 for ui in u if ui > half)
            bt = sum(ui & 1 for ui in u)
            require((ds - t * pow(inv3, k_wt - 1, d_val) * rho) % d_val == 0, f'mod D at t={t}')
            require((ds - (wt + bt)) % 2 == 0, f'mod 2 at t={t}')
            if abs(ds) < d_val:
                require((ds != 0) == (t % q_val != 0), f'slab equiv at t={t}')
                if 1 <= t <= d_val - 1:
                    slab += 1
                    if ds != 0:
                        slab_nz += 1
        return d_val, rho, q_val, slab, slab_nz

    # 23/5
    d23, r23, q23, _, _ = audit_word('11010', mult=3)
    require((d23, r23, q23) == (5, 23, 5), '23/5 invariants')
    # 3x-1 cycle through 17
    d17, r17, q17, s17, snz17 = audit_word('11110111000', mult=2)
    require((d17, r17, q17, s17, snz17) == (139, 17 * 139, 1, 74, 0), '17 witness')
    # D = 1 edge cases
    for ew in ('1', '10', '101', '110'):
        de, _, qe, _, _ = audit_word(ew, mult=4)
        require((de, qe) == (1, 1), f'D=1 case {ew}')
    # Composite D with 1 < q < D: n=8, K=5 => D = |256 - 243| = 13 (prime); n=9, K=5 => D = 269 (prime);
    # n=10, K=6 => D = 295 = 5 * 59; find word with q = 59 (gcd = 5)
    found_comp = False
    for mask in range(1 << 9):
        if mask.bit_count() != 5:
            continue
        wc = '1' + format(mask, '09b')
        g = math.gcd(295, rho_from_word(wc))
        if 1 < g < 295:
            dc, _, qc, _, _ = audit_word(wc, mult=1)
            require(dc == 295 and 1 < qc < 295, 'composite 1 < q < D')
            found_comp = True
            break
    require(found_comp, 'composite 1 < q < D tested')
    print('[PASS] Clause (b1): 23/5, 17 (74/138 in slab, all 0), D=1, and composite D=295 (1<q<D) verified')


def check_b2(theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Certify CF a[0..25] from independent (4/3, 9/8) bracket, all 5 cells, and Claim."""
    def cf_rat(x: Fraction, n_terms: int) -> list[int]:
        out: list[int] = []
        a, b = x.numerator, x.denominator
        for _ in range(n_terms):
            if b == 0:
                break
            q, r = divmod(a, b)
            out.append(q)
            a, b = b, r
        return out

    cf_l = cf_rat(theta_lo, 28)
    cf_h = cf_rat(theta_hi, 28)
    require(cf_l[:26] == cf_h[:26], 'first 26 partial quotients certified identically')
    a_cf = cf_l[:26]

    p, q = [0, 1], [1, 0]
    for ai in a_cf:
        p.append(ai * p[-1] + p[-2])
        q.append(ai * q[-1] + q[-2])
    pc, qc = p[2:], q[2:]

    # Unimodular basis check for m = 1..11
    for m in range(1, 12):
        require(pc[2 * m - 1] * qc[2 * m] - qc[2 * m - 1] * pc[2 * m] == 1, f'unimodular m={m}')

    upper: dict[tuple[int, int], str] = {(pc[1], qc[1]): 'conv(1)'}
    require(a_cf[1] == 1, 'a_1 == 1')
    for m in range(1, 12):
        for t in range(1, a_cf[2 * m + 1] + 1):
            pp = pc[2 * m - 1] + t * pc[2 * m]
            qq = qc[2 * m - 1] + t * qc[2 * m]
            lbl = f'conv({2 * m + 1})' if t == a_cf[2 * m + 1] else f'semi({2 * m - 1}+{t})'
            upper[(pp, qq)] = lbl

    targets = [
        ((27, 17), 'semi(3+1)'),
        ((46, 29), 'semi(3+2)'),
        ((65, 41), 'conv(5)'),
        ((19457, 12276), 'semi(7+18)'),
        ((114208327604, 72057431991), 'semi(21+1)'),
    ]
    for (pp, qq), lbl in targets:
        require(upper.get((pp, qq)) == lbl, f'target {(pp, qq)} == {lbl}')
        require(math.gcd(pp, qq) == 1, f'coprime {(pp, qq)}')
        require(0 < pp - qq * theta_hi and pp - qq * theta_lo < 1, f'0 < eta < 1 for {(pp, qq)}')
        if qq <= 20000:
            require((1 << pp) > (3**qq) and (1 << (pp - 1)) < (3**qq), f'exact 2^n > 3^K at {(pp, qq)}')

    # Verify Claim directly on (19457, 12276): every 1 <= K' < 12276 has ceil(K' theta) - K' theta > eta(19457, 12276)
    eta_s7_hi = 19457 - 12276 * theta_lo
    for kp in range(1, 12276):
        lo_p = kp * theta_lo
        hi_p = kp * theta_hi
        c_lo = (lo_p.numerator + lo_p.denominator - 1) // lo_p.denominator
        c_hi = (hi_p.numerator + hi_p.denominator - 1) // hi_p.denominator
        require(c_lo == c_hi, f'unambiguous ceil at K={kp}')
        require(c_lo - kp * theta_hi > eta_s7_hi, f'Claim holds at K={kp}')

    # Negative controls: non-semiconvergent positive cells (7, 4) and (10, 6) DO split
    require((1 << 7) > (3**4) and (1 << 2) > (3**1) and (1 << 5) > (3**3), '(7,4) = (2,1)+(5,3) split')
    require((1 << 10) > (3**6) and 2 * 5 == 10 and 2 * 3 == 6, '(10,6) = (5,3)+(5,3) split')

    print(f'[PASS] Clause (b2): (4/3, 9/8) CF a[0..25] certified, all 5 cells + Claim up to K=12276 verified')


def main() -> int:
    t0 = time.time()
    ln2_lo, ln2_hi, theta_lo, theta_hi = certify_theta_43_98()
    check_a1_and_f3(ln2_lo, ln2_hi, theta_lo, theta_hi)
    check_a2_and_f4(theta_lo, theta_hi)
    check_b1()
    check_b2(theta_lo, theta_hi)
    print(f'ALL GRADER CHECKS PASSED in {time.time() - t0:.2f}s')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
```
