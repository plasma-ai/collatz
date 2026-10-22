---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence
desc: |
  Retained collision states, failed scalar compression, exact unit-core
  witnesses, physical determinant covers and long-zero-run controls,
  followed by the source quotient, fixed-cell physical covers and actual
  parent-continuation evidence. Uniform conclusions rest on the proofs.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-21T02:00:28Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/main.py|main.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/_index|source_windows/]]: Exact signed physical-window quotients, bilateral covers, actual parent
continuations and retained finite counterexamples. A large integer
certificate checks the 179-bit floor without scanning its window.

***

Run `uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/main.py`
from the repository root. The driver reads `assets/witnesses.json`, regenerates
digits with L789's cells, certifies each cover witness through L796's
empty-state halo code, and uses L790's direct integer determinants as
controls. All dependencies are relative in-tree paths. Only the standard
library and `tools` are used; no files are written.

The prescribed two columns and signs run first. Subsequent checks cover
the four-state projection failure at 17/29, both explicit unit cores,
all four physical covers of [64,96), their exact signed determinants and
independent residue minima, extraction of a dominating row-zero cover,
missing-witness and period-relocation
mutations, and the two specified long-zero-run examples. The edge-hole
family is checked by all equal-cardinality nonempty deletions in its
edge bands: widths 1 through 3 in full mode (997 minors), widths 1
through 2 in quick mode (74 minors). The universal rejection is proved
in the frame-completion page, not inferred from this finite enumeration.

The separate L789--L796 entry points carry the cell identities, frame
formulas, rank profile, inverse completion, compact carrier, word gluing,
unit connectivity and complete finite-halo controls. This route entry
point retains their composition witnesses and
failed-attempt controls. The final leg executes the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/_index|source-window evidence]],
including L884's exact large certificate and L885's actual continuation
controls. Evidence execution confers no independent tier. Expected full
runtime is under a minute; quick mode omits the large certificate and
uses the documented smaller grids.

The asset records author-derived exact inputs: the arithmetic first-pair
states, two explicitly selected unit cores, finite covers selected from
the generated digit halos, and the two displayed members of the proved
long-zero-run family. The checker recomputes every listed value and cover;
the asset is a witness list, not cached success output or a gold pin.
