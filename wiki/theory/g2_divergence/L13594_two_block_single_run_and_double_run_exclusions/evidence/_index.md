---
name: theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/evidence
desc: |
  Exact integer/Fraction and 256-bit flint.arb verification for L13594:
  exponential-gap thresholds and positive-entropy lower bounds for
  L1206, L9960, and L9400, prefix-freeness, ord_(2^E)(3) = 2^(E-2) for
  3 <= E <= 25, growth-envelope induction, and exact double-run
  congruences on finite positive integer segments.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/evidence

[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|..]]

[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs
take under one second. Thresholds and entropy bounds are certified in
256-bit `flint.arb` ball arithmetic; all order, prefix-freeness,
growth-envelope, and double-run congruence checks run in exact Python
`int`/`Fraction` arithmetic. The program reads no external files and
writes no files.

**What is checked.**

1. **256-bit `flint.arb` thresholds and entropy lower bounds.**
   Certifies the exponential-gap ratios `(O_a log_2 3)/L_a` and
   positive-entropy ceilings `L_a / (L_a + g_max)` for `L1206` (`B_0`
   and `B_1`), `L9960`, and `L9400`.
2. **Prefix-freeness and `ord_(2^E)(3) = 2^(E - 2)`.** Verifies
   prefix-freeness of `{B_0, B_1}` for `L1206`, `L9960`, and `L9400`,
   and checks `3^(2^(E-2)) == 1 (mod 2^E)` and
   `3^(2^(E-3)) != 1 (mod 2^E)` for `3 <= E <= 25` (`<= 16` with
   `--quick`).
3. **Growth-envelope induction and double-run congruences.** Constructs
   genuine positive integers following `B_0^(k+1) B_1^(k'+1)` (`k = k' = 2`)
   for `L1206`, `L9960`, and `L9400`, simulates every block step in
   exact integers, checks `|x_(m+1)| + c_0 <= rho_(a_m) (|x_m| + c_0)`,
   and verifies exact divisibility `2^(L_0(k+1)) | (D_0 x_j + C_0)`,
   `v_2(M) = v_*`, and congruence (3.1).

**What the run cannot show.** Infinite-tail irrationality and integer
exclusions rest on the written proof; finite checks verify the
constants, group orders, and exact congruence machinery.
