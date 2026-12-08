---
name: theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/evidence
desc: |
  Exact Fraction, matrix-determinant, sieve, and orbit verification suite for
  L13702: unitriangular 3-adic frame determinants (r = 2..12), primitive
  3^(N_j) height floor, C_0(2) = 208, worked B_0 = 20 growing R(n) + L1153
  §2 (O) supermartingale ratio 0.3970 < 1/2, quantitative fixed-R excess,
  r = 2 L13653 vs L13637 comparison, stopping-time slope 2.286617..., mod-p
  affine commutators (+ and -), Matthews density 0.6975013584..., and 3x - 1
  horizon witness (0.6756... > 0.50 at X = 10000).
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T06:30:00Z
---

# theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/evidence

[[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|..]]

[[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/evidence/main.py

Exit status 0 means all checks passed. The default run completes in under
2 seconds and `--quick` in under 1 second. The program reads no external
files and writes no files.

**What is checked.**

1. **Clause (a) `L1151` $3$-adic frame, height floor, $C_0(r)$, and $r = 2$ comparison (2 checks).**
   Verifies exact determinant $\pm 1$ for the $3$-adic unitriangular frame
   across $r = 2, \dots, 12$ and all pivots $p$, the synthetic primitive
   $3^{N_j}$ height floor, $C_0(2) = 208$, and `L13653` beating `L13637` by
   $> 10^{114}$ in $\log_2\log_2$ at $r = 2$.
2. **Clause (b) fixed-$R$ quantitative excess and growing-$R(n)$ + `L1153` §2 `(O)` (1 check).**
   Verifies the worked $B_0 = 20$, $\eta = (\ln 2)/1000$, $\zeta = 1/1000$
   growing-$R(n)$ feasibility for $\ln\ln n \in [10^5, 10^{12}]$, automatic
   gap separation $\gg C_0(R(n))$, supermartingale ratio $0.3970 < 1/2$, and
   quantitative fixed-$R$ parameters at $R = 2$.
3. **Clause (c) bounded-gap stopping-time slope (1 check).** Verifies
   $\alpha/\ln 2 = 2.286617...$, ratio $> 18.2\times$ below
   $\gamma_{\mathrm{LW}} = 41.6776...$, and the concrete stopping orbit
   $\sigma(3) = 4$.
4. **Clause (d) mod-$p$ affine commutators, Matthews density, and `3x - 1` witness (2 checks).**
   Verifies $(f_1 f_0)(f_0 f_1)^{-1}(x) = x + 1/4$ and
   $(f_1^- f_0)(f_0 f_1^-)^{-1}(x) = x - 1/4$ across all primes $5 \le p < 200$,
   computes $\delta_{\mathrm{Aff}} = 0.6975013584...$ and empirical prime
   density up to $3 \times 10^5$ ($5 \times 10^4$ under `--quick`), and
   verifies `3x - 1` non-$1$ capture `0.6756... > 0.50` up to $X = 10000$.

**What the run cannot show.** The provisional statements-only imports
`L13653`, `L13637`, `L13655`, `L13639`, and `L13645` are assumed as
hypotheses; this script verifies the linear-algebraic frames, explicit
thresholds, group commutators, Euler product, and `3x - 1` witness.
