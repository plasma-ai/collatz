---
name: theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/evidence
desc: |
  Verification suite for L13704 checking primitivity divisibility d | (2^n - 3^K)
  on infinite families (d = 2^n - 3, d = 2^(2K) - 3^K, and T_5 cycles), the
  m = 1 L328-only slope 3.45 and constant 269, n_1(theta) clearance, and general
  fixed-m slope and epsilon_{2m, 2} identities.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/evidence

[[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|..]]

[[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/evidence/main.py|main.py]]: Executable verification suite for `L13704`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (c) sharpness family & primitive $T_d$-cycle divisibility:** Verifies $\gcd(d, 6) = 1$, $d \mid (2^n - 3^K)$, and exact $T_d$-cycle closure on the infinite $1$-circuit family $d = 2^n - 3$ ($3 \le n < 25$), the $2K$-period family $d = 2^{2K} - 3^K$ (reduced to primitive quotients), and the primitive $T_5$-cycles through $19$ and $23$.
2. **Clause (a) $m = 1$ `L328`-only bound & $n_1(\theta)$ clearance:** Verifies $\max_{K \ge 1}(14.3\log_2 K - 0.25 K) = 70.4134... < 70.42$, $(1 + \alpha)(4/3) = 3.4466... < 3.45$, $(1 + \alpha)(77.87 \cdot 4/3) = 268.39... < 269$, $(\varepsilon/(1 + \varepsilon))\cdot 3.45 < (1 - \theta)/2$ for $n_1(\theta) = \lceil 7/(1 - \theta) \rceil$, and $n_1(1/2) = 14 \implies 12 \cdot 14 + 90 = 258$.
3. **Clause (b) general fixed-$m$ slope & $\varepsilon_{2m, 2}$ identities:** Verifies $14.3 + b < 15$, $2 Q^{3/2}/b = 10.9287...$, exact $(1 + 2 m \varepsilon_{2m, 2})/(1 - (1 + (2 m + 1)b)\varepsilon_{2m, 2}) = 2$, and $(\varepsilon/(1 + \varepsilon))(\alpha_m + \theta \beta_m) < (1 - \theta)/2$ at $n_m(\theta) = \lceil 2(\alpha_m + \theta \beta_m)/(1 - \theta) \rceil$.

**What the run cannot show.** Clauses (a) and (b) depend on the provisional statements-only imports `L13637` and `L13653`, whose proofs remain unreleased and are assumed as premises.
