---
name: theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence
desc: "Exact commutator identities, compressed full gcd, changed-map controls and five fixed-word selection tests."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence

[[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence/commutator.py|commutator.py]]: ...

[[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence/coverage.py|coverage.py]]: ...

[[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence/main.py
```

The default and `--quick` execute the same finite domain in a few
seconds. `commutator.py` verifies the exact identity and compares
the compressed gcd with direct computation on small words. It
then evaluates the full gcd for Q B^322522 using only the retained
finite block maps and modular exponentiation. It also preserves
the named rational clearings, unit and common-fixed-point cases,
and changed-sign and changed-multiplier integer controls.

`coverage.py` retains five fixed high words and enumerates every
cyclic rotation and repeated terminal-block factorization. It
checks exact commutator bounds on these words only. No uniform
selection theorem is inferred. All acceptance comparisons use
integers or fractions; floating output is descriptive only.
The check functions use `tools.Checker`, remain active under
`python -O`, and fail nonzero. No output cache is an input.
