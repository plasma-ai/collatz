---
name: theory/g1_tower/L13621_log_depth_partial_tube_exclusion/evidence
desc: |
  Certified 133-bit flint.arb verification for L13621: rigorous
  tail-bracketed C_chain = 2.507486475969... (J = 150, tail <= 3 * 2^(-150)),
  full-plateau threshold > 1016/10000, partial-tube threshold < 7504/10000,
  and balanced-density thresholds 0.14564822... and 0.65372214... .
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13621_log_depth_partial_tube_exclusion/evidence

[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|..]]

[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 40-digit (~133-bit)
certified `flint.arb` ball arithmetic to verify:

1. Exact floor certification for every term `1 - j alpha` (`1 <= j <= 150`)
   and rigorous tail enclosure `C_chain in (2.507486475969, 2.507486475970)`
   with tail `<= 3 * 2^(-150)`.
2. Arbitrary-slope thresholds:
   - Full plateau (`delta = 1`): `alpha/(2 + C_chain) - 1/4 in (0.10162889, 0.10162890) > 1016/10000`.
   - Partial tube (`Delta* = 0`): `(3 + C_chain)/(4 alpha + 1) in (0.75035409, 0.75035410) < 7504/10000`.
3. Balanced-density thresholds (`avg b_t <= 1/2`):
   - Full plateau (`delta = 1`): `(5/4) alpha/(5/2 + C_chain) - 1/4 in (0.14564822, 0.14564823)`.
   - Partial tube (`Delta* = 0`): `(3 + C_chain)/(5 alpha + 1/2) in (0.65372214, 0.65372215)`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13621_log_depth_partial_tube_exclusion/evidence/main.py
```
