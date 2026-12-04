---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence
title: "Exact evidence for cyclic depth and complete-return tests"
desc: "Large primitive rational controls, a complete logarithm certificate, and independent cylinder-leaf replay."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for cyclic depth and complete-return tests

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/main.py
```

The full check uses exact Python integers and fractions and the shared
`tools.Checker`. It takes less than three minutes on an ordinary
workstation, writes no files, and leaves every check active under Python
optimization. The only required data file is
`assets/consumer_first_repeats.json`. Its cylinders and physical words
are mathematical inputs; cached success flags are not trusted.

The program checks:

- All 1965 coprime pairs 0<n<m<=80, their mechanical closing gcds and
  the exact full-rotation difference. The separate one-swap word at
  m=11,n=5 has raw gcd seven. Its complete 296-phase physical replay
  is also retained in
  [[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/_index|the block-lattice evidence]].
- Three formulaic large controls: the mechanical word A at m=4563,
  n=3085; A,A,B,B with B rotated by 3325; and A with swaps at positions
  zero and six. It checks every return and literal row, closing equality,
  exact valuations, positivity above one, reduced starting denominator,
  primitivity of the exponent word, and G=6. Odd exact rows and a
  denominator prime to six preserve reducedness at later phases.
  The physical counts are 124808,249616,124808. All depth-one floors
  have ratio greater than 7/4. The first control's complete depth-two
  and depth-three tests reject every phase; depth two exceeds the value
  by a factor greater than 450000.
- The weighted CRT minima for every t=11,...,80 and the explicit
  elementary tail inequalities for t>=81. Exact rational logarithm
  intervals then certify every m=1,...,111457, including the first
  scalar passing pair (111457,1524296).
- Both complete first-repeat cylinder partitions for S(6,66280) and
  S(6,67210): 375 leaves, pairwise disjoint, total mass one at each
  root, and 34 first repeats. Every retained physical prefix is replayed
  from its affine input cylinder. Repeated signatures, the absence of
  earlier repeats, the complete return maps and their slope signs are
  recomputed. The exact target counts test L10108's absorption into
  L2766 and its six residual cylinders. A first-repeat stopping rule
  alone proves no component closure.
- All 40000 multiples of five through 200000 in the declared signed
  shadow scan, and all 4096 post-zero pairs 1<=l<=256,1<=k<=16.
  Exhausting the 10000-row safety limit is a failure, never rejection.
  No claim is made outside these finite domains.

The infinite claims have separate proofs:
[[theory/g0_cycles/shifted_gcd/L10105_fixed_depth_near_balance/_index|L10105 gives the unbounded family]]
and [[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|L10106 supplies the finite reduction for the length bound]].
[[theory/g0_cycles/shifted_gcd/L10107_perturbed_mechanical_coprimality/_index|L10107 is refuted by its fixed finite word]].
[[theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction/_index|L10108 uses the complete cylinder partition and the held coalescence theorem]].
The program does not prove the global shifted-gcd bound, arbitrary mixed
closing, or exclusion of the consumer components beyond first repeats.

`assets/README.md` describes the files in `assets/`.
