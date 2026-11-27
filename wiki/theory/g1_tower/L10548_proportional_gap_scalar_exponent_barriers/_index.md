---
name: theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers
desc: "Common scalar exponents lose too much in two canonical dual reductions."
tags: []
sources: []
id: L10548
statement: "Let T be the actual A-null source lattice and Q the quotient of L10546. For C=(2^-n_h O_dual)^2 in T_dual, or C_prime=direct_sum_s d_h 2^-n_h Pi_s^-1 O_dual from L10547, denote the chosen sublattice by C0, let E be the exponent of T_dual/C0 and let L_C be its full preimage in Q_dual. The scalar-reduction supplier lambda1(L_C)/E has logarithm at most -(337/660)log2(a)h^2+o(h^2) for C, and at most -(183/440)log2(a)h^2+o(h^2) for C_prime. Both are smaller than -(8/15)h^2 at a=3, so neither scalar-exponent reduction supplies Q55. Direction-sensitive use of the finite quotient and Q55 itself are not refuted."
status: proved
tier: 0
depends_on:
- L10544
- L10546
- L10547
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:01:00Z
---

# theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers/_proof|_proof]]: Minkowski and the finite-group exponent cap the scalar-reduction supplier.

***

**Standing.** Author-recorded proof, tier0. The stated premises retain their
own standing. No independent examination, whole-tape proof or strict keystone
ruling is claimed.

The [proof](_proof.md) gives the argument and its exact scope.

## Dependency roles

[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_index|L10544 supplies the exact integral dual extension and its restricted fibers]].
[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 supplies the exact covolume of Q and its A-null sublattice]].
[[theory/g1_tower/L10547_proportional_gap_source_divisors/_index|L10547 supplies the actual coordinate dividends and repaired canonical family]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --mixed-gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page gives explicit finite subdomains, runtime and limitations]].
All-order bounds follow from the proof and its named premises, not finite tables.

## Roadmap

The auxiliary statement is proved at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform integral A-lift bound and Q55 as open]].
The fixed tape, the other X_c words, K_c and L527 remain open.
