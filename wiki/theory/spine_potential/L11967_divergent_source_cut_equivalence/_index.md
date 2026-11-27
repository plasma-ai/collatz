---
name: theory/spine_potential/L11967_divergent_source_cut_equivalence
desc: "Requiring the complete renewal only at the canonical offending cut of a hypothetical divergent original is equivalent to L529 by vacuity."
tags: []
sources: []
id: L11967
statement: |
  Set q=1/4, M=9/8, delta=9/10, and let p_K be the complete
  destination probability of L11957. For each hypothetical nonperiodic
  positive original m put K_m=floor(log_2 m), and let tau_m be the
  first t with 2^(-K_m)lambda_t(m)^q>M. Form the finite full tree
  rooted at (K_m,tau_m), terminal at (K,t) if K<=8 or t<=K,
  and otherwise with every child (J,t-K) for which p_K(J)>0.
  Among nodes with u_t(K)>M select C(m) with least remaining t,
  breaking ties by K. Let FF_div assert
  u_t(K)<=delta sum_J p_K(J)u_(t-K)(J) at C(m) for every such m.
  Then FF_div is equivalent to L529. The existence of tau_m and C(m)
  is part of this claim. This equivalence proves neither statement.
status: proved
tier: 0
depends_on: ["L11956", "L11957", "L11959", "L11960"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11967_divergent_source_cut_equivalence

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11967_divergent_source_cut_equivalence/_proof|_proof]]: Complete author argument for L11967 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11967_divergent_source_cut_equivalence/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]: A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence.
- [[theory/spine_potential/L11957_band_future_renewal_consumer/_index|L11957]]: A contracting comparison with the complete future of every destination band closes an ordinary-time induction.
- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.
- [[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]]: Exact radical enclosures certify the complete small-band base, FF for band 9, and three paid delayed reset boundaries.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
