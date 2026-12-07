---
name: theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/evidence
desc: |
  Exact rational and 256-bit flint.arb verification for L13635: certifies
  omega = 10000/19219 > 13/25, tau = 14219/19219 < 37/50,
  omega/(2 kappa) = 50000/2556127, and d_8 omega = 0.3228129755... against
  both L13617 (L13583) and L980 baselines.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/evidence

[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|..]]

[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/evidence/main.py
```

Exit status 0 means every check passed. Both default and `--quick` runs
finish in under one second.

**What is checked.**

1. **Exact rational identities and threshold crossings.** Checks
   $\omega = 1/(1 + \beta) = 10000/19219 > 13/25$,
   $\tau = 1 - \omega/2 = 14219/19219 < 37/50$, and
   $\omega/(2\kappa) = 50000/2556127$ at $\beta = 9219/10000$ and
   $\kappa = 133/10$.
2. **256-bit `flint.arb` downward-truncation enclosures.** Certifies every
   displayed 10-digit decimal truncation (`0.5203184348...`,
   `0.7398407825...`, `0.0195608434...`, `0.6204142576...`,
   `0.3228129755...`) and confirms strict improvement over both `L13617`
   (`L13583`, $\beta = 9273/10000$) and `L980` ($\beta = H_2(\log_3 2)$).

**What the run cannot show.** The fixed-lag return theorem itself is
proved analytically in `L13617` and `L13632`; this script verifies the
exact algebraic and ball-arithmetic exponent calculations of clauses (a)
and (b).
