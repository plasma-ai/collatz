---
name: theory/g2_divergence/L796_periodized_halo_wall_code/evidence
desc: |
  Empty-state periodized-halo construction reproduces both first-pair
  signs, then checks exhaustive small binary halos, deterministic larger
  halos, signed residue inputs and every finite/terminal branch.
tags: []
sources: []
created: 2026-10-21T00:13:43Z
updated: 2026-10-21T00:13:43Z
---

# theory/g2_divergence/L796_periodized_halo_wall_code/evidence

[[theory/g2_divergence/L796_periodized_halo_wall_code/_index|..]]

[[theory/g2_divergence/L796_periodized_halo_wall_code/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L796_periodized_halo_wall_code/evidence/main.py`
from the repository root. The driver first constructs both prescribed
columns and signs from L789's corrected source digits. Row 8 uses only
an auxiliary period 17, with the empty matrix as its sole inverse seed.
The raw target determinant is never an input to that constructor.

Both modes exhaust 170 binary halos of lengths 1,3,5,7, checking
q=1,2,3,8 residues and an exact q=8 symbol against direct integer
determinants. Full mode adds 16 deterministic halos at each matrix order
5 through 10; quick mode adds four at each order 5 through 8. Both
check signed integer halos, terminal and finite-window zero branches,
unit inversions, an even nonzero determinant, and refusal of nonbinary
input to the exact-symbol precision bound. The input domain and arithmetic
model of the residue algorithm are broader than the binary exact-zero
refinement and are tested separately.

The code imports only the declared L789, L790, L792 and L793 helpers,
the standard library and `tools`. It writes no files. Full execution
is expected to take a few seconds. No target conductor/order is an
argument to the constructor; the first-pair constants occur only in the
independent digit controls. The evidence gives no physical-window floor
or independent verification tier.
