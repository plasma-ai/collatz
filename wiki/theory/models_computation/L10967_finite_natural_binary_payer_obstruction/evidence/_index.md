---
name: theory/models_computation/L10967_finite_natural_binary_payer_obstruction/evidence
title: "L10967 exact finite evidence"
desc: "Exact junction, residue-tag, sparse-steering and rational-strip checks; their finite scope and replay command."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# L10967 exact finite evidence

[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|..]]

[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L10967_finite_natural_binary_payer_obstruction/evidence/main.py
```

`--quick` runs the same finite domain. Expected runtime is several seconds.
All inputs are deterministic constructions in the retained helpers. Arithmetic
is exact, with integers and fractions. No solver, network or Lean build is
needed. Failed predicates raise explicit exceptions, and the shared Checker
propagates every failure, including under `python -O`. Reports are written
only into ignored `output/`; a cached success report is never read as evidence.

The junction checks cover 454 upper junctions across 18 transformation
morphisms, with 87 valuation-lowering edits; eight ordinary moving-collar
families also check an auxiliary three-candidate guard construction. The
proof instead uses the directly tagged construction below. Six sparse
steering cases use moduli 27,81,243 and position strides 4,8,16, preserving
one source, distinct edited locations, both canonical ends and every
literal unit edge. The integer-denominator all-one counterexample is replayed.

The residue-tag checks compare 17,597 equal-fiber words across 18 morphisms.
Ten moving-collar families have denominators 1 or 7 and cancellation
exponents 20,24,40,80,160. They test fixed-depth paths and shorter allowed
paths whose primitive period 54 exceeds the tagged monoid size 24.
There are 329 further tagged junction cases, using run periods 1 through 24.

The rational-strip check makes 541,377 comparisons: all phases for reduced
odd denominators through 63, three integer parts and nine perturbations.
It checks 330 literal ordinary inverse paths at depths 1 through 12 and
pattern widths 1 through 12. Thirty-eight have no high source word beyond
the run and seven yield integer region coefficients. The largest denominator
is 2,176,250,895 and the largest discarded strip width is 34.

These finite checks do not enumerate all monoids or prove the asymptotic
barrier. The unbounded result rests on the written argument and its explicit
inputs. Complete native control cycles are checked by the separate
L10968 evidence. No independent verification tier is awarded.

`util/README.md` describes the files in `util/`.
