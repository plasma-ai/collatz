---
name: theory/models_computation/pair_trace/L1410_near_return_chains/evidence
desc: "Exact certificates for stacked near-return first descents with fixed valuation pairs and nested low bits."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T00:49:58Z
---

# theory/models_computation/pair_trace/L1410_near_return_chains/evidence

[[theory/models_computation/pair_trace/L1410_near_return_chains/_index|..]]

[[theory/models_computation/pair_trace/L1410_near_return_chains/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1410_near_return_chains/evidence/main.py
~~~

The full deterministic check certifies four one-sided rational brackets
and constructs nine chains at L=8,65,485,24727. For each it verifies the
block word, the expanding proper prefixes, the intercept bound, every
parity bit and proper prefix of every used block, each first descent and
contraction, both endpoint valuation pairs and agreement modulo
2^((K-k)L), with exact Python integers. Nine further constructions check
the fixed-modulus extension at the pairs listed in the proof, verifying
each first descent and both endpoint valuations and residues. All inputs occur in the script;
no files are written and no external data is needed. Expected runtime is
a few seconds and memory below 1 GiB. Failures return nonzero under
Python -O.

These are finite certificates for the construction, not independent
verification of its infinite or all-function quantifiers.
