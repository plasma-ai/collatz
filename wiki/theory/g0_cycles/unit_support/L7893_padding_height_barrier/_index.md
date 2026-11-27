---
name: theory/g0_cycles/unit_support/L7893_padding_height_barrier
desc: |
  An integral fixed-row padding requires an exponentially large source height because an unchanged ordinary arc carries an even gap.
tags: []
sources: []
id: L7893
statement: |
  Let M>=3 be odd and suppose every positive odd start below M reaches 1
  under the ordinary 3x+1 map. If a nontrivial positive ordinary odd unit-3
  cycle of maximum N has an integral normalization after inserting one or
  more exponent-2 branches in its cyclic order, then
  N >= M + 2^(floor(T(M))+2), where
  T(M)=log_2(3)*(2-log_2(3+1/M))/(log_2(3+1/M)-log_2(3)).
  In particular N>=8388625 when M=17. The retained exhaustive first-descent
  check through 2083333 also gives N>=2083335+2^2849786.
  These are necessary heights for the specified padding operation; they
  neither exclude a source cycle nor bound its height from above, and do
  not apply to arbitrary rearrangements of source exponents.
status: proved
tier: 0
depends_on: [L7892]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7893_padding_height_barrier

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7893_padding_height_barrier/_proof|_proof]]: An integral fixed-row padding requires an exponentially large source height because an unchanged ordinary arc carries an even gap.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/unit_support/L7892_fixed_seed_padding/_index|L7892 supplies positive aligned defects, nontriviality and the small convergence paths]].

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The proposition is complete at author standing. Its scope and the remaining source-conditioned integrality problem are developed in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the fixed-seed analysis]].
