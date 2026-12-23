---
name: theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence
desc: |
  Compare exact prices at adjacent even depths, check five
  substitutions and exclude entry to a rational cycle from
  the entire specified range of odd numerators.
tags: []
sources: []
created: 2026-12-23T00:42:36Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence

[[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/main.py
~~~

The [program](main.py) uses Python integers, exact fractions
and the repository harness. Both modes run the full calculation.
Allow a few seconds. All inputs are in the program and the
[[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/_proof|proof of L14354]].

* Section 2. Enumerate both inverse levels in each of the four
  rows, replay all sources under the shortcut and compare exact
  prices. Also test the inequalities and switch restrictions at
  all 499 odd targets from 3 to 999 and depths 1 to 10.
* Section 3. Compare lengths, counts and affine offsets for
  both families of substitutions, including all four choices
  of the last pair in the first family.
* Section 4. Check all four steps of the numerator cycle.
  From each of the other 4926 odd numerators strictly between
  139 and 9999, require a drop to at most 139 or a repetition
  outside the cycle within 45 steps. Check the maximum length.

The numerator test is exhaustive on the interval used in (6).
The proof supplies the reduction to this interval, the comparison
for arbitrary depths and the transfer to positive records. The
grid of small targets is only a check on the adjacent inequalities.
