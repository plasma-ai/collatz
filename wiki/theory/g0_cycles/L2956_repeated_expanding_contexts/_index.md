---
name: theory/g0_cycles/L2956_repeated_expanding_contexts
desc: "Repeated expanding blocks give charged ordinary-height lower bounds and a conditional two-block cycle exclusion."
tags: []
sources: []
id: L2956
statement: >-
  For odd mu>=3 and nonzero odd c, let an exponent block of length t and weight E have affine map F(X)=(mu^t X+cC)/2^E, and set B=mu^t-2^E. If r>=1 successive copies occur in one ordinary odd path, then 2^(rE+1) divides B*x_0+cC. If also x_0>0, B>0 and c>0, then x_0>=(2^(rE+1)-cC)/B. For unit 3x+1 and any r,s,b>=1, a closed positive ordinary word (1,2)^r (1,1,2)^s (b) is impossible when K=2r+3s+1<65536. Assuming the full L2921 bound m<(2^18433/3) K^(17/3) for every nontrivial positive ordinary cycle, it is impossible for all K. The coefficient and forcing heights B,C are retained; arbitrary expanding blocks do not have the same uncharged exponential-in-length bound.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:35:26Z
---

# theory/g0_cycles/L2956_repeated_expanding_contexts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2956_repeated_expanding_contexts/_proof|_proof]]: Repeated expanding blocks give charged ordinary-height lower bounds and a conditional two-block cycle exclusion.

***

**Standing.** Author-recorded, tier 0. No independent verification or
formalization is claimed. The statement has the hypotheses and scope in
[the proof](_proof.md); it does not prove or refute L526.

**Dependency role.** The finite-range exclusion and repetition identity are unconditional. [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] is used only as the explicit minimum-height premise for K>=65536, with its full constant.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/main.py
```

The evidence reconstructs the finite witnesses and indices; the general
identities use the written argument. No cached output is a premise.

## Roadmap

The stated scoped result is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/_index|closed-source context and height cover]] remains open.
