---
name: theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/report
title: "Independent Refutation-First Review Report — L13739"
desc: |
  Refutation-charge whole-claim review of L13739 frozen 2026-12-09T07:01:31Z,
  by a fresh-context non-author reviewer (Gemini 4 Neon (XHigh)). Attacks:
  Step 2 varying-K'/Delta' conditioning, fixed-g thresholds, disjoint T-orbit
  and fixed-half MITM r=2,4,6 verification on (65,41), wrap-parity edge cases,
  and zero-flint atanh CF certification up to K=12276. Discloses F1-F4 (all
  non-blocking). Verdict: refutation-failed.
tags: []
sources: []
created: 2026-12-09T08:12:35Z
updated: 2026-12-09T08:12:35Z
---

# Independent Refutation-First Review Report — L13739

***

**Verdict:** **refutation-failed**

## Subject

- **Claim:** `L13739` (`wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction`)
- **Reviewer role and model:** Independent blind refutation-first reviewer (`gemini-4-neon-xhigh`), distinct from author and grader, operating from a fresh isolated context.
- **Frozen subject paths and freeze time (UTC):** Frozen `2026-12-09T07:01:31Z`, examined `2026-12-09`:
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index.md`
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_proof.md`
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/_index.md`
  - `wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/main.py`
- **Scope and convention:** Whole-claim review of Clauses `(a1)`, `(a2)`, `(b1)`, and `(b2)` under convention `[map: shortcut T]`, where $T(x) = x/2$ for even numerator and $T(x) = (3x + 1)/2$ for odd numerator on positive rationals with odd denominator (extended via nonzero odd conductor $\Delta = 2^n - 3^K$ and $D = |\Delta|$ to negative conductors in Clause `(b1)`).
- **Independent computational leg:** `independent_check.py` (stdlib exact `int` and `Fraction` arithmetic only; zero imports from the subject's code, zero `flint` or floating-point arithmetic; reproduced verbatim at the end of this report).
- **Rerun instructions:**

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 \
  uv run --no-sync \
  python -O wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/independent_check.py
```

(When filed inside the repository verification directory, run with `python -O independent_check.py` using Python 3.10+ standard library only; no repository packages are required.)

## Independence

- **Separation from authorship:** Fresh isolated context with zero prior conversation history, no author working notes, no private plans or advocacy, and no access to sibling review verdicts or scratch directories outside the commissioned review folder.
- **Allowed and actually read material:**
  - Assignment packet (`assignment.md`, `contract.md`, `independence.md`) and `docs/verification.md`.
  - Frozen subject copy under `subject/` (`_index.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`).
  - Read-only corpus cards explicitly cited in `subject/_index.md` (`wiki/theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index.md`, `wiki/theory/g0_cycles/L116_sdw_ceiling_anatomy/_index.md`, `wiki/theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index.md`, `wiki/theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index.md`, `wiki/theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index.md`, `wiki/theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index.md`, and lines 1–120 of `wiki/theory/g0_cycles/_index.md`), read solely to confirm the corpus definition of condition `(V2)` and verify that none of those cards are load-bearing premises of `L13739`.
  - Reproducibility run of the verbatim evidence command from `subject/_index.md` lines 234–237 (default and `--quick` modes, both exiting 0 in 0.49s and 0.36s).
- **Frozen subject integrity:** No file inside the repository checkout or `subject/` was edited; all read bytes of the frozen subject remained unchanged.
- **Disclosure of extraction-cut deviation (Finding F1, for grader materiality ruling):** The supplied `subject/_index.md` is the unstripped card file rather than a cut `statement.md`; it retains `status: proved` (line 74), `tier: 0` (line 75), `## Standing` (lines 219–227), and `## Roadmap` (lines 242–249), which `docs/verification.md` ("Independence and the assignment", item 3) excludes from the reviewer's subject cut. Those lines record only that the card is author-recorded at tier 0 with no prior review record or Lean declaration; they contain no prior verdicts, sibling reviews, or mathematical hints. No other excluded communication or search exposure occurred.

---

## (a) Restatement

Under the shortcut map $T(x) = x/2$ (even numerator) and $T(x) = (3x + 1)/2$ (odd numerator) on positive rationals with odd denominator, put $\theta := \log_2 3$. For any binary word $w = (w_0, \dots, w_{n - 1}) \in \{0, 1\}^n$ with $n \ge 1$ and odd-step weight $K := \sum_{j = 0}^{n - 1} w_j \ge 1$ such that $\Delta := 2^n - 3^K \ne 0$, set $D := |\Delta|$ (necessarily odd and coprime to $3$), $\rho(w) := \sum_{j : w_j = 1} 3^{K - 1 - o_j} 2^j$ where $o_j := \#\{i < j : w_i = 1\}$, reduced cycle denominator $q(w) := D / \gcd(D, \rho(w))$, shortcut states $x_s := \rho(\sigma^s w) / \Delta$ for $0 \le s < n$ (with $\sigma$ the left cyclic shift), cleared integer numerators $X_s := q(w) x_s \in \mathbb{Z}$ forming $X = (X_0, \dots, X_{n - 1}) \in \mathbb{Z}^n$, the length-$K$ odd-position subvector $X_{\mathrm{odd}} = (X_s)_{w_s = 1} \in \mathbb{Z}^K$, and extrema $x_{\min}(w) := \min_{0 \le s < n} x_s$, $H(w) := \max_{0 \le s < n} x_s$, and $H_{\mathrm{odd}}(w) := \max_{w_s = 1} x_s$. Condition `(V2)` at a positive rational cycle point $x$ means $x + 1 \ge 2^{v_2(x + 1)}$.

The claim asserts four clauses:

1. **Clause `(a1)` (Unbounded-period bounded-support dual-vector obstruction for fixed $g \ge 1$):** For every fixed integer $g \ge 1$, there exists a threshold $k_0(g)$ such that for every upper continued-fraction convergent $p/k > \theta$ of $\theta = \log_2 3$ with $k \ge k_0(g)$, setting $n = g p$, $K = g k$ (so $\gcd(n, K) = g$), $\eta = n - K \theta = g(p - k \theta) > 0$, and $D = 2^n - 3^K > 0$, there exists a primitive length-$n$, weight-$K$ binary word $w$ whose positive rational $T$-cycle satisfies:
   - condition `(V2)` at every cycle point,
   - $x_{\min}(w) > [3(2^\eta - 1)]^{-1}$ (which tends to $+\infty$ as $k \to \infty$ for fixed $g$),
   - $q(w) \ge \sqrt{D}$,
   - $\log_2 H(w) \ge \log_2 H_{\mathrm{odd}}(w) \ge (9/100) n$, and
   - for EVERY nonempty signed vector $c \in \{-1, 0, 1\}^n$ with $1 \le |\operatorname{supp}(c)| \le 6$, $c \cdot X \ne 0$ and $v_2(c \cdot X) < \lceil 160 \log_2(2 n) \rceil$; in particular, the same nonvanishing and valuation bound hold for every $c \in \{-1, 0, 1\}^K$ with $1 \le |\operatorname{supp}(c)| \le 6$ acting on $X_{\mathrm{odd}}$, with $2^{v_2} < |\operatorname{supp}(c)| H_{\mathrm{odd}}(w) \le |\operatorname{supp}(c)| H(w)$.
2. **Clause `(a2)` (Explicit `(65, 41)` 4-run `(V2)` witness):** On the primitive 4-run `(V2)` word $w = 1^6 0 1^9 0 1^{13} 0 1^{13} 0^{21}$ ($n = 65$, $K = 41$, $\eta = 65 - 41 \theta < 0.15091$), one has $q(w) = D = 420491770248316829$, $H(w) = 83557442191951727649882112 / 420491770248316829 > 198{,}000{,}000$, and $H_{\mathrm{odd}}(w) = 55704961321137228350482465 / 420491770248316829 > 132{,}000{,}000$. Over all $c \in \{-1, 0, 1\}^{41}$ with $|\operatorname{supp}(c)| = r \in \{2, 4, 6\}$, every dot product $c \cdot X_{\mathrm{odd}}$ is nonzero and the exact maximum of $v_2(c \cdot X_{\mathrm{odd}})$ is $24$ ($r = 2$), $26$ ($r = 4$), and $29$ ($r = 6$), satisfying $2^{24} < 2 H_{\mathrm{odd}}(w) < 2 H(w)$, $2^{26} < 4 H_{\mathrm{odd}}(w) < 4 H(w)$, and $2^{29} < 6 H_{\mathrm{odd}}(w) < 6 H(w)$, while all odd support sizes $r \in \{1, 3, 5\}$ give $v_2(c \cdot X_{\mathrm{odd}}) = 0$ identically (hence also nonzero).
3. **Clause `(b1)` (Wrap-parity slab congruence and witnesses):** For any binary word $w$ of length $n \ge 1$ and weight $K \ge 1$ beginning with $1$ (odd positions $0 = E_0 < E_1 < \dots < E_{K - 1} < n$) and odd nonzero conductor $D = |2^n - 3^K|$, let $v_i := 2^{E_i} 3^{-i} \bmod D$ ($0 \le i < K$). For every $t \in \mathbb{Z}$, let $u_i(t) := (t v_i) \bmod D \in \{0, \dots, D - 1\}$, let $s_i(t) \in [-(D - 1)/2, (D - 1)/2]$ be the unique centered residue of $t v_i \bmod D$, and put $S(t) := D^{-1} \sum_{i = 0}^{K - 1} s_i(t)$, $W(t) := \#\{i : u_i(t) > (D - 1)/2\}$, and $B(t) := \sum_{i = 0}^{K - 1} (u_i(t) \bmod 2)$. Then
   $$D S(t) \equiv t\, 3^{1 - K} \rho(w) \pmod D \qquad\text{and}\qquad D S(t) \equiv W(t) + B(t) \pmod 2.$$
   Consequently, whenever $|S(t)| < 1$, one has $S(t) \ne 0 \iff q(w) \nmid t$. Oddness of $W(t) + B(t)$ is strictly stronger than $S(t) \ne 0$: on the primitive `(V2)` cycle through $23/5$ (`11010`, $D = q = 5$), $t = 1$ yields centered residues $(1, -1, 2)$ with nonzero even numerator $D S(1) = 2$ and $W(1) + B(1) = 2$; on the $3x - 1$ integer cycle through $17$ (`11110111000`, $D = 139$, $q = 1$), exactly $74$ of the $138$ multipliers $1 \le t \le 138$ satisfy $|S(t)| < 1$, and all $74$ have $S(t) = 0$.
4. **Clause `(b2)` (Best-approximation multi-cut obstruction):** Every upper convergent or upper semiconvergent $(n, K)$ of $\theta = \log_2 3$ (which in particular satisfies $\gcd(n, K) = 1$ and $0 < n - K \theta < 1$) admits no partition $n = \sum_{j = 1}^h n_j$, $K = \sum_{j = 1}^h K_j$ with $h \ge 2$, $n_j \in \mathbb{Z}_{\ge 1}$, $K_j \in \mathbb{Z}_{\ge 0}$, and $2^{n_j} > 3^{K_j}$ for all $j$. In particular, no binary word of length $n$ and weight $K$ in any such cell—including $(27, 17)$, $(46, 29)$, $(65, 41)$, $\mathrm{semi}(7 + 18) = (19457, 12276)$, and $\mathrm{semi}(21 + 1) = (114208327604, 72057431991)$—admits a partition into $h \ge 2$ positive-conductor blocks.

---

## (b) Checklist Verdicts

### Canonical Failure Modes

1. **"almost all" quietly upgraded to "all":** **pass (not triggered).** Clause `(a1)` uses a finite probability space strictly for existence ($\Pr(\mathcal{G} \setminus \bigcup E) > 0$), never upgrading a probabilistic bound to a universal claim over all words.
2. **induction that presupposes termination:** **pass (not triggered).** Step 2 uses finite induction over $0 \le t < M$ for fixed $M \ge 1$; Step 4.2 terminates in $r \le 7$ odd steps because $w_i = 0$ for all $i \equiv 0 \pmod 8$ (including $0$), which is proved rather than presupposed.
3. **probabilistic or averaging heuristics presented as proofs:** **pass (not triggered).** Step 3 is an exact deterministic inequality on the finite product space $\{0, 1\}^F$ using exact conditioning on $F \setminus I$, an exact union bound $< (512 n^6)^{-1} < (n + 1)^{-2}$, and an exact binomial-mode proof $\Pr(Y = k) \ge (N + 1)^{-1}$.
4. **circular use of a statement equivalent to the claim:** **pass (not triggered).** All four clauses are proved from elementary arithmetic and continued fractions with zero external claim dependencies.
5. **exceptional sets dropped from density arguments:** **inapplicable (not triggered).** No density argument is made.
6. **finite verification cited as more than base-case coverage:** **pass (not triggered).** `subject/evidence/_index.md` lines 65–68 explicitly state that `evidence/main.py` checks only explicit constants and finite witnesses while the asymptotic existence in `(a1)` rests on `_proof.md`. Clauses `(a2)` and the concrete witnesses in `(b1)` are finite claims completely covered by exhaustive verification.
7. **convergence of a relaxed or averaged system standing in for the actual objects:** **inapplicable (not triggered).** All constructed objects in `(a1)` and `(a2)` are exact finite periodic rational orbits of $T$; `What it does not give` explicitly disclaims integer orbits ($q = 1$).
8. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:** **pass (not triggered).** Step 2 works strictly in $\mathbb{Z}_{(2)}$ on exact rational periodic points $x_t = \rho(\sigma^t w) / (2^n - 3^{K'})$ satisfying the exact algebraic relation $2 x_{t + 1} = 3^{w_t} x_t + w_t$; no 2-adic shift property is transported to integer orbits, and the constructed cycles explicitly have $q(w) \ge \sqrt{D} > 1$.

### Named Patterns

1. **Model-class transport instead of entailment:** **pass (not triggered).** Clause `(b1)` compares `W(t) + B(t)` odd versus `S(t) != 0` by exact logical implication ($D S(t) \equiv W(t) + B(t) \pmod 2$) and an explicit separating model (`23/5` at $t = 1$).
2. **Uniformity over an infinite family asserted from finitely many instances:** **pass (not triggered).** Clause `(a1)` explicitly fixes $g \ge 1$ first and takes sufficiently large upper convergents $p/k$ (allowing $k_0(g)$ to depend on $g$), while proving the absolute constants $9/100$ and $160$ analytically. Clause `(b2)` is proved universally for all upper convergents and upper semiconvergents.
3. **Extremal claims are audited in the claim's own units:** **pass (not triggered).** Clause `(a2)`'s exact maxima $v_2 = 24, 26, 29$ and exact heights $H(w), H_{\mathrm{odd}}(w)$ were audited directly in exact integer $v_2(c \cdot X_{\mathrm{odd}})$ and exact rational `Fraction` units, with explicit attaining vectors verified. Clause `(b2)`'s one-sided approximation Claim was audited directly in exact rational brackets for $n' - K' \theta$.
4. **Consequence sentences are claim surfaces:** **pass** (with non-blocking notation slip noted in Finding **F2**). Every consequence sentence in `(a1)`, `(a2)`, `(b1)`, and `(b2)` was audited individually and holds mathematically: $x_{\min} \to \infty$ as $k \to \infty$; $2^{v_2} < |\operatorname{supp}(c)| H_{\mathrm{odd}} \le |\operatorname{supp}(c)| H$ for both $c \cdot X$ and $c \cdot X_{\mathrm{odd}}$; odd $r \in \{1, 3, 5\}$ give $v_2(c \cdot X_{\mathrm{odd}}) = 0$ identically; $|S(t)| < 1 \implies (S(t) \ne 0 \iff q \nmid t)$; oddness of $W(t) + B(t)$ strictly stronger than $S(t) \ne 0$; and block-partition impossibility on all five named cells.
5. **Carry hypotheses actually used by a quantified argument:** **pass** (with non-blocking inline-definition omission noted in Finding **F2**). Every quantified hypothesis used in `(a1)` (fixed $g \ge 1$, sufficiently large upper convergent), `(b1)` ($w$ beginning with $1$, $n, K \ge 1$, odd nonzero $D$, $|S(t)| < 1$), and `(b2)` (upper convergent/semiconvergent, $h \ge 2$, $n_j \ge 1$, $K_j \ge 0$, $2^{n_j} > 3^{K_j}$) is carried explicitly.
6. **A composition inherits its unproved premises:** **inapplicable (pass — zero external premises).** `depends_on: []`; no external claim card is consumed in the statement or proof.
7. **Reproducibility notes are claims:** **pass (not triggered).** Rerunning the verbatim command in `subject/_index.md` lines 234–237 and `subject/evidence/_index.md` lines 25–28 passed all 7 checks with exit code 0 in 0.49s (default) and 0.36s (`--quick`), matching the documented `< 2s` runtime and coverage description.
8. **Verifier quotations are claims:** **inapplicable.** No prior verifier ruling is quoted on the card (and verifying card standing text belongs to the non-blind grader/integrator).
9. **Verdict words spelled in full:** **pass.** Spelled **refutation-failed** in full throughout.
10. **Certified-bracket functions fail loudly:** **pass** (with non-blocking defensive-guard remark in Finding **F4**). In `subject/evidence/main.py`, `flint.arb` integer extractions use `.unique_fmpz()` (which raises `ValueError` on straddling balls) and inequalities use `bool(arb_a < arb_b)` (which returns `False` on overlapping balls, failing `chk.check`).
11. **A harness leg with no failing input is decoration:** **pass (not triggered).** Every one of the 7 `chk.check` legs in `subject/evidence/main.py` has concrete failing inputs: Leg 1 fails if $9/10$ is weakened to $19/20$ or support bound raised to $8$; Leg 2 fails if $K_1$ ratio $3/4$ is shifted to $4/5$ or $1/2$ or $n_0 = 10000$; Leg 3 fails on non-`(V2)` words such as $1^{41} 0^{24}$ or periodic words; Leg 4 fails on periodic words (zero difference at $r = 2$) or words exceeding $(24, 26, 29)$; Leg 5 fails on a shifted start $37/5$; Leg 6 fails on any non-integral cycle ($q > 1$); Leg 7 fails immediately if any non-semiconvergent positive cell such as $(7, 4)$ or $(10, 6)$ is tested in the DP.
12. **A gate that reads caches instead of re-running is defective:** **pass (not triggered).** `subject/evidence/main.py` reads zero cached summaries or external artifact files; all 7 checks recompute from inline definitions.

### Neighboring Disciplines

- **Correlated samples before statistical inference (`approach_vetting`):** Inapplicable; Step 3 is an exact deterministic inequality over a product measure, not empirical sampling or statistical inference.
- **Evidence contract (`anatomy#evidence`):** Checked; `evidence/main.py` runs deterministically with exact integer and 120-digit `flint.arb` arithmetic in `< 0.5s`, and `evidence/_index.md` accurately separates finite machine checks from the asymptotic proof in `_proof.md`.

---

## (c) Weakest Steps (Re-derived Independently)

### 1. Clause `(a1)` Step 2: Unique forbidden length-$M$ prefix under varying weight $K'$ and varying denominator $\Delta'$

This is the subtlest step in the proof because Step 3 samples the free bits in $F$ independently *before* conditioning on the exact weight event $\mathcal{G} = \{Y_1 = k_1, Y_2 = K_2\}$. Thus, when conditioning on $F \setminus I$ and varying the free bits inside $I \cap F$, both the word's total weight $K'$ and its conductor $\Delta' = 2^n - 3^{K'}$ change across assignments.

Re-derivation from scratch:

- For *every* binary word $w \in \{0, 1\}^n$ ($n \ge 1$) of arbitrary weight $K' \in \{0, \dots, n\}$, $2^n$ is even and $3^{K'}$ is odd, so $\Delta' = 2^n - 3^{K'}$ is always odd and nonzero. Hence every state $x_t(w) = \rho(\sigma^t w) / \Delta'$ belongs to $\mathbb{Z}_{(2)}$.
- Comparing $\rho(\sigma^t w)$ and $\rho(\sigma^{t + 1} w)$ directly from the sum definition gives $\rho(\sigma^t w) = 2 \rho(\sigma^{t + 1} w)$ when $w_t = 0$ and $2 \rho(\sigma^{t + 1} w) = 3 \rho(\sigma^t w) + (2^n - 3^{K'})$ when $w_t = 1$. Dividing by $\Delta'$ yields
  $$2 x_{t + 1}(w) = 3^{w_t} x_t(w) + w_t \qquad (t \in \mathbb{Z}/n\mathbb{Z}),$$
  which is **completely independent of $K'$ and $\Delta'$**.
- Fix $S \subseteq \mathbb{Z}/n\mathbb{Z}$ with $1 \le |S| \le 6$, $c \in \{-1, 1\}^S$, and $\sigma \in \{0, 1\}$. The $|S|$ clockwise gaps around $\mathbb{Z}/n\mathbb{Z}$ sum to $n$, so the largest gap is at least $\lceil n / |S| \rceil \ge \lceil n / 6 \rceil \ge M$ (for $n \ge 16000$, where $M = \lceil 160 \log_2(2n) \rceil \le \lceil n/6 \rceil$). Choosing $j \in S$ at the start of a maximum gap makes $I := \{j, j + 1, \dots, j + M - 1\} \pmod n$ disjoint from $S \setminus \{j\}$ (and of size $M < n$).
- For every $i \in S \setminus \{j\}$, writing $i \equiv j - d_i \pmod n$ with $1 \le d_i \le n - M$, the forward arc $\{j - d_i, \dots, j - 1\} \pmod n$ is strictly disjoint from $I$. Iterating the weight-independent step relation $d_i$ times along that arc gives $x_j = (3^{a_i} x_i + r_i) / 2^{d_i}$, hence $x_i = (2^{d_i} / 3^{a_i}) x_j - r_i / 3^{a_i}$, where $a_i, r_i \in \mathbb{Z}_{\ge 0}$ depend **only** on the bits outside $I$ (pinned on $Z \cup \{1, 2\}$ for fixed $\sigma$, and conditioned on $F \setminus I$).
- Summing gives $\sum_{i \in S} c_i x_i = U x_j + V$ with $U, V \in \mathbb{Z}_{(2)}$ completely fixed by $S, c, \sigma$ and $F \setminus I$, and $U \equiv c_j \equiv 1 \pmod{2 \mathbb{Z}_{(2)}}$ (since every $d_i \ge 1$). Therefore $U$ is invertible modulo $2^M \mathbb{Z}_{(2)}$, and the bad event $U x_j + V \equiv 0 \pmod{2^M \mathbb{Z}_{(2)}}$ pins a single residue class $\alpha_0 := -U^{-1} V \pmod{2^M \mathbb{Z}_{(2)}}$ independent of the bits in $I \cap F$.
- Finally, any completion $w^{(\sigma)}$ on $I \cap F$ satisfying $x_j(w^{(\sigma)}) \equiv \alpha_0 \pmod{2^M \mathbb{Z}_{(2)}}$ has $w_j \equiv x_j \equiv \alpha_0 \pmod{2 \mathbb{Z}_{(2)}}$ uniquely fixed, which in turn fixes $x_{j + 1} = (3^{w_j} x_j + w_j)/2 \pmod{2^{M - 1} \mathbb{Z}_{(2)}}$, and by induction uniquely fixes the entire length-$M$ prefix $(w_j, \dots, w_{j + M - 1})$ (again regardless of $K'$ and $\Delta'$). Hence at most one assignment to $I \cap F$ realizes $E(S, c, \sigma)$.

### 2. Clause `(a1)` Steps 3 & 4.4: Binomial-mode conditioning vs. union bound and adjacent-swap denominator floor

Re-derivation from scratch:

- Any cyclic interval $I$ of length $M \le n$ decomposes into at most two contiguous intervals of lengths $L_1, L_2$ with $L_1 + L_2 = M$; each contains at most $\lceil L_r / 8 \rceil \le L_r / 8 + 7/8$ multiples of $8$, so $|I \cap Z| \le M/8 + 7/4 < M/8 + 2$. Removing at most $\{1, 2\}$ yields $|I \cap F| \ge (7/8) M - 4 \ge M/2$ for all $M \ge 11$ (here $M \ge 160$).
- For $Y \sim \mathrm{Bin}(N, k/N)$ with integer $0 < k < N$, $\Pr(Y = j + 1)/\Pr(Y = j) = (N - j)k / [(j + 1)(N - k)]$, whose numerator minus denominator is $(k - j - 1) N + k$. This is strictly positive for $0 \le j \le k - 1$ and strictly negative for $k \le j \le N - 1$, proving $j = k$ is the unique mode and $\Pr(Y = k) \ge (N + 1)^{-1}$. By independence of $F_1$ and $F_2$, $\Pr(\mathcal{G}) \ge [(|F_1| + 1)(|F_2| + 1)]^{-1} > (n + 1)^{-2}$.
- Meanwhile, counting pairs $(S, \pm c, \sigma)$ gives at most $2 \sum_{r = 1}^6 2^{r - 1} \binom{n}{r} \le (286/45) n^6 < 8 n^6$ distinct bad events. Since $8 \cdot 9^{20} = 97261323672455430408 < 10^{20}$ gives $(9/10)^{20} < 2^{-3}$ and $M/2 \ge 80 \log_2(2n)$, each event has probability $\le (9/10)^{M/2} < (2n)^{-12}$, so the union has probability $< 8 n^6 (2n)^{-12} = (512 n^6)^{-1} < (n + 1)^{-2} < \Pr(\mathcal{G})$. Thus some assignment in $\mathcal{G}$ avoids every bad event for *both* $w^{(0)}$ and $w^{(1)}$.
- Because $w_0 = 0$ and $(w^{(0)}_1, w^{(0)}_2) = (0, 1)$, $(w^{(1)}_1, w^{(1)}_2) = (1, 0)$ while all bits $j \ge 3$ agree, the single `1` in $\{1, 2\}$ has prefix weight $o = 0$ in both words and every `1` at $j \ge 3$ has identical prefix weight $o_j$ in both words. Hence $\rho(w^{(0)}) - \rho(w^{(1)}) = 3^{K - 1}(2^2 - 2^1) = 2 \cdot 3^{K - 1}$. Since $\gcd(D, 6) = 1$, $d_0 := \gcd(D, \rho(w^{(0)}))$ and $d_1 := \gcd(D, \rho(w^{(1)}))$ are coprime divisors of $D$, so $d_0 d_1 \mid D$, giving $q(w^{(0)}) q(w^{(1)}) = D^2 / (d_0 d_1) \ge D$ and $\max(q(w^{(0)}), q(w^{(1)})) \ge \sqrt{D}$.

### 3. Clause `(b2)`: Unimodular-basis best-approximation Claim and exclusion of $h \ge 2$ partitions

Re-derivation from scratch:

- For $\theta = \log_2 3 = [1; 1, 1, 2, 2, 3, \dots]$, $a_1 = 1$, so no strict semiconvergents precede $(p_1, q_1) = (2, 1)$. Thus the complete set of upper convergents and upper semiconvergents is $\{(2, 1)\} \cup \{(p_{2m - 1} + t p_{2m}, q_{2m - 1} + t q_{2m}) : m \ge 1,\ 1 \le t \le a_{2m + 1}\}$.
- Put $\delta_r := p_r - q_r \theta$ ($\delta_{2m - 1} > 0$, $\delta_{2m} < 0$). Since $\delta_{2m + 1} = \delta_{2m - 1} + a_{2m + 1} \delta_{2m} > 0$, every $1 \le t \le a_{2m + 1}$ satisfies $0 < \delta_{2m + 1} \le n - K \theta = \delta_{2m - 1} + t \delta_{2m} < \delta_{2m - 1} \le 2 - \theta < 1$. Also $p_{2m - 1} q_{2m} - q_{2m - 1} p_{2m} = (-1)^{2m} = +1$, so $\{(p_{2m - 1}, q_{2m - 1}), (p_{2m}, q_{2m})\}$ is a unimodular $\mathbb{Z}$-basis of $\mathbb{Z}^2$ and $\gcd(n, K) = 1$.
- For any $(n', K') \in \mathbb{Z}^2$ with $1 \le K' < K$ and $n' - K' \theta > 0$ (vacuous for $(2, 1)$), expand $(n', K') = u(p_{2m - 1}, q_{2m - 1}) + v(p_{2m}, q_{2m})$. If $u \le 0$ and $v \ge 0$ then $n' - K' \theta = u \delta_{2m - 1} + v \delta_{2m} \le 0$; if $u \le 0$ and $v < 0$ then $K' = u q_{2m - 1} + v q_{2m} < 0$. Hence $u \ge 1$. Then $K' < q_{2m - 1} + t q_{2m}$ implies $(v - t) q_{2m} < -(u - 1) q_{2m - 1} \le 0$, so $v \le t - 1$. Therefore $(n' - K' \theta) - (n - K \theta) = (u - 1) \delta_{2m - 1} + (v - t) \delta_{2m} \ge -\delta_{2m} > 0$.
- In any partition $n = \sum_{j = 1}^h n_j$, $K = \sum_{j = 1}^h K_j$ with $h \ge 2$, $n_j \ge 1$, $K_j \ge 0$, and $n_j - K_j \theta > 0$, no block can have $K_j = K$ (else $n_j \le n - 1 < K \theta$, contradicting $2^{n_j} > 3^K$). Every block with $K_j = 0$ has $n_j - K_j \theta = n_j \ge 1 > n - K \theta$, and every block with $1 \le K_j < K$ has $n_j - K_j \theta > n - K \theta$. Summing yields $n - K \theta > h(n - K \theta) \ge 2(n - K \theta)$, contradicting $n - K \theta > 0$.

---

## (d) Strongest Attack

The strongest refutation attacks pursued were:

1. **Varying-$K'$/$\Delta'$ conditioning backdoor in Clause `(a1)` Step 2:** Tried to break the conditional bound $\Pr(E(S, c, \sigma) \mid F \setminus I) \le (9/10)^{M/2}$ by noting that varying bits inside $I \cap F$ changes $K'$ and $\Delta' = 2^n - 3^{K'}$, changing every $x_i(w^{(\sigma)})$ simultaneously. **Why it failed:** Because $2 x_{t + 1} = 3^{w_t} x_t + w_t$ holds in $\mathbb{Z}_{(2)}$ for *every* weight $K' \in \{0, \dots, n\}$ without referencing $K'$ or $\Delta'$, both the reduction $\sum c_i x_i = U x_j + V$ and the prefix recovery from $x_j \bmod 2^M \mathbb{Z}_{(2)}$ are invariant under varying $K'$. Confirmed empirically across 40 adversarial finite trials (`n = 18, M = 6`) where $K'$ varied over multiple values inside $I \cap F$ and at most 1 assignment hit $0 \pmod{2^M \mathbb{Z}_{(2)}}$ every time.
2. **Threshold and quantifier attacks on Clause `(a1)`:** Checked whether $M \le \lceil n / 6 \rceil$ breaks pigeonhole when $6 \nmid n$, whether cyclic wrap-around of $Z = 8 \mathbb{Z} \cap [0, n)$ creates odd runs $> 7$ or makes $|I \cap Z| > M/8 + 2$ (e.g. when $n \equiv 1 \pmod 8$ places $n - 1$ and $0$ cyclically adjacent), whether $n = 16000$ suffices for $2^M < H_{\mathrm{odd}}$, and whether fixed-$g$ uniformity breaks. **Why it failed:** Pigeonhole gives max gap $\ge \lceil n / 6 \rceil$ sharply even when $6 \nmid n$; cyclic wrap-around leaves at most $7$ ones between $\max Z$ and $0$ and at most $M/8 + 7/4 < M/8 + 2$ zeros in $I$; the threshold $k_0(g)$ is properly allowed to depend on $g$ ("For every fixed integer $g \ge 1$ and every sufficiently large upper convergent"); and $2^M < 2^{(9/100) n}$ holds for all $n \ge 30000$ (though line 32's prose parenthetical "further explicit large-$n$ thresholds below" slightly overstates explicitness—logged as non-blocking **F3**).
3. **MITM boundary, `m_cut`, and `(V2)`-at-non-head attacks on Clause `(a2)`:** Tested whether `exact_mitm_r6`'s `i2 < i3` filter or `m_cut = 24` cutoff missed any vanishing sum or higher $v_2$, or whether `(V2)` could fail at non-head states. **Why it failed:** Our structurally disjoint independent leg generated all 65 states by direct `Fraction` iteration of $T$, checked `(V2)` directly at all 65 states, brute-forced $r = 2$ and $r = 4$, and verified $r = 6$ via a fixed-half recursive partition ($L = \{0..20\}, R = \{21..40\}$) using lower cutoff $m_{\mathrm{cut}} = 16$ cross-checked against prime $P = 10^9 + 7$, covering all $\binom{41}{6} 2^6 = 287{,}768{,}832$ signed vectors: zero vanishing sums, exact maxima $(24, 26, 29)$, with explicit attaining vectors verified directly (`r = 2`: `((6, +1), (19, -1))`; `r = 4`: `(15, 16, 28, 29)`; `r = 6`: `((6, +1), (16, +1), (18, -1), (19, -1), (29, +1), (31, -1))`).
4. **Edge-case attacks on Clause `(b1)` (`D = 1`, negative $t$, negative $\Delta$, composite $D$ with $1 < q < D$):** Tested `w = '1'`, `'10'`, `'110'`, `'101'` ($D = 1$), negative and multi-period multipliers $t \in [-2D, 2D]$, and composite $D$ with $1 < q < D$. **Why it failed:** Every congruence and slab equivalence held identically; on `23/5` (`11010`), `(V2)` holds at all 5 points and $t = 1$ gives $(1, -1, 2)$, sum $2$, $W + B = 2$; on `17` (`3x - 1`), `11110111000` has $D = 139, q = 1$, exactly $74/138$ multipliers in $|S(t)| < 1$, all with $S(t) = 0$.
5. **Small-index semiconvergent and pure-zero-block attacks on Clause `(b2)`:** Tested whether $m = 0$ produces extra upper semiconvergents before $(2, 1)$, whether $(2, 1)$ itself splits, whether pure-zero blocks $K_j = 0$ evade the Claim, and whether `flint.arb` CF expansion hid a rounding defect on `semi(21+1)`. **Why it failed:** $a_1 = 1$ rules out any semiconvergent before $(2, 1)$, $(2, 1)$ cannot split, $K_j = 0$ gives $n_j \ge 1 > n - K \theta$, and pure-integer `atanh` rational-interval certification (`> 120` digits, zero `flint`, zero `float`) independently certified $a_0, \dots, a_{25}$, matched all five cells including `(114208327604, 72057431991)`, exhaustively certified the record-minimum Claim across all $1 \le K \le 12276$, and verified that every non-member cell in $1 \le K \le 200$ (all 191 of them) admits an explicit $h = 2$ positive-conductor split.

### Structurally Disjoint Computational Routes

| Component | Subject route (`evidence/main.py`) | Independent route (`independent_check.py`) | Why shared bug class is blocked |
|---|---|---|---|
| $\log_2 3$ & CF `a[0..25]` | 120-digit `flint.arb` ball arithmetic (`arb(3).log()/arb(2).log()`) | Pure stdlib integer `2*atanh(1/3)` & `2*atanh(1/5)` geometric tail brackets $\to$ exact `Fraction` interval $[L_\theta, U_\theta]$ + dual-endpoint Euclidean CF agreement + exact $2^p$ vs $3^q$ checks for $r \le 10$ | Completely independent arithmetic library, series representation, and CF certification primitive; no `flint` or float dependency. |
| `(65, 41)` cycle & `(V2)` | Evaluates $\rho(\sigma^s w)$ 65 times via string rotation; checks `(V2)` at 4 odd-run heads via run lengths | Computes $x_0 = \rho(w)/D$ once and iterates $T$ step-by-step 65 times in exact `Fraction`; checks $x_s + 1 \ge 2^{v_2(x_s + 1)}$ directly at all 65 points | Catches any rotation/indexing mismatch or non-head `(V2)` discrepancy directly via dynamical tracing. |
| `(65, 41)` $r = 6$ search | Ordered `(3, 3)` split $(i_0, i_1, i_2) / (i_3, i_4, i_5)$ with dynamic filter $i_2 < i_3$, mod $2^{24}$ | Fixed disjoint index-half recursive MITM ($L = \{0..20\}, R = \{21..40\}$, sub-splitting $(6,0)$ and $(0,6)$), lower cutoff mod $2^{16}$ + independent prime mod $10^9 + 7$ zero cross-check + exact vector-count check $\binom{41}{6} 2^6$ + explicit witness recovery | Eliminates dynamic $i_2 < i_3$ filter bugs and high-cutoff (`m_cut = 24`) blind spots; prime modulus checks zero sums independently of $2$-adic arithmetic. |
| `(b2)` multi-cut check | Knapsack DP for $h \ge 2$ on 3 cells + $h = 2$ scan on `(19457, 12276)` | Direct exhaustive record-minimum scan of $n - K\theta$ for all $1 \le K \le 12276$ (certifying all $h \ge 2$ up to `(19457, 12276)`) + explicit $h = 2$ split exhibition on all 191 non-(semi)convergent cells in $K \le 200$ | Tests both sides of the claimed boundary directly via the one-sided approximation functional rather than knapsack transitions. |

---

## (e) Dependencies

- **Declared dependencies (`subject/_index.md` line 76):** `depends_on: []`.
- **Actual load-bearing dependencies in `statement:` and `_proof.md`:** **None.** The proof is completely self-contained.
- **Contextual / definitional mentions:**
  - Condition `(V2)` (`subject/_index.md` lines 30, 37, 59) is corpus terminology defined in `L13578` (`tier: 0`, `x + 1 >= 2^{v_2(x + 1)}` at every cycle point) and verified directly by that inequality in `subject/_proof.md` line 208. Under `contract.md` lines 42–45, this purely definitional reference is well-defined without relying on any unproved assertion of `L13578`, so it is not an `(e)` load-bearing citation.
  - `L13570`, `L13577`, `L13578`, `L13715`, `L13628`, and `L526` appear only in contextual narrative (`What it says`, `What it does not give`, `What was on file and what is new`, `Roadmap`) and are not consumed as premises.
- **Dependency audit verdict:** **pass** (zero load-bearing dependencies; no tier-0 or stale premise consumed).

---

## Numbered Findings

- **F1 (Non-blocking — Assignment extraction-cut deviation, for grader materiality ruling):** `subject/_index.md` was supplied as the full raw card file containing `status: proved` (line 74), `tier: 0` (line 75), `## Standing` (lines 219–227), and `## Roadmap` (lines 242–249), rather than a stripped `statement.md` extraction per `docs/verification.md` ("Independence and the assignment", item 3). The included standing text contains no prior review rulings or private advocacy; disclosed transparently for the grader's materiality ruling.
- **F2 (Non-blocking — Minor inline-definition and notation slips in `statement:`):**
  - `subject/_index.md` lines 20, 30, 37, 59 use the left cyclic shift `sigma` and condition `(V2)` without defining them inline in `statement:` (both are unambiguous from `subject/_proof.md` lines 84 and 208 and corpus terminology `L13578`).
  - `subject/_index.md` line 36 (and `## Statement` line 117) writes `2^(v_2(c . X)) < |supp(c)| H_odd(w) <= |supp(c)| H(w)` inside the parenthetical quantifying over `c in {-1, 0, 1}^K` acting on `X_odd` (rather than `c . X_odd`). Because the bound holds for both `c . X` ($c \in \{-1, 0, 1\}^n$) and `c . X_odd` ($c \in \{-1, 0, 1\}^K$), this is purely a notational slip.
- **F3 (Non-blocking — Minor prose overstatement in `_proof.md` line 32):** `subject/_proof.md` line 32 states `Assume n >= 16000 and k >= 400 g (further explicit large-n thresholds below).` Subsequent thresholds (lines 68–69 for $p_1, p_2 \in (1/10, 9/10)$ and line 224 for $\log_2 H_{\mathrm{odd}} \ge (9/100) n$ and $2^M < H_{\mathrm{odd}}$, which requires $n \ge 30000$ since $M(16000) = 2395 > 1440 = 0.09 \cdot 16000$) are stated asymptotically ("for all sufficiently large $k$") rather than numerically. The theorem statement itself is asymptotic ("for every sufficiently large upper convergent"), so the mathematical proof is unaffected.
- **F4 (Non-blocking — Minor defensive-guard observation in `evidence/main.py` lines 70–142):** `exact_mitm_r4` (`m_cut=20`) and `exact_mitm_r6` (`m_cut=24`) do not internally assert `best >= m_cut`, so on a hypothetical input with true $\max v_2 < m_{\mathrm{cut}}$ they would return `best = 0`. On the actual `(65, 41)` witness, the returned maxima are $26 \ge 20$ and $29 \ge 24$ (checked explicitly on line 279), which certifies that the global maxima were captured.

---

## Independent Verification Script and Observed Output

Observed output of `independent_check.py` under `python -O`:

```text
[PASS] Clause (a1): all constants, Step 2 varying-K' lemma (40 trials), and Step 4.4 verified
[PASS] Clause (a2): (65,41) witness verified via T-iteration & fixed-half MITM (max v2 = 24, 26, 29; r=6 vectors covered = 287768832; wit2=((6, 1), (19, -1)), wit4=(15, 16, 28, 29), wit6=((6, 1), (16, 1), (18, -1), (19, -1), (29, 1), (31, -1)))
[PASS] Clause (b1): 23/5 (s=(1,-1,2), sum=2), 17 (74/138 in slab, all 0), D=1 edge cases, and 2 nontrivial 1<q<D words verified
[PASS] Clause (b2): pure-integer CF a[0..25]=[1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2]... certified; all 5 target cells matched; direct record-min exhaustion up to K=12276 found 29 upper (semi)convergents and split all 191 non-members in K<=200
ALL INDEPENDENT CHECKS PASSED in 0.45s
```

File: `independent_check.py`

Rerun command:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 \
  uv run --no-sync \
  python -O wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/independent_check.py
```

```python
#!/usr/bin/env python3
"""Independent first-principles exact-arithmetic verification for L13739.

Uses ONLY Python standard library exact integer and Fraction arithmetic
(zero imports from the subject's code, zero flint/float arithmetic).
"""

from __future__ import annotations

import math
import random
import time
from fractions import Fraction


def assert_true(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f'FAILED: {msg}')


def v2_int(n: int) -> int:
    """Exact 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) is undefined')
    n = abs(n)
    return (n & -n).bit_length() - 1


def atanh_inv_bracket(m: int, terms: int, scale: int) -> tuple[int, int]:
    """Rigorous integer bracket [lo, hi] for scale * (2 * atanh(1/m)), m >= 3.

    2 * atanh(1/m) = sum_{k >= 0} 2 / ((2k + 1) * m^(2k + 1)).
    Tail after `terms` terms is strictly positive and strictly bounded by:
      2 * m^2 / ((2*terms + 1) * (m^2 - 1) * m^(2*terms + 1)).
    """
    assert_true(m >= 3 and terms >= 1, 'valid atanh parameters')
    lo = 0
    hi = 0
    m2 = m * m
    pow_m = m  # m^(2k + 1)
    for k in range(terms):
        denom = (2 * k + 1) * pow_m
        num = 2 * scale
        q, r = divmod(num, denom)
        lo += q
        hi += q + (1 if r else 0)
        pow_m *= m2
    # Add rigorous upper bound for the strictly positive tail
    tail_num = 2 * m2 * scale
    tail_den = (2 * terms + 1) * (m2 - 1) * pow_m
    tail_hi = (tail_num + tail_den - 1) // tail_den
    hi += tail_hi
    return lo, hi


def certified_log2_3_bracket() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rigorous exact Fraction intervals for ln(2) and log_2(3)."""
    scale = 10**160
    # ln(2) = 2 atanh(1/3), ln(3) = ln(2) + 2 atanh(1/5)
    l2_lo, l2_hi = atanh_inv_bracket(3, terms=200, scale=scale)
    l32_lo, l32_hi = atanh_inv_bracket(5, terms=140, scale=scale)
    l3_lo = l2_lo + l32_lo
    l3_hi = l2_hi + l32_hi

    ln2_lo = Fraction(l2_lo, scale)
    ln2_hi = Fraction(l2_hi, scale)
    theta_lo = Fraction(l3_lo, l2_hi)
    theta_hi = Fraction(l3_hi, l2_lo)
    assert_true(theta_lo < theta_hi, 'theta bracket non-empty')
    assert_true(theta_hi - theta_lo < Fraction(1, 10**120), 'theta precision > 120 digits')
    return ln2_lo, ln2_hi, theta_lo, theta_hi


def cf_expansion_rational(x: Fraction, max_terms: int) -> list[int]:
    """Exact Euclidean continued-fraction expansion of a rational number."""
    out: list[int] = []
    num, den = x.numerator, x.denominator
    for _ in range(max_terms):
        if den == 0:
            break
        q, r = divmod(num, den)
        out.append(q)
        num, den = den, r
    return out


def certified_cf(theta_lo: Fraction, theta_hi: Fraction, count: int) -> list[int]:
    """Certify the first `count` partial quotients of theta from exact endpoints."""
    cf_lo = cf_expansion_rational(theta_lo, count + 2)
    cf_hi = cf_expansion_rational(theta_hi, count + 2)
    assert_true(len(cf_lo) >= count and len(cf_hi) >= count, 'enough CF terms')
    for i in range(count):
        if cf_lo[i] != cf_hi[i]:
            raise RuntimeError(
                f'CF enclosure failed to certify a_{i}: {cf_lo[i]} vs {cf_hi[i]}'
            )
    return cf_lo[:count]


def rho_exact(bits: str) -> int:
    """Direct definition rho(w) = sum_{w_j = 1} 3^(K - 1 - o_j) 2^j."""
    k_tot = bits.count('1')
    total = 0
    o_j = 0
    for j, ch in enumerate(bits):
        if ch == '1':
            total += (3 ** (k_tot - 1 - o_j)) * (1 << j)
            o_j += 1
    return total


def shortcut_step(x: Fraction, sign: int = 1) -> tuple[Fraction, str]:
    """One step of T(x) = x/2 (even num) or (3x + sign)/2 (odd num)."""
    assert_true(x.denominator % 2 == 1, 'odd denominator required')
    if x.numerator % 2 == 0:
        return x / 2, '0'
    return (3 * x + sign) / 2, '1'


def check_a1(ln2_lo: Fraction, ln2_hi: Fraction, theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Verify Clause (a1) analytic constants and directly test Step 2 and Step 4.4."""
    # 1. Exact union-bound arithmetic
    assert_true(8 * (9**20) == 97261323672455430408 < 10**20, '8 * 9^20 < 10^20')
    union_sum = sum(Fraction(2 ** (r - 1), math.factorial(r)) for r in range(1, 7))
    assert_true(union_sum == Fraction(143, 45), 'union sum = 143/45')
    assert_true(2 * union_sum == Fraction(286, 45) < 8, '2 * union sum < 8')

    # 2. Free-bit density limits in (1/10, 9/10)
    p1_lim = Fraction(6, 7)
    p2_lo = (16 / theta_hi - 6) / 7
    p2_hi = (16 / theta_lo - 6) / 7
    assert_true(Fraction(1, 10) < p1_lim < Fraction(9, 10), 'p1 in (1/10, 9/10)')
    assert_true(Fraction(1, 10) < p2_lo and p2_hi < Fraction(9, 10), 'p2 in (1/10, 9/10)')

    # 3. Height rate (3/8)*theta - 1/2 > 9/100
    h_rate_lo = Fraction(3, 8) * theta_lo - Fraction(1, 2)
    assert_true(h_rate_lo > Fraction(9, 100), 'height rate > 9/100')

    # 4. M(16000) = ceil(160 log_2(32000)) = 2395 <= ceil(16000/6) = 2667
    # Exact power check: 2^2394 < 32000^160 < 2^2395
    rhs = 32000**160
    assert_true((1 << 2394) < rhs < (1 << 2395), 'M(16000) == 2395 exactly')
    assert_true(2395 <= (16000 + 5) // 6 == 2667, 'M(16000) <= ceil(16000/6)')
    # Monotonicity of n/6 - 160 log_2(2n) for n >= 16000: derivative 1/6 - 160/(n ln 2) > 0
    assert_true(Fraction(160, 16000) / ln2_lo < Fraction(1, 6), 'strictly increasing gap')
    # Also check where 2^M < 2^(0.09 n): at n = 30000, M(30000) < 0.09 * 30000 = 2700
    assert_true(60000**160 < (1 << 2700), '2^M < 2^(0.09 n) holds by n = 30000')

    # 5. Check k >= 400 g implies x_min > 128 via 3*(2^(1/400) - 1) < 1/128
    # Equivalently 2^(1/400) < 385/384 <=> 2 * 384^400 < 385^400
    assert_true(2 * (384**400) < 385**400, 'eta <= 1/400 implies (3(2^eta - 1))^-1 > 128')

    # 6. Direct exact test of binomial-mode floor Pr(Y = k) >= 1/(N+1)
    for n_val, k_val in ((10, 3), (25, 21), (40, 23)):
        p = Fraction(k_val, n_val)
        probs = [
            math.comb(n_val, j) * (p**j) * ((1 - p) ** (n_val - j))
            for j in range(n_val + 1)
        ]
        assert_true(sum(probs) == 1, 'binomial sums to 1')
        assert_true(all(probs[k_val] > probs[j] for j in range(n_val + 1) if j != k_val), 'unique mode at k')
        assert_true(probs[k_val] >= Fraction(1, n_val + 1), 'mode >= 1/(N+1)')

    # 7. Adversarial direct test of Step 2 (varying K' and Delta' inside I)
    rng = random.Random(20261209)
    n_test = 18
    m_test = 6  # test M = 6 on supports with gap >= 6
    z_set = {i for i in range(n_test) if i % 8 == 0}
    res_set = {1, 2}
    free_set = [i for i in range(n_test) if i not in z_set and i not in res_set]

    for trial in range(40):
        # Pick S with 1 <= |S| <= 3 such that j = S[0] has forward interval I = [j, j+M-1] disjoint from S\{j}
        j = rng.randrange(n_test)
        interval_i = {(j + t) % n_test for t in range(m_test)}
        outside_i = [t for t in range(n_test) if t not in interval_i]
        r_size = rng.choice([1, 2, 3, 4])
        others = rng.sample(outside_i, r_size - 1)
        supp = [j] + others
        signs = [rng.choice([-1, 1]) for _ in supp]
        sigma = rng.choice([0, 1])

        # Fix outside free bits randomly
        fixed_bits = [0] * n_test
        fixed_bits[1], fixed_bits[2] = (0, 1) if sigma == 0 else (1, 0)
        free_in_i = [idx for idx in free_set if idx in interval_i]
        free_out_i = [idx for idx in free_set if idx not in interval_i]
        for idx in free_out_i:
            fixed_bits[idx] = rng.choice([0, 1])

        # Compute U and V from outside_i only (independently of free_in_i)
        u_rat = Fraction(signs[0], 1)
        v_rat = Fraction(0, 1)
        for pos, sgn in zip(others, signs[1:]):
            d_i = (j - pos) % n_test
            assert_true(1 <= d_i <= n_test - m_test, 'arc disjoint from I')
            a_i = 0
            r_i = 0
            for step in range(d_i):
                bit = fixed_bits[(pos + step) % n_test]
                a_i += bit
                r_i = (3 if bit else 1) * r_i + (bit << step)
            u_rat += Fraction(sgn * (1 << d_i), 3**a_i)
            v_rat -= Fraction(sgn * r_i, 3**a_i)
        assert_true(u_rat.numerator % 2 == 1 and u_rat.denominator % 2 == 1, 'U is a 2-adic unit')

        # Enumerate ALL 2^(|free_in_i|) assignments inside I cap F (total weight K' varies!)
        hits = 0
        seen_weights: set[int] = set()
        for mask in range(1 << len(free_in_i)):
            w_bits = fixed_bits[:]
            for bit_k, idx in enumerate(free_in_i):
                w_bits[idx] = (mask >> bit_k) & 1
            w_str = ''.join(str(b) for b in w_bits)
            k_prime = sum(w_bits)
            seen_weights.add(k_prime)
            delta_prime = (1 << n_test) - (3**k_prime)
            assert_true(delta_prime != 0 and delta_prime % 2 != 0, 'Delta_prime nonzero odd')
            lin = Fraction(0, 1)
            for pos, sgn in zip(supp, signs):
                rot = w_str[pos:] + w_str[:pos]
                lin += sgn * Fraction(rho_exact(rot), delta_prime)
            # Check U*x_j + V == lin identically!
            xj = Fraction(rho_exact(w_str[j:] + w_str[:j]), delta_prime)
            assert_true(u_rat * xj + v_rat == lin, 'exact U*x_j + V identity')
            if lin == 0 or v2_int(lin.numerator) >= m_test:
                hits += 1
        assert_true(len(seen_weights) >= 2, 'K_prime actually varied across assignments')
        assert_true(hits <= 1, f'at most 1 forbidden assignment (got {hits})')

    # 8. Adversarial direct test of Step 4.4 (adjacent-swap gcd(d0, d1) == 1)
    for _ in range(25):
        n_s = rng.randint(12, 30)
        k_s = rng.randint(3, n_s - 4)
        rem = [i for i in range(3, n_s)]
        ones_rem = set(rng.sample(rem, k_s - 1))
        w0 = ''.join('1' if (i == 2 or i in ones_rem) else '0' for i in range(n_s))
        w1 = ''.join('1' if (i == 1 or i in ones_rem) else '0' for i in range(n_s))
        d_s = abs((1 << n_s) - (3**k_s))
        r0 = rho_exact(w0)
        r1 = rho_exact(w1)
        assert_true(r0 - r1 == 2 * (3 ** (k_s - 1)), 'adjacent-swap rho difference')
        d0 = math.gcd(d_s, r0)
        d1 = math.gcd(d_s, r1)
        assert_true(math.gcd(d0, d1) == 1, 'gcd(d0, d1) == 1')
        q0, q1 = d_s // d0, d_s // d1
        assert_true(q0 * q1 >= d_s and max(q0, q1) ** 2 >= d_s, 'max(q0, q1) >= sqrt(D)')

    print('[PASS] Clause (a1): all constants, Step 2 varying-K\' lemma (40 trials), and Step 4.4 verified')


def signed_subset_sums_with_vecs(
    vals: list[int], indices: list[int], count: int
) -> list[tuple[int, tuple[tuple[int, int], ...]]]:
    """Generate all (sum, signed-index-tuple) of `count` elements from `vals`."""
    if count == 0:
        return [(0, ())]
    res: list[tuple[int, tuple[tuple[int, int], ...]]] = []
    n = len(vals)

    def rec(start: int, left: int, acc: int, chosen: list[tuple[int, int]]) -> None:
        if left == 0:
            res.append((acc, tuple(chosen)))
            return
        for idx in range(start, n - left + 1):
            v = vals[idx]
            orig_i = indices[idx]
            chosen.append((orig_i, 1))
            rec(idx + 1, left - 1, acc + v, chosen)
            chosen[-1] = (orig_i, -1)
            rec(idx + 1, left - 1, acc - v, chosen)
            chosen.pop()

    rec(0, count, 0, [])
    return res


def mitm_disjoint_pair(
    left_vals: list[int],
    left_idx: list[int],
    a: int,
    right_vals: list[int],
    right_idx: list[int],
    b: int,
    m_cut: int,
    prime_mod: int,
) -> tuple[int, int, int, tuple[tuple[int, int], ...] | None]:
    """Exact MITM over disjoint index subsets choosing `a` from left and `b` from right.

    Counts ALL 2^(a+b) sign vectors (including both +c and -c).
    Uses a small 2-adic modulus `2^m_cut` for max-v2 AND an independent prime
    modulus `prime_mod` to cross-check zero sums.
    """
    left_size = math.comb(len(left_vals), a) << a
    right_size = math.comb(len(right_vals), b) << b
    total_vectors = left_size * right_size

    if left_size <= right_size:
        small_vals, small_idx, s_cnt = left_vals, left_idx, a
        big_vals, big_idx, b_cnt = right_vals, right_idx, b
    else:
        small_vals, small_idx, s_cnt = right_vals, right_idx, b
        big_vals, big_idx, b_cnt = left_vals, left_idx, a

    small_items = signed_subset_sums_with_vecs(small_vals, small_idx, s_cnt)
    assert_true(len(small_items) == min(left_size, right_size), 'exact small count')

    mask = (1 << m_cut) - 1
    buckets_2: dict[int, list[tuple[int, tuple[tuple[int, int], ...]]]] = {}
    buckets_p: dict[int, list[int]] = {}
    for sv, svec in small_items:
        buckets_2.setdefault((-sv) & mask, []).append((sv, svec))
        buckets_p.setdefault((-sv) % prime_mod, []).append(sv)

    zeros_2 = 0
    zeros_p = 0
    best_v2 = 0
    best_vec: tuple[tuple[int, int], ...] | None = None

    n_big = len(big_vals)
    chosen_big: list[tuple[int, int]] = []

    def scan_big(start: int, left: int, acc: int) -> None:
        nonlocal zeros_2, zeros_p, best_v2, best_vec
        if left == 0:
            hit2 = buckets_2.get(acc & mask)
            if hit2 is not None:
                for sv, svec in hit2:
                    tot = acc + sv
                    if tot == 0:
                        zeros_2 += 1
                    else:
                        vb = v2_int(tot)
                        if vb > best_v2:
                            best_v2 = vb
                            best_vec = tuple(sorted(svec + tuple(chosen_big)))
            hitp = buckets_p.get(acc % prime_mod)
            if hitp is not None:
                for sv in hitp:
                    if acc + sv == 0:
                        zeros_p += 1
            return
        for idx in range(start, n_big - left + 1):
            v = big_vals[idx]
            orig_i = big_idx[idx]
            chosen_big.append((orig_i, 1))
            scan_big(idx + 1, left - 1, acc + v)
            chosen_big[-1] = (orig_i, -1)
            scan_big(idx + 1, left - 1, acc - v)
            chosen_big.pop()

    scan_big(0, b_cnt, 0)
    assert_true(zeros_2 == zeros_p, '2-adic and mod-prime zero counts agree')
    return total_vectors, zeros_2, best_v2, best_vec


def check_a2(theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Structurally independent check of Clause (a2): (65, 41) 4-run (V2) witness."""
    word = '1' * 6 + '0' + '1' * 9 + '0' + '1' * 13 + '0' + '1' * 13 + '0' * 21
    n = len(word)
    k_wt = word.count('1')
    assert_true((n, k_wt) == (65, 41), '(n, K) == (65, 41)')

    # Primitivity via both string-doubling and divisor checks
    assert_true((word + word).find(word, 1) == n, 'word is primitive')
    for d in (1, 5, 13):
        assert_true(word != word[:d] * (n // d), f'not periodic with period {d}')

    d_val = (1 << n) - (3**k_wt)
    assert_true(d_val == 420491770248316829, 'exact D value')

    # Certified eta = 65 - 41*theta < 0.15091
    eta_hi = 65 - 41 * theta_lo
    eta_lo = 65 - 41 * theta_hi
    assert_true(0 < eta_lo and eta_hi < Fraction(15091, 100000), '0 < eta < 0.15091')

    # Independent state generation: compute x_0 once, then iterate T step-by-step
    rho0 = rho_exact(word)
    g0 = math.gcd(d_val, rho0)
    assert_true(g0 == 1, 'gcd(D, rho(w)) == 1 so q(w) == D')
    q_val = d_val // g0

    x_cur = Fraction(rho0, d_val)
    states: list[Fraction] = []
    traced_bits: list[str] = []
    for _ in range(n):
        states.append(x_cur)
        x_cur, bit = shortcut_step(x_cur, sign=1)
        traced_bits.append(bit)
    assert_true(x_cur == states[0], 'T^65(x_0) == x_0')
    assert_true(''.join(traced_bits) == word, 'traced parity word matches w')
    assert_true(len(set(states)) == n, 'all 65 states distinct')
    assert_true(all(st.denominator == q_val for st in states), 'every state has denom q = D')

    # Check (V2) directly at EVERY SINGLE ONE of the 65 cycle states (not only run heads!)
    x_all = [st.numerator for st in states]
    for s, st in enumerate(states):
        y = st + 1  # (X_s + q) / q
        v2_y = v2_int(y.numerator)
        assert_true(y >= (1 << v2_y), f'(V2) failed at position {s}')

    x_odd = [x_all[s] for s in range(n) if word[s] == '1']
    assert_true(len(x_odd) == 41, '41 odd states')
    assert_true(all(x % 2 == 1 for x in x_odd), 'all X_odd entries are odd')

    h_state = max(states)
    h_odd_state = max(states[s] for s in range(n) if word[s] == '1')
    assert_true(
        h_state == Fraction(83557442191951727649882112, 420491770248316829),
        'exact H(w)',
    )
    assert_true(h_state > 198_000_000, 'H(w) > 198,000,000')
    assert_true(
        h_odd_state == Fraction(55704961321137228350482465, 420491770248316829),
        'exact H_odd(w)',
    )
    assert_true(h_odd_state > 132_000_000, 'H_odd(w) > 132,000,000')

    # r = 2: direct exhaustive
    zeros_2 = 0
    max_v2_2 = 0
    wit_2 = None
    for i in range(41):
        for j in range(i + 1, 41):
            for sgn in (1, -1):
                tot = x_odd[i] + sgn * x_odd[j]
                if tot == 0:
                    zeros_2 += 1
                else:
                    vb = v2_int(tot)
                    if vb > max_v2_2:
                        max_v2_2 = vb
                        wit_2 = ((i, 1), (j, sgn), tot)
    assert_true(zeros_2 == 0 and max_v2_2 == 24, f'r=2: zeros={zeros_2}, max_v2={max_v2_2}')

    # r = 4: direct exhaustive brute force over all C(41, 4) * 8 = 810,960 signed sums
    zeros_4 = 0
    max_v2_4 = 0
    wit_4 = None
    count_4 = 0
    for i0 in range(38):
        v0 = x_odd[i0]
        for i1 in range(i0 + 1, 39):
            v1 = x_odd[i1]
            p1, m1 = v0 + v1, v0 - v1
            for i2 in range(i1 + 1, 40):
                v2 = x_odd[i2]
                t_list = (p1 + v2, p1 - v2, m1 + v2, m1 - v2)
                for i3 in range(i2 + 1, 41):
                    v3 = x_odd[i3]
                    for base in t_list:
                        for tot in (base + v3, base - v3):
                            count_4 += 1
                            if tot == 0:
                                zeros_4 += 1
                            else:
                                vb = v2_int(tot)
                                if vb > max_v2_4:
                                    max_v2_4 = vb
                                    wit_4 = ((i0, i1, i2, i3), tot)
    assert_true(count_4 == math.comb(41, 4) * 8, 'exact r=4 coverage count')
    assert_true(zeros_4 == 0 and max_v2_4 == 26, f'r=4: zeros={zeros_4}, max_v2={max_v2_4}')

    # r = 6: structurally different fixed-index-partition recursive MITM (m_cut = 16, plus prime mod check)
    # Partition indices {0..40} into fixed disjoint halves L = {0..20} (21) and R = {21..40} (20).
    # For (6, 0) split L into L1={0..10}, L2={11..20}; for (0, 6) split R into R1={21..30}, R2={31..40}.
    left_half, left_idx = x_odd[:21], list(range(21))
    right_half, right_idx = x_odd[21:], list(range(21, 41))
    m_cut = 16
    prime_mod = 1_000_000_007

    total_6 = 0
    zeros_6 = 0
    max_v2_6 = 0
    wit_6: tuple[tuple[int, int], ...] | None = None

    # Cross splits a in {1, 2, 3, 4, 5}, b = 6 - a
    for a in range(1, 6):
        b = 6 - a
        cnt, zc, mv, bv = mitm_disjoint_pair(
            left_half, left_idx, a, right_half, right_idx, b, m_cut, prime_mod
        )
        total_6 += cnt
        zeros_6 += zc
        if mv > max_v2_6:
            max_v2_6 = mv
            wit_6 = bv

    # Pure-left (6, 0): split L into L1 (11) and L2 (10)
    l1, l1_i = left_half[:11], left_idx[:11]
    l2, l2_i = left_half[11:], left_idx[11:]
    for a in range(0, 7):
        b = 6 - a
        cnt, zc, mv, bv = mitm_disjoint_pair(l1, l1_i, a, l2, l2_i, b, m_cut, prime_mod)
        total_6 += cnt
        zeros_6 += zc
        if mv > max_v2_6:
            max_v2_6 = mv
            wit_6 = bv

    # Pure-right (0, 6): split R into R1 (10) and R2 (10)
    r1, r1_i = right_half[:10], right_idx[:10]
    r2, r2_i = right_half[10:], right_idx[10:]
    for a in range(0, 7):
        b = 6 - a
        cnt, zc, mv, bv = mitm_disjoint_pair(r1, r1_i, a, r2, r2_i, b, m_cut, prime_mod)
        total_6 += cnt
        zeros_6 += zc
        if mv > max_v2_6:
            max_v2_6 = mv
            wit_6 = bv

    expected_all_signed_6 = math.comb(41, 6) * (1 << 6)
    assert_true(total_6 == expected_all_signed_6, f'r=6 full coverage: {total_6} vs {expected_all_signed_6}')
    assert_true(zeros_6 == 0 and max_v2_6 == 29, f'r=6: zeros={zeros_6}, max_v2={max_v2_6}')
    assert_true(wit_6 is not None and len(wit_6) == 6, 'explicit r=6 witness found')
    assert_true(len({i for i, _ in wit_6}) == 6, 'distinct indices in r=6 witness')
    wit_6_sum = sum(sgn * x_odd[i] for i, sgn in wit_6)
    assert_true(wit_6_sum != 0 and v2_int(wit_6_sum) == 29, 'direct recomputation of r=6 witness == 29')

    # Exact threshold inequalities
    assert_true((1 << 24) < 2 * h_odd_state < 2 * h_state, '2^24 < 2 H_odd < 2 H')
    assert_true((1 << 26) < 4 * h_odd_state < 4 * h_state, '2^26 < 4 H_odd < 4 H')
    assert_true((1 << 29) < 6 * h_odd_state < 6 * h_state, '2^29 < 6 H_odd < 6 H')

    print(
        f'[PASS] Clause (a2): (65,41) witness verified via T-iteration & fixed-half MITM '
        f'(max v2 = 24, 26, 29; r=6 vectors covered = {total_6}; '
        f'wit2={wit_2[:2]}, wit4={wit_4[0]}, wit6={wit_6})'
    )


def verify_wrap_parity_word(word: str, test_range_mult: int = 2) -> dict[str, object]:
    """Independently test all Clause (b1) identities for a binary word starting with '1'."""
    assert_true(word[0] == '1', 'word must begin with 1')
    n = len(word)
    e_pos = [i for i, ch in enumerate(word) if ch == '1']
    k_wt = len(e_pos)
    delta = (1 << n) - (3**k_wt)
    assert_true(delta != 0 and delta % 2 != 0, 'odd nonzero Delta')
    d_val = abs(delta)
    rho_val = rho_exact(word)
    q_val = d_val // math.gcd(d_val, rho_val)
    inv3 = pow(3, -1, d_val)
    v_vec = [((1 << e) * pow(inv3, i, d_val)) % d_val for i, e in enumerate(e_pos)]

    half = (d_val - 1) // 2
    in_slab_1_to_d_minus_1 = 0
    in_slab_nonzero_1_to_d_minus_1 = 0

    for t in range(-test_range_mult * d_val, test_range_mult * d_val + 1):
        u_vals = [(t * vi) % d_val for vi in v_vec]
        s_vals = [u if u <= half else u - d_val for u in u_vals]
        assert_true(all(-half <= s <= half for s in s_vals), 'centered residue range')
        ds_val = sum(s_vals)
        w_val = sum(1 for u in u_vals if u > half)
        b_val = sum(u % 2 for u in u_vals)

        rhs_mod_d = (t * pow(inv3, k_wt - 1, d_val) * rho_val) % d_val
        assert_true(ds_val % d_val == rhs_mod_d, f'mod D congruence failed at t={t}')
        assert_true((ds_val - (w_val + b_val)) % 2 == 0, f'mod 2 congruence failed at t={t}')

        if abs(ds_val) < d_val:  # |S(t)| < 1
            assert_true((ds_val != 0) == (t % q_val != 0), f'slab equiv failed at t={t}')
            if 1 <= t <= d_val - 1:
                in_slab_1_to_d_minus_1 += 1
                if ds_val != 0:
                    in_slab_nonzero_1_to_d_minus_1 += 1

    return {
        'D': d_val,
        'rho': rho_val,
        'q': q_val,
        'v': v_vec,
        'in_slab': in_slab_1_to_d_minus_1,
        'in_slab_nonzero': in_slab_nonzero_1_to_d_minus_1,
    }


def check_b1() -> None:
    """Verify Clause (b1) on 23/5, 3x-1 cycle through 17, D=1 edge cases, and nontrivial q|D."""
    # 1. Witness 23/5 under 3x + 1
    x = Fraction(23, 5)
    bits_23: list[str] = []
    states_23: list[Fraction] = []
    while x not in states_23:
        states_23.append(x)
        x, b = shortcut_step(x, sign=1)
        bits_23.append(b)
    assert_true(x == Fraction(23, 5), '23/5 is periodic')
    w23 = ''.join(bits_23)
    assert_true(w23 == '11010', '23/5 word is 11010')
    assert_true((w23 + w23).find(w23, 1) == len(w23), '11010 is primitive')
    # Verify (V2) at every point of 23/5
    for st in states_23:
        y = st + 1
        assert_true(y >= (1 << v2_int(y.numerator)), f'23/5 (V2) at {st}')
    info23 = verify_wrap_parity_word(w23, test_range_mult=3)
    assert_true(info23['D'] == 5 and info23['q'] == 5 and info23['rho'] == 23, '23/5 invariants')
    # Check t = 1 explicitly
    v23 = info23['v']
    assert_true(isinstance(v23, list), 'v23 is list')
    u1 = [vi % 5 for vi in v23]
    s1 = [u if u <= 2 else u - 5 for u in u1]
    assert_true(s1 == [1, -1, 2], f's(1) == (1, -1, 2), got {s1}')
    assert_true(sum(s1) == 2, 'D*S(1) == 2')
    w1 = sum(1 for u in u1 if u > 2)
    b1 = sum(u % 2 for u in u1)
    assert_true(w1 + b1 == 2, 'W(1) + B(1) == 2')

    # 2. Witness 17 under 3x - 1
    x = Fraction(17, 1)
    bits_17: list[str] = []
    states_17: list[Fraction] = []
    while x not in states_17:
        states_17.append(x)
        x, b = shortcut_step(x, sign=-1)
        bits_17.append(b)
    assert_true(x == Fraction(17, 1), '17 is periodic under 3x - 1')
    w17 = ''.join(bits_17)
    assert_true(w17 == '11110111000', f'17 word is 11110111000, got {w17}')
    info17 = verify_wrap_parity_word(w17, test_range_mult=2)
    assert_true(
        info17['D'] == 139
        and info17['rho'] == 17 * 139
        and info17['q'] == 1
        and info17['in_slab'] == 74
        and info17['in_slab_nonzero'] == 0,
        f'17 witness mismatch: {info17}',
    )

    # 3. Edge cases: D = 1 words and nontrivial composite D with 1 < q < D
    for edge_w in ('1', '10', '110', '101'):
        info_e = verify_wrap_parity_word(edge_w, test_range_mult=5)
        assert_true(info_e['D'] == 1 and info_e['q'] == 1, f'D=1 edge case {edge_w}')

    # Composite D with 1 < q < D: find words where gcd(D, rho) > 1 and q > 1
    found_nontrivial = 0
    for n_c, k_c in ((8, 5), (9, 5), (10, 6), (11, 6), (12, 7)):
        d_c = abs((1 << n_c) - (3**k_c))
        # test a few words starting with '1'
        for trial in range(1, 1 << (n_c - 1)):
            if bin(trial).count('1') != k_c - 1:
                continue
            w_c = '1' + format(trial, f'0{n_c - 1}b')
            g_c = math.gcd(d_c, rho_exact(w_c))
            if 1 < g_c < d_c:
                verify_wrap_parity_word(w_c, test_range_mult=1)
                found_nontrivial += 1
                break
    assert_true(found_nontrivial >= 2, 'tested nontrivial 1 < q < D words')

    print(
        f'[PASS] Clause (b1): 23/5 (s=(1,-1,2), sum=2), 17 (74/138 in slab, all 0), '
        f'D=1 edge cases, and {found_nontrivial} nontrivial 1<q<D words verified'
    )


def check_b2(theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Verify Clause (b2) via pure-integer CF certification and direct Claim exhaustion."""
    a_cf = certified_cf(theta_lo, theta_hi, count=26)

    # Sanity-check convergents directly with exact integer powers 2^p vs 3^q up to r = 10
    p_conv: list[int] = []
    q_conv: list[int] = []
    p_m2, p_m1 = 0, 1
    q_m2, q_m1 = 1, 0
    for r, ai in enumerate(a_cf):
        pr = ai * p_m1 + p_m2
        qr = ai * q_m1 + q_m2
        p_conv.append(pr)
        q_conv.append(qr)
        if r <= 10:
            if r % 2 == 0:
                assert_true((1 << pr) < (3**qr), f'even convergent r={r} < theta')
            else:
                assert_true((1 << pr) > (3**qr), f'odd convergent r={r} > theta')
        p_m2, p_m1 = p_m1, pr
        q_m2, q_m1 = q_m1, qr

    # Build complete catalog of upper convergents and upper semiconvergents through m = 11
    upper_catalog: dict[tuple[int, int], str] = {(p_conv[1], q_conv[1]): 'conv(1)'}
    assert_true(a_cf[1] == 1, 'a_1 == 1 so no semiconvergents precede conv(1) = (2, 1)')
    for m in range(1, 12):
        for t in range(1, a_cf[2 * m + 1] + 1):
            pp = p_conv[2 * m - 1] + t * p_conv[2 * m]
            qq = q_conv[2 * m - 1] + t * q_conv[2 * m]
            lbl = f'conv({2 * m + 1})' if t == a_cf[2 * m + 1] else f'semi({2 * m - 1}+{t})'
            upper_catalog[(pp, qq)] = lbl

    targets = [
        ((27, 17), 'semi(3+1)'),
        ((46, 29), 'semi(3+2)'),
        ((65, 41), 'conv(5)'),
        ((19457, 12276), 'semi(7+18)'),
        ((114208327604, 72057431991), 'semi(21+1)'),
    ]
    for (pp, qq), lbl in targets:
        assert_true(upper_catalog.get((pp, qq)) == lbl, f'target {(pp, qq)} label mismatch')
        assert_true(math.gcd(pp, qq) == 1, f'gcd{(pp, qq)} == 1')
        assert_true(pp - qq * theta_hi > 0, f'{(pp, qq)} strictly above theta')
        assert_true(pp - qq * theta_lo < 1, f'{(pp, qq)} has eta < 1')

    # Structurally different check of multi-cut impossibility:
    # Directly verify the one-sided best-approximation Claim for ALL 1 <= K' < 12276,
    # proving impossibility for ALL h >= 2 on EVERY upper (semi)convergent up to (19457, 12276)!
    # Also verify the sharp boundary: for 1 <= K <= 200, (ceil(K*theta), K) is a record minimum
    # of n - K*theta IF AND ONLY IF it lies in upper_catalog, and every non-member splits into h >= 2!
    def ceil_k_theta(k_val: int) -> int:
        # Exact ceil(k * theta) using certified rational bracket (and check endpoints agree!)
        lo_prod = k_val * theta_lo
        hi_prod = k_val * theta_hi
        lo_c = (lo_prod.numerator + lo_prod.denominator - 1) // lo_prod.denominator
        hi_c = (hi_prod.numerator + hi_prod.denominator - 1) // hi_prod.denominator
        assert_true(lo_c == hi_c, f'ambiguous ceil at K={k_val}')
        assert_true(lo_prod < lo_c and hi_prod < lo_c, f'strict inequality n > K*theta at K={k_val}')
        return lo_c

    best_delta_hi = Fraction(2, 1)  # upper bound on running record minimum
    best_delta_lo = Fraction(2, 1)
    records_found: list[tuple[int, int]] = []
    non_records_split_ok = 0

    # Keep list of all previous positive-conductor pairs for 1 <= K <= 200 to test boundary splits
    small_min_n: dict[int, int] = {0: 1}
    for k_cur in range(1, 12277):
        n_cur = ceil_k_theta(k_cur)
        delta_lo = n_cur - k_cur * theta_hi
        delta_hi = n_cur - k_cur * theta_lo
        if k_cur <= 200:
            small_min_n[k_cur] = n_cur

        is_upper_best = (n_cur, k_cur) in upper_catalog
        if is_upper_best:
            # Must strictly beat ALL previous 1 <= K' < k_cur!
            assert_true(delta_hi < best_delta_lo, f'upper (semi)convergent {(n_cur, k_cur)} must beat prior records')
            best_delta_lo, best_delta_hi = delta_lo, delta_hi
            records_found.append((n_cur, k_cur))
        else:
            # Must be strictly WORSE than current record!
            assert_true(delta_lo > best_delta_hi, f'non-record {(n_cur, k_cur)} beat record!')
            # Boundary-sensitivity check (contract.md): for 1 <= K <= 200, exhibit an explicit h=2 positive split!
            if k_cur <= 200:
                found_split = False
                for k1 in range(1, k_cur):
                    k2 = k_cur - k1
                    if small_min_n[k1] + small_min_n[k2] <= n_cur:
                        found_split = True
                        break
                assert_true(found_split, f'non-semiconvergent {(n_cur, k_cur)} failed to split!')
                non_records_split_ok += 1

    assert_true((19457, 12276) in records_found, 'semi(7+18) certified as record min up to K=12276')
    print(
        f'[PASS] Clause (b2): pure-integer CF a[0..25]={a_cf[:12]}... certified; '
        f'all 5 target cells matched; direct record-min exhaustion up to K=12276 found '
        f'{len(records_found)} upper (semi)convergents and split all {non_records_split_ok} '
        f'non-members in K<=200'
    )


def main() -> int:
    t0 = time.time()
    ln2_lo, ln2_hi, theta_lo, theta_hi = certified_log2_3_bracket()
    check_a1(ln2_lo, ln2_hi, theta_lo, theta_hi)
    check_a2(theta_lo, theta_hi)
    check_b1()
    check_b2(theta_lo, theta_hi)
    print(f'ALL INDEPENDENT CHECKS PASSED in {time.time() - t0:.2f}s')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
```
