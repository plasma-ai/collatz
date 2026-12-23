---
name: theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence
desc: |
  Reuse the L10642 certificates for all 16,666 small gap-one
  divisors. Test the final congruences on 36 index pairs,
  the numerical margins and examples of the middle gcd.
tags: []
sources: []
created: 2026-12-22T23:09:17Z
updated: 2026-12-22T23:15:24Z
---

# theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence

[[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_index|..]]

[[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/main.py --quick
~~~

Allow a few seconds for the full run. Both modes use exact integer
arithmetic, the standard library and the repository evidence helpers.
There are no data files.

For the [[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_proof|middle divisor calculation]],
test $(g,c)=(1,4),(5,2),(11,2)$. The base starts are $1,3,7$.
The two half-traces agree at the first base. In each
of the two Pell sequences at each base, generate the half-traces
and the factors by their separate recurrences at odd indices
$1,3,\ldots,15$. Check both square identities and odd integral
middle sites on the 48 rows. For each of the 168 pairs of rows
within a sequence check that the gcd of the middle sites is the
middle site at the gcd of the indices. These checks treat the
two fields separately. They do not assume a collision.

Both modes check the integer margins used with $e>27/10$,
the two logarithm constants and the substitutions giving the
bounds on $H,N$. At gap one, given $J<16$, enumerate the 36
choices with $1<j<J$, both odd, $g\equiv5\bmod6$ and $g\le J$.
Check the factors directly and their residues modulo three,
eight and $2g$. At $g=5$ and $11$ only $(13,15)$ survives
modulo 24. Both fail modulo $2g$.

Full mode reruns the
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence/_index|L10642 finite certificate]]
by calling `run()` in that page's `util/finite.py`. It constructs
directed logarithm intervals at scale $2^{256}$ and certifies the
distance inequalities from the initial bound $J<10^{22}$ on every
$5\le g<100000$ with $g\equiv5\bmod6$. Require all 16,666 cases
and maximum strict cutoff 16, attained at $g=5$. Quick mode
omits this replay and takes $J<16$ as input.

The checks do not prove Matveev's inequality, the reductions for
unbounded indices, the independence of the three integer forms
or the absence of collisions at larger gaps.
