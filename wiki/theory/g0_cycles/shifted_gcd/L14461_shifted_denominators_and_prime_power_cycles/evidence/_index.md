---
name: theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/evidence
desc: |
  Compute both lists of shifted coordinates, their first
  returns and the exact inequalities for the determinant.
tags: []
sources: []
created: 2026-12-23T04:50:06Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/evidence

[[theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/_index|..]]

[[theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/evidence/main.py
~~~

Both modes use Python integers and rational arithmetic
with the repository checker. Allow a few seconds.
The optional `--quick` flag runs the full calculation.

The program checks both candidate counts with multiplicity
and the full lists of first returns. The logarithm of
$(u+1)/(u-1)$ is bounded by summing the first 24 terms
$2/((2i+1)u^{2i+1})$ and bounding the remainder by
$2/(49u^{47}(u^2-1))$ at $u=3,5$. It checks the
determinant estimates and the pair count constants.
The [proof](../_proof.md) gives the coverage argument
and uses the existing Pell and descent results separately.
