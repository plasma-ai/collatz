---
name: theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts
desc: "The complete B projection still needs its arithmetic A-lift coset."
tags: []
sources: []
id: L10544
statement: "For the actual integral macroscopic source image N of L3693 and L3695, let I_A=pr_A N and T={(b0,b1):(0,b0,b1) in N}. Trace duality gives the exact additive sequence 0 -> I_A^vee -> N^vee -> T^vee -> 0. In the restricted rank55 dual, every fiber over beta in T^vee is a coset of the rank15 pure-A lattice Lambda_A, and its minimum squared norm is ||s(beta)||^2+dist(delta(beta),Lambda_A)^2, where s is the least real lift. With n_h the floor of the uniform dyadic remainder valuation, beta=2^(-n_h)(1/20,1/20) belongs to T^vee for a=3 or5 but ||s(beta)|| <= 2^[-(373/180)log2(a)h^2+O(h+log h)]. Thus the lower separation required for Q55 is false after dropping the arithmetic A-lift condition, even with the full projected B lattice; Q55 itself remains open."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L10542
- L10543
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:15:48Z
---

# theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_proof|_proof]]: Trace-dual exactness isolates the arithmetic A-lift coset and proves the full-B real relaxation too small.

[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/finite_tests|finite_tests]]: Exact integral-fiber and restricted-dual certificates distinguish the arithmetic lift from its real relaxation.

***

**Standing.** Author-recorded proof, tier0. No independent examination,
Lean verification, whole-tape proof or strict keystone ruling is claimed.

The [proof](_proof.md) gives the complete argument and its scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the exact safe source scales, local values and ordinary heights]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the actual quotient, descent equations and original weighted metric]].
[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|L10542 controls the pure-A branch only, with its explicit gcd premise]].
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 supplies the uniform two-completion remainder bound]].

The exact sequence, coset identity and relaxed counterexample use no gcd
theorem. Only the separately cited pure-A asymptotic estimate uses that
external premise. [Exact finite certificates](finite_tests.md) distinguish
specific integral fibers from their real relaxations.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the finite domains, exact arithmetic, subdomain selectors and limitations]].
The all-order conclusions follow from the proof, not from finite tables.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform arithmetic gluing estimate and Q55 as open links]].
The same original positive integer must realize every prefix of the fixed
tape before the conditional integer consumer applies. No other X_c word,
K_c or L527 obligation is discharged here.
