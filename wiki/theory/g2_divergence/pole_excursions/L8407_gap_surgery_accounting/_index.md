---
name: theory/g2_divergence/pole_excursions/L8407_gap_surgery_accounting
title: "Guarded gap surgery and late-cut accounting"
desc: "Exact original-price gap trades and finite starting-cut horizons for strict same-endpoint rewrites with bounded added length or odd count."
tags: []
sources: []
id: "L8407"
statement: "Let z_t=T^t(n), A_t count odd inputs, and P_t=3^A_t/2^t for the positive shortcut 3x+1 map. For an actual segment W[s,u), deleting p=2*3^k zeroes from the gap after its zero-indexed k-th odd input, when that gap contains at least p zeroes, gives a literal positive inverse at z_u whose full original price ratio is P_s/2^p. More generally, for words W,V of equal odd count a and lengths L,L-D with D>0, an integer R=(2^D*C_V-C_W)/3^a gives the positive companion m=(x-R)/2^D at every actual W-source x>R; at cut s its ratio is P_s/2^D. If n diverges, every positive strict merging source m has constants d_m,eta_m such that every merge T^ell(m)=z_u obeys ell=u+d_m and O_m(ell)=A_u-eta_m. There are finitely many such m. Hence a strict rewrite V of W[s,u) to that same endpoint has added length s+d_m and added odd count A_s-eta_m; for every fixed H, only finitely many starting cuts s admit either added count at most H. This does not bound later common endpoints of an early-cut rewrite or different-target transplants."
status: "proved"
tier: 0
depends_on: ["L3924", "L8390"]
created: 2026-10-28T07:40:00Z
updated: 2026-10-31T21:28:12Z
---

# Guarded gap surgery and late-cut accounting

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Proof.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/gap_surgery|The complete argument supplies each inverse guard, the original price, and the clock/count horizon]].
The single-gap floor inequality alone does not give a horizon when its
odd index grows; the finite-source alignment argument supplies that step.

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies finite completion and the finite positive source cap]].
[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 supplies the exact multiplier comparison for a literal common future]].
These are consumed only for the divergent late-cut conclusion. The finite
gap identities are proved directly.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/evidence/_index|the exact evidence contract for the gap identities and retained positive histories]].
The universal clock/count statement is a written proof, not an inference
from a convergent sample. Standing is author-recorded, tier 0.

## Roadmap

The stated identities and restrictions are closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/_index|The source-descent sketch leaves early-source acquisition and actual donor occurrence open]].
