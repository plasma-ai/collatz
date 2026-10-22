---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence
desc: |
  A retained signed renewal row, exact rotated and retry-delay
  conductor controls, the original contact duals, and coupled clocks.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence/main.py|main.py]]: ...

***

The entry point [main.py](main.py) checks the explicit inputs and
finite controls for
[[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755]],
[[theory/g1_tower/L756_renewal_degree_price/_index|L756]], and the
[signed renewal route](../_index.md). Its standing is an author
check. The unbounded conclusions are their written arguments.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence/main.py
```

Default and `--quick` have identical coverage and write no files.
Arithmetic is exact integer or rational, with python-flint limited
to one thread. The explicit failure predicates remain active under
Python optimization. Runtime is a few seconds. No optimizer,
discovery search, recurrence census or private input is required.

The compressed [signed row](assets/signed_row.json.xz) retains the
complete 1927-bit word, actual n=11 parameters and every coefficient
of V as a signed hexadecimal integer. The checker reconstructs
U=(V S_M)_(<M), P=V-U and Q=(1-2z)V. It checks all contact
coefficients, degrees, integer content, polynomial gcd, signed
feedback, strict cone, actual q evaluation and relative escape,
and the full coefficient price including the normalized-kernel
scale. It also checks every support condition excluding nonnegative
feedback at every permitted valuation on that same word.

Formula-defined rotated controls use M=64,65,67,128,512, covering
all branches of the run-length choice. They check the primitive
row, canonical determinant, coefficient cone, modular conductor,
relative inequalities, and the cheap period replacement after
cancellation. The retry controls use (M,t)=(64,4),(65,4),
(67,4),(70,4),(128,8),(512,8),(512,16), covering every
rounding value eta=0,1,2,3. Scalar and nonconstant determinant quotients,
and lifted rows with monomial and polynomial common factors,
test the binomial resultant divisibility and final height bound.
Integer inequalities also check conservative upper and lower
prices at actual logarithmic scales, without constructing enormous
matrices or conductor integers at those scales.

The contact-module calculation reads the existing
[overlap controls](../../binary_feedback/evidence/assets/overlap_controls.json)
at their canonical path. It checks both retained dual optima,
the nonzero new discrepancy and the two-function determinant.
Those input witnesses are reused without modification or copying.

The [coupled-clock controls](../../coupled_clock_control.md) use
(p,q)=(6,7),(13,14),(31,32). Their full words and integer rows
are reconstructed from the formulas. The checker tests the exact
first forbidden ratio, proper degree, gcd, height, relative escape,
the actual M=1928 prefix, and both the early-return and degree
failures of the stated unstable couplings. No arbitrary-word
conclusion follows from these prescribed words.

Coefficient and transition corruption controls must be rejected
by the same exact predicates; both original dual certificates
are checked with all their inequalities. The
[runtime closure](assets/runtime_closure.json) records all loaded
repository modules, external modules, standard-library modules,
retained mathematical inputs and environment files. No temporary
file or local source packet is a runtime dependency.
