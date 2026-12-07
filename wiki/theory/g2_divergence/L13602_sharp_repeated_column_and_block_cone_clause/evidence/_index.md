---
name: theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/evidence
desc: |
  Exact integer, rational, and 256-bit arb checks for L13602: L328
  distinct-carries and L_0 != 0 thresholds, exact carry recurrence,
  and all certified repeated-column and repeated-block height floors
  across r in {2, 3, 4, 5, 6, 8, 10, 17, 20, 30, 100}.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/evidence

[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|..]]

[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/evidence/main.py --quick
```

## What is checked

Using exact integer/rational arithmetic and 256-bit `flint.arb`,
[main.py](main.py) verifies:

- **Clause (a) `L328` thresholds and synthetic carry recurrence:**
  `720 * 5001 * 5000^26.6 < 2^4500`, derivative positivity for
  `d >= 5000`, and exact integer carry recurrence on a synthetic
  4-column modulus-120 candidate.
- **Clause (b) sharp repeated-column floors:** `L328` kill threshold
  `720 * 5000^13.3 < 2^2500`, `A = 0` floors (`r = 2, 3, 4, 5, 10, 20, 100`,
  hitting `> 0.3858` at `r = 2`, `> 0.2388` at `r = 3`, `> 0.3410` at
  `r = 10`, `> 0.3653` at `r = 20`), arbitrary-`A` floors (`r = 3`
  `> 0.1717 > 1/6`, `r = 2, r >= 4` `> 0.195`), and `v >= 1` floor
  `> 0.239`.
- **Clause (c) sharp repeated-block floors (`r >= 5`):** `B'/P < 11/10000`,
  Case 1 dominance over Case 2 and `L_0 = 0` branch for all
  `r in {5, 6, 8, 10, 17, 30, 100}`, and exact standard-modulus floors
  (`0.1270 / 0.2310` at `r = 5`, `0.1420 / 0.2626` at `r = 6`,
  `0.1796 / 0.3474` at `r = 17`).

## What is not checked

Finite parameter sweeps verify the constants and inequalities across
the tested copy counts; the universal claims for all `d >= 5000`,
`M >= 100`, and `r >= 5` follow from the written proof consuming `L328`.
