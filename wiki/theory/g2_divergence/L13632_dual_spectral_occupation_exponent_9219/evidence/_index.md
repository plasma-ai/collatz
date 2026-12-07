---
name: theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/evidence
desc: |
  Zero-float exact integer and 256-bit flint.arb certification for L13632:
  273 Base-2 spectral rates (d = 8, 9), 11 Base-3 zero-FFT spectral rates
  (d = 5, 6), 2810 x 4000 exact integer Lagrangian dual certificate, and
  retained summary asset for fast --quick verification.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/evidence

[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|..]]

[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/evidence/main.py --quick
```

Exit status 0 means every check passed. `--quick` finishes in under ten
seconds; the default full run takes about 5.5 minutes and recomputes every
spectral rate and the entire `2810 x 4000` exact-integer dual certificate
from scratch.

**What is checked.**

1. **Fundamental constants and corollary inequalities.** Encloses
   $\log_2 3$ between `1584962500721/10^12` and `1584962500722/10^12` in
   256-bit `flint.arb`, verifies $\alpha_{\mathrm{up}} p_0 < 1$,
   $9/10 < \rho_0 < 1$, $2\alpha_{\mathrm{lo}}(8/25) > 1$,
   $\alpha_{\mathrm{up}}(8/25) < 1$, $1/g_L = 22/19 < 6/5$, NumPy signed
   floor division, and all exact rational inequalities of clauses (a)–(f)
   plus the `L13496` comparison (`10000/9219 > 13/12`, `12/13 > 9219/10000`,
   `781/9219 > 1/12`, `609961/92190000 > 1/152`, `781/10000 > 771/10000`).
2. **Retained summary asset audit (`assets/spectral_certificate_summary.json`).**
   Re-derives every stored `base3_rate_units` ($11$ Base-3 pairs) and
   `F_bar_units` ($3$ Base-2 sample pairs) directly from its stored
   `(p_R, q_R)` in 256-bit `flint.arb` with `+10^(-8)` slack, and checks
   exact rational `nu = (44/25)(R_bar + 10^(-6)) = 5761472256199/6250000000000 < 9219/10000`.
3. **Live zero-float spectral certifications.**
   - In `--quick` mode, runs live zero-float exact integer certifications
     at `d = 8` for Base-2 `(k=2, z=13/10)` and at `d = 5` for Base-3
     `(k=2, y=21/50)` and `(k=3, y=21/50)`, confirming the live certified
     rates match or improve the retained bounds in `assets/`.
   - In default full mode, runs all `273` Base-2 certifications (`d = 8, 9`),
     all `11` Base-3 zero-FFT certifications (`d = 5, 6`), and the full
     `2810`-interval by `4000`-cell exact 64-bit integer dual certificate
     with pre-operation overflow guards (`max intermediate < 2^62`),
     confirming `R_bar <= 523769205109/10^12` and `nu < 9219/10000`.

**Retained files under `assets/`.**

- `assets/spectral_certificate_summary.json`: the exact rational and
  integer summary of the `273` Base-2 + `11` Base-3 spectral dual
  certification (`R_bar_units = 523769205109`, `nu_exact`, worst
  multiplier interval `[3709/8000, 9273/20000]`, worst slope
  `mu = 44029/100000`, all `11` Base-3 rates, and `3` sample Base-2 rates).

**What the run cannot show.** The orbit visit constant $C$ is non-effective
because `L13533` Clause (c) inherits an ineffective Subspace-theorem
threshold; no finite computation can determine $h_0$ or $C$.
