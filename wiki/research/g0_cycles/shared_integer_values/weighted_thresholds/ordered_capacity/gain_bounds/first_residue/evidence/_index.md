---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence
desc: Complete dyadic logarithm interval, first-run cone, source-cost tests and native controls.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: 2026-10-29T22:37:41Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence/main.py
```

The default full check uses integer arithmetic and exact rational ratios.
The roots leg reconstructs all 109200 targets modulo 2^80, checks every
returned exponent, its forbidden interval, planted exponents and exact
tail bases. The source-slice leg enumerates all 10104670 potential
(a,b,e) tuples with a<=256 and reconstructs r, its odd quotient and
the actual second descent without bounds on their sizes.

The actual-source leg covers 653312 (a,r) pairs with a=1,...,319 and
all odd r<=4095; 326639 have a positive next ascent. It reconstructs
the unique first-cone exception and exact cost maximum, checks 163310
eligible terminal certificates, the failed zero-lift induction, fifteen
source lifts, and six instances of the separately proved infinite
one-bit family bound. The controls leg checks all seven stated native
cycles with actual sign, multiplier and offset.

These finite legs support the separately written infinite reductions.
They do not verify the published Bugeaud--Laurent theorem and do not
prove the uniform cost, V, arbitrary-run propagation or L526. Expect
seconds to tens of seconds. Only ignored `output/results.json` is
written; no cached output is an input. Explicit failures and the shared
Checker preserve nonzero exit behavior under optimized Python.
