---
name: theory/g0_cycles/L2440_two_state_return_fold/evidence
desc: "Six exact affine identities, complete fixed-map classification, short closed grammar walks and signed or multiplier controls."
tags: []
sources: []
created: 2026-10-27T12:07:03Z
updated: 2026-10-27T12:07:03Z
---

# theory/g0_cycles/L2440_two_state_return_fold/evidence

[[theory/g0_cycles/L2440_two_state_return_fold/_index|..]]

[[theory/g0_cycles/L2440_two_state_return_fold/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2440_two_state_return_fold/evidence/main.py
```

Default and `--quick` perform the same exact checks: both coefficients
of all six intertwiners and their sign twins; all 7350 fixed-map
candidates and complete positive target sets; every closed grammar
walk through six source atoms; and the four ordinary signed or
multiplier-five controls. Rational source walks test the identities,
not the ordinary-source hypothesis.

All inputs are embedded, with no scratch files or cached success
records. The infinite scope comes from the six identities and their
composition in the proof. The checker uses exact integer and Fraction
arithmetic, writes no files, runs in a few seconds, and remains active
under optimized Python. It supplies author evidence, not independent
verification or a full-source coverage theorem.
