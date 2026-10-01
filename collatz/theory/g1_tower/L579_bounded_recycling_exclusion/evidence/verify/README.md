---
name: theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/README
title: L579 independent attack harness
desc: |
  Run sheet for the independent L579 attack harness: the exact rerun
  command, structural disjointness from the author route (Cartesian
  (a,b) carry grid covering both signs, exact-fraction telescope
  product), the per-leg mutation failing inputs, and the
  integer-power certificate refuting the statement's literal 0.42P
  asymptotic.
tags: []
sources: []
created: 2026-07-29T23:41:42Z
updated: 2026-09-05T00:54:50Z
---

# L579 independent attack harness

***

Exact rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --a-max 60 \
  --b-max 60 \
  --odd-max 15 \
  --carry-max 15 \
  --threshold-search-cap 1000 \
  --output /tmp/L579_verify_results.json
```

The run writes its summary to the `--output` path given on the command
line; no run output is committed, and a cached summary warrants nothing.

All bounds are explicit. Every verdict-bearing calculation uses Python
integers or `Fraction`; no floating-point approximation decides a check.

## Structural disjointness

The frozen author evidence advances raw shortcut-\(T\) orbits, fixes \(b\) in
the recurrence grid and tests whether a quotient is a power of two, and checks
the bank telescope through one cross-multiplied integer accumulator. This
harness jumps anchor-to-anchor, generates the signed carry \(c\) from a
Cartesian \((a,b)\) grid (covering both carry signs), and checks the telescope
as a direct product of exact fractions. These routes do not share the author’s
transition, solution-generation, or telescope accumulator bug classes.

The orbit battery contains every seed through 1500, 27, 703, 26623, and all
twelve saturation skeletons \(2^N-1,2^N-3,2^N-5\) for
\(N\in\{32,64,128,256\}\).

## Failing inputs

The run prints a concrete failure for each mutation: delete the factor \(3\)
from recurrence sparsity, delete LTE’s \(+1\), reverse THEOREM U’s carry,
lower each certified \(d^*\) upper bound by one, and replace the telescope
error bound \(N+1\) by \(N\). Any true-check disagreement exits nonzero with
the exact seed/type.

The asymptotic attack itself is certified by integer powers. The true leading
coefficient for \(d^*/P\) is
\(\alpha=\log_3(\log_2 3)\). The inequalities
\(3^{200}<2^{317}\) and \((317/200)^{50}<3^{21}\) prove
\(\alpha<21/50=0.42\), so literal asymptotic equivalence to \(0.42P\) is
false. More decisively, the statement also applies that asymptotic to
\(\max(D_0,G,d^*)\) without fixing an inventory: at \(B=1\), \(P=G\) and
\(\log_2 3<8/5\) gives \(D_0>5G/3\), which cannot be asymptotic to
\((21/50)G\).
