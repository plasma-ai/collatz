---
name: theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/evidence
desc: |
  Exact int/Fraction and 256-bit flint.arb verification for L13624:
  alpha = 1.02 margin beating elementary single-gap thresholds on L1206,
  L9960, and L9400, exact integer vector x_K primitivity, 3-adic
  divisibility, and exact S-product identities.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/evidence

[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|..]]

[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 256-bit `flint.arb` ball arithmetic to verify:

1. For `L1206`, `L9960`, and `L9400`, the growth ratio `alpha = 1.02`
   lies strictly below the elementary single-gap thresholds
   `(O_0 log_2 3) / L_0` (`1.02556...`, `1.05664...`, `1.13211...`), yet
   choosing `m` with `1.02^(m + 1) > (O_0 log_2 3) / L_0` gives strictly
   positive multi-gap margin `delta > 0.002` and `min_gap >= 40` at
   `K = 600` on `I_k = floor(1.02^k) + k`.
2. Exact integer vector `x_K in Z^(m + 2)` construction (`K = 12, m = 2`)
   verifies `x_(-1) in Z`, primitivity `gcd(x_0, x_m) = 1`, exact
   `3^(P_K - P_(K - m))` divisibility of `x_(-1)`, and exact
   `{2, 3}`-unit factorization of every `x_j`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/evidence/main.py
```
