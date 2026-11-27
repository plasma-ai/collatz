---
name: theory/models_computation/pair_trace/L6016_shifted_completion_comparison/evidence
desc: "Exact finite certificates for monotone completion exclusions, the stated 39-bit source progression, incoming guards, and control maps."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6016_shifted_completion_comparison/evidence

[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|..]]

[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6016_shifted_completion_comparison/evidence/main.py
~~~

Both modes run the full exact check, normally in seconds, with
standard-library arithmetic and the repository tools package.
There are no external inputs or output files. The fixed integers
and words are retained in the driver. They are finite certificates
selected by the completion construction; the driver recomputes
their stopping events and every required endpoint equation.

The nine progression certificates reject every possible shorter
improving head after a justified all-length reduction. The
39-bit certificate combines 110 such equations with the known
gain-32 head. Actual fixed lifts test the full conductor; the
written affine identity proves all nonnegative parameters.

The 155 and 795 calibrations check first meetings of the two
displayed paths, not absence of every other earlier supplier.
The comparison controls do not prove convergence of either map.
