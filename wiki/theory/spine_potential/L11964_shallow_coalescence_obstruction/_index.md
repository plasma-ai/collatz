---
name: theory/spine_potential/L11964_shallow_coalescence_obstruction
desc: "An actual all-odd source forces exponential pointwise comparison costs at fixed depth and at depths up to one quarter of the band index."
tags: []
sources: []
id: L11964
statement: |
  For the laws of L11963, q=1/4, z=3^q, and integers K>b>=0,
  R_b(K)>=3^(K-b)/(2^(b+1) z^b S_(K,b+1)),
  where S_(K,b+1)=sum_(d=0..b+1)binom(K,d)z^(-d).
  No fixed b, or choice b_K<=K/4 for every K, gives
  R_(b_K)(K)<=(9/10)kappa^(-K) for all K>8.
  In particular at K=256,b=64 the left side exceeds 1.44*10^10
  while the allowed right side is less than 808.
status: proved
tier: 0
depends_on: ["L11959", "L11963"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11964_shallow_coalescence_obstruction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11964_shallow_coalescence_obstruction/_proof|_proof]]: Complete author argument for L11964 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11964_shallow_coalescence_obstruction/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.
- [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]]: The exact signed defect retains both complete futures; a same-time domination boundary pays every later comparison.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
