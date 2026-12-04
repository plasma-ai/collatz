---
name: theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays
desc: |
  L9753: At sufficiently large source heights, the first contracting power ratio through sixteen native blocks pays descent.
tags: []
sources: ["../library/matveev_2000_linear_forms/_index"]
id: L9753
statement: |
  Let x>1 be odd, h=floor(log2 x), and 2^A_T n_T=3^T x+C_T
  be its actual accelerated 3x+1 iterates with moving-height blocks.
  If h>=64, the first boundary j<=16 with 3^T_j<2^A_j, if it exists,
  is exactly the first boundary with n_j<x. Thus D16(x) is equivalent
  on this height range to a contracting cumulative power ratio at some
  actual boundary through sixteen. If h>=40, the analogous first
  power crossing at any odd edge through completion of block sixteen,
  if it exists, is the first ordinary descent. Consequently, on that
  horizon an entirely unpaid ordinary history is equivalent to all its
  prefix power ratios being >=1, and its normalized full carry satisfies
  C_T/3^T<=T/3. Existence of either kind of crossing is not asserted.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_proof|_proof]]: Proof of L9753, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the native cap and fixed-original carry reserve]].
The external premise is Matveev (2000), Corollary 2.3, specialized to the
two real logarithms of 2 and 3. The proof states every parameter and uses
an exact rational finite-height bridge. The published theorem is imported;
its proof is not reconstructed here.

The result closes the carry-sign obstruction on the contracting-power
region. The assertion that every native original enters that region by
boundary sixteen is still open. Small source heights are not silently
covered by an external Collatz computation.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
