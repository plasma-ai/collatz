---
name: theory/g2_divergence/L13625_padic_order_one_mahler_two_block/evidence
desc: |
  Exact integer and Fraction verification for L13625: order-1 k-Mahler
  identities through degree 200 across all named families, 250-bit 2-adic
  balanced-pair collapse of Thue-Morse on L1206, and explicit auxiliary
  series E(z) certifying v_2(E(q^(k^h))) = v_2(c_r) + L r k^h on
  Thue-Morse and Cantor (3, {0, 2}).
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13625_padic_order_one_mahler_two_block/evidence

[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|..]]

[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) uses pure exact Python `int`
and `Fraction` arithmetic (zero floating point) to verify:

1. Order-1 `k`-Mahler functional equations `P(z) f(z) = Q(z) f(z^k) + T(z)`
   and nonvanishing `Q(q^(k^t)) != 0` (`q in {8/9, 128/243}`, `t = 0..4`)
   through degree `200` (`100` in `--quick`) for Cantor `(3, {0, 2})`,
   Cantor `(10, {0..8})`, even-base digit-sum parity (`k = 2, 4, 6`),
   Regular Paperfolding, Period-Doubling, and Fredholm (`k = 2, 3`).
2. Exact `2`-adic balanced-pair collapse of Thue-Morse on `L1206`
   modulo `2^250` (`2^120` in `--quick`) against direct backward block
   composition.
3. Explicit Gaussian-elimination construction of the auxiliary series
   `E(z) = sum_(j=0)^2 A_j(z) f(z)^j` (`deg A_j <= 2`, vanishing order
   `r >= 8`) on Thue-Morse (`k = 2`) and Cantor `(3, {0, 2})` (`k = 3`),
   verifying exact `2`-adic valuation `v_2(E(q^(k^h))) = v_2(c_r) + L r k^h`
   at `q = 8/9`, `h in {2, 3}`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13625_padic_order_one_mahler_two_block/evidence/main.py
```
