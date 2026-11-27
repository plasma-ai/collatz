---
name: theory/g1_tower/L10554_proportional_gap_finite_joint_completion
desc: "Degree five retains the full actual source at one order with a paid uniform lift."
tags: []
sources: []
id: L10554
statement: "Let N_h be the actual physical source image of L3695, Q_h its original rank55 weighted quotient, and M_D the full O-coefficient degree-at-most-D polynomial module satisfying the compressed mixed graph of L10549. Put J_D=ev_{a/2}(M_D), N_D=N_h intersect J_D, Y_D=N_D intersect {A in K5}. At a=3,h=6,D=5, N_h subset J_D without localization, and every u in the original Q_h has an integral f in M_D representing the same physical source with power-basis Euclidean coefficient norm ||f||<=2^789||u||_Q+2^105. At a3,h6,D4 the full and descended indices are 2^75 3^40 and 2^56 3^40; at a5,h6,D4 they are 2^75 5^40*49 and 2^56 5^40*49. All statements are finite; no cofinal containment or Q55 bound is claimed."
status: proved
tier: 0
depends_on:
- L3695
- L10549
- L10550
- L10555
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:41:11Z
---

# theory/g1_tower/L10554_proportional_gap_finite_joint_completion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10554_proportional_gap_finite_joint_completion/_proof|_proof]]: Degree five retains the full actual source at one order with a paid uniform lift.

***

**Standing.** Author-recorded proof, tier0. No independent verification,
whole-tape proof or strictly weaker keystone ruling is claimed.

The [proof](_proof.md) states the exact scope and qualifications.

## Dependency roles

[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the actual source and original weighted quotient metric]].
[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_index|L10549 supplies the compressed A-dependent graph]].
[[theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_index|L10550 supplies the exact descended-index identity]].
[[theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel/_index|L10555 supplies the primitive integral kernel and rounding lemma]].

## How to verify

Read the proof and its named premises. The exact finite checks run from the
repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --joint-completion-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the checked domains, arithmetic, runtime and limits]].
Finite cases do not establish an asymptotic estimate.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/joint_completion|The research argument states its role and the remaining cofinal gap]].
The fixed tape and L527 remain open.
