---
name: theory/models_computation/annular_gluing/L9314_finite_binary_source_height
title: "Finite native binary source-height bound"
desc: "Complete exact minimization proves k>=64^t for every native binary prefix with0<=t<=41 signed steps."
tags: []
sources: []
id: L9314
statement: "For every integer 0<=t<=41 and positive integers k_0,...,k_t with phases delta_0,...,delta_t in {0,1}, if 128k_(i+1)-243k_i=delta_(i+1)-delta_i for 0<=i<t and 128k_i-delta_i=106 modulo 115 for 0<=i<=t, then k_0>=64^t."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T16:01:16Z
---

# Finite native binary source-height bound

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9314_finite_binary_source_height/_proof|_proof]]: Reduction of all native phase-labelled prefixes to a complete cyclic half-sum search, with independent cylinder cross-checks.

[[theory/models_computation/annular_gluing/L9314_finite_binary_source_height/evidence/_index|evidence/]]: Exact retained checks selected from the binary integer-clock evidence owner, with full coverage and limitations stated there.

***

The [proof](_proof.md) reduces the universal finite-length claim to exact
least-residue calculations. It enumerates all words by two half tables;
it does not scan a bounded initial-integer range and extrapolate.

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|binary-clock argument]] uses this
as a first test of [[theory/models_computation/annular_gluing/L9313_binary_source_height/_index|uniform GH]], which remains open.
There is no deduction of GE_bin or Collatz from this finite theorem.

## Roadmap

The stated finite range is closed. Its uniform extension is L9313.

## Standing and verification

Author-recorded, tier0. No independent review or Lean warrant. From the
repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9314_finite_binary_source_height/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/_index|evidence specification]] gives
the arithmetic model, full range and reduced quick mode.
