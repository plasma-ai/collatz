---
name: research/models_computation/source_jet_filters/evidence
title: "Exact evidence for source filters"
desc: "Deterministic integer and rational checks of source jets, full native prices, saturated symbolic lattices and explicit zero-value controls."
tags: []
sources: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Exact evidence for source filters

[[research/models_computation/source_jet_filters/_index|..]]

[[research/models_computation/source_jet_filters/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/models_computation/source_jet_filters/evidence/main.py`.
The same command with `python -O` retains every mathematical obligation.
The default is the full finite domain; there is no quick mode. It uses
Python integers, fractions and python-flint from the repository environment.
The retained checks take a few seconds on the development machine; allow
a few minutes on slower machines. No network, private files or floating
optimization is required.

The exact input `assets/windows.json` holds fifteen finite windows:
twelve symbolic windows and three positive3/2 controls. Nine symbolic
windows are nested triples at the same original within each native ratio;
three more use constant or periodic9/8 words. Twelve windows also carry
both source-jet kernel bases, giving24 jet lattices. The retained vectors
are candidate inputs discovered by exact lattice reduction. The checker
independently verifies their membership, full rational rank and primitive
integer row lattice using Smith form; it does not trust a saved rank or
success flag.

Checks include literal native parity guards, endpoint recurrences, symbolic
polynomial and conductor identities, the exact saturation refund, weighted
Gram comparison, both jet bounds, bounded real decompositions, all cleared
original coefficients, their entire gcds and resulting dyadic precision.
The symbolic sign count and the fixed3/2 positive-zero counts are
recomputed. No reported logarithmic size is used as an exact premise.

`assets/controls.json` contains three exact positive-cone dual separators,
three fixed-separator native prefixes, a unit-leading-coordinate witness
whose dominance shortcut is impossible, sixteen native correction cases and
eight full original primitive pairs. For the native cases the checker uses
the retained selected row on sources27 and871 and an explicit periodic
difference row on each control cycle, in degrees1 and2. It replays all
literal cycles and every correction identity. It does not claim to rerun
the exploratory search for every possible kernel basis or optimum.

The mathematical proofs of
[[theory/models_computation/L11168_binary_quadratic_source_jets/_index|L11168]],
[[theory/models_computation/L11169_short_source_identity_filters/_index|L11169]]
and [[theory/models_computation/L11170_native_correction_filters/_index|L11170]]
establish their universal clauses. These finite witnesses test the exact
interfaces and failed shortcuts; they do not supply an infinite native
source or a uniform nonzero-direction estimate. All standing is author
recorded, with no independent review or Lean claim.
