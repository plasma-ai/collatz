---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/refutation_review/report
title: "Independent Refutation Review of Claim L13586"
desc: |
  Refutation-charge whole-claim review of L13586 (arbitrary fixed-width band
  residence), frozen 2026-12-09T05:47:22Z, by a fresh-context non-author
  reviewer (Gemini 4 Neon (XHigh)). Attacks: full re-derivation of Lemmas
  1-2, Steps 1-5, and clause (b); disjoint forward-horizon exact-rational
  stress test across 19,712 tight-X cases and 4 negative probes; audit of
  ancillary evidence (findings F1-F3 outside statement). Verdict:
  refutation-failed.
tags: []
sources: []
created: 2026-12-09T06:48:00Z
updated: 2026-12-09T06:48:00Z
---

# Independent Refutation Review of Claim L13586

***

## Verdict

**`refutation-failed`** (for claim L13586 and its self-contained mathematical proof in `subject/statement.md` and `subject/_proof.md`).

The mathematical statement and self-contained proof in `subject/_proof.md` survive every commissioned mathematical and exact-computational attack, with zero load-bearing gaps and zero undeclared premises. However, the audit of the frozen non-load-bearing computational evidence files (`subject/evidence/main.py` and `subject/evidence/_index.md`) uncovered three concrete harness and reproducibility-note defects (**F1**, **F2**, **F3** below: an omitted Lemma 2(i) check paired with a tautological Lemma 2(ii)–(iii) sub-check, overstated boundary-case stretch coverage for `m = 1` and `N = 0`, and floating-point arithmetic described as exact integer checks). Because `subject/_proof.md` is purely mathematical and does not rely on `subject/evidence/main.py`, these defects do not invalidate the proof; they are filed explicitly so the grader can either certify tier 1 on the self-contained proof plus the reviewer's independent exact verification, or condition acceptance on repairing the non-load-bearing `subject/evidence/` files outside the `statement:` field.

---

## Subject

- **Claim ID:** L13586 (`arbitrary_width_band_residence`)
- **Reviewer role:** Fresh-context independent refutation reviewer (distinct from the author; model: Gemini 4 Neon (XHigh)).
- **Frozen subject (repository-relative paths, frozen on `2026-12-09T05:47:22Z`):**
  - `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/_index.md` (`statement:` field and Statement section only, extracted to `subject/statement.md`)
  - `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/_proof.md` (extracted to `subject/_proof.md`)
  - `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/` excluding `evidence/verify/` (extracted to `subject/evidence/`, files: `_index.md`, `harness.py`, `main.py`)
- **Claim scope and convention:** Arbitrary real width $W > 1$ band-residence upper bound for stretches of consecutive odd values (clause (a), unconditional on all positive-integer orbits of $O$) and logarithmic-residence corollary under `H1` (clause (b), conditional on `H1`). Map convention: `[map: shortcut T and odd-point Syracuse map O]`, where $T(x) = x/2$ for even $x \ge 1$, $T(x) = (3x+1)/2$ for odd $x \ge 1$, and for odd $z \ge 1$, $e(z) = v_2(3z+1)$ and $O(z) = (3z+1)/2^{e(z)}$.
- **Declared consumed ledger rows:** None (self-contained statement and proof).
- **Independent reasoning and verification code:** Pure mathematical re-derivation of every lemma and step (parts (c)–(d)) paired with a structurally disjoint exact-arithmetic verification and adversarial stress-test program (`independent_check.py`, embedded in full below and run in the reviewer's scratch folder). Rerun command from the directory containing `independent_check.py`:
  ```sh
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O independent_check.py
  ```
  (Uses Python 3 standard library only; executed in `-O` mode with zero failures across 8,235 forward-horizon Lemma 1–2 checks, 158 exact boundary checks, 19,712 adversarial tight-$X$ exact rational checks, and 4 negative boundary-sensitivity probes.)

---

## Independence

- **Separation from authorship:** This review was conducted in a fresh context by an independent reviewer (model: Gemini 4 Neon (XHigh)) who had no role in drafting, proving, coding, or reviewing L13586 prior to this assignment.
- **Allowed and actually read material:** Only `assignment.md`, `contract.md`, general agent instructions, and the frozen extraction in `subject/` (`subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md`, `subject/evidence/harness.py`, `subject/evidence/main.py`) were read. Zero mathematical content outside `subject/` was supplied or consulted.
- **Integrity of frozen subject:** All files in `subject/` were read directly and left completely unchanged. All test copies and independent scripts were created and executed solely inside the reviewer's scratch folder.
- **Excluded material and communications:** The card's Standing, Significance, Roadmap, and front-matter tier were excluded from `subject/` and never viewed. No files elsewhere on the machine (including `L13569` or any other wiki card) were opened, no web search was performed, and no excluded communication occurred.

---

## (a) Restatement

Working under the map convention `[map: shortcut T and odd-point Syracuse map O]`:

- On positive integers $x \ge 1$, define the shortcut Collatz map $T(x) = x/2$ when $x$ is even and $T(x) = (3x+1)/2$ when $x$ is odd.
- On positive odd integers $z \ge 1$, define $e(z) = v_2(3z+1)$ and the odd-point Syracuse map $O(z) = (3z+1)/2^{e(z)}$.
- For every positive integer $x \ge 1$, define its depth $d(x) = v_2(x+1)$ and its forward envelope $G(x) = \max_{j \ge 0} (3d(T^j(x)) - 2j)$, asserted to be an attained maximum. Call $x$ **present-dominated (pd)** if $G(x) = 3d(x)$.
- An orbit $(T^t(n))_{t \ge 0}$ of $T$ satisfies hypothesis **`H1`** if for every integer $V \ge 0$, only finitely many times $t \ge 0$ have $T^t(n)$ present-dominated with $d(T^t(n)) \le V$.
- Given real $W > 1$ and real $X$, a **band system of width $W$ below $X$** is a finite nonempty strictly increasing sequence of real numbers $1 \le L_1 < L_2 < \dots < L_J$ ($J \ge 1$) satisfying the separation condition $L_{j+1} \ge 2 W L_j$ for all $1 \le j < J$ and the cap $W L_J \le X$. Its pairwise disjoint half-open bands are $[L_j, W L_j)$ and their union is $U = \bigcup_{j=1}^J [L_j, W L_j)$. Let $m = \lceil \log_{3/2} W \rceil \ge 1$ be the smallest integer such that $(3/2)^m \ge W$.

The claim consists of two parts:

- **(a) Arbitrary-width band inequality (unconditional):** For every real $W > 1$, every orbit of $O$ on positive odd integers, every band system of width $W$ below $X$, and every finite stretch $z_1, \dots, z_N$ of $N \ge 0$ consecutive odd values of that orbit, define:
  - $D_{\mathrm{in}}$ as the number of indices $i$ strictly between the first and last indices of the stretch lying in $U$ for which $z_i \notin U$ (and $D_{\mathrm{in}} = 0$ if no $z_i \in U$);
  - $D_{\mathrm{out}}$ as the number of indices $i$ before the first or after the last index of the stretch lying in $U$ (and $D_{\mathrm{out}} = N$ if no $z_i \in U$);
  - $D_0 = D_{\mathrm{in}} + D_{\mathrm{out}}$ (total indices in the stretch outside $U$);
  - $K_m$ as the number of indices $i \in \{1, \dots, N\}$ for which $z_i$ is pd and $d(z_i) \le m$.

  Then
  $$2N \le 5(m+1)D_{\mathrm{in}} + 2D_{\mathrm{out}} + 3\log_2(X+1) + 5K_m + 5m - 6 \le 5(m+1)D_0 + 3\log_2(X+1) + 5K_m + 5m - 6.$$

- **(b) Logarithmic residence under `H1` (conditional on `H1`):** Fix any real $W > 1$ and $\varepsilon \in (0, 2)$, and let $m = \lceil \log_{3/2} W \rceil$. On any orbit of $T$ that satisfies `H1`, let $K_0(m)$ denote the (finite) number of times $t \ge 0$ at which $T^t(n)$ is odd, pd, and satisfies $d(T^t(n)) \le m$. Then for every real $X > 1$, every band system of width $W$ below $X$, and every stretch of $N \ge 0$ consecutive odd values of that orbit satisfying $D_0 \le \frac{2-\varepsilon}{5(m+1)} N$,
  $$N \le \frac{3}{\varepsilon}\log_2(X+1) + \frac{5K_0(m) + 5m - 6}{\varepsilon}.$$

*(Note: Both the YAML `statement:` field and the `## Statement` prose in `subject/statement.md` match in all quantifiers, definitions, inequalities, and convention.)*

---

## (b) Checklist Verdicts

### Canonical Failure Modes

1. **"almost all" quietly upgraded to "all":** **PASS (no violation).** Every statement in `subject/statement.md` and `subject/_proof.md` is deterministic and holds for every positive-integer orbit (clause (a)) or every orbit satisfying `H1` (clause (b)). No density or "almost all" statement appears anywhere.
2. **Induction that presupposes termination:** **PASS (no violation in `subject/_proof.md`).** Neither Lemma 1, Lemma 2, nor Steps 1–5 assume that any orbit reaches $1$. In particular, Lemma 2(i) proves attainment of $G(x) = \max_{j \ge 0}(3d(T^j(x)) - 2j)$ purely from $T(x)+1 \le \frac{3}{2}(x+1)$ and $5 - 3\log_2 3 > 0$, which holds unconditionally on convergent, cyclic, and divergent orbits alike. *(Observation on non-load-bearing `subject/evidence/main.py`: its loop `while x > 1:` and hardcoded `gs[-1] = 3` do rely on Collatz termination for the tested starts; this is noted in F1 and avoided in the reviewer's independent forward-horizon script.)*
3. **Probabilistic or averaging heuristics presented as proofs:** **PASS (no violation).** No probabilistic, heuristic, or averaging argument appears in the proof.
4. **Circular use of a statement equivalent to the claim:** **PASS (no violation).** The proof builds strictly from elementary arithmetic identities for $v_2$ and $T$, telescoping sums, and finite double-counting. No equivalent or downstream claim is invoked.
5. **Exceptional sets dropped from density arguments:** **PASS (inapplicable / no violation).** No density argument or exceptional set is used.
6. **Finite verification cited as more than base-case coverage:** **PASS (no violation).** `subject/_proof.md` is completely self-contained and never cites `subject/evidence/main.py` or any finite verification range.
7. **Convergence of a relaxed or averaged system standing in for the actual objects:** **PASS (no violation).** Every inequality is proved directly for exact positive-integer $T$- and $O$-orbits.
8. **Collatz-specific mode — 2-adic conjugacy misuse (true-for-the-shift is not true-for-the-integers):** **PASS (no violation).** Although $d(x) = v_2(x+1)$ and $e(z) = v_2(3z+1)$ are 2-adic valuations, the proof never passes to $\mathbb{Z}_2$ or invokes the 2-adic parity-vector shift. On the contrary, it relies directly on archimedean positive-integer inequalities ($d(x) \le \log_2(x+1)$, $T(x)+1 \le \frac{3}{2}(x+1)$, $\frac{3}{2}z < O(z) \le 2z$) that are specific to $\mathbb{Z}_{\ge 1}$.

### Named Patterns

1. **Model-class transport instead of entailment:** **PASS (inapplicable).** No axiom-system or certificate-class classification is claimed.
2. **Uniformity over an infinite family asserted from finitely many instances:** **PASS (no violation).** Uniformity in $W > 1$, $X$, $J$, $N$, and orbits is proved analytically with explicit dependence on $W$ via $m = \lceil \log_{3/2} W \rceil$, $X$ via $3\log_2(X+1)$, and the orbit via $K_0(m)$ in clause (b).
3. **Extremal claims are audited in the claim's own units:** **PASS (inapplicable / checked where relevant).** Neither clause (a) nor clause (b) claims sharpness or attainment of the overall bound. The single attainment assertion in the statement—that $G(x) = \max_{j \ge 0}(3d(T^j(x)) - 2j)$ is an attained maximum—was audited directly in its own integer coordinates and proved unconditionally in part (c). Lemma 2(iii)'s increment endpoints ($0$, $5$, $2$) were also verified as attained in `independent_check.py`.
4. **Consequence sentences are claim surfaces:** **PASS (no violation).** Every consequence in `subject/statement.md` (clause (b) and the second inequality of clause (a)) and `subject/_proof.md` (Steps 1–5 and Section 3) was audited separately as its own claim. In particular, clause (b) is explicitly framed as a conditional quantitative upper bound under `H1` and $D_0 \le \frac{2-\varepsilon}{5(m+1)} N$, with no smuggled unconditional forcing claim.
5. **Carry hypotheses actually used by a quantified argument:** **PASS (no violation).** All used hypotheses—$W > 1$, $1 \le L_1 < \dots < L_J$ ($J \ge 1$), $L_{j+1} \ge 2WL_j$, $WL_J \le X$, $N \ge 0$, $\varepsilon \in (0, 2)$, `H1`, and $D_0 \le \frac{2-\varepsilon}{5(m+1)}N$—are explicitly stated in `subject/statement.md`. (Clause (b)'s requirement $X > 1$ is redundant whenever a band system exists, since $X \ge W L_1 > 1$, and vacuously satisfied when $1 < X < W$.)
6. **A composition inherits its unproved premises:** **PASS (no violation).** No external premises are composed; clause (b) explicitly carries `H1` as a hypothesis and composes only with clause (a), which is proved unconditionally in the same document.
7. **Reproducibility notes are claims:** **DEFECT FILED ON NON-LOAD-BEARING `subject/evidence/` (Findings F1, F2, F3).**
   - Rerunning `subject/evidence/main.py` (copied alongside `subject/evidence/harness.py` as `tools.py` in the reviewer's scratch folder, since the verbatim `uv run --no-sync python wiki/...` command cannot be run from the repo root under the isolation contract) reproduces `ALL CHECKS PASS (4 checks)` with `14430` stretches (`2070` under `--quick`), matching the reported stretch count `14,430`.
   - However, three coverage/method descriptions in `subject/evidence/_index.md` and `subject/evidence/main.py` do **not** match what the script actually executes:
     - **F1:** `main.py` claims to verify `Lemma 1 and Lemma 2(i)-(iii) along the orbit`, yet never checks Lemma 2(i) and checks Lemma 2(ii)–(iii) tautologically against `gs` computed from Lemma 2(ii) itself.
     - **F2:** `evidence/_index.md` claims item 2 verifies `N = 0`, stretches with zero or one visit to $U$, and $m = 1$ ($W = 3/2$, where $m-1=0$ starts can exit past $v$), yet `main.py` never evaluates any orbit stretch with $m = 1$, $N = 0$, or $N = 1$ (checking only the scalar float `3.0 * math.log2(2.5) + 5 * 1 - 6 > 2.0`).
     - **F3:** `evidence/_index.md` describes `main.py` as running "pure-Python exact integer checks", yet boundary checks, band endpoints, `x_cap`, and clause (a) inequalities all use IEEE-754 floating-point arithmetic (`rng.uniform`, `math.log2`, `-1e-9`).
   - Because `subject/_proof.md` does not depend on `subject/evidence/main.py`, these defects affect only the ancillary evidence card and script, not the validity of the proof.
8. **Verifier quotations are claims:** **INAPPLICABLE (blind review).** Standing text and verifier quotations are excluded from `subject/`; this check belongs to the non-blind grader/integrator.
9. **Verdict words spelled in full:** **PASS.** No abbreviated verdict words appear in `subject/`, and this report spells `refutation-failed`, `refuted-as-stated`, and `proof defective; statement unresolved` in full everywhere.
10. **Certified-bracket functions fail loudly:** **PASS (no violation).** No bracket/enclosure routine with an iteration cap appears in `subject/_proof.md` or `subject/evidence/main.py`. `compute_m` in `main.py` and `exact_horizon` / `exact_m` in `independent_check.py` terminate on mathematically guaranteed exact integer stopping conditions without artificial caps.
11. **A harness leg with no failing input is decoration:** **PARTIAL DEFECT FILED ON NON-LOAD-BEARING `subject/evidence/main.py` (Finding F1).** Leg-by-leg audit of `subject/evidence/main.py`:
    - *Leg 1* (`exact m = ceil(log_(3/2) W) ... and matches L13569 at W = 8`): fails if `compute_m` returns a wrong $m$ (e.g., off-by-one) or if $m(8) \ne 6$, though `all_valid` merely re-checks `compute_m`'s own loop postcondition.
    - *Leg 2* (`boundary cases m = 1 (W = 3/2), N = 0, and single-visit slack > 0 hold`): fails if `compute_m(3, 2) != 1` or if the constant $5m - 6$ were replaced by $5m - 7$ or smaller (making `3*log2(2.5) + 5 - 7 < 2`), so it is not strictly tautological—but it misses a wrong constant like $5m - 6.5$ that fails near $X \to 1^+$ (F2).
    - *Leg 3* (`Lemmas 1-2 hold on every step of all tested orbits`): as a whole, Leg 3 can fail if Lemma 1 failed (`ds[i] != 0` for even or `ds[i+1] != ds[i] - 1` for odd). **However, all three Lemma 2(iii) checks inside Leg 3 have NO failing input** once `gs` is defined by `gs[i] = max(3*ds[i], gs[i+1]-2)` and Lemma 1 holds—they are pure algebraic tautologies of the backward recurrence, and Lemma 2(i) is absent (F1).
    - *Leg 4* (`clause (a) holds on all 14430 random stretches ...`): fails on any stretch/band system violating the first inequality of clause (a) (`min_slack <= 0.0`), so it has a real failing input, though `x_cap` inflation weakens its sensitivity (F3).
    - *Reviewer's `independent_check.py`*: every leg has explicit failing inputs, directly demonstrated by Negative Probes A–D.
12. **A gate that reads caches instead of re-running is defective:** **PASS (no violation).** `subject/evidence/main.py` reads no cached files or summaries and computes every orbit and stretch fresh on execution.

### Neighboring Disciplines (Reported Where Applicable)

- **Correlated samples before statistical inference:** Inapplicable; neither the proof nor the computational checks perform statistical inference.
- **Matching checks to actual coverage under the evidence contract:** Addressed directly by Findings **F1–F3** on `subject/evidence/`, and resolved independently by `independent_check.py`.

---

## (c) Weakest Steps (Re-derived in Reviewer's Own Words)

### Weakest Step 1: Unconditional Attainment and Upper Bound of $G(x)$ (Lemma 2(i))

*Why this step is load-bearing:* Every later step uses both the existence of the maximum $G(x)$ and the archimedean upper bound $G(x) \le 3\log_2(x+1)$ on arbitrary (possibly non-terminating) orbits of $T$. A hidden termination assumption or a failure of attainment would destroy both the definition of pd and Step 3's telescope.

*Independent re-derivation:* Let $x \ge 1$ be any positive integer.

- If $x$ is odd, $T(x) + 1 = \frac{3x+1}{2} + 1 = \frac{3}{2}(x+1)$.
- If $x$ is even, $x \ge 2$, so $T(x) + 1 = \frac{x}{2} + 1 < \frac{3x+3}{2} = \frac{3}{2}(x+1)$.

Thus $T(x) + 1 \le \frac{3}{2}(x+1)$ holds for all $x \in \mathbb{Z}_{\ge 1}$, and since $T(\mathbb{Z}_{\ge 1}) \subseteq \mathbb{Z}_{\ge 1}$, induction on $j \ge 0$ gives
$$T^j(x) + 1 \le \left(\frac{3}{2}\right)^j (x+1) \qquad (j \ge 0).$$
Because $T^j(x) + 1 \ge 2$ is a positive integer divisible by $2^{d(T^j(x))}$, we have $2^{d(T^j(x))} \le T^j(x) + 1$, hence
$$d(T^j(x)) \le \log_2(T^j(x) + 1) \le \log_2(x+1) + j\log_2(3/2).$$
Multiplying by $3$ and subtracting $2j$ gives
$$3 d(T^j(x)) - 2j \le 3\log_2(x+1) - \left(5 - 3\log_2 3\right) j = 3\log_2(x+1) - j\log_2\!\left(\frac{32}{27}\right).$$
Since $32 > 27$, $\log_2(32/27) > 0$. Therefore:
1. For all $j \ge 0$, $3d(T^j(x)) - 2j \le 3\log_2(x+1)$.
2. Whenever $j$ satisfies $32^j > 27^j (x+1)^3$, we have $j\log_2(32/27) > 3\log_2(x+1)$, so $3d(T^j(x)) - 2j < 0 \le 3d(x)$ (the $j=0$ value).

Hence the supremum over all $j \ge 0$ equals the maximum over the finite set $\{0, 1, \dots, J_{\max}(x)\}$, where $J_{\max}(x)$ is the least integer with $32^j > 27^j(x+1)^3$. The maximum is attained, satisfies $0 \le 3d(x) \le G(x) \le 3\log_2(x+1)$, and requires zero assumptions about orbit termination.

### Weakest Step 2: Bounding Deep Odd Values in $[u, v)$ and Exact Right-Boundary Spillover (Steps 1 and 4)

*Why this step is load-bearing:* This is the combinatorial core where the arbitrary real width $W > 1$ enters via $m = \lceil \log_{3/2} W \rceil$, where band separation $2WL_j$ prevents cross-band rising jumps, and where an off-by-one error in counting interior holes $D_{\mathrm{in}}$ or right-boundary spillover $m - 1$ (especially at $m = 1$) would falsify clause (a).

*Independent re-derivation:* Let $z_1, \dots, z_N$ be $N$ consecutive odd values of an orbit of $O$, embedded in the $T$-orbit starting at $x_0 = z_1$ at strictly increasing odd $T$-times $t_1 < t_2 < \dots < t_N$ (since $O(z) = T^{e(z)}(z)$ and $T^r(z)$ is even for $1 \le r < e(z)$). Suppose at least two indices lie in $U$, and let $1 \le p < q \le N$ be the first and last indices of the stretch in $U$, so $u = t_p < t_q = v$, $z_p \in U$, and $z_q \in U$.

1. *Band confinement of rising steps (Step 1):* If $z \in [L_j, W L_j)$ is odd and $O(z) \in U$ with $O(z) > z$, then $O(z) \le (3z+1)/2 \le 2z$ (since $z \ge 1$) and $z < W L_j$ (half-open band), so $O(z) < 2 W L_j$. For $j < J$, $2 W L_j \le L_{j+1}$, so $O(z)$ lies strictly below every higher band $[L_i, W L_i)$ ($i > j$); for $j = J$, no higher band exists. Since $O(z) > z \ge L_j$, $O(z)$ lies strictly above every lower band ($i < j$). As $O(z) \in U$, we must have $O(z) \in [L_j, W L_j)$.
2. *Escape of deep runs:* Let $k \in \{p, \dots, q-1\}$ satisfy $d(z_k) \ge m + 1$. Since $z_k$ is odd and $d(T(z)) = d(z) - 1$ for odd $z$ (Lemma 1), induction for $r = 0, 1, \dots, m - 1$ shows $d(z_{k+r}) = d(z_k) - r \ge (m+1) - (m-1) = 2$, so $e(z_{k+r}) = 1$ and $z_{k+r+1} = O(z_{k+r}) = (3z_{k+r}+1)/2 > \frac{3}{2} z_{k+r}$ (note $z_{k+r}$ may extend along the infinite $O$-orbit past $z_N$ when $k + m > N$). Multiplying these $m$ strict inequalities gives
   $$z_{k+m} > \left(\frac{3}{2}\right)^m z_k \ge W z_k$$
   by definition of $m = \lceil \log_{3/2} W \rceil$. If all $m+1$ consecutive odd values $z_k, z_{k+1}, \dots, z_{k+m}$ lay in $U$, applying Step 1 $m$ times would confine all of them to the band $[L_j, W L_j)$ containing $z_k$, forcing $z_{k+m} < W L_j \le W z_k$, a contradiction. Hence at least one $j \in \{k, k+1, \dots, k+m\}$ has $z_j \notin U$.
3. *Exact partition and double count:* Partition $S = \{k \in \{p, \dots, q-1\} : d(z_k) \ge m+1\}$ into
   $$S_1 = \{k \in S : k + m \le q\}, \qquad S_2 = \{k \in S : k + m > q\}.$$
   - For $k \in S_1$, $\{k, \dots, k+m\} \subseteq \{p, \dots, q\}$. Since $z_p \in U$ and $z_q \in U$, the witness $j \in \{k, \dots, k+m\}$ with $z_j \notin U$ must satisfy $p < j < q$, so $j$ belongs to the set $I_{\mathrm{in}} = \{j \in \{p+1, \dots, q-1\} : z_j \notin U\}$ of cardinality $D_{\mathrm{in}}$. For each fixed $j \in I_{\mathrm{in}}$, the condition $k \le j \le k + m$ is equivalent to $j - m \le k \le j$, which admits at most $m + 1$ integer values of $k$. Double-counting pairs $(k, j) \in S_1 \times I_{\mathrm{in}}$ with $k \le j \le k+m$ gives $|S_1| \le (m+1)D_{\mathrm{in}}$.
   - For $k \in S_2$, we have $q - m + 1 \le k \le q - 1$. When $m = 1$, this interval is empty ($|S_2| = 0 = m - 1$); for $m \ge 2$, it contains $(q - 1) - (q - m + 1) + 1 = m - 1$ integers. Thus $|S_2| \le m - 1$ in all cases.

Combining gives $|S| = |S_1| + |S_2| \le (m+1)D_{\mathrm{in}} + (m-1)$ with no fencepost error. (Notice `independent_check.py` confirms exact equality $|S| = (m+1)D_{\mathrm{in}} + (m-1)$ is actually achieved on 2,962 tested stretches.)

### Weakest Step 3: Constant Assembly ($5m - 6$), Trivial Cases, and Passage to Clause (b) (Steps 2, 3, 5, and Section 3)

*Why this step is load-bearing:* Small sign or boundary errors in the telescoping endpoints ($G_u \ge 3$, $G_v \le 3\log_2(X+1)$), the count $n_1 = N - D_{\mathrm{out}} - 1$, or the $W \to 1^+$ trivial-case margin would break the exact constant $5m - 6$. Clause (b) also bridges $T$-orbits (possibly starting at even integers) to $O$-stretches and bounds $K_m$ by $K_0(m)$.

*Independent re-derivation:*

- *Lower bound for trivial cases:* Because a band system has $J \ge 1$, $L_1 \ge 1$, $W > 1$, and $W L_J \le X$, we always have $X \ge W > 1$, so $\log_2(X+1) > 1$. Together with $m \ge 1$,
  $$3\log_2(X+1) + 5m - 6 > 3(1) + 5(1) - 6 = 2.$$
  - If no $z_i \in U$ (including $N = 0$), $D_{\mathrm{in}} = 0$, $D_{\mathrm{out}} = N$, and RHS $\ge 2N + (3\log_2(X+1) + 5m - 6) > 2N + 2 > 2N$.
  - If exactly one $z_i \in U$ ($p = q$, $u = v$), $D_{\mathrm{in}} = 0$, $D_{\mathrm{out}} = N - 1$, and RHS $\ge 2(N-1) + (3\log_2(X+1) + 5m - 6) > 2N - 2 + 2 = 2N$.
- *Non-trivial case ($p < q$, $u < v$):* The odd $T$-times in $[u, v)$ are $t_p, \dots, t_{q-1}$, of count $n_1 = q - p = (q - p + 1) - 1 = (N - D_{\mathrm{out}}) - 1$. Let $n_0$ be the count of even $T$-times in $[u, v)$ and $n_{\mathrm{pd}}$ the count of odd pd $T$-times in $[u, v)$. By Lemma 2(iii), every non-pd step contributes $0$, every odd pd step contributes $\le 5$, and every even step contributes $\le 2$ (whether pd or not), so
  $$2(n_1 + n_0) + G_u - G_v = \sum_{t=u}^{v-1} (G_t + 2 - G_{t+1}) \le 5 n_{\mathrm{pd}} + 2 n_0.$$
  Cancelling $2 n_0$, using $G_u \ge 3 d(x_u) \ge 3$ ($x_u$ is odd) and $G_v \le 3\log_2(x_v + 1) < 3\log_2(X+1)$ ($x_v \in U \implies x_v < W L_J \le X$), yields
  $$5 n_{\mathrm{pd}} > 2 n_1 + 3 - 3\log_2(X+1) = 2(N - D_{\mathrm{out}} - 1) + 3 - 3\log_2(X+1).$$
  The odd pd indices in $\{p, \dots, q-1\}$ with depth $\le m$ form a subset of the stretch indices counted by $K_m$, and the remaining odd pd indices in $\{p, \dots, q-1\}$ belong to $S$, so by Step 4,
  $$K_m \ge n_{\mathrm{pd}} - |S| \ge n_{\mathrm{pd}} - (m+1)D_{\mathrm{in}} - (m-1).$$
  Multiplying by $5$ and combining:
  $$5 K_m > 2N - 2D_{\mathrm{out}} - 2 + 3 - 3\log_2(X+1) - 5(m+1)D_{\mathrm{in}} - 5m + 5 = 2N - 2D_{\mathrm{out}} - 5(m+1)D_{\mathrm{in}} - 3\log_2(X+1) - 5m + 6,$$
  which rearranges to
  $$2N < 5(m+1)D_{\mathrm{in}} + 2D_{\mathrm{out}} + 3\log_2(X+1) + 5K_m + 5m - 6.$$
  Since $5(m+1) \ge 10 > 2$ and $D_{\mathrm{out}} \ge 0$, replacing $2D_{\mathrm{out}}$ by $5(m+1)D_{\mathrm{out}}$ yields the second inequality of clause (a) in all cases (trivial and non-trivial alike).
- *Clause (b):* For any positive integer start $n$, the odd terms of the $T$-orbit $(T^t(n))_{t \ge 0}$ start at $z_0 = n / 2^{v_2(n)}$ and follow the $O$-orbit $(O^k(z_0))_{k \ge 0}$, each term occurring at a distinct $T$-time. Under `H1` applied at $V = m \ge 1$, only finitely many pd times $t \ge 0$ have $d(T^t(n)) \le m$; hence the subset of times $t \ge 0$ where $T^t(n)$ is odd, pd, and satisfies $d(T^t(n)) \le m$ is finite of cardinality $K_0(m)$, and every stretch of $N$ consecutive odd values satisfies $K_m \le K_0(m)$. For $1 < X < W$, the quantification over band systems of width $W$ below $X$ is vacuous; for $X \ge W$, applying clause (a)'s second inequality with $D_0 \le \frac{2-\varepsilon}{5(m+1)} N$ and $K_m \le K_0(m)$ gives $2N \le (2 - \varepsilon)N + 3\log_2(X+1) + 5K_0(m) + 5m - 6$, and dividing by $\varepsilon > 0$ produces clause (b).

---

## (d) Strongest Attack

### Attack 1 (Mathematical — Targeting the $5m - 6$ Constant, $m = 1$ Boundary, Tight $X$, Non-pd Runs, and Multiplicity)

The strongest mathematical attack attempted to violate the first inequality of clause (a) by simultaneously minimizing all loss terms in Steps 2–5:
1. **Driving $W \to 1^+$ ($m = 1$) and $X \to 1^+$:** Setting $W = 1 + 10^{-9}$, $L_1 = 1$, $X = W$, and $N = 0$ (or $N = 1$ with $z_1 = 3 \notin U$) drives $3\log_2(X+1) + 5m - 6$ down to $2.000000002$, testing whether the constant $-6$ could fail near $W = 1$. The attack failed because $X \ge W L_1 > 1$ enforces $3\log_2(X+1) > 3$ strictly and $m \ge 1$ enforces $5m - 6 \ge -1$, guaranteeing strict slack $> 2$ for $N = 0$ and all zero-/single-visit stretches.
2. **Crafting $u < v$ non-pd stretches with $D_{\mathrm{in}} = D_{\mathrm{out}} = K_m = 0$ and tight $X = W L_J$:** To eliminate $K_m$ and $D_0$ while making $G_v \approx 3\log_2(X+1)$ and minimizing $G_u$, we constructed backward $O$-preimage chains landing on Mersenne numbers $2^r - 1$ (where $G(2^r - 1) = 3r = 3\log_2(x_v+1)$ exactly) and rising Mersenne prefixes $z_0 = 2^k - 1$ (which force exact equality $|S| = m - 1$ in Step 4's spillover term), paired with greedy tight-cap band systems where $W L_J = \max(\text{covered}) + 10^{-6}$ and $L_{j+1} = 2 W L_j$. Across 19,712 exact rational adversarial cases (14,612 with $u < v$, including $m = 1$ fractional widths, threshold transitions $(3/2)^k$ and $(3/2)^k + 10^{-5}$, and huge non-terminated starts up to $2^{60} - 1$), **zero violations occurred**—even though our tight construction achieved exact Step 4 equality 2,962 times and cut the minimum $u < v$ slack from `17.344` (in the author's loose random harness) down to `4.965785` (witness: $z_1 = 9 \to z_2 = 7$, $W = 3/2$, $m = 1$, $L_1 = (9 + 10^{-6})/(3/2)$, $X = 9 + 10^{-6}$, $D_{\mathrm{in}} = D_{\mathrm{out}} = K_1 = 0$, $G(9) = 5$, $G(7) = 9$). The attack failed mathematically because every non-pd odd step increases $G$ by $+2$, so eliminating $K_m$ forces $G_v \ge G_u + 2(n_1 + n_0) \ge 5 + 2(N - 1) + 2n_0$, which in turn forces $3\log_2(X+1) > G_v$ by an irreducible margin.
3. **Testing periodicity / repeated values ($1$-cycle) and non-terminating starts:** Testing $z_1 = \dots = z_N = 1$ ($N \le 50$) confirmed that counting by stretch positions (and $T$-times) preserves every inequality, while the $1$-cycle confirms `H1` is essential for clause (b) (Negative Probe D). Testing non-terminated starts up to $2^{80} - 1$ via the unconditional forward horizon confirmed Lemma 1 and Lemma 2(i)–(iii) without assuming termination.
4. **Boundary-necessity probes:** Relaxing the band gap from $2 W L_j$ to $1.45 W L_j$ breaks Step 1 ($7 \to 11$ jumps bands, Negative Probe A); replacing $m = 6$ by $m' = 5$ at $W = 8$ breaks Step 4 ($63, 95, 143, 215, 323, 485 \subset [63, 504)$, Negative Probe B); weakening $5m - 6$ to $5m - 9$ breaks $N = 0$ at $W = X = 1 + 10^{-9}$ (Negative Probe C). Every hypothesis in L13586 is sharp enough to be necessary for the proof mechanism.

### Attack 2 (Evidence & Reproducibility Audit — Succeeded on Non-Load-Bearing `subject/evidence/`)

Auditing `subject/evidence/main.py` and `subject/evidence/_index.md` line by line against `contract.md`'s reproducibility and non-tautological-harness rules succeeded in exposing three concrete defects (**F1–F3**, detailed in Findings below). Because `subject/_proof.md` is purely mathematical and does not cite or depend on `subject/evidence/main.py`, Attack 2 leaves the proof of L13586 intact.

---

## (e) Dependencies

- **Declared consumed ledger rows:** None.
- **Audit of `subject/statement.md` and `subject/_proof.md`:** Zero undeclared claims, external theorems, or finite computations are consumed. Every lemma and step in `subject/_proof.md` follows from elementary arithmetic and real logarithms. No assignment defect exists in the dependency list.
- **Explicit disclosure regarding `L13569` in `subject/evidence/`:** `subject/evidence/_index.md` (lines 5, 26–29) and `subject/evidence/main.py` (lines 6–7, 44, 51) refer to `L13569` as a cross-check label at $W = 8$ (`m = 6, 5(m + 1) = 35, 5m - 6 = 24`). Neither `subject/statement.md` nor `subject/_proof.md` cites or consumes `L13569`. The reviewer verified the arithmetic $m(8) = 6$, $5(m+1) = 35$, and $5m - 6 = 24$, and notes under the isolation contract that whether `L13569` itself carries those constants lies outside `subject/` and was not checked.
- **Conditional hypothesis exposure:** Clause (b) explicitly assumes `H1` ("On any orbit of $T$ satisfying `H1`") and presents no conditional conclusion as unconditional.
- **Live dependency reading:** Vacuously satisfied (zero consumed ledger rows).

---

## Findings

- **F1 (Non-load-bearing evidence defect — omitted Lemma 2(i) check and tautological Lemma 2(ii)–(iii) sub-checks in `subject/evidence/main.py` lines 88–106, 155 and `subject/evidence/_index.md` lines 33–35):**
  `main.py` line 92 comments `# Verify Lemma 1 and Lemma 2(i)-(iii) along the orbit` and line 155 reports `'Lemmas 1-2 hold on every step of all tested orbits'`. In fact: (i) Lemma 2(i) ($0 \le 3d(x) \le G(x) \le 3\log_2(x+1)$ and attained maximum) is never checked anywhere in `main.py`; (ii) `gs` is *computed* via Lemma 2(ii)'s backward recurrence `gs[i] = max(3 * ds[i], gs[i + 1] - 2)` from hardcoded `gs[-1] = 3` (relying on `while x > 1:` termination), which makes all three Lemma 2(iii) checks (`not is_pd and inc != 0`, `odd pd and not 0 <= inc <= 5`, `even pd and not 0 <= inc <= 2`) algebraic tautologies once Lemma 1 holds—no input can make those Lemma 2 sub-checks fail even if $G(x)$ were misdefined; and (iii) Lemma 1's Syracuse equivalence ($e(z) = 1 \iff d(z) \ge 2$, $O(z) > \frac{3}{2}z$) and the terminal step `i = n_t - 1` ($x = 1$) are omitted.
  *Recommended repair (outside `statement:`):* Compute $G(x)$ from the unconditional forward horizon $32^j > 27^j(x+1)^3$ (as in `independent_check.py`) or cross-check backward `gs` against the forward definition, and explicitly check Lemma 1 (both $T$ and $O$ forms) and Lemma 2(i)–(iii).

- **F2 (Non-load-bearing evidence defect — overstated boundary-case coverage in `subject/evidence/main.py` lines 8, 55–61, 116–128 and `subject/evidence/_index.md` lines 30–32):**
  `subject/evidence/_index.md` claims item 2 verifies "`N = 0`, stretches with zero or one visit to $U$, and $m=1$ ($W=3/2$, where $m-1=0$ starts can exit past $v$)." In reality, `check_width_table_and_boundaries` checks only `m_half == 1 and 3.0 * math.log2(2.5) + 5 * m_half - 6 > 2.0`, and `check_orbit_stretches` restricts `widths` to integers `[2, 3, 4, 5, 8, 12, 16, 32, 64, 100]` (all having $m \ge 2$) and enforces `b >= a + 2` ($N \ge 2$). Consequently, **zero orbit stretches** are tested with $m = 1$ ($W \le 3/2$), $N = 0$, or $N = 1$, and checking $X = 3/2$ does not even test the tight infimal boundary $X \to 1^+$. (Random stretches in `check_orbit_stretches` do hit 1,567 zero-visit and 2,080 single-visit cases with $N \ge 2$.)
  *Recommended repair (outside `statement:`):* Add explicit stretch-level tests for $m = 1$ ($W \in \{1 + 10^{-9}, 3/2\}$), $N \in \{0, 1\}$, and periodic $1$-cycle stretches, or narrow the prose in `evidence/_index.md` to match what is tested.

- **F3 (Non-load-bearing evidence defect — floating-point arithmetic described as exact integer checks and loose `x_cap` in `subject/evidence/_index.md` lines 4, 23 and `subject/evidence/main.py` lines 2, 57, 119–125, 144, 150):**
  `subject/evidence/_index.md` describes `main.py` as running "pure-Python exact integer checks", whereas `check_width_table_and_boundaries` (`3.0 * math.log2(2.5)`) and `check_orbit_stretches` (`rng.uniform`, float `bands`, float `x_cap`, `3.0 * math.log2(x_cap + 1.0)`, tolerance `slack < -1e-9`) use IEEE-754 floating-point arithmetic. Furthermore, `x_cap = max(bands[-1][1], max_val + 1.0)` inflates $X$ to at least the full orbit maximum plus $1$, yielding an artificially large minimum slack (`17.344` across all 14,430 stretches, versus `4.966` for $u < v$ and `2.000000002` at $N = 0$ under tight $X$).
  *Recommended repair (outside `statement:`):* Use `fractions.Fraction` and the exact integer/rational check $2^A < (X+1)^3$ (or describe the float checks accurately) and test tight $X = W L_J$.

---

## Independent Verification Route and Code

### Structural Disjointness of the Two Computational Routes

- **Author's route (`subject/evidence/main.py`):** Simulates $T$ forward down to $1$ (`while x > 1:`), computes $G(x)$ via **backward dynamic programming** from hardcoded $G(1) = 3$ using Lemma 2(ii), samples loose random floating-point band systems over 10 integer widths $W \in [2, 100]$ ($m \ge 2$ only) with $X \ge \max(\text{orbit}) + 1$, and evaluates clause (a)'s first inequality in IEEE-754 floats.
- **Reviewer's structurally disjoint route (`independent_check.py`):**
  1. Computes $G(x)$ directly from its **forward definition** $\max_{0 \le j \le J_{\max}(x)} (3d(T^j(x)) - 2j)$ using the exact unconditional integer horizon $32^j > 27^j (x+1)^3$, never assuming termination at $1$ and never using Lemma 2(ii)'s recurrence.
  2. Performs **exact rational/integer arithmetic** (`fractions.Fraction` and $2^A < (X+1)^3$) with zero IEEE-754 floats in any pass/fail decision.
  3. Checks Lemma 1 (both $T$ and $O$ forms), Lemma 2(i)–(iii) (including horizon invariance and sharpness witnesses), internal proof Steps 1, 3, and 4, and both inequalities of clause (a).
  4. Uses **targeted adversarial construction** rather than random loose bands: $W \to 1^+$ and $m = 1$ fractional widths, $(3/2)^k$ threshold transitions, $N \in \{0, 1\}$, periodic $1$-cycles, huge non-terminated starts up to $2^{80} - 1$, backward $O$-preimage chains of $2^r - 1$, greedy tight-$X$ band systems with $X = W L_J$, and 4 negative boundary-sensitivity probes.

Because the two routes differ in $G$-computation primitive (backward DP from $G(1)=3$ vs forward horizon from definition), arithmetic domain (IEEE-754 float vs exact integer/rational), and test generation (random loose bands at $m \ge 2$ vs tight adversarial bands including $m = 1$ and non-terminated starts), suspected bug classes—termination assumptions, backward-recurrence tautologies, float rounding, loose-$X$ slack masking, and omitted $m = 1$ / $N = 0, 1$ edge cases—cannot affect both routes in the same way.

### Frozen Author Evidence Rerun (in the reviewer's scratch folder)

Copying `subject/evidence/main.py` and `subject/evidence/harness.py` (as `tools.py`) into a subdirectory of the reviewer's scratch folder and running:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O main.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O main.py --quick
```

Observed output (exit code `0` for both):

```text
  [ok] exact m = ceil(log_(3/2) W) verified across 10 widths and matches L13569 at W = 8
  [ok] boundary cases m = 1 (W = 3/2), N = 0, and single-visit slack > 0 hold
  [ok] Lemmas 1-2 hold on every step of all tested orbits
  [ok] clause (a) holds on all 14430 random stretches across 10 widths (min slack > 0)
ALL CHECKS PASS (4 checks)
--- QUICK ---
  [ok] exact m = ceil(log_(3/2) W) verified across 10 widths and matches L13569 at W = 8
  [ok] boundary cases m = 1 (W = 3/2), N = 0, and single-visit slack > 0 hold
  [ok] Lemmas 1-2 hold on every step of all tested orbits
  [ok] clause (a) holds on all 2070 random stretches across 10 widths (min slack > 0)
ALL CHECKS PASS (4 checks)
```

### Independent Verification Program

`independent_check.py`

```python
#!/usr/bin/env python3
"""Structurally disjoint exact-arithmetic verification and adversarial stress test for L13586.

Disjointness from subject/evidence/main.py:
- Computes G(x) directly from its forward definition max_{j >= 0} (3 d(T^j(x)) - 2j)
  using the exact unconditional integer horizon 32^j > 27^j * (x + 1)^3, without
  assuming Collatz termination at 1 and without backward recurrence from G(1) = 3.
- Uses exact Fraction / arbitrary-precision integer arithmetic throughout (no IEEE-754
  floats in any inequality test: A <= 3 log2(X + 1) is checked as 2^A <= (X + 1)^3).
- Verifies Lemma 1 (T and O forms), Lemma 2(i)-(iii) with sharpness witnesses, and
  internal proof Steps 1, 3, 4, 5 alongside both inequalities of clause (a).
- Tests adversarial tight-X band systems, exact gap boundary L_{j+1} = 2 W L_j,
  m = 1 fractional widths (W <= 3/2), N in {0, 1, 2}, the periodic 1-cycle,
  huge non-terminated starts (up to 2^80 - 1), and negative boundary-sensitivity probes.
"""

from __future__ import annotations

from fractions import Fraction
import math
import sys


def v2(n: int) -> int:
    """Exact 2-adic valuation of positive integer n."""
    if n <= 0:
        raise ValueError(f"v2 requires positive integer, got {n}")
    return (n & -n).bit_length() - 1


def T_step(x: int) -> int:
    """Shortcut Collatz map on positive integers."""
    return (3 * x + 1) // 2 if (x & 1) else (x // 2)


def O_step(z: int) -> tuple[int, int]:
    """Odd-point Syracuse map: returns (e(z), O(z)) for odd z >= 1."""
    if z < 1 or (z & 1) != 1:
        raise ValueError(f"O_step requires odd positive integer, got {z}")
    val = 3 * z + 1
    e = v2(val)
    return e, val >> e


def d_val(x: int) -> int:
    """Depth d(x) = v2(x + 1)."""
    return v2(x + 1)


def exact_horizon(x: int) -> int:
    """Least integer j >= 0 with 32^j > 27^j * (x + 1)^3.

    For all k >= j, 3 d(T^k(x)) - 2k <= 3 log2(x + 1) - (5 - 3 log2 3) k < 0 <= 3 d(x).
    """
    rhs_base = (x + 1) ** 3
    p32 = 1
    p27 = 1
    j = 0
    while p32 <= p27 * rhs_base:
        j += 1
        p32 *= 32
        p27 *= 27
    return j


def G_forward_exact(x: int, extra_steps: int = 0) -> tuple[int, int]:
    """Compute G(x) = max_{j >= 0} (3 d(T^j(x)) - 2j) directly by forward scan.

    Returns (G(x), argmax_j). Does not assume termination or use Lemma 2(ii).
    """
    J = exact_horizon(x) + extra_steps
    cur = x
    best = 3 * d_val(cur)
    best_j = 0
    for j in range(1, J + 1):
        cur = T_step(cur)
        score = 3 * d_val(cur) - 2 * j
        if score > best:
            best = score
            best_j = j
    return best, best_j


def exact_m(W: Fraction) -> int:
    """Least integer m >= 1 with (3/2)^m >= W using exact rational arithmetic."""
    if W <= 1:
        raise ValueError(f"W must exceed 1, got {W}")
    m = 1
    p3, p2 = 3, 2
    while Fraction(p3, p2) < W:
        m += 1
        p3 *= 3
        p2 *= 2
    return m


def check_int_le_3log2(A: int, X: Fraction) -> tuple[bool, bool, float]:
    """Check exact inequalities A <= 3 log2(X + 1) and A < 3 log2(X + 1).

    Returns (non_strict_ok, strict_ok, approx_slack).
    """
    if X <= 1:
        raise ValueError(f"X must exceed 1, got {X}")
    xp1 = X + 1
    approx = 3.0 * math.log2(float(xp1)) - A
    if A <= 0:
        return True, True, approx
    lhs = Fraction(1 << A, 1)
    rhs = xp1 * xp1 * xp1
    return (lhs <= rhs), (lhs < rhs), approx


def validate_band_system(W: Fraction, Ls: list[Fraction], X: Fraction) -> None:
    """Raise ValueError if any band-system axiom fails (active even under python -O)."""
    if W <= 1 or not Ls or Ls[0] < 1:
        raise ValueError("invalid W, empty Ls, or L_1 < 1")
    for i in range(len(Ls) - 1):
        if Ls[i + 1] < 2 * W * Ls[i]:
            raise ValueError(f"band separation violated at index {i}")
    if W * Ls[-1] > X:
        raise ValueError("top band exceeds X")


def eval_clause_a_exact(
    zs: list[int],
    ds: list[int],
    pds: list[bool],
    W: Fraction,
    Ls: list[Fraction],
    X: Fraction,
) -> dict:
    """Evaluate clause (a) and internal Steps 1, 3, 4 in exact rational arithmetic."""
    validate_band_system(W, Ls, X)
    m = exact_m(W)
    N = len(zs)
    bands = [(L, W * L) for L in Ls]

    def in_band_index(z: int) -> int | None:
        fz = Fraction(z, 1)
        for idx, (lo, hi) in enumerate(bands):
            if lo <= fz < hi:
                return idx
        return None

    band_ids = [in_band_index(z) for z in zs]
    in_u = [b is not None for b in band_ids]

    # Step 1: rising steps stay in one band
    step1_ok = True
    for i in range(N - 1):
        if in_u[i] and in_u[i + 1] and zs[i + 1] > zs[i]:
            if band_ids[i + 1] != band_ids[i]:
                step1_ok = False

    u_lt_v = False
    step3_ok = True
    step4_ok = True
    step4_margin = None

    if not any(in_u):
        d_in = 0
        d_out = N
    else:
        first = in_u.index(True)
        last = N - 1 - in_u[::-1].index(True)
        d_out = first + (N - 1 - last)
        d_in = sum(1 for k in range(first + 1, last) if not in_u[k])
        if first < last:
            u_lt_v = True
            # Step 3: 5 n_pd >= 2 n_1 + 3 - 3 log2(X + 1)
            n_1 = last - first
            if n_1 != N - d_out - 1:
                raise ValueError("n_1 mismatch")
            n_pd = sum(1 for k in range(first, last) if pds[k])
            A3 = 2 * n_1 + 3 - 5 * n_pd
            _, step3_strict, _ = check_int_le_3log2(A3, X)
            step3_ok = step3_strict
            # Step 4: deep odd count in [u, v) <= (m + 1) D_in + (m - 1)
            deep_count = sum(1 for k in range(first, last) if ds[k] >= m + 1)
            step4_bound = (m + 1) * d_in + (m - 1)
            step4_ok = deep_count <= step4_bound
            step4_margin = step4_bound - deep_count

    d_0 = d_in + d_out
    k_m = sum(1 for i in range(N) if pds[i] and ds[i] <= m)

    # Clause (a), first inequality: 2N <= 5(m+1) D_in + 2 D_out + 3 log2(X+1) + 5 K_m + 5m - 6
    A1 = 2 * N - 5 * (m + 1) * d_in - 2 * d_out - 5 * k_m - 5 * m + 6
    ineq1_ok, ineq1_strict, slack1 = check_int_le_3log2(A1, X)

    # Clause (a), second inequality: 5(m+1) D_in + 2 D_out <= 5(m+1) D_0
    ineq2_ok = 5 * (m + 1) * d_in + 2 * d_out <= 5 * (m + 1) * d_0

    return {
        "m": m,
        "N": N,
        "u_lt_v": u_lt_v,
        "d_in": d_in,
        "d_out": d_out,
        "k_m": k_m,
        "A1": A1,
        "step1_ok": step1_ok,
        "step3_ok": step3_ok,
        "step4_ok": step4_ok,
        "step4_margin": step4_margin,
        "ineq1_ok": ineq1_ok,
        "ineq1_strict": ineq1_strict,
        "ineq2_ok": ineq2_ok,
        "slack1": slack1,
    }


def make_greedy_band_system(
    targets: list[int], W: Fraction, eps: Fraction = Fraction(1, 10**6)
) -> tuple[list[Fraction], Fraction]:
    """Construct a tight valid band system covering selected odd values in targets."""
    vals = sorted(set(targets))
    Ls: list[Fraction] = []
    for v in vals:
        fv = Fraction(v, 1)
        if not Ls:
            Ls.append(fv)
        else:
            lo, hi = Ls[-1], W * Ls[-1]
            if lo <= fv < hi:
                continue
            if fv >= 2 * W * Ls[-1]:
                Ls.append(fv)
    if not Ls:
        Ls = [Fraction(1, 1)]
    # Tighten top band so W * L_J is just above the largest covered target if valid
    last_L = Ls[-1]
    covered_top = [v for v in vals if last_L <= v < W * last_L]
    if covered_top:
        max_cov = Fraction(max(covered_top), 1)
        min_cov = Fraction(min(covered_top), 1)
        lower_lim = max(Fraction(1, 1), (max_cov + eps) / W)
        if len(Ls) >= 2:
            lower_lim = max(lower_lim, 2 * W * Ls[-2])
        if lower_lim <= min_cov:
            Ls[-1] = lower_lim
    X = W * Ls[-1]
    validate_band_system(W, Ls, X)
    return Ls, X


def run_all() -> int:
    failures: list[str] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        status = "PASS" if ok else "FAIL"
        suffix = f" ({detail})" if detail else ""
        print(f"[{status}] {name}{suffix}")
        if not ok:
            failures.append(f"{name}: {detail}")

    # 1. Independent Lemma 1 & Lemma 2(i)-(iii) verification via forward horizon
    lemma_starts = (
        list(range(1, 201))
        + [(1 << k) - 1 for k in (10, 15, 20, 31, 40, 60, 80)]
        + [3 * (1 << 70) - 1, (1 << 50) + 1]
    )
    l1_ok = True
    l2_i_ok = True
    l2_ii_ok = True
    l2_iii_ok = True
    horizon_stable = True
    saw_odd_inc5 = False
    saw_even_inc2 = False
    saw_nonpd_inc0 = False
    steps_checked = 0

    for x0 in lemma_starts:
        cur = x0
        window = 40 if x0 < (1 << 35) else 15
        xs = [cur]
        for _ in range(window):
            cur = T_step(cur)
            xs.append(cur)
        gs = []
        for idx, x in enumerate(xs):
            g, _ = G_forward_exact(x)
            gs.append(g)
            if idx < 3 and x < (1 << 45):
                g_ext, _ = G_forward_exact(x, extra_steps=40)
                if g_ext != g:
                    horizon_stable = False
            dx = d_val(x)
            if not (0 <= 3 * dx <= g) or (1 << g) > (x + 1) ** 3:
                l2_i_ok = False

        for i in range(window):
            x, x_next = xs[i], xs[i + 1]
            dx, dx_next = d_val(x), d_val(x_next)
            if (x & 1) == 0:
                if dx != 0:
                    l1_ok = False
            else:
                if dx_next != dx - 1:
                    l1_ok = False
                e, oz = O_step(x)
                if (e == 1) != (dx >= 2):
                    l1_ok = False
                if e == 1 and not (2 * oz > 3 * x and d_val(oz) == dx - 1 and oz == x_next):
                    l1_ok = False
            if gs[i] != max(3 * dx, gs[i + 1] - 2):
                l2_ii_ok = False
            inc = gs[i] + 2 - gs[i + 1]
            is_pd = gs[i] == 3 * dx
            if not is_pd:
                if inc != 0:
                    l2_iii_ok = False
                saw_nonpd_inc0 = True
            elif (x & 1) == 1:
                if not (0 <= inc <= 5):
                    l2_iii_ok = False
                if inc == 5:
                    saw_odd_inc5 = True
            else:
                if not (0 <= inc <= 2):
                    l2_iii_ok = False
                if inc == 2:
                    saw_even_inc2 = True
            steps_checked += 1

    check(
        "Lemma 1 (both T and O forms) via forward scan",
        l1_ok,
        f"{steps_checked} steps incl. starts up to 2^80-1",
    )
    check(
        "Lemma 2(i) exact 0 <= 3d(x) <= G(x) and 2^G(x) <= (x+1)^3 + horizon invariance",
        l2_i_ok and horizon_stable,
        f"{steps_checked} steps",
    )
    check(
        "Lemma 2(ii)-(iii) verified against forward-horizon G(x) + sharpness",
        l2_ii_ok and l2_iii_ok and saw_odd_inc5 and saw_even_inc2 and saw_nonpd_inc0,
        f"inc5={saw_odd_inc5}, inc2={saw_even_inc2}, nonpd0={saw_nonpd_inc0}",
    )

    # 2. Exact boundary cases: N=0, N=1, m=1 (W -> 1+), periodic 1-cycle
    boundary_ok = True
    min_boundary_slack = 1e18
    boundary_count = 0

    near_one_Ws = [
        Fraction(10**9 + 1, 10**9),
        Fraction(101, 100),
        Fraction(5, 4),
        Fraction(3, 2),
        Fraction(3, 2) + Fraction(1, 10**6),
        Fraction(9, 4),
        Fraction(9, 4) + Fraction(1, 10**6),
        Fraction(27, 8),
        Fraction(8, 1),
    ]

    for W in near_one_Ws:
        res = eval_clause_a_exact([], [], [], W, [Fraction(1, 1)], W)
        boundary_count += 1
        min_boundary_slack = min(min_boundary_slack, res["slack1"])
        if not (res["ineq1_strict"] and res["ineq2_ok"]):
            boundary_ok = False

    for W in near_one_Ws:
        for z in (1, 3, 5, 7, 15, 27, 31):
            g, _ = G_forward_exact(z)
            d = d_val(z)
            pd = g == 3 * d
            if z >= 3 and W < z:
                res = eval_clause_a_exact([z], [d], [pd], W, [Fraction(1, 1)], W)
                boundary_count += 1
                min_boundary_slack = min(min_boundary_slack, res["slack1"])
                if not (res["ineq1_strict"] and res["ineq2_ok"]):
                    boundary_ok = False
            res = eval_clause_a_exact([z], [d], [pd], W, [Fraction(z, 1)], W * z)
            boundary_count += 1
            min_boundary_slack = min(min_boundary_slack, res["slack1"])
            if not (res["ineq1_strict"] and res["ineq2_ok"]):
                boundary_ok = False

    g1, _ = G_forward_exact(1)
    if g1 != 3 or d_val(1) != 1:
        boundary_ok = False
    for N in (0, 1, 2, 5, 20, 50):
        for W in (Fraction(10**9 + 1, 10**9), Fraction(3, 2), Fraction(8, 1)):
            res_in = eval_clause_a_exact(
                [1] * N, [1] * N, [True] * N, W, [Fraction(1, 1)], W
            )
            res_out = eval_clause_a_exact(
                [1] * N, [1] * N, [True] * N, W, [Fraction(2, 1)], 2 * W
            )
            boundary_count += 2
            min_boundary_slack = min(min_boundary_slack, res_in["slack1"], res_out["slack1"])
            if not (
                res_in["ineq1_strict"]
                and res_in["ineq2_ok"]
                and res_in["step3_ok"]
                and res_in["step4_ok"]
                and res_out["ineq1_strict"]
                and res_out["ineq2_ok"]
            ):
                boundary_ok = False

    check(
        "Exact boundary cases (N=0,1, m=1 W->1+, 1-cycle) with strict rational inequality",
        boundary_ok,
        f"{boundary_count} cases, min_slack={min_boundary_slack:.9f}",
    )

    # 3. Adversarial tight-X & Steps 1, 3, 4 stress test across 11 widths
    preimage_starts = []
    for r in (5, 7, 9, 11, 13, 15):
        cur = (1 << r) - 1
        for _ in range(6):
            found = None
            for e in (2, 3, 4):
                num = (cur << e) - 1
                if num % 3 == 0:
                    cand = num // 3
                    if (cand & 1) == 1 and O_step(cand)[1] == cur:
                        found = cand
                        break
            if found is None:
                break
            cur = found
            preimage_starts.append(cur)

    adv_starts = (
        list(range(3, 401, 2))
        + preimage_starts
        + [(1 << k) - 1 for k in (6, 8, 12, 16, 24, 40, 60)]
    )

    adv_Ws = [
        Fraction(101, 100),
        Fraction(5, 4),
        Fraction(3, 2),
        Fraction(3, 2) + Fraction(1, 10**5),
        Fraction(141421356, 10**8),
        Fraction(2, 1),
        Fraction(9, 4),
        Fraction(27182818, 10**7),
        Fraction(31415926, 10**7),
        Fraction(8, 1),
        Fraction(100, 1),
    ]

    adv_ok = True
    step1_all_ok = True
    step3_all_ok = True
    step4_all_ok = True
    step4_zero_margin_hits = 0
    adv_cases = 0
    u_lt_v_cases = 0
    min_adv_slack = 1e18
    min_adv_witness = None
    min_ultv_slack = 1e18
    min_ultv_witness = None

    for z0 in adv_starts:
        max_odd_steps = 35 if z0 < (1 << 30) else 14
        zs = [z0]
        cur = z0
        for _ in range(max_odd_steps - 1):
            _, cur = O_step(cur)
            zs.append(cur)
        ds = [d_val(z) for z in zs]
        pds = [G_forward_exact(z)[0] == 3 * d for z, d in zip(zs, ds)]

        for W in adv_Ws:
            m = exact_m(W)
            slices = [(0, min(len(zs), m)), (0, min(len(zs), m + 1)), (0, len(zs))]
            if len(zs) >= 8:
                slices.append((2, min(len(zs), 2 + m + 4)))
            for a, b in slices:
                sub_z = zs[a:b]
                sub_d = ds[a:b]
                sub_pd = pds[a:b]
                if not sub_z:
                    continue
                Ls, X = make_greedy_band_system(sub_z, W)
                L_single = Fraction(min(sub_z), 1)
                for band_Ls, band_X in ((Ls, X), ([L_single], W * L_single)):
                    res = eval_clause_a_exact(sub_z, sub_d, sub_pd, W, band_Ls, band_X)
                    adv_cases += 1
                    if not res["step1_ok"]:
                        step1_all_ok = False
                    if not res["step3_ok"]:
                        step3_all_ok = False
                    if not res["step4_ok"]:
                        step4_all_ok = False
                    if res["step4_margin"] == 0:
                        step4_zero_margin_hits += 1
                    if not (res["ineq1_strict"] and res["ineq2_ok"]):
                        adv_ok = False
                    info = (z0, str(W), m, a, b, res["d_in"], res["d_out"], res["k_m"], round(res["slack1"], 6))
                    if res["slack1"] < min_adv_slack:
                        min_adv_slack = res["slack1"]
                        min_adv_witness = info
                    if res["u_lt_v"]:
                        u_lt_v_cases += 1
                        if res["slack1"] < min_ultv_slack:
                            min_ultv_slack = res["slack1"]
                            min_ultv_witness = info

    check(
        "Adversarial tight-X stretches & Steps 1,3,4 across 11 widths (incl. m=1, huge starts)",
        adv_ok and step1_all_ok and step3_all_ok and step4_all_ok,
        f"{adv_cases} exact cases ({u_lt_v_cases} with u<v), step4_equality_hits={step4_zero_margin_hits}, "
        f"min_slack_all={min_adv_slack:.6f} at {min_adv_witness}, "
        f"min_slack_u<v={min_ultv_slack:.6f} at {min_ultv_witness}",
    )

    # 4. Negative / falsification boundary probes (confirming our checks can fail)
    W_p = Fraction(5, 4)
    L1_p = Fraction(59, 10)
    L2_p = Fraction(145, 100) * W_p * L1_p
    z_p, oz_p = 7, O_step(7)[1]
    check(
        "Negative probe A: relaxing gap 2 W L_j to 1.45 W L_j breaks Step 1 (7 -> 11 jumps bands)",
        (L2_p < 2 * W_p * L1_p) and (oz_p == 11) and (L1_p <= z_p < W_p * L1_p) and (L2_p <= oz_p < W_p * L2_p) and (oz_p > z_p),
        f"band0=[{float(L1_p):.3f},{float(W_p*L1_p):.3f}), band1=[{float(L2_p):.3f},{float(W_p*L2_p):.3f})",
    )

    z_cur = 63
    run6 = [z_cur]
    for _ in range(5):
        _, z_cur = O_step(z_cur)
        run6.append(z_cur)
    check(
        "Negative probe B: replacing m=6 by m'=5 at W=8 breaks Step 4 (63..485 fits in [63,504))",
        d_val(run6[0]) == 6 and all(63 <= val < 8 * 63 for val in run6) and run6[-1] == 485,
        f"run={run6}, ratio={run6[-1]/run6[0]:.4f} < 8",
    )

    A_bad = 9 - 5 * 1
    bad_ok, _, bad_slack = check_int_le_3log2(A_bad, Fraction(10**9 + 1, 10**9))
    check(
        "Negative probe C: weakening 5m-6 to 5m-9 fails N=0 at W=X=1+10^-9",
        not bad_ok,
        f"A={A_bad}, slack={bad_slack:.6f} < 0",
    )

    res_d = eval_clause_a_exact([1] * 100, [1] * 100, [True] * 100, Fraction(2, 1), [Fraction(1, 1)], Fraction(2, 1))
    check(
        "Negative probe D: without H1, 1-cycle achieves D_0=0 for N=100 at X=2 (K_m=N unbounded)",
        res_d["d_in"] == 0 and res_d["d_out"] == 0 and res_d["k_m"] == 100 and res_d["ineq1_strict"],
        "clause (a) holds via K_m=100 while H1 fails",
    )

    print(f"\nSUMMARY: {len(failures)} failures")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(run_all())
```

Rerun command (from the reviewer's scratch folder):

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 python3 -O independent_check.py
```

Observed output (exit code `0`):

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
