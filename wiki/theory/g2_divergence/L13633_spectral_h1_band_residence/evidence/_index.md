---
name: theory/g2_divergence/L13633_spectral_h1_band_residence/evidence
desc: |
  Zero-float exact integer and continuous 256-bit flint.arb certification
  for L13633: 420 Base-2 spectral pairs (d in {7, 8, 9, 10}), retained summary
  asset audit, live 1D continuous arb proof in --quick mode, and full 2D + 1D
  continuous arb proofs in default mode.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/g2_divergence/L13633_spectral_h1_band_residence/evidence

[[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|..]]

[[theory/g2_divergence/L13633_spectral_h1_band_residence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13633_spectral_h1_band_residence/evidence/main.py --quick
```

Exit status 0 means every check passed. `--quick` runs in about nine
seconds; the default full run takes about three minutes and recomputes all
`420` zero-float spectral rates (`d = 7..10`) and all five continuous
256-bit `flint.arb` 2D/1D proofs from scratch.

**What is checked.**

1. **Constants and Corollary 1.1.** Certifies 256-bit `flint.arb`
   enclosures of $\alpha = \log_2 3$, $p_0 = 1/\alpha$, $q(2/5)$, $s^*$,
   $\mathrm{Floor}_2(2/5)$, and `10000/5711 = 1.7510068289... > 7/4`.
2. **Full 420-pair asset audit (`assets/spectral_h1_certificate_summary.json`).**
   Re-derives every single one of the `420` stored `F_bar_units_1e12`
   entries from its stored `(k, z, p_R, q_R)` in 256-bit `flint.arb` with
   `+10^(-8)` slack, checking exact counts (`105` at `d = 7`, `180` at
   `d = 8`, `108` at `d = 9`, `27` at `d = 10`) and exact summary bounds.
3. **Live zero-float spectral certifications and continuous 256-bit `arb` proofs.**
   - In `--quick` mode, runs live zero-float exact Python integer Base-2
     certifications at `d = 7` for `(k=2, z=1/5)`, `(k=4, z=2/5)`, and
     `(k=8, z=1/1)`, and executes the full live continuous 256-bit
     `flint.arb` 1D proof of clause (c.3) (`a_0 = 89/200`, `L = 89/50`,
     target `4773/10000`) across all $\ell \in [0, 1/g_L]$ and
     $a \in [0, 647/1024]$ using the loaded `420`-pair spectral table.
   - In default full mode, re-certifies all `420` spectral pairs live in
     exact arbitrary-precision Python integers (`d = 7..10`) and executes
     all five continuous 256-bit `flint.arb` proofs (clause (b) 2D
     `5711/10000`, plus all four clause (c) 1D proofs `557/1000`,
     `4999/10000`, `1249/2500`, `4773/10000`).

**Retained files under `assets/`.**

- `assets/spectral_h1_certificate_summary.json`: all `420` certified
  `(k, z, d, p_R, q_R, F_bar_units_1e12)` Base-2 spectral records and the
  certified 2D/1D interval-count summaries for clauses (b) and (c).

**What the run cannot show.** The `H1` orbit thresholds in clauses (b)–(c)
are non-effective because `L13611` and `L13612` inherit `L13533`'s
Subspace-theorem threshold.
