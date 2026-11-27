---
name: theory/g0_cycles/L2388_constant_mass_normalization
desc: "An integral trace of constant odd mass need not normalize to an integral target."
tags: []
sources: []
id: L2388
statement: |
  Let a primitive positive rational 3x+1 source have length K=3t, total
  A=3a and minimum at least 3. Form its three-strand dyadic trace: at tick i,
  levels l_s are the exponent sums from i to i+s*t minus s*a, weights are
  2^(l_s-min l), trace S_i is the weighted sum of the three source phases,
  and mass Q_i is the sum of the weights. If every S_i is integral and
  Q_i is a constant odd c, then every normalized phase S_i/c is integral.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2388_constant_mass_normalization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2388_constant_mass_normalization/_refutation|_refutation]]: An integral trace of constant odd mass need not normalize to an integral target. Argument and exact scope.

***

The statement without a coprime-normalizer guard is false. This does not
remove the guard in L2900 and does not refute a theorem assuming the full
source is ordinary. The full ordinary-source normalizer implication is open.

**Standing.** Author-recorded refutation, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_refutation.md](_refutation.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
