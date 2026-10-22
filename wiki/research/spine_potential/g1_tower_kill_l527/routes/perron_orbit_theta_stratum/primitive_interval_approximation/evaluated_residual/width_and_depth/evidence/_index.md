---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence
desc: |
  Exact rational controls for the depth and relative-width bound,
  including the retained wrong-sign row at its actual large depth.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for
[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761]].
The universal implication is proved on the claim's proof page.
From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence/main.py
```

Default and `--quick` run the same fixed domain, with an
expected runtime below one minute on one thread. The program
uses exact integers, rational fractions and `python-flint`,
with `tools.Checker` and `tools.evidence_parser` and their
ordinary package initialization. The remaining direct
imports are from the Python standard library. These are
the complete runtime imports; installed dependencies are
specified by the repository's `uv.lock`. All mathematical
inputs and check code are in `main.py`. It reads and writes
no files and never consumes cached success output.

Three rational binary models, 1/(1-z), 1/(1-2z), and
(1+z)/(1-2z^2), check formal contact, the sufficient height
condition, exact depth of the row value, and the denominator
inequality at actual depths 8, 12 and 20. Multiplying the
denominator by z^3 checks exact covariance of eta when
the contact order increases by three. The unchanged-order
version is required to give a different value.

The rational values 2^d/B-1 at (d,B)=(3,1),(8,5),(13,17)
attain the basic depth identity B|y+1|=2^d. A bounded
value without the stated depth is required to fail the
purported bound, preventing omission of that hypothesis.

The final case recomputes the polynomials and depth
d=1990028, a=3154117 of
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]].
It checks contact, actual plateau parameters, wrong sign,
4<xi<16, eta<1, eta>2^(-32), exact depth and both stated
denominator bounds. It uses homogeneous integer evaluations;
the inequalities do not depend on decimal approximations.
This is one fixed short-contact control, not a new search
or a uniform selection result. Its large integers are
recomputed and are not retained as data assets.

Each check compares an actual quantity to the stated
identity or strict inequality and exits nonzero on failure,
including with Python optimization enabled. Author checks
confer no independent tier.
