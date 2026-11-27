---
name: theory/g1_tower/L3160_repeated_reset_compression/evidence
desc: |
  Exact affine compression, signed subsums, finite realizers,
  repeated-block roots, and control-map diagnostics.
tags: []
sources: []
created: 2026-10-26T05:36:04Z
updated: 2026-10-26T05:37:46Z
---

# theory/g1_tower/L3160_repeated_reset_compression/evidence

[[theory/g1_tower/L3160_repeated_reset_compression/_index|..]]

[[theory/g1_tower/L3160_repeated_reset_compression/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3160_repeated_reset_compression/evidence/main.py
```

The same full domain runs under `python -O`. It uses the shared `Checker`,
exact Python integers and `Fraction`, with no assets or external process.
Runtime is a few seconds. A failed obligation exits nonzero. There is no
reduced mode and no output file is required.

The checker constructs legal finite bank realizers and verifies the compressed
identity for increasing constant-depth blocks of widths 1 through 4, with
each repetition count 1 through 3. It enumerates every signed subsum there.
It separately tests nonmonotone depths in {2,3,4}, widths 1 through 4,
with repetition count 2, leading-term protection above 72, and removal of
zero subsums. Base words of widths 1 through 4 over {2,3,4}, repeated
1, 2 and 4 times, test composition and the fixed-point interval (1,9].

Single constant-depth runs use depths 2 through 8 and lengths 1 through 8.
Their exact root-bearing divisibility is checked before any lower bound.
The depth-1 3x+1 and depth-2 3x-1 bank-1 cyclic controls retain their zero
linear forms; the 5x+1 depth-2 gap-3 control retains its actual-state filter.
Geometric-plateau and h=3 mass ratios are finite diagnostics only.

For h=3 at q=2,3,5,10,20,40, the checker uses the least common denominator
and verifies the exact outside-product formula and absence of a common
outside factor among all correction coefficients. These checks support the
[research obstruction](../../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression.md);
they are not an extrapolated proof of a limit.

The owner is [[theory/g1_tower/L3160_repeated_reset_compression/_index|L3160's fixed-term theorem]].
Its infinite criterion and geometric-sum asymptotic are proved in prose.
The program does not prove Evertse's published inequality, bound its changing
dimension constant, or verify a full H1 exclusion. Finite realizers vary with
the requested word and never stand for one infinite integer orbit.
