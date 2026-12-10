---
name: theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/evidence
desc: |
  Zero-assert exact integer verification suite for L13763 certifying the N = 87
  primitive witness, 532 e = 2 lossless reductions, exhaustive [2, 94] and
  [2, 4096] censuses, exact unrestricted all-e maxima at N = 2795, 5055, 7567,
  exact w-disjoint Bernoulli laws with non-disjoint control, fixed t = 5
  competitors, and the e >= 3 Hensel family with 9,665 endpoint exclusions.
tags: []
sources: []
created: 2026-12-10T07:19:10Z
updated: 2026-12-10T07:19:10Z
---

# theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/evidence

[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|..]]

[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/evidence/main.py|main.py]]: Zero-assert exact integer verification driver for L13763.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in about
45 seconds using exact Python integer arithmetic; `--quick` finishes in under
two seconds.

**What is checked.**

1. **Exact $e = 2$ lossless reduction (Clause `(a)`).** Verifies the algebraic
   reduction $(a, 2, b, t, u) \mapsto (a - 1, 1, b + 1, t, u/3)$ on all `532`
   exact $(a, b)$ pairs ($2 \le a \le 29, 1 \le b \le 19$) with exact $1$-bit
   ceiling savings and zero score loss, plus the $a = 1$ bound $a + b \le N - 2$
   over $2 \le N \le 20$.
2. **Primitive $N = 87$ witness and exhaustive `[2, 94]` census (Clause `(b1)`).**
   Executes all `101` exact shortcut Collatz steps of `Run(61, 4) -> Run(34, 2)`
   at $N = 87$, checks primitivity/coprimality/$15 \nmid u$, verifies
   $M_1(87) = 91$ (with sharp witness `a = 42, b = 49, t = 28450176007399`),
   and exhaustively scans all `93` cutoffs $2 \le N \le 94$ (`30` primitive
   $e \ge 3$ failures, maximum loss `5` at $N = 12$ and $N = 48$).
3. **Exact unrestricted all-$e$ maxima and `[2, 4096]` census (Clause `(b2)`).**
   Verifies primitivity, coprimality, $(2^e - 1) \nmid u$, and exact $M_1(N)$
   for all four large witnesses `N = 2795, 5055, 7567, 27693`. In full mode,
   runs the bit-parallel exhaustive census for $e \in \{1, 3, 4, 5\}$ on
   $2 \le N \le 4096$ (`855` strict failures, `3240` ties, cross-checked against
   brute force on $2 \le N \le 29$) and certifies exact unrestricted all-$e$
   maxima (`2814` vs `2803`, `5077` vs `5065`, `7591` vs `7579`) via the exact
   12-bit screen for $1 \le e \le j$ plus unique-cofactor exhaustion over all
   $e > j$.
4. **Joint Bernoulli laws, negative control, and fixed $t = 5$ competitors (Clause `(c)`).**
   Verifies exact joint $\mathrm{Bernoulli}(2^{-w})$ counts across three
   $w$-disjoint windows for $d = 1, 2, 3$, confirms via negative control at
   $d = 2$ ($w = 3$) with $j_1 = 3, j_2 = 5$ that non-disjoint windows break
   independence (`0` simultaneous hits vs independent expectation `1`), and
   verifies the fixed $t = 5$ logarithmic lifts through precision $k = 150$.
5. **Infinite $t = 1, e \ge 3$ Hensel family and exclusion strip (Clause `(d)`).**
   Verifies $t = 1, e = 1$ impossibility for $b \ge 2$, constructs `96` exact
   primitive $t = 1$ witnesses ($e \in \{3..6\}, b \in [2, 25]$) with
   $(2^e - 1) \nmid u$, verifies `9,665` exact endpoint exclusions across
   $e \in [3, 9], k \in [3, e + 60]$, and confirms live middle-strip sharpness
   competitors at $(e = 3, b = 5, N = 46, j = 35)$ and
   $(e = 3, b = 10, N = 1198, j = 1090)$.

**What the run cannot show.** In `--quick` mode, exact $M_1(N)$ for
$N \in \{5055, 7567, 27693\}$, the `[2, 4096]` census, and the three large
all-$e$ exhaustions at $N = 2795, 5055, 7567$ are skipped (run default full
mode for them). Asymptotic density-$1$ statements and universal quantifiers
over all $N, e, b$ rest on [the proof page](../_proof.md).
