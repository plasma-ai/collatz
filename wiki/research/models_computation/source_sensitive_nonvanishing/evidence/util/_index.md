---
name: research/models_computation/source_sensitive_nonvanishing/evidence/util
desc: "Exact arithmetic helpers for binary recurrences, native source fixtures, weighted lattices and coupled donor replay."
tags: []
sources: []
---

# Exact arithmetic helpers

***

These local modules are called by `../main.py`. The shared `require`
function records every obligation with `tools.Checker` and raises on
failure even under Python optimization. The entry point and its index
state the coverage and the distinction between exact checks and
diagnostic floating logarithms.
