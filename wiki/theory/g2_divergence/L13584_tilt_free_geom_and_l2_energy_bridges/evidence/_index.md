---
name: theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/evidence
desc: |
  50-digit mpmath constant checks and float64/complex128 finite identity
  checks for L13584: Fejer majorant and Psi(L, M) bound (M <= 12), exact
  tilt-free duality, closed-form omega_l, and first-bit splitting
  (l <= 10), Geom(log_2 3) filter dissipation and paired-cosine majorant
  (K <= 20 / 12), and the L1167 dyadic lift u_K = 3^K - 2^floor(1.4 K)
  (K <= 40).
tags: []
sources: []
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T08:47:43Z
---

# theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/evidence

[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|..]]

[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/evidence/main.py

Exit status 0 means every check passed. The default full run takes a few
seconds; `--quick` takes about one second with reduced sizes. Constants
and elementary inequalities are evaluated in 50-digit `mpmath`
arithmetic; the finite Fourier, duality, filter-dissipation,
paired-cosine, and dyadic-lift checks run in `float64`/`complex128`
arithmetic with explicit tolerances (`1e-11` to `1e-13`). The program
reads no external files and writes no files.

**What is checked.**

1. **50-digit constants and Step A inequalities.** Verifies
   `0.2946 < gamma_0 < 0.295`, `0.31528 < nu_*(gamma_0) < 0.31529 < 1`,
   `2^(-gamma_0) > 1 - theta`, `2 (1 - 2 theta/3) > 1`,
   `gamma_0 / 2 < 3/20`, `64/9 > 6`, and `6 (3/2)^(N/2) < 2^N` for
   `4 <= N < 20`.
2. **Fejer majorant and `Psi(L, M)` bound (clause (a1)).** Checks
   `d_r > 0`, `sum d_r^2 = D/2`, `Q(t) >= 1` on a 200-point grid of `I`,
   and `Psi(L, M) <= 2 * 2^(L-M) (1 + 2 S(L, M))` for all
   `1 <= L < M <= 12` (`<= 9` with `--quick`).
3. **Tilt-free duality, `omega_l`, and first-bit splitting (clause (b)).**
   Checks the closed form for `omega_l`, the exact duality identity
   (3.1) against brute-force enumeration of all `K`-subsets for
   `u in {1, 5, 7, -11}`, and the first-bit splitting recursion (3.3)
   for `w in {1, 2, 5, -7, 9}`, across `1 <= l <= 10` (`<= 7` with
   `--quick`).
4. **Filter energy dissipation and paired-cosine majorant (clause (c)).**
   Checks `E_(j-1) - E_j = ((1 - theta)/theta^2) ||D d_j||_2^2` and
   `W_j^+ <= C_diss (E_(j-1) - E_(j+1))` for `u in {1, 5, 7}` and
   `K in {4, 5, 6, 7, 8, 12, 20}` (`{4, 5, 6, 8}` with `--quick`), plus
   `sup_tau |Phi_K^(theta)(u, tau)| <= C_K^(theta)(u)` over a 2048-point
   FFT twist grid for `K <= 12` (`<= 8` with `--quick`).
5. **`L1167` dyadic lift (clause (d)).** For
   `u_K = 3^K - 2^(floor(1.4 K))` at `K in {10, 16, 24, 32, 40}`
   (`{10, 16, 24}` with `--quick`), checks `u_K > 0` odd and prime to
   `3`, nonvanishing conditional expectation
   `|E[e(-u_K X_K / 3^K) | B_K = k]| > 0.02`, and
   `|c_K^(theta)(k; u_K)| <= sqrt(E_K^(theta)(u_K))`.

**What the run cannot show.** The conditional bridges and asymptotic
statements of `L13584` rest on the written proof; finite checks confirm
the exact identities, constants, and bounds at small scales without
proving any conditional decay input.
