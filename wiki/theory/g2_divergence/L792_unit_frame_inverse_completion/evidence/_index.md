---
name: theory/g2_divergence/L792_unit_frame_inverse_completion/evidence
desc: |
  Exact finite controls of all four unit-frame inverse formulas, with
  independently checked inverses and determinants, including zero and
  even nonzero interiors. No propagation law is inferred from the samples.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L792_unit_frame_inverse_completion/evidence

[[theory/g2_divergence/L792_unit_frame_inverse_completion/_index|..]]

[[theory/g2_divergence/L792_unit_frame_inverse_completion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L792_unit_frame_inverse_completion/evidence/main.py`
from the repository root. The entry point imports only its local helper,
the declared L790 exact determinant/rank helper and the L791 completed-window
selector, plus the standard library and `tools`. It writes no files.

Both modes retain the first-pair 3 by 3 and 5 by 5 windows, all boundary
choices when distances tie, and row-zero windows of sides 1 through 9.
The full mode adds completed windows in eight deterministic length-80
binary streams at rows 0 through 12, columns [16,48); quick mode uses
two streams, rows 0 through 8, columns [16,32). Every matrix inverse
is checked by multiplication. The formulas at q=1,2,3,5,8 are compared
with direct exact integer determinants. Deliberate nonunit inversion is
rejected. The expected runtime is a few seconds.

The proof establishes uniformity. These finite computations establish
neither inverse-carrier propagation nor a window floor and confer no
independent verification tier.
