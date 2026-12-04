---
name: theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/evidence
desc: "Exact native growing-repeat, source-price, primitive-content and control checks."
tags: []
sources: []
created: 2026-10-29T01:23:39Z
updated: 2026-10-29T01:32:41Z
---

# theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/evidence

[[theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/_index|..]]

[[theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/evidence/main.py
```

The standard-library implementation and shared Checker use exact integers and
fractions and remain effective under Python optimization. The check normally
takes less than a second. It reconstructs one positive source for each of the
three native word pairs and each complemented orientation, preserving that
same source across s=1,2,4,8,16,32 and the complete 128-block prefix.
It verifies every native parity guard, all repeated-word affine identities,
primitive pole contents, initial-source bounds, and the exact relation to a
cleared source form obtained from the finite Thue–Morse product.

One-mismatch tests use s=4,8,16 and first differing positions 0,s/2,s-1 for
each pair. Their scope is the exact local precision loss, not a new infinite
counterorbit. The controls retain the 3x-1 cycles through 5 and 17 and the
5x+1 cycles through 13 and 17. Required finite inputs are the explicit words
and lengths in the driver; the residue construction is deterministic.

Each different finite fixture may use a different source. No limit of those
fixtures is used. The author-recorded proof, rather than the computation,
supplies the all-source and infinite-tape conclusions.
