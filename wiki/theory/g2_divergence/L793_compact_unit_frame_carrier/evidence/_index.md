---
name: theory/g2_divergence/L793_compact_unit_frame_carrier/evidence
desc: |
  Constructive first-pair perimeter walks from upper-left seed carriers,
  followed by finite-ring interior filling; direct determinants and matrix
  products independently check every generated value and inverse.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L793_compact_unit_frame_carrier/evidence

[[theory/g2_divergence/L793_compact_unit_frame_carrier/_index|..]]

[[theory/g2_divergence/L793_compact_unit_frame_carrier/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L793_compact_unit_frame_carrier/evidence/main.py`
from the repository root. The driver uses the L789 reciprocal strip and
division-free small determinant, L790 exact determinant controls, L791
window selector, and L792 unit-seed inversion and boundary formulas. These
are explicit relative in-tree dependencies; no private input or cached
output is required. It writes no files.

Both modes start with the prescribed first-pair collision at 64,76 for
both signs. The row-8 outputs are then reconstructed: ordinary unit
condensation at 64, the generated unit perimeter for plus at 76, and
the generated inverse-frame fill for minus at 76. No target determinant
is an input to these steps. Only the upper-left seed matrices are
inverted by elimination; subsequent inverse carriers use the proved
updates. Every result is independently compared with a direct exact
determinant, and every expanded inverse with a matrix-product identity.

Additional controls use q=1,2,3,5,8 on the two specified windows and
row-zero windows of sides 1 through 9. Full mode adds all completed
windows in eight deterministic length-80 binary streams, rows 0 through
12, columns [16,48); quick mode uses two streams, rows 0 through 8,
columns [16,32). Cyclic-shift Toeplitz matrices with edge widths 1 through
4 test the two-vector formula when a corner inverse entry is zero.
Invalid seed/geometry and nonunit-step mutations are refused. Expected
runtime is a few seconds. The samples confer no independent tier.
