---
name: theory/g1_tower/L10550_proportional_gap_integral_interpolation_price
desc: "A source sublattice must retain the original A image to meet Q55."
tags: []
sources: []
id: L10550
statement: "Let N_h be the actual rank60 source image of L3695 in the parameter family of L10546, and Y_h its rank55 descent kernel, with the original quotient metric. For any full-rank N_prime contained in N_h, set Y_prime=N_prime intersect Y_h and let D be the five-equation descent map. Then [Y_h:Y_prime]=[N_h:N_prime]/[D(N_h):D(N_prime)]. If pr_A(N_prime) is contained in 2^ell_h O with integer ell_h>=0, then [Y_h:Y_prime]>=2^(15ell_h-O(1)) and log2 lambda55(Y_prime)>=(53/165)log2(a)h^2+(3/11)ell_h-o(h^2), under the premises of L10546. At a=3 any such sublattice certificate for Q55 must satisfy limsup ell_h/h^2<=(88-53log2(3))/45. The finite interpolated bases in the proof do not preserve the actual A image; no cofinal failure of all interpolants is claimed."
status: proved
tier: 0
depends_on:
- L3695
- L10542
- L10546
- L10549
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:01:00Z
---

# theory/g1_tower/L10550_proportional_gap_integral_interpolation_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_proof|_proof]]: Exact source/image indices and the rank15 A image impose a necessary dyadic price.

***

**Standing.** Author-recorded proof, tier0. The stated premises retain their
own standing. No independent examination, whole-tape proof or strict keystone
ruling is claimed.

The [proof](_proof.md) gives the argument and its exact scope.

## Dependency roles

[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 identifies the source descent kernel with the original quotient lattice]].
[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|L10542 supplies the bounded two-part of the scalar first-source ideal]].
[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 supplies the exact original quotient covolume]].
[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_index|L10549 supplies the actual A-dependent interpolation data]].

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
