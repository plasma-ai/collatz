---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence
title: "Primitive-selection evidence"
desc: "Exact certificate replay for integer positive suffixes, bounded rounding, coordinate-margin barriers, complemented prefixes and shadow controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:05:34Z
---

# Primitive-selection evidence

[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|..]]

[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/main.py
```

The default and quick modes have identical coverage. Expected runtime
is under one minute. Required dependencies are the repository Python
environment and python-flint for exact small determinants and literal
native helpers. The entry point uses integer and Fraction arithmetic;
it runs no real optimization, lattice reduction or discovery search.

The assets retain16 integer selections, seven real points with their
short integer spans and rounded outputs, four complete coordinate-margin
failure/repair pairs,24 complemented-prefix prices, five linear-width
baselines and the two paired-window certificates. Real points were
proposed by finite optimization; no optimality is claimed. All ordinary
originals, complete words and terminal digits needed for replay are
retained by path. The checker fails explicitly under python -O too.

The pure algebraic shadow test regenerates its3744 small multiplier
cases and30 delayed-coefficient controls. The3/2 positive recurrence,
negative fixed point, full-alphabet costs and native-five multiplier are
separate controls. The entry point checks each literal native binary
path, including the GE first normalization and next-block guard.

These are author finite checks of the
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|selection argument and open supplier]].
They supply neither an asymptotic bound nor independent verification.
No success cache is consumed and no disposable output is required.

The author replay under Python optimization reports
`ALL CHECKS PASS (5 checks)`. Its five groups cover integer selection,
rounding and duals, coordinate margins, complemented prefixes, and
shadow controls. This observation does not replace rerunning the entry
point or verify the missing asymptotic supplier.
