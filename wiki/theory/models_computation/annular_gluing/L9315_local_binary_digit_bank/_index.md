---
name: theory/models_computation/annular_gluing/L9315_local_binary_digit_bank
title: "Fixed local digit banks for native binary steps"
desc: "Exact native rational duals refute nonnegative base 128 digit banks and globally lower-bounded ordered binary window banks of widths 4 and 8."
tags: []
sources: []
id: L9315
statement: "There exists a fixed function V(k,delta), with real phase constants, of at least one of these forms: a sum of nonnegative phase-dependent weights of the canonical base 128 digits of k; or a sum of real phase-dependent weights of all contiguous width-w windows of 0^(w-1)bin(k)0^(w-1), for w=4 or w=8, with the resulting function bounded below on all legal native sources. It satisfies V(k,delta)-V(k',delta')>=1 for every positive integer pair and phases in {0,1} satisfying 128k'-243k=delta'-delta and 128k-delta=106 modulo 115."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T16:01:16Z
---

# Fixed local digit banks for native binary steps

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9315_local_binary_digit_bank/_refutation|_refutation]]: Rational summation certificates and a de Bruijn reweighting argument at the three specified feature scopes.

[[theory/models_computation/annular_gluing/L9315_local_binary_digit_bank/evidence/_index|evidence/]]: Exact retained checks selected from the binary integer-clock evidence owner, with full coverage and limitations stated there.

***

The [refutation](_refutation.md) uses three exact positive rational duals,
with 245,18 and 258 native transition atoms. It first refutes nonnegative
weights, then uses a de Bruijn potential to cover the globally
lower-bounded signed window forms in the statement.

All coefficients are fixed across sources. An arbitrary original-only
offset cancels from a transition inequality. Original-dependent
coefficients, position-dependent features and widths other than4 or8 are
outside this claim. In particular this is not a refutation of
[[theory/models_computation/annular_gluing/L9313_binary_source_height/_index|the uniform native height supplier]]
or of Collatz. The
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|binary-clock construction]] states
the surviving arithmetic-separation gap.

## Roadmap

The stated three-form existence claim is refuted. A source-sensitive
reserve requires structure beyond these fixed local features.

## Standing and verification

Author-recorded, tier0. No independent review or Lean warrant. From the
repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9315_local_binary_digit_bank/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/_index|exact witness specification]]
records all inputs and their limits. No floating infeasibility status is
used as evidence.
