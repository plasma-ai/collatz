---
name: research/g2_divergence/occupation_exponent_l980/evidence
desc: |
  The probe for the open links: multi-window non-descent counts for
  N <= 24, the flatness ratios of (E), the tilted interval mass Psi with
  a check of Step 3a's bound, and the Fourier coefficients of mu_theta
  with Parseval, duality and recursion checks and the slow family at
  powers of 3. Calibration for the open links, not a proof.
tags: []
sources: []
created: 2026-11-03T17:53:12Z
updated: 2026-11-03T17:53:12Z
---

# research/g2_divergence/occupation_exponent_l980/evidence

[[research/g2_divergence/occupation_exponent_l980/_index|..]]

[[research/g2_divergence/occupation_exponent_l980/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes about twenty seconds and writes no files; `--quick` takes
about a second and stops at `N = 18`, `N = 16` and level `16`. It has four
parts, each with exact or interval arithmetic where it states a bound.

Part 1 prints `log_2 F_k(N)/N` for `k = 1, ..., 4` and `8 <= N <= 24`, where
`F_k(N)` counts the starts `x` in `[2^(N-1), 2^N)` with
`T^(kN)(x) >= 2^N/3`. It recounts `N <= 12` with Python integers, checks that
no value reaches `2^62` (so the vectorized `3x + 1` never overflows), and
checks the exact rows pinned at `N = 12, 16, 20, 24`.

Part 2 prints the flatness ratio of condition (E) at `N` in `{16, 20, 24}`
and `j` in `{4, 8}`, recounts it with Python integers at `N = 12`, and checks
the exact ratios pinned as fractions.

Part 3 computes the tilted mass `Psi(N+1, N+j)` of Step 3a for `N` in
`{12, 16, 20, 22}` and `j <= N/2`, as an interval sum over exact weight
counts. It checks `Psi(L, M) = 2^(L-M)` for `M <= L`, checks Step 3a's bound
against exact counts of `G_(N+j)(V, V/3)` at three values of `V`, prints
`2^(j-1) Psi(N+1, N+j)`, and checks that every computed value with `j >= 2`
lies in `(0.98, 1)`. Its control pins `L = 9`, `M = 36`, where
`2^(M-L) Psi(L, M)` exceeds `2.2`, so the deficit is not a law.

Part 4 computes the Fourier coefficients `m_l(u)` of `mu_theta` at levels
`l <= 20` by a fast Fourier transform of the tilted masses of the residues
mod `2^20`. It checks Parseval's identity at every level, the duality of
Step 3b(i) at levels `8` and `12` against a direct sum over words with exact
offsets `c_v`, and the recursion of Step 3b(iv) on the frequencies `3^k/2^l`.
It prints, for `8 <= l <= 20`, the largest coefficient, where it sits, `l`
times it, and the largest coefficient over numerators up to `2^(l/2)`, and
checks that the largest sits at a power of `3` up to sign and that `l` times
it stays in `(0.5, 0.75)`.

The printed values are calibration for the page's links `(K_kappa)`, (E),
`(E_theta)` and `(D_(a,c))`; no finite computation proves them.
