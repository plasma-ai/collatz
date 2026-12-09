---
name: theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence
desc: |
  Exact Fraction, annihilator, H1 stretch-realization, coverage-matrix, and
  multi-pillar barrier verification suite for L13706: 41-of-41 catalogued tier
  partition (12 + 19 + 8 + 2 = 41), L13533(a) exact modular annihilators (with
  M <= 2^(q - s_1 + 1) boundary witness) and Dirichlet pigeonhole witness,
  local 1-hop H1 stretch realization on [e_s, c_(s+1)) (and internal c_s + 1
  counterexample), five-wall L526 witnesses (L328 vs L13637 > 1200 bits,
  L13572 cofactor fence at r = 1, 2, SmoothPlane output constant 60^(4e15) ~=
  2^(2^(54.39...)) and EffectiveRoth input threshold 2^(2^(71.92...))),
  and six-wall witnesses (L102 bracket, L13607 ceiling, 3x - 1 finite census
  6756/10000, ratio test 0.053605... with floor-error witness).
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|..]]

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence/main.py|main.py]]: Executable verification suite (5 checks) for `L13706`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence/main.py

Exit status 0 means all checks passed. Both the default run and `--quick`
complete in under one second using exact Python integer, `Fraction`, and
`math` arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a) 41-of-41 catalogued tier partition (1 check).** Verifies that
   the four disjoint tier sets (`12` Tier-1, `19` Tier-2, `8` Tier-3, `2`
   Tier-4 unverified: `L13640` and `L13647`) partition `L13636`–`L13676` with
   zero overlaps and zero omissions.
2. **Clause (b1) `L13533(a)` exact annihilators and Dirichlet pigeonhole (1 check).**
   Verifies exact left-endpoint (with $M \le 2^{q - s_1 + 1}$ and the finite
   counterexample at $d = 1, q = 4, s_1 = 0, e_1 = 1, D'_1 = 11, M = 64$),
   right-endpoint, and all 9 interior-pair modular annihilators across three
   parameter configurations, plus an explicit Dirichlet pigeonhole collision
   witness.
3. **Clause (b2) local 1-hop `H1` stretch realization (1 check).** Verifies
   strict $B_t < B_{c_{s+1}}$ on $[e_s, c_{s+1})$ and $B_{c_s} > B_{c_{s+1}}$
   across $d_{s+1} \in \{25, 100, 400, 1600, 6400\}$, exact rational geometric
   toll $A_s$, the three local limits $G_s/K_s \to 3/5$,
   $(\log_2 A_s)/G_s \to \alpha$, and $(h_{s+1} - h_s)/(d_s + G_s) \to \alpha - 1$,
   the internal $t = c_s + 1$ counterexample ($59 > 0$ at $d_s = d_{s+1} = 16$),
   and exact integer orbit realization at $d_{s+1} = 16$.
4. **Clause (c) five-wall `L526` witnesses (1 check).** Verifies `L328`
   beating `L13637` by $> 1200$ bits at $K = 10^6, \varepsilon = 10^{-3}$,
   `L13572` $3x + 5$ cofactor fence ($c((32^r - 27^r)/5) = 10$ and
   $c(32^r - 27^r) = 0$ by exhaustive word enumeration at both $r = 1$ and
   $r = 2$), binary entropy $H_2(1/\alpha) = 0.9499555...$, `SmoothPlane`'s
   additive output upper-bound constant $\log_2\log_2(60^{4 \cdot 10^{15}}) = 54.39...$,
   and `EffectiveRoth`'s input activation threshold $\log_2\log_2(2^{2^{64} \cdot 243}) = 71.92...$
   (vs. `L13653`'s small hyperplane output ceiling $144$).
5. **Clause (d) six-wall witnesses (1 check).** Verifies the `3x - 1` finite
   census (`6,756/10,000` closed non-$1$ cycles at $X = 10000$), `L102`
   $m = 3$ G-track bracket in `(17/10000, 18/10000)`, `L13607` Fourier–Hölder
   ceiling $\beta_{\mathrm{FH}} = 0.90468123...$, and the linear-schedule
   ratio test $1 - 3/(2\log_2 3) = 0.053605...$ together with its finite
   floor-error witness ($\theta = 1/\sqrt{2}, K = 100, m = 5 \implies 142/134 > 2\alpha/3$).

**What the run cannot show.** Provisional conditional standing of
`L13636`–`L13676` (proofs unreleased) is tracked in `_index.md`; this script
verifies the exact arithmetic, combinatorial realizations, partition
completeness, and quantitative barrier witnesses.
