---
name: theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/evidence
desc: |
  Certified 133-bit flint.arb Sturmian cut enumeration and exact Python
  integer verification for L13618: all five finite facts of fixed_lag (b),
  (B_12, B_17) minimal starts (2167070, 626262302), exhaustive 11,124 x
  565,353 cluster uniqueness, and exact 119-step / 120-step word and
  bridge counts.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/evidence

[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|..]]

[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 40-digit (~133-bit)
certified `flint.arb` Sturmian cut separation and exact integer
arithmetic to verify:

1. Exact enumeration of all `221` length-`220` clean lists (all contain
   the length-`55` phase-`0` marker) and all `331` length-`330` clean
   lists (yielding exactly `rb_53` and `rb_94`).
2. Exact track verification of both `rb_53` and `rb_94` giant starts,
   primitive factorization `rb_53 = B_12^3 B_17` and
   `rb_94 = B_12^2 B_17 B_12^3 B_17`, minimal starts `x_12 = 2167070`
   and `x_17 = 626262302`, and the 359-step CRT chain yielding `1,440`
   pairwise distinct odd values within span `215`.
3. Exhaustive classification of all `11,124` self-loop words of `B_12`
   and (in full mode) all `565,353` self-loop words of `B_17`, proving
   uniqueness of `(x_0 = 6 mod 8, {0, 78, 94, 126})` among simultaneous
   self-returning clusters of size `>= 4`.
4. Exact 119-step (`120`-site) and 120-step (`121`-site) word and bridge
   counts across all `120` / `121` clean lists, matching the 41-digit
   minimum bridge count and enclosing `gamma_1` and `gamma_2`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/evidence/main.py
```
