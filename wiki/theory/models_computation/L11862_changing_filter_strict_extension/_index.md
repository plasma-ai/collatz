---
name: theory/models_computation/L11862_changing_filter_strict_extension
desc: "Changing nonnegative two-term filters exclude formal tapes that almost surely evade every fixed integer-filter repetition test."
tags: []
sources: []
id: L11862
statement: |
  There is a probability law on binary tapes avoiding both 000 and 111
  such that every tape has nonnegative integer filters c_k, including
  their starting shifts, with constant outputs of lengths m_k+1 and
  8^(m_k+1)/c_k(9/8) tending to infinity. With probability one under
  this same law, for every fixed nonzero integer polynomial c, the
  quantities 3h-log2(9/8)*v over its repeated filtered words of length
  h>=1 at starts 0<=u<v are bounded. The tapes are formal codes;
  no infinite positive integer realization is asserted.
status: proved
tier: 0
depends_on: [L11859]
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11862_changing_filter_strict_extension

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11862_changing_filter_strict_extension/_proof|_proof]]: Changing nonnegative two-term filters exclude formal tapes that almost surely evade every fixed integer-filter repetition test; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

This separates changing-filter coverage from the union of all fixed-filter
repetition exclusions. The probability law is specified in the proof.

The argument is in [_proof.md](_proof.md). Its finite witnesses and checks
belong to the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/_index|integer-source evidence owner]].
The analytic proof, rather than a finite sample, supports any infinite or
almost-sure conclusion.

## How to verify

Read the statement and proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py
```

The evidence page identifies the exact finite coverage and limitations.

## Roadmap

The stated result has an author-recorded proof. Independent review remains
outstanding. Its use in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]]
does not discharge original-integer coverage or the full boundedness consumer.
