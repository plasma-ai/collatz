---
name: theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/evidence
desc: |
  Multiply integer polynomials for 397 Wiener intervals.
  Enclose three scalar roots by rational series. A separate
  calculation tests the continuum hypotheses for the cutoffs.
tags: []
sources: []
created: 2026-12-23T04:43:54Z
updated: 2026-12-23T04:56:43Z
---

# theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/evidence

[[theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/_index|..]]

[[theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/evidence/main.py
~~~

The default verifies all 397 inequalities in
[Section 3](../_proof.md) and the scalar cutoff enclosures in
Section 5 in about ten seconds. It uses rational arithmetic and
GMP integers. The optional flag --quick checks the partitions,
the last interval of each and the scalar enclosures in a few
seconds.

Add --all-heavy for the separate continuum tests. Allow several
minutes and several GiB of memory. NumPy floating transforms
generate candidates, which can depend on the platform. Only
the resulting integers enter the tests. The code checks the
normalization, curvature, derivative allowance and minimum
over grid cells. It uses signed 64-bit fixed-point arithmetic
at scale $2^{54}$ on $2^{25}$ points and mpmath intervals at
110 decimal digits for the rotation constants and binary
rescaling. An unsuccessful search does not disprove the
existence of a majorant. The smaller runs establish neither
the vector tests nor the existence of such vectors.

The analytic arguments, including interpolation and error
propagation, are in the proof.
