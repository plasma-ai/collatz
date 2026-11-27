---
name: theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence
desc: |
  Recompute exact junction and charge tests, literal controls, changed conductors and separately conditional support lists.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:06:53Z
---

# theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence

[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/_index|..]]

[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/main.py

Expected runtime is a few seconds. The deterministic entry point uses
the repository environment and standard-library exact integers and
Fractions. Its guards raise on failure even under Python optimization.
Inputs are specified in the helper functions; nothing is read from a
private path, cached success summary or generated output. Reproducible
details and enumerator certificates go only into ignored output/.

The junction helper checks 3,948 admissible three-prime vector pairs
with valuations between one and five, their sign alternatives and
anchors, seven literal lifts of 7->11, and all seven controls. The
universal assertions of L7888 depend on its written proof, not this box.
The augmentation helper also checks the 360 valuation-one cases, 129
integer charge systems, the literal index-77 powerful pair, exact ranks
of the Pell-rich window, signed index-law counterexamples and the
changed-conductor equations. L7889's universal statement is algebraic.

Two complete support lists call L7856's retained enumerator by its
corpus path. Their completeness is conditional on that claim's section 3:
the four-row positive window has 34 integer-neighbor pairs and seven
eligible rows, of which only its four originals lie in its integer
weight-one coset; the primes through 31 give 482 pairs and 86 eligible
rows. Literal arithmetic and ranks do not depend on completeness. No
enumerator premise is needed by L7888 or L7889.

The quadratic-character Gram tests and unit-conductor controls accompany
the research analysis. The separately reported Matveev expression uses
floating point only to illustrate scale; no bound or theorem consumes
that comparison, and the external theorem is not rederived here.
