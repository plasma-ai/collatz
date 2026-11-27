---
name: theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence
desc: "Complete carry paths, shadow counterexamples, symbolic physical words and replay of the constant-four graph premise."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/_index|..]]

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence/main.py|main.py]]: ...

***

The entry point checks the full denominator-free finite reduction,
both local shadow counterexamples, all-label physical-word identities and
the finite periodic-core bound. Fifteen small carry domains are compared
with exhaustive inverse-word enumeration; an additional E=5 tree checks
the restricted denominator lattice. The deep-denominator family tests
that the proof does not silently cap its rational depths.

The driver calls the retained resonant-controls entry point, including
its complete denominator-251 graph and the native sign and multiplier
controls. It reads L11060's template by a repository-relative path.
The graph compiler is C++17; all other arithmetic is Python integers
and exact fractions. Runtime is normally about a minute, with less
than 0.5 GiB needed. The optional large inverse-tree C++ calculation
is not a dependency of the theorem or of this default replay.

From the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence/main.py

Only ignored `output/` or `--outdir` receives generated reports and
binaries. A saved report is not an input. The finite calculation reaches
the infinite statement only through the reduction in the proof. No
ordinary cyclic source or independent verification is asserted.
