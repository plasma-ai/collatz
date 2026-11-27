---
name: theory/models_computation/pair_trace/L1409_first_descent_obstruction/evidence
desc: "Exact parity-residue, first-descent and valuation certificates for the scoped logarithmic block obstruction."
tags: []
sources: []
created: 2026-10-24T22:50:00Z
updated: 2026-10-24T22:51:42Z
---

# theory/models_computation/pair_trace/L1409_first_descent_obstruction/evidence

[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1409_first_descent_obstruction/evidence/main.py
~~~

The full deterministic check constructs positive witnesses at lengths
8,13,21,51,65,100,254,485,501,1002,2002. It verifies parity, every
proper prefix, the first descent, both valuation pairs, and the affine
identities with exact Python integers and fractions. Three rational
brackets certify the stronger small-drop premise, without floating
logarithms. All input lengths and brackets occur in the script. No files
are written and no external data is needed. Expected runtime is below a
minute and memory below 1 GiB. There is no reduced mode, and failures
return nonzero under Python -O.

These are finite certificates for the construction, not independent
verification of its infinite or all-function quantifiers.
