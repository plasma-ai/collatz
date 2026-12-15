---
name: theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence
desc: |
  Reconstruct the signed offsets and reverse word costs at levels zero through seven.
tags: []
sources: []
created: 2026-12-15T06:10:03Z
updated: 2026-12-15T06:10:27Z
---

# theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence

[[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_index|..]]

[[theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence/main.py --quick
~~~

Both modes use Python integers and rational arithmetic and take
less than a second for the calculation. The check recovers the
eight rows of the [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_proof|proof]], a total
finite cost of $178201$ millionths and a bound of $191589$
millionths including the tail. It checks the numerical cutoff
inequalities. The reduction from a contact to a signed offset and
the vanishing error for long visits require the paper argument.
