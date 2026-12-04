---
name: theory/g1_tower/L10546_proportional_gap_quotient_layers
desc: "Exact quotient volumes and the flat rank15 A factor."
tags: []
sources: []
id: L10546
statement: "For a=3 or5, integer h>=6, alpha=log2(a), m=floor(18h/5), D=floor(h/6), let Q_h be the actual rank55 source quotient of L3695 in its original weighted metric, Q_0 its rank40 A-null sublattice, and P=Q_h/Q_0. With the actual residual-index and first-source-ideal premises of L3699 and L10542, every minimum of P has logarithm -(31/5)alpha h^2+o(h^2), log2 covol(Q_h)=(53/3)alpha h^2+o(h^2), and log2 covol(Q_0)=(332/3)alpha h^2+o(h^2). All minima of P dual have the opposite rate. These volume equalities do not bound lambda55(Q_h)."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L3699
- L10542
- L10543
created: 2026-10-28T20:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g1_tower/L10546_proportional_gap_quotient_layers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_proof|_proof]]: The actual source index and both weighted Gram estimates give matching volume rates.

***

**Standing.** Author-recorded proof, tier0. The stated premises retain their
own standing. No independent examination, whole-tape proof or strict keystone
ruling is claimed.

The [proof](_proof.md) gives the argument and its exact scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the actual safe rows and ordinary remainder bounds]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the integral source quotient and original weighted metric]].
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 supplies the actual residual index, local index factors and determinant lower bound]].
[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|L10542 supplies the first-source ideal sandwich with its fixed-base gcd premise]].
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 supplies the exact dyadic and ordinary remainder bounds]].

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

- [ ] The proof cites L3699's display DIMAGE for the two-order of I60, and
  "L3699's leftmost block" for the determinant lower bound, which is the
  display GRAM there. Dependency roles credits L3699 with both. They are
  displays of L3699's proof. L3699's statement asserts only its covolume
  bound and log2 R_h=o(h^2). Clauses for the two displays in L3699's
  statement, or derivations of them here, would close this.
