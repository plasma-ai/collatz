---
name: theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence
desc: |
  Check strict parameter bounds and the five durations of a
  six-gap completion on every unit class modulo 2187.
tags: []
sources: []
created: 2026-12-23T00:45:26Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence

[[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_index|..]]

[[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/main.py
~~~

The default and quick modes run the same tests in a few seconds
or less. The [program](main.py) uses the repository tools and
the Python standard library. It encloses each fractional power
between adjacent multiples of $10^{-7}$ by integer comparisons
of thousandth powers. Rational inequalities check the root and
mean bounds at six and the bounds from seven on in
[[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_proof|Section 1 of the proof]].

For Section 5 it enumerates $6^6$ words over $1,\ldots,6$.
At each duration from 19 through 23 it computes both target
classes of each word that give a unit source. The minimum
multiplicity among the 1458 unit classes modulo $3^7$ is one
at each duration.

These checks do not establish the entropy comparison, uniform
passage to all positive targets or the asymptotic count.
