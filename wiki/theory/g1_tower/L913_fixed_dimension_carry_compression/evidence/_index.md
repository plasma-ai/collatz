---
name: theory/g1_tower/L913_fixed_dimension_carry_compression/evidence
desc: |
  Exact positive-prefix checks of the compressed equation, its primitive
  and nondegenerate form, the grouped carry valuations and prime-to-6
  content, with an admissible seed-111 tuple and finite staircase and
  escape controls. No numerical verification of the external finiteness
  theorem or whole-H1 demand is claimed.
tags: []
sources: []
created: 2026-10-20T23:28:50Z
updated: 2026-10-20T23:28:50Z
---

# theory/g1_tower/L913_fixed_dimension_carry_compression/evidence

[[theory/g1_tower/L913_fixed_dimension_carry_compression/_index|..]]

[[theory/g1_tower/L913_fixed_dimension_carry_compression/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L913_fixed_dimension_carry_compression/evidence/main.py`.
The default and `--quick` modes have the same finite domain and take about
a second. The driver writes no files; failures produce a nonzero exit,
including under `python -O`.

The 729 lists in {2,3,5}^6 and four longer fixed depth schedules are each
realized by two positive integer lifts. The actual shortcut orbit checks
the depths and gap-one convention before the compressed equation is
tested at h=1 and h=2. An explicit subset check tests nondegeneracy;
integer valuations test exactly how much of the grouped carry can be
removed. Mutations try an extra factor of 3 and an invalid geometric-series
constant. Four consecutive-group partitions of each prefix test the
groupwise content bounds and primitive normalization; seed 1019 has
nontrivial divisor 17, so this normalization is substantive. The retained
seed 111 supplies a nonempty finite instance of the source's height
condition, while its final source fails the pd hypothesis of the
canonical-landing corollary.

The near-critical staircase reproduces the existing positive completion,
and finite geometric prefixes demonstrate that the asymptotic corollary
cannot be used as a finite-prefix exclusion. The escape statistic is
bounded by exact rational enclosures. These checks support the finite
algebra and distinguish scopes; the proof and its disclosed Evertse
premise carry the infinite conclusions.
