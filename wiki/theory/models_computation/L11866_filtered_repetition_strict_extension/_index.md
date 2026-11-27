---
name: theory/models_computation/L11866_filtered_repetition_strict_extension
desc: "A fixed two-term filter already excludes some no-000 formal tapes missed by ordinary repetition bills."
tags: []
sources: []
id: L11866
statement: |
  There is a probability law on binary tapes avoiding 000 under which
  the fixed filter c(x)=1+x^2 has repeated output words with unbounded
  bills 3m-log2(9/8)*v, while almost surely the corresponding bills
  over all ordinary unfiltered repetitions are bounded. In particular,
  a fixed-filter test strictly extends ordinary repetition coverage on
  formal tapes. No infinite positive integer realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11866_filtered_repetition_strict_extension

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11866_filtered_repetition_strict_extension/_proof|_proof]]: A fixed two-term filter already excludes some no-000 formal tapes missed by ordinary repetition bills; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

The construction distinguishes these symbolic certificates; it supplies
no all-integer coverage theorem.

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
