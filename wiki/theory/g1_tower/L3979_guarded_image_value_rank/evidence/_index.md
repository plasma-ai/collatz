---
name: theory/g1_tower/L3979_guarded_image_value_rank/evidence
desc: Exact finite image witnesses, relation-height certificates, value-rank controls and literal-source replay.
tags: []
sources: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# theory/g1_tower/L3979_guarded_image_value_rank/evidence

[[theory/g1_tower/L3979_guarded_image_value_rank/_index|..]]

[[theory/g1_tower/L3979_guarded_image_value_rank/evidence/main.py|main.py]]: ...

***

These are author checks supporting the interfaces of
[[theory/g1_tower/L3979_guarded_image_value_rank/_index|the fixed-image value-rank criterion]].
The infinite argument is in its proof, not inferred from this finite evidence.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3979_guarded_image_value_rank/evidence/main.py
```

The full run takes under two minutes and uses Python integers and the
repository's python-flint dependency. `--quick` checks only the first
precision in each image and control family. Failed obligations exit
nonzero, including with `python -O`. Output is disposable under `output/`.

The assets retain six exact saturated image specifications and 24 selected
primitive polynomials, their congruence bases and coefficient weights, the
integer-seven comparison and four sqrt(73) witnesses. They were obtained
by exact contact elimination, integer saturation, basis reduction and a
finite box search. They are witnesses and basis upper bounds, not certified
shortest vectors. `main.py` rebuilds the rational image and saturation,
checks each selected combination and full gcd, verifies the modular guard,
and evaluates against literal shortcut words at 12288 and 12545 bits.
No cached success or stored floating-point logarithm is a premise.

For the full quadratic image, exact inverse matrices give relation-height
exclusions through norms 2^399, 2^799, 2^1597 and 2^3197 at the four
precisions. This is a finite bound, not quadratic transcendence. Separate
checks retain the correct even/odd Thue-Morse identities, the rapid-depth
affine calibration, actual signed cycles and the real-place boundary.

The [source-arithmetic application](../../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/value_rank.md)
states the finite claims and remaining specialized-value input. No proof
of Thue-Morse source irrationality or L527 is asserted.
