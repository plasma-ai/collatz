---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence
desc: |
  Reconstruct one proper binary row with a nonzero modular root,
  check an explicit smaller row, and test periodic recentering.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for
[[theory/g1_tower/L762_binary_nonzero_root_control/_index|L762]]
and
[[theory/g1_tower/L763_single_defect_window_exit/_index|L763]].
From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/main.py
```

Default and `--quick` run the same fixed domain, with an
expected runtime below one minute on one thread. All
mathematical inputs and algorithms are in `main.py`.
It imports Python standard-library modules, `python-flint`,
and `tools.Checker` and `tools.evidence_parser` with their
ordinary package initialization. These are the complete
runtime imports; installed dependencies are specified in
`uv.lock`. It reads and writes no files, consults no cache,
and uses exact integer and rational arithmetic throughout.

## The modular controls

The proper-row leg constructs the 64 coefficients of the
word repeating eleven ones and thirteen zeros, with only
b_32 changed from one to zero. It constructs the exact
32 by 33 matrix in L762's proof, checks its rank and
nullity, and normalizes its integer kernel row. Formal
contact is then recomputed directly by polynomial
multiplication. Restoring the changed bit is required to
break that contact.

It checks degrees, primitive content, coefficient height,
the polynomial gcd over F_17, the constant coefficient,
and the exact 17-adic valuation of the resultant. At
d=21,a=31 it recomputes the actual point modulo 17 and
the homogeneous gcd away from 2 and 3. It also checks
that this row has positive quotient and passes the
relative real-error test. Thus the modular obstruction
does not refute the alternative literal exit.

The smaller control has 32 coefficients from the word
repeating five ones and seven zeros, with only b_12
changed from one to zero. Both full polynomial vectors
are explicit in the program. The code checks contact,
primitive content, the resultant 2^99 13^32 43 up to
sign, the modular gcd z+26 over F_43, and the actual
homogeneous gcd 43 at d=46,a=70. A corrupted numerator
is required to fail contact.

## The constructive controls

Three specified periods at M=16,32,64 use respectively
2,5,11 leading ones followed by zeros, with period
p=M-floor(5M/8). Each is tested without a defect and
with a defect at the first, middle and last eligible
bit. The checks reconstruct the selected normalized
segment, its phase, its contact, degree and height,
and the signed value and relative-width bounds at
actual depths 8,20,46.

Two final integer calculations at n=1024,2048 check
the strict height margin with a fixed prefix constant
C_nu=2^20. These compute only the size parameters, not
the enormous words. The universal eventual margin is
proved on the research page; neither these two values
nor the fixed word controls supply an asymptotic
inference by sampling.

Every check can fail on its specified identity or
inequality, and failures remain active under Python
optimization. No old word census is repeated, and no
independent verification tier is claimed.
