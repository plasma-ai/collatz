---
name: theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence
desc: >-
  Reconstructs the literal word, checks every common-context pair sum and
  every two-prime pair, checks all 306 strips, and preserves the six integer
  controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T11:14:24Z
---

# theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence

[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_index|..]]

[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/main.py|main.py]]: ...

***

Run the main.py entry point from the repository root with
`uv run --no-sync python`. It uses only integer and Fraction arithmetic and
the repository's Checker. The full check takes seconds and less than
256 MiB. There is no reduced-coverage quick mode or cached-result dependency.
It checks the finite counterexample and repairs, not a uniform Collatz theorem.

The literal exponents are in [fixture.json](assets/fixture.json). The word
was constructed by a finite search for large minimum certificate ratios;
the search heuristic and its numerical scores have no role in verification.
The same input includes the offset-five exact-zero control. The checker
reconstructs every state and inequality from these inputs.
