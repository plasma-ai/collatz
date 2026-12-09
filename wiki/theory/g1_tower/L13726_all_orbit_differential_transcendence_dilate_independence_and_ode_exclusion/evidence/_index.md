---
name: theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence
desc: |
  Verification suite for L13726 checking 2-field integer-tail identities,
  3-adic Lagrange and Hankel bounds, support-redistribution and U_d
  Eisenstein checks, live 25-gate Pade row + full positive-Fourier kernel
  ball-arithmetic integral certifying C_cert < 3.15582780, exact bounded
  rational reconstruction on literal C = 1 prefixes, and optional full
  250-run replay.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T21:40:00Z
---

# theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|..]]

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/main.py|main.py]]: Exact integer, rational, and 192-bit `python-flint` ball-arithmetic verification driver for L13726.

***

The verification driver [main.py](main.py) verifies all finite and certified
numerical components of L13726 without bare `assert`s:

1. **Clauses (a)–(b):** exact $2$-field ($\mathbb{R} + \mathbb{Q}_2$)
   integer-tail identity $R_N(F) = -3^{E(N)}(x_N + 1) \in \mathbb{Z}$, exact
   recurrence $2 R_{N + 1}(F) = 3(R_N(F) - [X^N] F)$, exact identity
   $(1 - X) G(X) = 1 + 2 X(F(X) - x_0 - 1)$ through degree $44$, exact
   $3$-adic Hankel determinant valuation check on sample orbit prefixes, and
   exact $3$-adic Lagrange residue-class bound ($\le d$ classes mod $L_h$).
2. **Clause (c):** exact value-preserving support-redistribution control
   (evaluating $F(q^2)$ on the 2-bit-count support through $s \le 1024$,
   verifying exact value invariance, $\{2, 3\}$-smooth denominator control,
   and SHA-256 `14b3df1edd374498...`), plus exact Eisenstein irreducibility
   and nonzero integer resultant check for sample $U_d$ truncations.
3. **Clause (d) asymptotic cutoff (live in default mode):** 192-bit outward
   `python-flint` ball arithmetic verifying all $25$ strict positivity gates
   of the tuned single-entrance quadratic Padé row, building the complete
   positive-Fourier kernel table ($m_0 \in [2, 40]$, $q_0 \in [17 m_0, 36 m_0]$,
   verifying positivity and SHA-256 `36870cab...`), and integrating
   $I_{\mathrm{up}}$ across all $65{,}536 + 1 + 65{,}536$ monotone
   subintervals to certify
   $C_{\mathrm{cert}} = \sqrt{2 I_{\mathrm{up}}} = 3.15582779951075376491... < 3.15582780$
   and $C_{\mathrm{cert}}/\ln 2 = 4.55289711625369431700... < 4.55289712$.
4. **Clause (d) bounded rational reconstruction & literal $C = 1$ replay:**
   exact $L_\infty$ shortest odd-denominator vector solver (Gauss reduction +
   bounded search) with regression checks on $X_N = 7 \bmod 16$ (exact
   minimum $(5, 3)$, height $5$, catching semiconvergents missed by pure
   convergent scans), $30 \bmod 128$, and $114 \bmod 512$, plus live exact
   50-run literal $C = 1$ certificate replay (and optional `--full-250`
   replay certifying all 250 runs, $N = 7{,}475{,}709$ bits, $2{,}182{,}856$
   divisions, unique shortest vector of $3{,}737{,}853$ bits, and exact
   SHA-256 digests).

## What the run cannot show

In default mode (runtime $\approx 3\text{s}$), [main.py](main.py) runs the
full live Padé + positive-Fourier kernel integral (`< 3.15582780`) and
replays the first 50 runs of the literal $C = 1$ word; pass `--full-250`
($\approx 11\text{s}$) to live-replay the complete 250-run $C = 1$
certificate as well. Analytic and algebraic steps in Clauses (a)–(c) are
checked by reading [_proof.md](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/main.py
```
