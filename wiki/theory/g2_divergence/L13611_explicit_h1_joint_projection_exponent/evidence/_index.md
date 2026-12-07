---
name: theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence
desc: |
  Exact Python and 133-bit flint.arb interval certification for L13611:
  brute-force Lemma 1 lifting checks, exact b = 16 nmod_poly moment table
  cross-checked bit-for-bit against L13537, continuous 2D arb certificates for
  5728/10000 (b = 1) and 5719/10000 (b = 16), and window-maximum exponent checks.
tags: []
sources: []
created: 2026-12-07T10:15:00Z
updated: 2026-12-07T10:15:00Z
---

# theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence

[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|..]]

[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact integer, rational, and 133-bit `flint.arb`
interval-arithmetic checks for
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]:

1. **Generalized block-moment lifting (clause (a)).** Cross-checks the
   modular `flint.nmod_poly` autocorrelation routine against direct brute
   force at $b = 6$ for $k \in \{2, 3, 4\}$, and verifies exact `Fraction`
   inequalities $A_k[G] \le A_{k,b}(z)^{n_{\mathrm{free}}/b}$ on mixed
   fixed-`1` and free patterns of length $u = 8$ for $b = 1$ (6 patterns)
   and $b = 2$ (3 patterns) across $k \in \{2, 3, 4\}$.
2. **Exact $b = 16$ autocorrelation table.** Computes $F_{k,16}(z)$ for
   40 rational tilts and 10 finite orders $k \in \{2, 3, 4, 5, 6, 8, 10, 12, 16, 24\}$
   using exact modular polynomial multiplication (`P_MOD = 998244353 > 2^16`)
   and cross-checks all 180 shared $(z, k)$ entries bit-for-bit against
   `L13537`'s retained `moment_rates_16.txt` asset.
3. **Continuous 2D `flint.arb` certificates (clause (c)).** Covers
   $(a, q) \in [0, 1]^2$ and $l \in [0, 1/g_L]$ with exact dyadic partitions
   and zero grid gaps, certifying $\sigma \le 5728/10000$ at $b = 1$
   ($L = 139/100$, $s_p = -7/10$) and $\sigma \le 5719/10000$ at $b = 16$
   ($L = 7/5$, $s_p = -18/25$).
4. **Orbit residence and window-maximum constants (clause (d)).** Certifies
   $s^* \in (0.5768506779, 0.5768506780)$, $s^* - 5719/10000 > 0.00495$, and
   $10000/5719 \in (1.74855744, 1.74855745) > 1/s^*$ in 133-bit `flint.arb`.

In `--quick` mode, the driver verifies clause (a) brute-force lifting, the
$b = 6$ exact convolution cross-check, the `L13537` asset format check, and
the clause (d) `arb` constants; full mode runs the complete $b = 16$ table
recomputation and both continuous 2D `flint.arb` certificates.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence/main.py
