---
name: research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence
desc: "Re-runnable exact residue-transfer graphs, potential checks and fixed ordinary donor witnesses."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:26:18Z
---

# research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence

[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/main.py

Default and `--quick` run the same full finite domains. The check is
single-threaded, uses Python integer and Fraction arithmetic and the shared
Checker, and is expected to take a few minutes. There are no external
packages beyond the prepared repository environment, no network inputs
and no Lean work. A failed obligation exits nonzero even under `python -O`.

The driver regenerates native control carries and residual charges,
the exact U-fold identities, the b<=12 canonical residue panel, all
2124 joined two-tile rounded cases, and the 119-phase rational winding
control including 28420 descending boundary shifts. It reconstructs both
fixed source paths in the assets, checks all target support divisibilities,
gcd-free coordinate decompositions, full rational ranks and quadratic
span escapes, and checks the unpaid forced successors. Discovery of those
fixed paths is not part of their proof.

`assets/scaled_path.json` and `assets/rounded_path.json` are exact
mathematical inputs: full ordinary state lists, exponent words and
pairwise coprime coordinate bases. They were obtained by adjoining
monotone inverse ancestors to the six-row local source paths. The checker
freezes each entire input before checking support. These files contain
no cached verdict or external provenance dependency.

All phase graphs are regenerated from their domain definitions. The
59-shift one-tile bound is proved by exact dyadic normalization and
combined with all two-tile b,c<=6 words. Power-of-three fixed charts
include complete single-tile tails and all two- and three-tile words
with b<=6; changing charts include complete single tails and joint length
two. The checker verifies every potential inequality, predecessor loop,
and mixed affine identity. It also checks the canonical smaller panels,
the a,b<=30 excursion test and the integer CRT lift's 119 failed windows.

Outputs, including regenerated graphs, potentials and exact large control
numerators, go only to ignored `output/`. No retained check reads a
previous output as a success certificate: the entry point regenerates all
required outputs in dependency order before checking them. The inherited
nonlinear-generation evidence remains a separate entry point in the parent
`evidence/` directory.

The proofs are author-recorded in L9097–L9102. The finite grammars do not
cover arbitrary shifts, all joint lengths, all charts or actual-source
nonlinear operations. The evidence supplies no universal cyclic cover,
no new positive periodic integer source, no independent review and no
conditional count bound without its premise.
