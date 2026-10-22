---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/evidence
title: Exact certificates for a complete affordable contact span
desc: |
  Prescribed binary words test saturated integer contact bases,
  the affordable-prefix price, projection and signed rounding.
  All literal and weight checks use the same resulting row.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T09:57:09Z
---

# Exact certificates for a complete affordable contact span

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) reconstructs the finite controls for
the [complete affordable-span construction](../_index.md).
It is author-recorded work by Plasma AI. It consumes the
explicit transition words in [words.json](assets/words.json),
which records each formula or retained-input prefix. The two
128-coefficient controls use exactly the first 127 transitions
of their named longer inputs; no check of the entire longer
word is claimed.

## Checked scope

The primitive border construction enforces every original
contact coefficient. For each final denominator basis K the
checker verifies A K^t=0, the exact rational kernel dimension,
and an integer right inverse KJ=I. Those identities prove
saturation independently of the proposed reduction algorithm.
It reconstructs the rational Gram factorization, checks both
reduction inequalities, and checks the last-admissible-length
cutoff and every selected generator's height.

The periodic 128-coefficient control has a full kernel of rank
34 and a complete affordable span of rank 33 at H=3^192.
Its selected generators already have height below H. This
proves equality with the actual affordable span for that case,
not only inclusion in an inflated span. Its projected width
exceeds 1/2. Every prescribed span has width at least 2^(-8).

Exact orthogonal projection provides the real direction. Signed
rounding then produces an integer row for which the checker
verifies the joint height, entire original contact, relative
width, bounded rational comparison, normalized integer weights
and every normalized kernel equation. Two distinct finite
rational tails test the cleared literal integer and its complete
2-adic divisibility. At least one literal form is nonzero.
These finite cylinders have no asserted infinite fixed seed.
The signed infinite nonvanishing implication rests on the proof
and its explicitly named premises.

A near-dependent pair on the constant word has individually
tiny evaluations but projected width exceeding 1/2. It tests
cancellation and the absence of a coefficient-conditioning
charge; no saturation claim is made for that pair. A separate
height-two binary control refutes the proposed factor-2q
bound for one additional contact. Its exact two projectors
and the orthogonal-loss formula are checked. Neither control
refutes the uniform final width target.

Doubling a certified integer basis is detected by the integral
right-inverse check. Changing a numerator constant is detected
by the original contact equations. Preconditions and exact
certificate checks fail explicitly, also under optimized Python.

## Execution and limits

From the repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/evidence/main.py
```

Default and `--quick` perform the same finite reconstruction.
Arithmetic uses integers and rational numbers, with one
python-flint thread from the pinned project environment.
The checker uses the shared Checker and parser. The
[runtime manifest](assets/runtime_closure.json) records its
observed repository imports and environment files, excluding
the launcher's non-file input. It reads only
its declared word asset and writes no files. Expected execution
is a few seconds. No optimizer status, floating-point rank,
cached lattice basis or cached successful output is accepted
as a certificate.

The universal prefix and projection statements are proved on
the owning page. These finite checks neither establish the
all-binary width bound, price whole-plateau root removal, nor
exclude a new arbitrary-choice class or settle L527.
