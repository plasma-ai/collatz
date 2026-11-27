---
name: theory/spine_potential/L1571_geometric_defect_source_exclusion/evidence
desc: Exact window brackets, finite binary identities, complete source and parity checks, and numerical and cycle controls for the geometric-defect exclusion.
tags: []
sources: []
created: 2026-10-29T17:32:00Z
updated: 2026-10-29T17:46:22Z
---

# theory/spine_potential/L1571_geometric_defect_source_exclusion/evidence

[[theory/spine_potential/L1571_geometric_defect_source_exclusion/_index|..]]

[[theory/spine_potential/L1571_geometric_defect_source_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/spine_potential/L1571_geometric_defect_source_exclusion/evidence/main.py

The same command with python -O retains every check. The entry point
uses exact integers and fractions and the shared tools.Checker. It
needs no external source, private file, cached output or generated input.

The finite fixture uses kappa=3444/25 and t=32, with windows
(i,j,m)=(138,202,13). Complete integer trajectories cover four ratios,
both codings, suffix offsets zero and seven, and a finite alteration
before the windows. Every native parity and endpoint is checked.
The checker also verifies the full binary block identity at several
small scales and exact clean-window witnesses for kappa=1 at large
scales, without pretending to construct those enormous integer paths.

The infinite implication is the written irrational-rotation proof and
the bound for one unchanged source. Nonautomaticity follows from the
written language-counting and finite-dimensional arguments, not a
finite kernel census. The failed hard-ratio margin and genuine signed
and quinary cycles are explicit controls.
