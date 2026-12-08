---
name: theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence
desc: |
  Exact Fraction, annihilator, H1 stretch-realization, coverage-matrix, and
  multi-pillar barrier verification suite for L13706: 41-of-41 tier partition
  (13 + 19 + 9 + 0 = 41), L13533(a) exact modular annihilators and Dirichlet
  pigeonhole witness, H1-compatible stretch realization attaining
  3 ln Lambda_* = 7.679237..., five-wall L526 witnesses (L328 vs L13637
  > 1200 bits, L13572 cofactor fence, smallest constant >= 2^(2^54)), and
  six-wall almost-all/L528/L529 witnesses (L102 bracket, L13607 ceiling,
  3x - 1 > 50% capture, L13624 switch threshold 0.053605...).
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T06:30:00Z
---

# theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|..]]

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence/main.py

Exit status 0 means all checks passed. Both the default run and `--quick`
complete in under one second using exact Python integer, `Fraction`, and
`math` arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a) 41-of-41 tier partition (1 check).** Verifies that the four
   disjoint tier sets (`13` Tier-1, `19` Tier-2, `9` Tier-3, `0` Tier-4)
   partition `L13636`–`L13676` with zero overlaps and zero omissions.
2. **Clause (b1) `L13533(a)` exact annihilators and Dirichlet pigeonhole (1 check).**
   Verifies exact left-endpoint, right-endpoint, and all 9 interior-pair
   modular annihilators across three parameter configurations, plus an
   explicit Dirichlet pigeonhole collision witness.
3. **Clause (b2) `L13690` `H1`-compatible sharpness word (1 check).**
   Verifies strict $B_t < B_{c_{s+1}}$ and $B_{c_s} \ge B_{c_{s+1}}$ across
   $d_{s+1} \in \{25, 100, 400, 1600, 6400\}$, exact rational geometric toll
   $A_s$, convergence $G_s/K_s \to 3/5$ and $(\log_2 A_s)/G_s \to \alpha$,
   $3\ln\Lambda_* = 7.679237...$, and exact integer orbit realization at
   $d_{s+1} = 16$.
4. **Clause (c) five-wall `L526` witnesses (1 check).** Verifies `L328`
   beating `L13637` by $> 1200$ bits at $K = 10^6, \varepsilon = 10^{-3}$,
   `3x - 1` cycles $\{5, 7\}$ and $\{17, \dots, 91\}$, `L13572` $3x + 5$
   cofactor fence ($c((32^r - 27^r)/5) = 10$ at $r = 1, 2$), binary entropy
   $H_2(1/\alpha) = 0.9499555...$, and archive constant floor
   $\log_2\log_2(60^{4 \cdot 10^{15}}) = 54.39... > 54$.
5. **Clause (d) six-wall almost-all / `L528` / `L529` witnesses (1 check).**
   Verifies `3x - 1` non-$1$ capture `> 0.50` (`X = 10000` full, `X = 2000`
   quick), `L102` $m = 3$ G-track bracket in `(17/10000, 18/10000)`,
   `L13607` Fourier–Hölder ceiling $\beta_{\mathrm{FH}} = 0.90468123...$,
   and `L13624` positive-entropy switch threshold
   $1 - 3/(2\log_2 3) = 0.053605... > 0.0536$.

**What the run cannot show.** Provisional conditional standing of
`L13636`–`L13676` (proofs unreleased) is tracked in `_index.md`; this script
verifies the exact arithmetic, combinatorial realizations, partition
completeness, and quantitative barrier witnesses.
