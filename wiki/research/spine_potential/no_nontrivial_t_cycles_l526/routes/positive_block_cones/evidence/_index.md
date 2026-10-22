---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence
desc: |
  Exact composition, adjacent-floor commutator and whole-gcd checks,
  with retained three-column, positive-refinement, mixed-sign coordinate
  and induced-return controls. Finite corroboration of the written
  arguments, not an unrestricted extraction theorem.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T04:16:10Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence/main.py
```

The deterministic full check takes a few seconds and uses exact integers
and rational numbers. It writes no files. `--quick` reduces the two
enumeration domains; it retains every named control.

The floor-word domain contains every coprime pair \((N,k)\) with
\(1\le N\le16\), \(0\le k\le N\), including the words
0 and 1. Every ordered determinant-one pair is checked for the exact
mediant word and adjacent exchange. For every same-sign pair, all mixed
prototype-label words of lengths 2 through 6 and all two-run counts from
1 through 4 are checked. The general-prototype domain contains all
nonempty binary words of length at most 5, paired in both orders on
the three switching patterns displayed in the code. These checks
include nonsmooth commutators and test the ratio bound at its actual
constant, not only the smooth special case.

The small controls are written explicitly in the mathematical pages
and in `main.py`: `0000101` with its three actual block weights,
the nonliteral column refinement of `00011`, the negative integral
word `011`, the positive transformed cycle `(8,3,5)` from `00111`,
the rational-refinement failure at the trivial word `10`,
and the mixed prototypes `01,1`. The latter's complete
run grid has 1 through 4 runs, each from 0 through 3, with at least
one homogeneous occurrence. Every cyclic boundary is checked for
the Cramer coordinate, inverse recovery, exact reduced denominator,
and the next-run exponent in the induced equation.

The checker recomputes chronological affine matrices and compares
their numerators with the direct positional sum. Every theorem check
survives Python optimization and returns a nonzero exit on failure.
The coefficient and residual negative controls distinguish retaining
the full weighted sum from discarding its kernel term. Universal
exclusion at the stated hypotheses rests on the written proof;
this program does not classify arbitrary integral itineraries.
