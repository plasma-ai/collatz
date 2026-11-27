---
name: research/g0_cycles/higher_support_literal_descent/source_refinement/evidence
desc: "Exact replay of transfer, equal-count order, native refinement, literal returns and the positive-window box obstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:41:47Z
---

# research/g0_cycles/higher_support_literal_descent/source_refinement/evidence

[[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py` from the repository root. The full deterministic check takes seconds to one minute, uses exact Python integers, fractions and the installed SymPy dependency, and writes no files. Explicit guards survive optimization and the shared Checker controls the exit status.

The exact finite inputs are embedded in `util/transfer_checks.py`, `util/refinement_checks.py` and `util/window_checks.py`; target words are derived from the declared source means and exact prefixes. The only data asset read from another owner is `wiki/research/g0_cycles/integer_cycle_divisibility/evidence/assets/spacing_controls.json`, specifically its held all-pairs spacing witness, checked with that owner's helper. The window replay imports the existing source_lattices exact construction. All paths resolve from this tree; no cached success output or private state is required.

The check covers the offset-59 fresh-prime transfer, equal-count fibre/direct equivalence through eight phases and record cells through sixty, 4,720 small exact root-bound cases, the explicit unit and signed refinement obstructions, repaired early-repeat decoding on 210 offset/length cases, the original declared mean seeds, minimum cuts, complete literal target rows and primitive ranks, and six positive-window certificates with an exact bound over the entire specified rounding box. Finite tests do not prove ordinary-selector existence. Universal claims have separate written proofs at author standing.
