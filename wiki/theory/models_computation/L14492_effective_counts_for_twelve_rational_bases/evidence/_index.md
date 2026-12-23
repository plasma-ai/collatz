---
name: theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/evidence
desc: |
  Reconstruct twelve greedy automata and their carry graphs.
  Check the integer energy inequalities and the finite and
  large-height estimates using rational bounds.
tags: []
sources: []
created: 2026-12-23T06:28:49Z
updated: 2026-12-23T06:35:13Z
---

# theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/evidence

[[theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/_index|..]]

[[theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/evidence/main.py
~~~

The default run checks all twelve rows in a few seconds on
a single processor. It uses exact integers and fractions,
the standard library and the repository checker. The optional
`--quick` flag checks the scalar bounds and witness format for
all bases and skips the 470,680 energy inequalities at $3/2$.

The twelve compressed integer vectors in `assets/` come from
a search for positive upper bounds on the action of the energy
matrices. Section 3 of the [proof](../_proof.md) specifies
their file names, binary format and coordinate order. The
vectors themselves are the input. Their construction need not
be reproduced.

The checker builds the automata from the expansion of one,
counts all ordered digit choices with multiplicity, and
verifies positivity, the minimum on zero carry and every
coordinate of (4). It then bounds the logarithms by the
series with its tail in Section 7, checking both inequalities
of (7) and all the required bounds in (13).

The passage from a finite matrix inequality to every length,
the selection of separated blocks and the Fourier estimates
are mathematical arguments.
