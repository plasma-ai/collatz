---
name: g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence
desc: |
  Exact-integer finite checks for convention inertness: pd recurrence on
  real T-orbits, antitonicity of the potential 3d(k)-2k along pd
  positions, the anchor supply bound from every pd anchor, pd-freeness of
  the stratum's words, the run law d(k)=d(k+1)+1 at one-letters, and pd's
  backward propagation through a run. Three mutations, all of which must
  fail.
tags: []
sources: []
status: complete
created: 2026-08-01T00:00:00Z
updated: 2026-08-01T02:39:40Z
---

# g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence

[[g1_tower/L601_tape_infinitude_form/leads/convention_inertness/_index|..]]

[[g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence/main.out|main.out]]: ...

[[g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
python math/g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence/main.py /tmp/inert.out
python math/g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence/main.py /tmp/inert-m1.out --ceiling-slope 1
python math/g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence/main.py /tmp/inert-m2.out --potential-coeff 2
python math/g1_tower/L601_tape_infinitude_form/leads/convention_inertness/evidence/main.py /tmp/inert-m3.out --run-law-offset 2
```

The first exits 0 with `RESULT=PASS`; all three mutations exit nonzero with
`RESULT=FAIL`, at `P3`, `P3` and `P5` respectively. Standard library only,
exact integer arithmetic, no floating point.

Because pd is a forward-infinite condition, the driver decides pd only for
positions with a full look-ahead margin inside the computed window and
excludes the `--tail` positions rather than guessing them. The window is
finite computational evidence for the finite shadows of six infinite
statement groups; the statements themselves are carried by the Lean pins in
`VacuityHarmless.lean`.

`--potential-coeff 2` fails through the supply-bound check rather than the
antitonicity check: changing the coefficient changes which positions are
classified pd, and the surviving set no longer satisfies `3V ≤ 3D + 2Δt`.

Mutation coverage is honest but not uniform: `--ceiling-slope` and
`--potential-coeff` both surface at `P3`, and `--run-law-offset` at `P5`. `P1`,
`P4` and `P6` carry no dedicated mutation and are cross-checks, not
exit-determining controls — read them that way.
