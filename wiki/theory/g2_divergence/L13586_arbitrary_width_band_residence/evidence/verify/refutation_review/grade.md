---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/grade
title: "Independent Grade of the Refutation Review of Claim L13586"
desc: |
  Grade of the refutation-charge review of L13586 by a separate fresh-context
  grader (Gemini 4 Neon (XHigh)): assignment and contract checks (two
  immaterial defects), weakest-step re-derivation, reruns of frozen evidence
  and reviewer code, independent 100-bit and 22,590-case exact check, rulings
  on F1-F3 with 16 word-for-word evidence corrections outside statement. Grade
  pass; verdict refutation-failed; tier 1 asserted as of 2026-12-09.
tags: []
sources: []
created: 2026-12-09T06:48:00Z
updated: 2026-12-09T06:48:00Z
---

# Independent Grade of the Refutation Review of Claim L13586

***

## Formal Grade, Accepted Verdict, and Tier Assertion

- **Grade:** **pass**
- **Accepted verdict:** **refutation-failed**
- **Tier assertion:** Under the tier law and `contract.md`, **tier 1** is asserted for claim **L13586** (`arbitrary_width_band_residence`) as of **2026-12-09** (UTC), **subject to the exact conditions listed in Section 6 below** (principally applying the word-for-word corrections for accepted non-load-bearing evidence findings **F1**, **F2**, and **F3**, all strictly outside the `statement:` field, filing the durable verification record with the pinned commit SHA, and rerunning all checks cleanly).

---

## Role and Independence Record

- **Grader role:** Fresh-context independent grader (model: Gemini 4 Neon (XHigh)), distinct from both the author of claim L13586 and the reviewer who filed `report.md`, with no prior involvement in drafting, proving, coding, or reviewing L13586.
- **Allowed and read material:** Read only `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md`, and the frozen extraction in `subject/` (`subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md`, `subject/evidence/harness.py`, `subject/evidence/main.py`). No other files on the machine were opened, no web search was conducted, and no external theorem-prover commands were run.
- **Frozen integrity:** Every file in `subject/` and `report.md` was inspected read-only and left untouched. All reruns, patch tests, and independent grader scripts were executed strictly inside the grader's scratch folder.

---

## 1. Audit of the Assignment Against `independence.md`

Every required item of `independence.md` ("Independence and the assignment") was checked directly against `assignment.md` and the frozen extraction in `subject/`:

1. **Refutation charge (Item 1 — PASS):** `assignment.md` Section 1 issues a clear adversarial charge to refute the claim (find a real error, counterexample, unproved load-bearing step, or checklist failure), explicitly states that agreement is not the goal, and requires serious exhibited attacks if the claim survives.
2. **Exact claim statement, convention, and consumed ledger rows (Item 2 — PASS):** `assignment.md` Section 2 points to the frozen `statement:` YAML field and `## Statement` section in `subject/statement.md`, preserving `[map: shortcut T and odd-point Syracuse map O]`, and declares consumed ledger rows as **None** (self-contained), instructing disclosure of any undeclared premise. Direct inspection of `subject/statement.md` and `subject/_proof.md` confirms zero undeclared consumed claims, external theorems, or finite computations. The cross-check label `L13569` appears solely in `subject/evidence/_index.md` and `subject/evidence/main.py` at $W = 8$, is never cited by the statement or proof, and was properly disclosed by the reviewer without opening `L13569`.
3. **Exact subject and extraction cut (Item 3 — PASS WITH ONE NON-MATERIAL OMISSION):**
   - `assignment.md` Section 3 gives the repository-relative paths of `_index.md` (`statement:` and `## Statement` only), `_proof.md`, and `evidence/` excluding `evidence/verify/`, together with the freeze timestamp `2026-12-09T05:47:22Z`.
   - Direct inspection of every file in `subject/` confirms a clean extraction cut: zero Standing, Significance, Status, History, Roadmap, prior-review summary, or front-matter tier text appears anywhere in `subject/`.
   - **Minor defect A (omitted pinned commit SHA):** `independence.md` Item 3 specifies that a private commission also names the pinned revision alongside the freeze date; `assignment.md` records `2026-12-09T05:47:22Z` but does not include a commit SHA. **Materiality ruling: non-material.** The reviewer read only the immutable files frozen in `subject/` rather than a moving working tree, so no version drift or contamination occurred. Condition 3 in Section 6 requires the integrator to record the commit SHA corresponding to `2026-12-09T05:47:22Z` in `evidence/verify/`.
   - *(Note on harness placement and execution option: `subject/evidence/harness.py` holds the shared `tools/core/harness.py` helper inside the frozen extraction so `main.py` can be run in isolation; although `assignment.md` mentioned a repository `PYTHONPATH` alternative alongside copying into scratch, the reviewer used the strictly isolated copy-to-scratch route and opened nothing outside `subject/`.)*
4. **Complete audit checklist and report contract (Item 4 — PASS):** `assignment.md` Section 4 supplies the full `contract.md` beside it without abbreviation, including the complete report contract, independent-route rules, grading rules with exact verdict words, all 7 base canonical failure modes, all 12 named patterns, both neighboring disciplines, and the repository's 8th canonical mode (2-adic conjugacy misuse).
5. **Durable verification home and preservation instructions (Item 5 — PASS WITH ONE NON-MATERIAL OMISSION):** `assignment.md` Section 5 instructs preserving all independent reasoning, full verification code, rerun commands, and outputs inside the report while keeping temporary files in scratch.
   - **Minor defect B (staging path instead of durable home):** Section 5 names the staging draft filename rather than explicitly naming the claim's final durable home `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/`. **Materiality ruling: non-material.** All verification artifacts are preserved in full inside `report.md` ready for durable filing in `evidence/verify/`.
6. **Dependency standing check at verdict filing (Item 6 — PASS):** `assignment.md` Section 6 instructs verifying under part (e) that every consumed premise is declared and stands at tier $\ge 1$ with no stale mark (vacuously satisfied here with zero consumed premises).
7. **Batch and cycle specification (Item 7 — PASS):** `assignment.md` Section 7 specifies a single claim in a fresh independent review cycle.
8. **Exclusions and isolation check (PASS — ZERO EXPOSURE):** No author plans, memory, advocacy, sibling verdicts, Standing, Roadmap, Significance, or tier text was supplied in `assignment.md`, `contract.md`, or `subject/`. No excluded text reached the reviewer, so no exposure-materiality cure is required.

---

## 2. Audit of `report.md` Against `contract.md`

Every mandatory component of `contract.md` is present and properly executed in `report.md`:

- **Verdict words spelled in full:** `report.md` writes **`refutation-failed`** (and references **`refuted-as-stated`** and **`proof defective; statement unresolved`**) in full throughout, with zero ambiguous abbreviations.
- **Subject block:** Present and complete (claim ID, reviewer role and model, frozen repository-relative paths and freeze date `2026-12-09T05:47:22Z`, exact scope and `[map: shortcut T and odd-point Syracuse map O]` convention, declared consumed rows, and independent code location with concrete rerun command and summary).
- **Independence section:** Present and complete (authorship separation, exact allowed/read files, confirmation that `subject/` stayed unchanged, confirmation of zero excluded material, search, or communication). Contains zero absolute local paths and zero person, session, or tool-harness names.
- **Part (a) Restatement:** Faithful restatement in the reviewer's own words preserving all definitions ($T$, $e$, $O$, $d$, $G$, pd, `H1`, band system, $m$), quantifiers ($W > 1$, $X$, $J \ge 1$, $N \ge 0$, $\varepsilon \in (0, 2)$), scope conditions, and both clauses (a) and (b).
- **Part (b) Checklist verdicts:** Explicit item-by-item verdict on every checklist item (zero silence):
  - All **8/8 canonical failure modes**: (1) "almost all" to "all", (2) induction presupposing termination, (3) probabilistic/averaging heuristics, (4) circularity, (5) exceptional sets dropped, (6) finite verification overreach, (7) relaxed/averaged convergence, and (8) Collatz-specific 2-adic conjugacy misuse.
  - All **12/12 named patterns**: model-class transport, uniformity from finite instances, extremal claims in own units, consequence sentences as claim surfaces, carrying used hypotheses, composition inheriting unproved premises, reproducibility notes as claims (defects F1–F3 filed), verifier quotations (explicitly marked inapplicable under blind review), verdict words spelled in full, certified-bracket functions failing loudly, harness leg with no failing input (partial defect F1 filed with leg-by-leg analysis), and cache-reading gates.
  - Both neighboring disciplines (correlated samples before statistical inference; matching checks to actual coverage) explicitly reported.
- **Part (c) Weakest steps:** Re-derives three genuinely load-bearing steps in the reviewer's own words (Lemma 2(i) attainment and upper bound; Steps 1 and 4 band confinement, deep-run escape, and exact $S_1 \cup S_2$ double-count at $m = 1$; Steps 2, 3, 5 constant assembly $5m - 6$ and Section 3 passage to clause (b)). All three derivations are mathematically valid.
- **Part (d) Strongest attack:** Exhibits serious, well-targeted mathematical attacks (Attack 1: $W \to 1^+, X \to 1^+$ margin pressure; backward $O$-preimage chains into Mersenne targets $2^r - 1$ minimizing $u < v$ slack to `4.965785` and attaining exact Step 4 equality 2,962 times; periodic $1$-cycle multiplicity; non-terminated starts up to $2^{80} - 1$; and 4 negative boundary-necessity probes A–D) and explains concretely why each failed to refute L13586. Attack 2 audits `subject/evidence/` and succeeds in finding concrete defects F1–F3 outside the proof.
- **Part (e) Dependencies:** Correctly verifies zero consumed ledger rows in `subject/statement.md` and `subject/_proof.md`, discloses the non-load-bearing `L13569` label in `subject/evidence/`, confirms `H1` is explicitly stated as a conditional hypothesis in clause (b), and records the live dependency reading.
- **Independent route and executable code:** Although the proof is purely mathematical, `report.md` supplies a genuinely structurally disjoint exact-arithmetic verification script (`independent_check.py`) embedded in full with concrete rerun commands and exact observed output, clearly contrasting backward DP from $G(1)=3$ in floats over loose random bands ($m \ge 2$) against forward-horizon evaluation from definition in exact `Fraction`/integer arithmetic over tight adversarial bands (including $m = 1$, $N \in \{0, 1\}$, and non-terminated starts).

**Contract verdict:** All required parts of `contract.md` are satisfied. The report is **not void**.

---

## 3. Grader's Independent Mathematical and Computational Verification

### 3.1 Independent Mathematical Audit of Weakest Steps

The grader re-checked every definition, quantifier, and proof step in `subject/statement.md` and `subject/_proof.md` from scratch without relying on `report.md`:

1. **Lemma 1 and Lemma 2(i)–(iii) (Unconditional attainment and bounds):**
   - For even $x \ge 2$, $x+1$ is odd so $d(x) = v_2(x+1) = 0$, and $T(x) + 1 = x/2 + 1 < \frac{3}{2}(x+1)$.
   - For odd $x \ge 1$, $T(x) + 1 = (3x+3)/2 = \frac{3}{2}(x+1)$, so $d(T(x)) = d(x) - 1$; moreover $e(x) = v_2(3x+1) = 1 \iff T(x)$ is odd $\iff d(T(x)) \ge 1 \iff d(x) \ge 2$, in which case $O(x) = T(x) = (3x+1)/2 > \frac{3}{2}x$ and $d(O(x)) = d(x) - 1$.
   - Induction gives $T^j(x) + 1 \le (3/2)^j (x+1)$ for all $j \ge 0$. Because $2^{d(T^j(x))} \le T^j(x) + 1$,
     $$3d(T^j(x)) - 2j \le 3\log_2(x+1) - (5 - 3\log_2 3)j.$$
     Since $2^5 = 32 > 27 = 3^3$, $5 - 3\log_2 3 > 0$, so terms tend to $-\infty$ as $j \to \infty$ regardless of orbit behavior (convergent, periodic, or divergent). Hence $G(x) = \max_{j \ge 0}(3d(T^j(x)) - 2j)$ is attained on a finite prefix, satisfies $0 \le 3d(x) \le G(x) \le 3\log_2(x+1)$, obeys $G_t = \max(3d_t, G_{t+1} - 2)$, and yields increments $G_t + 2 - G_{t+1}$ equal to $0$ when $x_t$ is not pd, in $[0, 5]$ when $x_t$ is odd pd (via $G_{t+1} \ge 3d_{t+1} = 3d_t - 3 = G_t - 3$), and in $[0, 2]$ when $x_t$ is even pd (via $G_t = 0$ and $G_{t+1} \ge 0$).

2. **Band confinement, deep-odd double-count, and exact $m = 1$ boundary (Steps 1 and 4):**
   - Existence of a band system ($J \ge 1$, $L_1 \ge 1$, $W > 1$, $L_{j+1} \ge 2 W L_j$, $W L_J \le X$) ensures pairwise disjointness ($W L_j < 2 W L_j \le L_{j+1}$) and $X \ge W > 1$, hence $3\log_2(X+1) + 5m - 6 > 3 + 5 - 6 = 2$.
   - If $z \in [L_j, W L_j)$ is odd and $O(z) \in U$ with $O(z) > z$, then $O(z) \le (3z+1)/2 \le 2z < 2 W L_j$ (strict because $[L_j, W L_j)$ is half-open). Hence $O(z) < L_i$ for all $i > j$ and $O(z) > z \ge L_j > W L_i$ for all $i < j$, forcing $O(z) \in [L_j, W L_j)$.
   - Embed the $N$ consecutive odd values $z_1, \dots, z_N$ as the first $N$ odd terms of the $T$-orbit starting at $z_1$, at strictly increasing $T$-times $t_1 < \dots < t_N$ (strictly increasing even on periodic orbits, so multiplicity along the stretch is tracked cleanly by index/$T$-time; note the statement's parenthetical "($N$ if none lies in $U$)" confirms counts are by stretch position, not distinct integer value).
   - For $u = t_p < t_q = v$ and any $k \in \{p, \dots, q-1\}$ with $d(z_k) \ge m + 1$, $m$ iterations of Lemma 1 stay at $d(z_{k+r}) \ge m + 1 - r \ge 2$ for $0 \le r < m$, giving $e(z_{k+r}) = 1$ and $z_{k+m} > (3/2)^m z_k \ge W z_k$ (extending along the infinite $O$-orbit past $z_N$ if needed). If all $z_k, \dots, z_{k+m} \in U$, Step 1 traps them in $z_k$'s band $[L_j, W L_j)$, giving $z_{k+m} < W L_j \le W z_k$, contradiction.
   - Partitioning $k \in \{p, \dots, q-1\}$ with $d(z_k) \ge m + 1$ into $k + m \le q$ and $k + m > q$:
     - When $k + m \le q$, the escape index $s \in \{k, \dots, k+m\}$ with $z_s \notin U$ cannot equal $p$ or $q$ (as $z_p, z_q \in U$), so $s \in (p, q)$ is counted in $D_{\mathrm{in}}$; each fixed $s$ satisfies $s - m \le k \le s$, admitting at most $m + 1$ starts $k$ (including $k = s$ when $z_k \notin U$). Count $\le (m + 1) D_{\mathrm{in}}$.
     - When $k + m > q$, we have $q - m + 1 \le k \le q - 1$, which is empty ($0 = m - 1$) at $m = 1$ and has size $m - 1$ for $m \ge 2$.
     - Total deep odd positions in $[u, v)$ is at most $(m + 1)D_{\mathrm{in}} + (m - 1)$.

3. **Telescope, exact $5m - 6$ constant, and conditional clause (b) (Steps 2, 3, 5, Section 3):**
   - Trivial cases: zero visits ($D_{\mathrm{in}} = 0, D_{\mathrm{out}} = N$) gives RHS $> 2N + 2 > 2N$; one visit ($D_{\mathrm{in}} = 0, D_{\mathrm{out}} = N - 1$) gives RHS $> 2(N - 1) + 2 = 2N$.
   - Non-trivial case ($u < v$): $n_1 = q - p = N - D_{\mathrm{out}} - 1$. Summing Lemma 2(iii) over $[u, v)$ yields $2(n_1 + n_0) + G_u - G_v \le 5 n_{\mathrm{pd}} + 2 n_0$. Cancelling $2 n_0$ and using $G_u \ge 3 d(x_u) \ge 3$ and $G_v \le 3\log_2(x_v + 1) < 3\log_2(X + 1)$ gives $5 n_{\mathrm{pd}} > 2(N - D_{\mathrm{out}} - 1) + 3 - 3\log_2(X + 1)$.
   - Since $K_m \ge n_{\mathrm{pd}} - (m + 1)D_{\mathrm{in}} - (m - 1)$, multiplying by $5$ yields
     $$5 K_m > 2N - 2 D_{\mathrm{out}} - 2 + 3 - 3\log_2(X + 1) - 5(m + 1)D_{\mathrm{in}} - 5m + 5,$$
     where $-2 + 3 + 5 = +6$, rearranging identically to
     $$2N < 5(m + 1)D_{\mathrm{in}} + 2 D_{\mathrm{out}} + 3\log_2(X + 1) + 5 K_m + 5m - 6.$$
     Since $5(m + 1) \ge 10 > 2$ and $D_{\mathrm{out}} \ge 0$, the second inequality of clause (a) holds in all cases.
   - Clause (b): Every periodic $T$-orbit attains a global maximum of $G$ on its cycle at a pd point of bounded depth, so no terminating or periodic orbit satisfies `H1`; clause (b) is an exact conditional statement governing orbits that do satisfy `H1` (vacuously true if none exist, and vacuously true for $1 < X < W$ where no band system exists). On any $T$-orbit starting at any $n \ge 1$ (even or odd) satisfying `H1`, the odd terms form an $O$-orbit occurring at distinct $T$-times, so $K_m \le K_0(m) < \infty$ on every stretch; substituting $D_0 \le \frac{2-\varepsilon}{5(m+1)}N$ into clause (a)'s second inequality and dividing by $\varepsilon \in (0, 2)$ yields clause (b) unconditionally under its stated hypotheses (including at $N = 0$, where RHS $> 2/\varepsilon > 0$).

### 3.2 Reruns of Frozen Author Evidence and Reviewer Code

1. **Frozen author evidence (`subject/evidence/main.py`):** Copied together with `subject/evidence/harness.py` (as `tools.py`) into a subdirectory of the grader's scratch folder and executed under Python `-O`:
   ```sh
   OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O main.py
   OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O main.py --quick
   ```
   Observed output (exit code `0` for both, matching `report.md` byte-for-byte):
   ```text
     [ok] exact m = ceil(log_(3/2) W) verified across 10 widths and matches L13569 at W = 8
     [ok] boundary cases m = 1 (W = 3/2), N = 0, and single-visit slack > 0 hold
     [ok] Lemmas 1-2 hold on every step of all tested orbits
     [ok] clause (a) holds on all 14430 random stretches across 10 widths (min slack > 0)
   ALL CHECKS PASS (4 checks)
   ```
   and under `--quick`: `clause (a) holds on all 2070 random stretches across 10 widths (min slack > 0)` / `ALL CHECKS PASS (4 checks)`.

   An auxiliary census of `main.py`'s exact random sequence also confirmed every metric cited by the reviewer: `14430` stretches total, `1567` zero-visit stretches, `2080` single-visit stretches, `min_n = 2`, `min_m = 2`, and `min_slack = 17.344079`.

2. **Reviewer's independent script (`independent_check.py`):** Extracted verbatim from `report.md` (558 lines) into the grader's scratch folder and executed:
   ```sh
   OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O independent_check.py
   ```
   Observed output (exit code `0`, exact byte-for-byte match with `report.md`):
   ```text
   [PASS] Lemma 1 (both T and O forms) via forward scan (8235 steps incl. starts up to 2^80-1)
   [PASS] Lemma 2(i) exact 0 <= 3d(x) <= G(x) and 2^G(x) <= (x+1)^3 + horizon invariance (8235 steps)
   [PASS] Lemma 2(ii)-(iii) verified against forward-horizon G(x) + sharpness (inc5=True, inc2=True, nonpd0=True)
   [PASS] Exact boundary cases (N=0,1, m=1 W->1+, 1-cycle) with strict rational inequality (158 cases, min_slack=2.000000002)
   [PASS] Adversarial tight-X stretches & Steps 1,3,4 across 11 widths (incl. m=1, huge starts) (19712 exact cases (14612 with u<v), step4_equality_hits=2962, min_slack_all=3.000001 at (3, '101/100', 1, 0, 1, 0, 0, 0, 3.000001), min_slack_u<v=4.965785 at (9, '3/2', 1, 0, 2, 0, 0, 0, 4.965785))
   [PASS] Negative probe A: relaxing gap 2 W L_j to 1.45 W L_j breaks Step 1 (7 -> 11 jumps bands) (band0=[5.900,7.375), band1=[10.694,13.367))
   [PASS] Negative probe B: replacing m=6 by m'=5 at W=8 breaks Step 4 (63..485 fits in [63,504)) (run=[63, 95, 143, 215, 323, 485], ratio=7.6984 < 8)
   [PASS] Negative probe C: weakening 5m-6 to 5m-9 fails N=0 at W=X=1+10^-9 (A=4, slack=-1.000000 < 0)
   [PASS] Negative probe D: without H1, 1-cycle achieves D_0=0 for N=100 at X=2 (K_m=N unbounded) (clause (a) holds via K_m=100 while H1 fails)

   SUMMARY: 0 failures
   ```

### 3.3 Grader's Independent Verification Program

To verify additional surfaces not explicitly tested by `independent_check.py`—namely 100-bit non-terminated starts, multi-band falling non-pd chains ($109 \to 41 \to 31$ at $m = 1$), straddling widths $(3/2)^k \pm 10^{-12}$, exact rational verification of clause (b)'s algebraic inequality across rational $\varepsilon \in (0, 2)$, an exhaustive tight-band search over odd $z_1 \in [1, 501]$ and $N \in \{2, \dots, 6\}$, and a direct empirical proof of the F1 tautology—the grader wrote and ran `grader_check.py` in the grader's scratch folder.

`grader_check.py`

```python
#!/usr/bin/env python3
"""Independent grader verification script for claim L13586.

Checks performed in exact integer/rational arithmetic (zero IEEE-754 floats in
any pass/fail predicate):
1. Unconditional forward-horizon Lemma 1 & Lemma 2(i)-(iii) verification on
   100-bit non-terminated starts and Mersenne/near-Mersenne starts.
2. Exact verification of both inequalities of clause (a) AND the conditional
   algebraic inequality of clause (b) across exact rational eps in (0, 2),
   including multi-band falling non-pd chains (e.g. 109 -> 41 -> 31),
   straddling widths (3/2)^k +- 10^-12, W = 1 + 10^-12, and N in {0, 1, 2, ...}.
3. Exhaustive tight-band search over odd starts z_1 in [1, 501], N in {2..6},
   across 6 widths including m = 1, recording minimum u < v slack.
4. Direct verification of Findings F1, F2, F3 against the exact algorithm of
   subject/evidence/main.py (tautology under corrupted gs[-1], exact stretch
   and visit-count census, and loose-X slack).
"""

from __future__ import annotations

from fractions import Fraction
import math
import random
import sys


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(f"v2 requires positive integer, got {n}")
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if (x & 1) else (x >> 1)


def O(z: int) -> tuple[int, int]:
    if z <= 0 or (z & 1) == 0:
        raise ValueError(f"O requires positive odd integer, got {z}")
    y = 3 * z + 1
    e = v2(y)
    return e, y >> e


def d(x: int) -> int:
    return v2(x + 1)


def G_exact(x: int) -> int:
    """Exact G(x) = max_{j >= 0} (3 d(T^j(x)) - 2j) via unconditional horizon."""
    # Stop once 32^j > 27^j * (x + 1)^3, since then 3 d(T^k(x)) - 2k < 0 <= 3 d(x)
    # for all k >= j.
    bound = (x + 1) ** 3
    p32 = 1
    p27 = 1
    j = 0
    cur = x
    best = 3 * d(cur)
    while p32 <= p27 * bound:
        j += 1
        p32 *= 32
        p27 *= 27
        cur = T(cur)
        val = 3 * d(cur) - 2 * j
        if val > best:
            best = val
    return best


def m_exact(W: Fraction) -> int:
    if W <= 1:
        raise ValueError(f"W must exceed 1, got {W}")
    m = 1
    num, den = 3, 2
    while Fraction(num, den) < W:
        m += 1
        num *= 3
        den *= 2
    return m


def rat_le_3log2(q: Fraction, X: Fraction) -> tuple[bool, bool]:
    """Exact check of q <= 3 log2(X + 1) and q < 3 log2(X + 1) for rational q, X > 1.

    Writes q = a / b with b > 0. For a <= 0, q <= 0 < 3 < 3 log2(X + 1).
    For a > 0, q <= 3 log2(X + 1) iff 2^a <= (X + 1)^(3b).
    """
    if X <= 1:
        raise ValueError(f"X must exceed 1, got {X}")
    a, b = q.numerator, q.denominator
    if a <= 0:
        return True, True
    lhs = Fraction(1 << a, 1)
    rhs = (X + 1) ** (3 * b)
    return lhs <= rhs, lhs < rhs


def check_band_system(W: Fraction, Ls: list[Fraction], X: Fraction) -> None:
    if W <= 1 or not Ls or Ls[0] < 1:
        raise ValueError("invalid band system header")
    for i in range(len(Ls) - 1):
        if Ls[i + 1] < 2 * W * Ls[i]:
            raise ValueError("band separation violated")
    if W * Ls[-1] > X:
        raise ValueError("band top exceeds X")


def eval_clause_a_and_b(
    zs: list[int],
    ds: list[int],
    pds: list[bool],
    W: Fraction,
    Ls: list[Fraction],
    X: Fraction,
    eps_list: tuple[Fraction, ...],
) -> tuple[bool, bool, bool, bool, float, int]:
    """Return (a1_strict, a2_ok, b_all_ok, u_lt_v, approx_slack_a1, b_checked)."""
    check_band_system(W, Ls, X)
    m = m_exact(W)
    N = len(zs)
    bands = [(L, W * L) for L in Ls]
    in_u = [any(lo <= z < hi for lo, hi in bands) for z in zs]

    if not any(in_u):
        d_in, d_out, u_lt_v = 0, N, False
    else:
        first = in_u.index(True)
        last = N - 1 - in_u[::-1].index(True)
        d_out = first + (N - 1 - last)
        d_in = sum(1 for k in range(first + 1, last) if not in_u[k])
        u_lt_v = first < last

    d_0 = d_in + d_out
    k_m = sum(1 for i in range(N) if pds[i] and ds[i] <= m)

    # Clause (a) first inequality: A1 < 3 log2(X + 1)
    A1 = Fraction(2 * N - 5 * (m + 1) * d_in - 2 * d_out - 5 * k_m - 5 * m + 6, 1)
    _, a1_strict = rat_le_3log2(A1, X)
    approx_slack = 3.0 * math.log2(float(X + 1)) - float(A1)

    # Clause (a) second inequality
    a2_ok = 5 * (m + 1) * d_in + 2 * d_out <= 5 * (m + 1) * d_0

    # Clause (b) algebraic bound whenever D_0 <= ((2 - eps) / (5(m + 1))) N
    # Using K_0(m) = k_m (sharpest valid upper bound on this stretch)
    b_all_ok = True
    b_checked = 0
    for eps in eps_list:
        if Fraction(d_0, 1) <= ((Fraction(2, 1) - eps) / Fraction(5 * (m + 1), 1)) * N:
            b_checked += 1
            q_rhs = eps * N - Fraction(5 * k_m + 5 * m - 6, 1)
            ok_b, _ = rat_le_3log2(q_rhs, X)
            if not ok_b:
                b_all_ok = False

    return a1_strict, a2_ok, b_all_ok, u_lt_v, approx_slack, b_checked


def main() -> int:
    failures: list[str] = []

    def report(name: str, ok: bool, detail: str) -> None:
        tag = "PASS" if ok else "FAIL"
        print(f"[{tag}] {name}: {detail}")
        if not ok:
            failures.append(name)

    # 1. Unconditional Lemma 1 & Lemma 2 on 100-bit non-terminated starts
    rng = random.Random(20261209)
    big_starts = [
        (1 << 100) - 1,
        (1 << 100) + 3,
        3 * (1 << 95) - 1,
        *[rng.randrange(1 << 99, 1 << 100) for _ in range(8)],
    ]
    l_ok = True
    l_steps = 0
    for x0 in big_starts:
        xs = [x0]
        for _ in range(10):
            xs.append(T(xs[-1]))
        gs = [G_exact(x) for x in xs]
        for i in range(10):
            x, xn = xs[i], xs[i + 1]
            dx, dxn = d(x), d(xn)
            # Lemma 1
            if (x & 1) == 0:
                if dx != 0:
                    l_ok = False
            else:
                if dxn != dx - 1:
                    l_ok = False
                e, oz = O(x)
                if (e == 1) != (dx >= 2):
                    l_ok = False
                if e == 1 and not (2 * oz > 3 * x and d(oz) == dx - 1):
                    l_ok = False
            # Lemma 2(i)
            if not (0 <= 3 * dx <= gs[i]) or (1 << gs[i]) > (x + 1) ** 3:
                l_ok = False
            # Lemma 2(ii)
            if gs[i] != max(3 * dx, gs[i + 1] - 2):
                l_ok = False
            # Lemma 2(iii)
            inc = gs[i] + 2 - gs[i + 1]
            pd = gs[i] == 3 * dx
            if not pd and inc != 0:
                l_ok = False
            if pd and (x & 1) == 1 and not (0 <= inc <= 5):
                l_ok = False
            if pd and (x & 1) == 0 and not (0 <= inc <= 2):
                l_ok = False
            l_steps += 1
    report(
        "Unconditional Lemmas 1-2 on 100-bit non-terminated starts",
        l_ok,
        f"{l_steps} steps across {len(big_starts)} starts",
    )

    # 2. Multi-band falling non-pd chain + straddling widths + clause (b) exact check
    eps_list = (
        Fraction(1, 100),
        Fraction(1, 5),
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(199, 100),
    )
    # 109 -> 41 -> 31: 109 and 41 are non-pd, 31 has d=5 > 1; fits in 2 bands at W = 41/31 + 10^-6 (m=1)
    chain = [109, 41, 31]
    c_ds = [d(z) for z in chain]
    c_pds = [G_exact(z) == 3 * d(z) for z in chain]
    W_chain = Fraction(41, 31) + Fraction(1, 10**6)
    Ls_chain = [Fraction(31, 1), Fraction(109, 1)]
    X_chain = W_chain * Ls_chain[-1]
    a1_ok, a2_ok, b_ok, u_lt_v, sl_chain, b_cnt = eval_clause_a_and_b(
        chain, c_ds, c_pds, W_chain, Ls_chain, X_chain, eps_list
    )
    chain_ok = (
        O(109)[1] == 41
        and O(41)[1] == 31
        and (not c_pds[0])
        and (not c_pds[1])
        and c_pds[2]
        and c_ds[2] == 5
        and m_exact(W_chain) == 1
        and a1_ok
        and a2_ok
        and b_ok
        and u_lt_v
        and b_cnt == len(eps_list)
    )
    report(
        "Multi-band falling non-pd chain (109->41->31, m=1, D_0=0, K_1=0) + clause (b)",
        chain_ok,
        f"W={float(W_chain):.6f}, X={float(X_chain):.6f}, slack={sl_chain:.6f}, b_checks={b_cnt}",
    )

    # Straddling widths (3/2)^k +- 10^-12 and W = 1 + 10^-12 at N = 0, 1
    straddle_Ws = [Fraction(1, 1) + Fraction(1, 10**12)]
    for k in range(1, 7):
        base = Fraction(3**k, 2**k)
        straddle_Ws.extend([base - Fraction(1, 10**12), base, base + Fraction(1, 10**12)])
    straddle_ok = True
    min_straddle_slack = 1e18
    straddle_b_cnt = 0
    for W in straddle_Ws:
        for zs_case in ([], [1], [7]):
            ds_case = [d(z) for z in zs_case]
            pds_case = [G_exact(z) == 3 * d(z) for z in zs_case]
            L1 = Fraction(zs_case[0], 1) if zs_case else Fraction(1, 1)
            a1, a2, bk, _, sl, bc = eval_clause_a_and_b(
                zs_case, ds_case, pds_case, W, [L1], W * L1, eps_list
            )
            straddle_b_cnt += bc
            min_straddle_slack = min(min_straddle_slack, sl)
            if not (a1 and a2 and bk):
                straddle_ok = False
    report(
        "Straddling widths (3/2)^k +- 10^-12 & W=1+10^-12 (N=0,1) + clause (b)",
        straddle_ok,
        f"{len(straddle_Ws) * 3} cases, {straddle_b_cnt} clause-(b) checks, min_slack={min_straddle_slack:.12f}",
    )

    # 3. Exhaustive tight-band search over odd starts z_1 in [1, 501], N in {2..6}
    search_Ws = [
        Fraction(10**6 + 1, 10**6),
        Fraction(4, 3),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(9, 4),
        Fraction(8, 1),
    ]
    g_cache: dict[int, int] = {}

    def get_pd(z: int) -> bool:
        if z not in g_cache:
            g_cache[z] = G_exact(z)
        return g_cache[z] == 3 * d(z)

    search_ok = True
    total_cases = 0
    total_ultv = 0
    total_b = 0
    best_ultv_slack = 1e18
    best_ultv_witness = None
    eps_t = Fraction(1, 10**6)

    for z1 in range(1, 502, 2):
        zs_full = [z1]
        cur = z1
        for _ in range(5):
            _, cur = O(cur)
            zs_full.append(cur)
        ds_full = [d(z) for z in zs_full]
        pds_full = [get_pd(z) for z in zs_full]

        for N in (2, 3, 4, 5, 6):
            zs = zs_full[:N]
            ds_s = ds_full[:N]
            pds_s = pds_full[:N]
            vals = sorted(set(zs))
            for W in search_Ws:
                # Tightest single band anchoring at max covered element, plus greedy multi-band
                cand_systems: list[tuple[list[Fraction], Fraction]] = []
                # Single band ending just above max(vals)
                L_hi = max(Fraction(1, 1), (Fraction(vals[-1], 1) + eps_t) / W)
                cand_systems.append(([L_hi], W * L_hi))
                # Single band starting at min(vals)
                L_lo = Fraction(vals[0], 1)
                cand_systems.append(([L_lo], W * L_lo))
                # Greedy multi-band from smallest up
                Ls_g: list[Fraction] = []
                for v in vals:
                    fv = Fraction(v, 1)
                    if not Ls_g:
                        Ls_g.append(fv)
                    elif Ls_g[-1] <= fv < W * Ls_g[-1]:
                        continue
                    elif fv >= 2 * W * Ls_g[-1]:
                        Ls_g.append(fv)
                cand_systems.append((Ls_g, W * Ls_g[-1]))

                for Ls, X in cand_systems:
                    a1, a2, bk, ultv, sl, bc = eval_clause_a_and_b(
                        zs, ds_s, pds_s, W, Ls, X, eps_list
                    )
                    total_cases += 1
                    total_b += bc
                    if not (a1 and a2 and bk):
                        search_ok = False
                    if ultv:
                        total_ultv += 1
                        if sl < best_ultv_slack:
                            best_ultv_slack = sl
                            best_ultv_witness = (z1, N, str(W), m_exact(W), round(sl, 6))

    report(
        "Exhaustive tight-band search (z_1 in [1,501], N in 2..6, 6 widths) + clause (b)",
        search_ok,
        f"{total_cases} cases ({total_ultv} u<v), {total_b} clause-(b) checks, min_u<v_slack={best_ultv_slack:.6f} at {best_ultv_witness}",
    )

    # 4. Direct verification of F1 tautology on main.py's backward-DP Leg 3
    f1_starts = [*range(1, 1000, 2), *((1 << k) - 1 for k in (12, 15, 20, 25, 31))]
    corrupted_high_passes = True
    corrupted_zero_passes = True
    l2_i_violations_missed = 0
    for z0 in f1_starts:
        xs = [z0]
        x = z0
        while x > 1:
            x = T(x)
            xs.append(x)
        n_t = len(xs)
        ds_o = [d(val) for val in xs]
        for bogus_val, is_high in ((10000, True), (0, False)):
            gs_b = [0] * n_t
            gs_b[-1] = bogus_val
            for i in range(n_t - 2, -1, -1):
                gs_b[i] = max(3 * ds_o[i], gs_b[i + 1] - 2)
            ok_leg3 = True
            for i in range(n_t - 1):
                if (xs[i] & 1) == 0:
                    if ds_o[i] != 0:
                        ok_leg3 = False
                elif ds_o[i + 1] != ds_o[i] - 1:
                    ok_leg3 = False
                inc = gs_b[i] + 2 - gs_b[i + 1]
                is_pd = gs_b[i] == 3 * ds_o[i]
                if not is_pd and inc != 0:
                    ok_leg3 = False
                if is_pd and (xs[i] & 1) == 1 and not (0 <= inc <= 5):
                    ok_leg3 = False
                if is_pd and (xs[i] & 1) == 0 and not (0 <= inc <= 2):
                    ok_leg3 = False
                if is_high and (1 << gs_b[i]) > (xs[i] + 1) ** 3:
                    l2_i_violations_missed += 1
            if is_high and not ok_leg3:
                corrupted_high_passes = False
            if (not is_high) and not ok_leg3:
                corrupted_zero_passes = False

    report(
        "Finding F1 tautology witness (main.py Leg 3 passes with gs[-1]=10000 and gs[-1]=0)",
        corrupted_high_passes and corrupted_zero_passes and l2_i_violations_missed > 0,
        f"high_passes={corrupted_high_passes}, zero_passes={corrupted_zero_passes}, l2_i_violations_missed={l2_i_violations_missed}",
    )

    print(f"\nSUMMARY: {len(failures)} failures")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
```

Rerun command (from the grader's scratch folder):

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O grader_check.py
```

Observed output (exit code `0`):

```text
[PASS] Unconditional Lemmas 1-2 on 100-bit non-terminated starts: 110 steps across 11 starts
[PASS] Multi-band falling non-pd chain (109->41->31, m=1, D_0=0, K_1=0) + clause (b): W=1.322582, X=144.161399, slack=14.544542, b_checks=6
[PASS] Straddling widths (3/2)^k +- 10^-12 & W=1+10^-12 (N=0,1) + clause (b): 57 cases, 342 clause-(b) checks, min_slack=2.000000000002
[PASS] Exhaustive tight-band search (z_1 in [1,501], N in 2..6, 6 widths) + clause (b): 22590 cases (15001 u<v), 36126 clause-(b) checks, min_u<v_slack=4.965785 at (9, 2, '4/3', 1, 4.965785)
[PASS] Finding F1 tautology witness (main.py Leg 3 passes with gs[-1]=10000 and gs[-1]=0): high_passes=True, zero_passes=True, l2_i_violations_missed=22735

SUMMARY: 0 failures
```

---

## 4. Finding-by-Finding Rulings and Word-for-Word Corrections

Every finding below lies **strictly outside the `statement:` field** (confined solely to `evidence/main.py` and `evidence/_index.md`; neither `_index.md`'s `statement:` field nor `_proof.md` requires any change). Under `contract.md`, applying exact corrections confined to reviewed bytes outside `statement:` and disclosing them on the card leaves this **pass** acceptance in force without re-review.

All word-for-word edits across **F1**, **F2**, and **F3** below are mutually non-overlapping on the frozen files and were applied together and verified in the grader's scratch folder: the repaired `evidence/main.py` passes cleanly with exit code `0` in both default (`14430` stretches) and `--quick` (`2070` stretches) modes, and fails loudly (`exit=1`) when `gs[-1]` is corrupted to `10000` or `0`.

### Finding F1 — **ACCEPTED (Required; grade/tier-1 assertion depends on this edit)**

- **Why accepted:** `subject/evidence/main.py` (lines 92, 155) and `subject/evidence/_index.md` (line 35) claim to verify Lemma 1 and Lemma 2(i)–(iii) along every step of the tested orbits. Direct inspection and `grader_check.py` confirm all three defects: (i) Lemma 2(i) ($0 \le 3d(x) \le G(x) \le 3\log_2(x+1)$) is never checked; (ii) `gs` is defined by Lemma 2(ii)'s backward recurrence from hardcoded `gs[-1] = 3`, making all three Lemma 2(iii) sub-checks algebraic tautologies for every non-negative terminal value `gs[-1] >= 0` (setting `gs[-1] = 10000` violates Lemma 2(i) on all 22,735 steps and setting `gs[-1] = 0` violates $G(1) \ge 3d(1)$, yet Leg 3 still passes; minor precision note: only a negative `gs[-1] < 0` would trip `0 <= inc <= 2` at $x = 2$); and (iii) Lemma 1's Syracuse equivalence ($e(z) = 1 \iff d(z) \ge 2$, $O(z) > \frac{3}{2}z$) and the terminal step `x = 1` are omitted. Leaving a tautological check leg and false coverage claim on committed evidence files violates `contract.md` ("Reproducibility notes are claims" and "A harness leg with no failing input is decoration").
- **Location relative to `statement:`:** Strictly **outside** the `statement:` field (`evidence/main.py` and `evidence/_index.md` only).
- **Dependency of grade:** **Required** (the tier-1 assertion depends on applying these exact edits).

**Word-for-word correction F1.1 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
def compute_m(width_num: int, width_den: int = 1) -> int:
    """Return least integer m >= 1 with (3/2)^m >= width_num / width_den."""
    m = 1
    while (3**m) * width_den < width_num * (2**m):
        m += 1
    return m
```

New text:
```python
def compute_m(width_num: int, width_den: int = 1) -> int:
    """Return least integer m >= 1 with (3/2)^m >= width_num / width_den."""
    m = 1
    while (3**m) * width_den < width_num * (2**m):
        m += 1
    return m


def g_forward(x: int) -> int:
    """Compute G(x) = max_{j >= 0} (3 d(T^j(x)) - 2j) via the exact horizon."""
    bound = (x + 1) ** 3
    p32 = 1
    p27 = 1
    j = 0
    cur = x
    best = 3 * v2(cur + 1)
    while p32 <= p27 * bound:
        j += 1
        p32 *= 32
        p27 *= 27
        cur = (3 * cur + 1) // 2 if (cur & 1) else (cur >> 1)
        score = 3 * v2(cur + 1) - 2 * j
        if score > best:
            best = score
    return best
```

**Word-for-word correction F1.2 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
        # Verify Lemma 1 and Lemma 2(i)-(iii) along the orbit
        for i in range(n_t - 1):
            if (xs[i] & 1) == 0:
                if ds[i] != 0:
                    lemmas_ok = False
            elif ds[i + 1] != ds[i] - 1:
                lemmas_ok = False
            inc = gs[i] + 2 - gs[i + 1]
            is_pd = gs[i] == 3 * ds[i]
            if not is_pd and inc != 0:
                lemmas_ok = False
            if is_pd and (xs[i] & 1) == 1 and not (0 <= inc <= 5):
                lemmas_ok = False
            if is_pd and (xs[i] & 1) == 0 and not (0 <= inc <= 2):
                lemmas_ok = False
```

New text:
```python
        # Cross-check backward gs against unconditional forward horizon G(x)
        for probe in {0, n_t // 2, n_t - 1}:
            if gs[probe] != g_forward(xs[probe]):
                lemmas_ok = False

        # Verify Lemma 2(i) at every step (including terminal x = 1)
        for i in range(n_t):
            if not (0 <= 3 * ds[i] <= gs[i]) or (1 << gs[i]) > (xs[i] + 1) ** 3:
                lemmas_ok = False

        # Verify Lemma 1 (T and O forms) and Lemma 2(ii)-(iii) along every step
        for i in range(n_t - 1):
            if (xs[i] & 1) == 0:
                if ds[i] != 0:
                    lemmas_ok = False
            else:
                if ds[i + 1] != ds[i] - 1:
                    lemmas_ok = False
                e_z = v2(3 * xs[i] + 1)
                if (e_z == 1) != (ds[i] >= 2):
                    lemmas_ok = False
                if e_z == 1 and 2 * xs[i + 1] <= 3 * xs[i]:
                    lemmas_ok = False
            inc = gs[i] + 2 - gs[i + 1]
            is_pd = gs[i] == 3 * ds[i]
            if not is_pd and inc != 0:
                lemmas_ok = False
            if is_pd and (xs[i] & 1) == 1 and not (0 <= inc <= 5):
                lemmas_ok = False
            if is_pd and (xs[i] & 1) == 0 and not (0 <= inc <= 2):
                lemmas_ok = False
```

**Word-for-word correction F1.3 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
    checker.check('Lemmas 1-2 hold on every step of all tested orbits', lemmas_ok)
```

New text:
```python
    checker.check(
        'Lemmas 1-2 (T/O, forward-horizon G, Lemma 2(i)-(iii)) hold on all orbits',
        lemmas_ok,
    )
```

**Word-for-word correction F1.4 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/_index.md`:**

Old text:
```markdown
3. **Random stretches across 10 widths.** Computes exact $(d,G,\text{pd})$
   on orbits from odd starts $z_0\in[1,999]$ and $2^k-1$
   ($k\in\{12,15,20,25,31\}$), verifies Lemmas 1–2 on every transition,
   and checks clause (a) across 14,430 random stretches (fewer in
   `--quick` mode) with zero violations.
```

New text:
```markdown
3. **Random stretches across 10 widths.** Computes $(d,G,\text{pd})$ on
   orbits from odd starts $z_0\in[1,999]$ and $2^k-1$
   ($k\in\{12,15,20,25,31\}$), cross-checks backward $G$ against the
   unconditional forward horizon $32^j>27^j(x+1)^3$, verifies Lemma 1
   ($T$ and $O$ forms) and Lemma 2(i)–(iii) across all steps, and checks
   both inequalities of clause (a) in exact rational arithmetic with
   tight $X=WL_J$ across 14,430 random stretches (fewer in `--quick`
   mode) with zero violations.
```

---

### Finding F2 — **ACCEPTED (Required; grade/tier-1 assertion depends on this edit)**

- **Why accepted:** `subject/evidence/_index.md` (lines 30–32) and `subject/evidence/main.py` (lines 8, 55–61) claim to verify `N = 0`, stretches with zero or one visit to $U$, and $m = 1$ ($W = 3/2$). In reality, `check_width_table_and_boundaries` checks only the single scalar float `3.0 * math.log2(2.5) + 5 * m_half - 6 > 2.0`, while `check_orbit_stretches` uses only $W \ge 2$ ($m \ge 2$) and $N \ge 2$ (confirming 0 stretches with $m = 1$, 0 with $N = 0$, and 0 with $N = 1$, though 1,567 zero-visit and 2,080 single-visit random stretches with $N \ge 2$ do occur). This violates `contract.md` ("Reproducibility notes are claims").
- **Location relative to `statement:`:** Strictly **outside** the `statement:` field (`evidence/main.py` and `evidence/_index.md` only).
- **Dependency of grade:** **Required** (the tier-1 assertion depends on applying these exact edits; note that F2's `main.py` edit uses `g_forward` from F1 and `clause_a_exact_ok` from F3).

**Word-for-word correction F2.1 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
2. Exact boundary cases: N = 0, no visit to U, single visit to U, and m = 1.
```

New text:
```python
2. Exact stretch-level boundaries: m = 1 (W = 1 + 10^-9, 3/2), N = 0, N = 1, 9 -> 7.
```

**Word-for-word correction F2.2 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
    # Boundary case m = 1 (W = 3/2): X = 3/2 -> 3 log2(5/2) + 5*1 - 6 > 2
    m_half = compute_m(3, 2)
    rhs_n0 = 3.0 * math.log2(2.5) + 5 * m_half - 6
    checker.check(
        'boundary cases m = 1 (W = 3/2), N = 0, and single-visit slack > 0 hold',
        m_half == 1 and rhs_n0 > 2.0,
    )
```

New text:
```python
    # Exact stretch-level boundary cases: m = 1 (W -> 1+, 3/2), N = 0, N = 1, 9 -> 7
    w_near_one = Fraction(10**9 + 1, 10**9)
    w_half = Fraction(3, 2)
    boundary_ok = (
        compute_m(w_near_one.numerator, w_near_one.denominator) == 1
        and compute_m(3, 2) == 1
    )
    for w_b in (w_near_one, w_half):
        one = Fraction(1, 1)
        boundary_ok &= clause_a_exact_ok([], [], [], w_b, [(one, w_b)], w_b)
        boundary_ok &= clause_a_exact_ok([3], [2], [True], w_b, [(one, w_b)], w_b)
        boundary_ok &= clause_a_exact_ok([1], [1], [True], w_b, [(one, w_b)], w_b)
    x_97 = Fraction(9, 1) + Fraction(1, 10**6)
    l_97 = x_97 / w_half
    boundary_ok &= clause_a_exact_ok(
        [9, 7],
        [v2(10), v2(8)],
        [g_forward(9) == 3 * v2(10), g_forward(7) == 3 * v2(8)],
        w_half,
        [(l_97, x_97)],
        x_97,
    )
    checker.check(
        'exact boundary stretches (m = 1, N = 0, N = 1, tight 9 -> 7) hold',
        boundary_ok,
    )
```

**Word-for-word correction F2.3 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/_index.md`:**

Old text:
```markdown
2. **Boundary and edge cases.** Verifies `N = 0`, stretches with zero
   or one visit to $U$, and $m=1$ ($W=3/2$, where $m-1=0$ starts can
   exit past $v$).
```

New text:
```markdown
2. **Boundary and edge cases.** Verifies stretch-level clause (a) bounds
   in exact rational arithmetic for $m=1$ ($W=1+10^{-9}$ and $W=3/2$),
   $N=0$, $N=1$ (zero-visit and single-visit), and a tight $u<v$
   stretch ($9\to 7$ at $W=3/2$).
```

---

### Finding F3 — **ACCEPTED (Required for exactness mismatch; tight `x_cap` folded into the same edit)**

- **Why accepted:** `subject/evidence/_index.md` (lines 4, 23) and `subject/evidence/main.py` (line 2) advertise "pure-Python exact integer checks" / "Exact checks", whereas the boundary and clause-(a) checks actually use IEEE-754 floating-point arithmetic (`rng.uniform`, float `bands`, float `x_cap`, `math.log2`, and tolerance `slack < -1e-9`), violating `contract.md` ("Reproducibility notes are claims"). Additionally, `x_cap = max(bands[-1][1], max_val + 1.0)` unnecessarily inflates $X$ above the entire orbit maximum (giving `min_slack = 17.344079`); setting `x_cap = bands[-1][1]` in exact `Fraction` arithmetic resolves both the exactness mismatch (required) and the loose cap (strengthening folded cleanly into the same edit).
- **Location relative to `statement:`:** Strictly **outside** the `statement:` field (`evidence/main.py` and `evidence/_index.md` only).
- **Dependency of grade:** **Required** (the tier-1 assertion depends on eliminating the refuted "exact integer checks" / float mismatch via the exact edits below).

**Word-for-word correction F3.1 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
"""Exact checks for L13586 (arbitrary fixed-width band residence).
```

New text:
```python
"""Exact integer/rational checks for L13586 (arbitrary fixed-width band residence).
```

**Word-for-word correction F3.2 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
3. Lemmas 1-2 and clause (a) across 14,430 random orbit stretches over
   10 widths (reduced sample under --quick).
```

New text:
```python
3. Forward-horizon G cross-check, Lemma 1 (T/O), Lemma 2(i)-(iii), and exact
   rational clause (a) across 14,430 tight-X stretches (reduced under --quick).
```

**Word-for-word correction F3.3 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
import math
import random
import sys
```

New text:
```python
import random
import sys
from fractions import Fraction
```

**Word-for-word correction F3.4 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
def check_width_table_and_boundaries(checker: Checker) -> dict[int, int]:
```

New text:
```python
def clause_a_exact_ok(
    zs: list[int],
    ds: list[int],
    pds: list[bool],
    w: Fraction,
    bands: list[tuple[Fraction, Fraction]],
    x_cap: Fraction,
) -> bool:
    """Check both inequalities of clause (a) in exact rational arithmetic."""
    m = compute_m(w.numerator, w.denominator)
    n_len = len(zs)
    in_u = [any(lo <= z < hi for lo, hi in bands) for z in zs]
    if not any(in_u):
        d_in, d_out = 0, n_len
    else:
        first = in_u.index(True)
        last = n_len - 1 - in_u[::-1].index(True)
        d_out = first + (n_len - 1 - last)
        d_in = sum(1 for k in range(first + 1, last) if not in_u[k])
    d_0 = d_in + d_out
    k_m = sum(1 for i in range(n_len) if pds[i] and ds[i] <= m)
    a1 = 2 * n_len - 5 * (m + 1) * d_in - 2 * d_out - 5 * k_m - 5 * m + 6
    ineq1_ok = a1 <= 0 or Fraction(1 << a1, 1) < (x_cap + 1) ** 3
    ineq2_ok = 5 * (m + 1) * d_in + 2 * d_out <= 5 * (m + 1) * d_0
    return ineq1_ok and ineq2_ok


def check_width_table_and_boundaries(checker: Checker) -> dict[int, int]:
```

**Word-for-word correction F3.5 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
    lemmas_ok = True
    ineq_ok = True
    min_slack = 1e18
```

New text:
```python
    lemmas_ok = True
    ineq_ok = True
```

**Word-for-word correction F3.6 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
        for w in widths:
            m = m_of[w]
            for _ in range(3):
                l1 = rng.uniform(1.0, max(2.0, min(50.0, max_val / w)))
                bands: list[tuple[float, float]] = []
                lv = l1
                while lv <= max_val:
                    bands.append((lv, w * lv))
                    lv *= 2.0 * w * rng.uniform(1.0, 1.5)
                x_cap = max(bands[-1][1], max_val + 1.0)
                a = rng.randrange(0, len(odd_vals) - 2)
                b = rng.randrange(a + 2, len(odd_vals) + 1)
                n_len = b - a
                in_u = [
                    any(lo <= odd_vals[idx] < hi for lo, hi in bands)
                    for idx in range(a, b)
                ]
                if not any(in_u):
                    d_in, d_out = 0, n_len
                else:
                    first = in_u.index(True)
                    last = len(in_u) - 1 - in_u[::-1].index(True)
                    d_out = first + (n_len - 1 - last)
                    d_in = sum(1 for k in range(first, last + 1) if not in_u[k])
                k_m = sum(1 for idx in range(a, b) if odd_pd[idx] and odd_d[idx] <= m)
                rhs = (
                    5 * (m + 1) * d_in
                    + 2 * d_out
                    + 3.0 * math.log2(x_cap + 1.0)
                    + 5 * k_m
                    + 5 * m
                    - 6
                )
                slack = rhs - 2 * n_len
                if slack < -1e-9:
                    ineq_ok = False
                min_slack = min(min_slack, slack)
                checks += 1
```

New text:
```python
        for w in widths:
            fw = Fraction(w, 1)
            hi_num = max(20, min(500, (10 * max_val) // w))
            for _ in range(3):
                l1 = Fraction(rng.randint(10, hi_num), 10)
                bands: list[tuple[Fraction, Fraction]] = []
                lv = l1
                while lv <= max_val:
                    bands.append((lv, fw * lv))
                    lv = lv * 2 * fw * Fraction(rng.randint(10, 15), 10)
                x_cap = bands[-1][1]
                a = rng.randrange(0, len(odd_vals) - 2)
                b = rng.randrange(a + 2, len(odd_vals) + 1)
                if not clause_a_exact_ok(
                    odd_vals[a:b], odd_d[a:b], odd_pd[a:b], fw, bands, x_cap
                ):
                    ineq_ok = False
                checks += 1
```

**Word-for-word correction F3.7 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py`:**

Old text:
```python
    checker.check(
        f'clause (a) holds on all {checks} random stretches across 10 widths (min slack > 0)',
        ineq_ok and checks > 0 and min_slack > 0.0,
    )
```

New text:
```python
    checker.check(
        f'clause (a) holds exactly on all {checks} tight-X stretches across 10 widths',
        ineq_ok and checks > 0,
    )
```

**Word-for-word correction F3.8 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/_index.md`:**

Old text:
```markdown
  Pure-Python exact checks for L13586: m = ceil(log_(3/2) W) for ten widths,
  W = 8 match with L13569, run and envelope identities, boundary cases, and
  14,430 random orbit stretches across W in {2, 3, 4, 5, 8, 12, 16, 32, 64, 100}.
```

New text:
```markdown
  Pure-Python exact integer and rational checks for L13586: m = ceil(log_(3/2) W)
  for ten widths, W = 8 match with L13569, run and envelope identities, boundary
  cases, and 14,430 tight-X random orbit stretches across
  W in {2, 3, 4, 5, 8, 12, 16, 32, 64, 100}.
```

**Word-for-word correction F3.9 — `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/_index.md`:**

Old text:
```markdown
[main.py](main.py) runs pure-Python exact integer checks for
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586]]:
```

New text:
```markdown
[main.py](main.py) runs pure-Python exact integer and rational checks for
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586]]:
```

---

## 5. Recorded Grade and Accepted Verdict

- **Grade:** **pass**
- **Accepted verdict:** **refutation-failed**

Claim L13586's frozen statement (`subject/statement.md`) and self-contained mathematical proof (`subject/_proof.md`) are completely sound, consume zero external premises, and survive both the reviewer's and the grader's independent mathematical and exact-computational attacks. The report meets every requirement of `contract.md` and `independence.md` with zero material defects.

---

## 6. Formal Tier Assertion and Exact Conditions

As of **2026-12-09** (UTC), this **pass** grade on the full-contract refutation review with accepted verdict **refutation-failed** asserts **tier 1** for claim **L13586** (`wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/_index.md`), **conditional on all of the following:**

1. **Exact evidence corrections applied and disclosed (outside `statement:`):** Apply the word-for-word corrections **F1.1–F1.4**, **F2.1–F2.3**, and **F3.1–F3.9** to `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py` and `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/_index.md`, and explicitly disclose on the claim card where those two evidence files differ from the frozen text reviewed on `2026-12-09T05:47:22Z`.
2. **Unchanged `statement:` field and proof:** Make zero edits to the `statement:` field (or `## Statement` and `_proof.md`) of `L13586`. Under `contract.md`, any edit to `statement:` voids this tier-1 assertion and requires a fresh blind review of the repaired statement.
3. **Durable verification record filed with pinned revision:** File `report.md` (preserving `independent_check.py`), this grade (preserving `grader_check.py`), and the frozen subject metadata—including the freeze date `2026-12-09T05:47:22Z` and the corresponding pinned repository commit SHA—in `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/`, identifying the reviewer and grader by role and disclosed model (`Gemini 4 Neon (XHigh)`) only.
4. **Clean-checkout verification rerun:** On the clean checkout containing the applied corrections, rerun the repaired `evidence/main.py` (default and `--quick`), `independent_check.py`, and `grader_check.py` with exit code `0`.
5. **Standing, Roadmap, and non-load-bearing label reconciliation:** Reconcile the claim card's Standing prose and Roadmap items in the same commit, confirm zero consumed dependencies in `depends_on` (all live dependencies vacuously satisfied), and—if the non-load-bearing `L13569` cross-check label at $W = 8$ is kept in `evidence/`—confirm at integration time that `L13569`'s live constants match `m = 6`, `5(m + 1) = 35`, and `5m - 6 = 24` (as `L13569` was outside the blind review and grading read set).
