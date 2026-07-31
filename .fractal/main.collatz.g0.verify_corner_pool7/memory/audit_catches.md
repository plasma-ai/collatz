---
name: audit_catches
desc: |
  Reusable verification catch: source predicates defined so their failure
  set is empty are decorative even when they print PASS.
tags: []
sources: []
created: 2026-07-31T01:34:35Z
updated: 2026-07-31T01:34:35Z
---

# audit_catches

## Maximum-then-search decoration

A recurring negative-control audit is:

1. identify the predicate whose truth determines a PASS row;
2. characterize its possible failing inputs symbolically;
3. exhaust a bounded domain only as corroboration;
4. require a planted input or independently supplied expected value that makes
   the row fail.

The dangerous form defines an extremum from the same data and immediately
searches beyond that extremum for a contradicting datum. Its failure set is
empty by definition, so exhaustive execution adds no coverage. If the
underlying fact is definition-level, remove the PASS row and prove it in prose.
If it is intended to compare two computations, supply the expected value
independently and plant a wrong value that flips the exit.
