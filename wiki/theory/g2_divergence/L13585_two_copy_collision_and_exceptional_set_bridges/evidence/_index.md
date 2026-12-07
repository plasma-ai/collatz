---
name: theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/evidence
desc: |
  256-bit flint.arb constant enclosures and finite verification checks
  for L13585: double-Parseval identity, monotonicity, and diagonal mass
  at K = 4 and U in {1, 2, 4, 8}, physical-space top-bit Parseval
  identity on Z/2^l Z at l = 8 and l = 10, and threshold/index
  inequalities of clauses (b) and (c).
tags: []
sources: []
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T08:47:43Z
---

# theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/evidence

[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|..]]

[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/evidence/main.py

Exit status 0 means every check passed. The default full run takes a few
seconds; `--quick` takes under one second with reduced truncation and
sizes. Constants and elementary inequalities are certified in 256-bit
`flint.arb` ball arithmetic; finite Parseval checks run in
`float64`/`complex128` arithmetic with explicit tolerances (`1e-11` to
`1e-13` in full mode; `1e-10` on the reduced `b_max = 14` truncation in
`--quick`). The program reads no external files and writes no files.

**What is checked.**

1. **256-bit `flint.arb` constants.** Encloses `gamma_0`, `zeta`,
   `Omega`, `theta/(2 - theta)`, `-log_2(theta/(2 - theta))`, and
   `-log_2(theta^2 + (1 - theta)^2)`, and certifies `2 gamma_0 - 1/4 > 1/3`,
   `2 zeta - 3/4 > 1/3`, and `eta* < h`.
2. **Double-Parseval identity, monotonicity, and diagonal mass (clause
   (a)).** At `K = 4` and `U in {1, 2, 4, 8}`, compares the dynamic
   program for `2 sum_(u=1)^(U-1) (1 - u/U) E_K^(theta)(u)` (`H = 4K + 60`)
   against brute-force two-copy Fejer enumeration truncated at `b_i <= 18`
   (`b_i <= 14` with `--quick`), checks `E_K(U)` nondecreasing in `U`,
   and checks the exact diagonal mass `(theta/(2 - theta))^K`.
3. **Physical-space top-bit Parseval identity.** Verifies the direct
   `O(2^(2l))` two-copy Fejer identity on `Z/2^l Z` at `l = 8`, the
   FFT-autocorrelation check at `l = 10` (skipped under `--quick`), and
   the diagonal mass `(theta^2 + (1 - theta)^2)^l` for `U in {1, 2, 4, 8}`.
4. **Threshold and index inequalities (clauses (b) and (c)).** Checks
   `K >= K_*` and `ceil(2^(a l + 1)) <= floor(2^(a' K))` across a grid
   of `(a', K_*, l, K)` for clause (b), and checks `2 <= j <= N//2`,
   `l - N - 1 < a l`, and `j - 1 - c N < 0` across a grid of
   `(a, c, N, l)` for clause (c).

**What the run cannot show.** Clauses (b) and (c) are conditional
asymptotic bridges resting on the written proof; finite checks confirm
the underlying Parseval identities, constants, and threshold bounds
without proving either conditional input.
