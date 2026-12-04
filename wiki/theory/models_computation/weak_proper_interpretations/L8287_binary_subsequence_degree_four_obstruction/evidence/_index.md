---
name: theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/evidence
desc: "Exact rational covariance and scalar-tail certificates, with finite numeral interface checks."
tags: []
sources: []
created: 2026-10-27T20:25:00Z
updated: 2026-10-27T20:29:14Z
---

# theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root using `uv run --no-sync python`.
It uses only the standard library and the shared evidence harness, needs
no solver, and normally takes a few seconds. Its default run performs
every check; there is no quick subset.

The retained `assets/certificates.json` contains two covariance witnesses
and one scalar witness, found by linear programming and reconstructed
over the rationals. The checker recomputes the actual subsequence counts,
the complete covariance matrices, and every scalar balance. The separate
degree-one covariance identity is checked from its two explicit inputs.

The finite interfaces cover direct counting on every suffix through length
eight, suffix expansion through degree four on positive prefixes at most
64 and appended runs at most five, and literal positive-integer transport.
These support, and do not replace, the all-word arguments in the proof.
No cached output, private file, optimizer, or independent review is used.
