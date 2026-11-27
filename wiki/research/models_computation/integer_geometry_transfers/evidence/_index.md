---
name: research/models_computation/integer_geometry_transfers/evidence
title: "Exact integer-transfer checks"
desc: "Complete short-block exhaustion, control-cycle reconstructions, local interpolation tests, and finite conditional period consumers."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# Exact integer-transfer checks

[[research/models_computation/integer_geometry_transfers/_index|..]]

[[research/models_computation/integer_geometry_transfers/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/evidence/main.py

The full check uses Python integers and Fraction, with the shared tools
package. Inputs are embedded in the retained helpers. No PDF, network,
scratch file, or saved output is needed. Runtime is a few seconds; there
is no reduced mode. Failed obligations exit nonzero, including under -O.

The checker reconstructs all four requested integer controls, rational
cycles through 19/5, 5/7, and 19/37, the complete block-rule classifications
at widths 2, 3, and 4, and 636 comparisons of two exact reconstruction
methods with successor identities. Width one follows by padding with an
ignored second input. It checks the XOR witnesses at widths 2 through 21;
the unbounded statement has a separate parity-word proof. It also checks
the incomplete chart on starts 1 through 26 and its failure at 27.

Polynomial tests cover full-cycle residue conflicts, fixed-iterate
witnesses for h=1 through 16, odd-cycle Lagrange coefficients and
nonexpansion, and the single orbit of 27 containing 31 and 121. The finite
consumers enumerate all 606 binary words at lengths 1, 2, 3, 4, 6, 9 and
all 49642 positive exponent vectors at those odd lengths with total at
most twice the length. The latter bound is justified on actual positive
integer cycles in the mathematical note.

These are author checks. The two reconstruction methods are not an
independent review. The finite consumers do not establish that an arbitrary
Collatz cycle has one of the source theorem's permitted polynomial periods.
