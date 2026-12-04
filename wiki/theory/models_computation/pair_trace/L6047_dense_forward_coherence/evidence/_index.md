---
name: theory/models_computation/pair_trace/L6047_dense_forward_coherence/evidence
desc: "the dense real-coherence counterexample and exact repair tests."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:09:29Z
---

# theory/models_computation/pair_trace/L6047_dense_forward_coherence/evidence

[[theory/models_computation/pair_trace/L6047_dense_forward_coherence/_index|..]]

[[theory/models_computation/pair_trace/L6047_dense_forward_coherence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6047_dense_forward_coherence/evidence/main.py
```

The 160-block rational shadow, its exact denominator and initial parity mismatch, the induced integer branches, the balanced-pair interval arithmetic, and complete repeated-prefix divisibility are recomputed from literal inputs. The infinite counterexample is proved in the text; finite checks do not establish an infinite integer orbit or consume an external rationality theorem.

Default and quick modes run the same obligations, normally under ten
seconds and below 1 GiB. All comparisons are exact integer or rational
arithmetic. Checks remain active under optimized Python. No scratch
artifact or cached success is read. This is author evidence and adds
no independent verification tier.
