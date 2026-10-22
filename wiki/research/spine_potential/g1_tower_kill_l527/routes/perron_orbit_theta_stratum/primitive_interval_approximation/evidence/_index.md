---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evidence
desc: |
  Exact finite rows, literal seed identities, arithmetic nonvanishing,
  actual error margins and dyadic-contact failure controls.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T12:27:48Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evidence/main.py
```

The default and `--quick` check the same complete retained set.
Python integers, rational arithmetic and `python-flint` are the
dependencies. Expected runtime is less than one minute. A failed
obligation exits nonzero, including under `python -O`; no output
files or saved success records are read.

`assets/witnesses.json` contains two exact 512-choice words,
their two newly constructed polynomial rows, and two proper
wrong-sign controls. The words were selected by deterministic
unbiased and changing-bias sampling for the finite height stress
test; their exact bits, not a random generator, are the inputs.
The rows were found by lattice reduction on the normalized
window kernel. Their verification requires only polynomial
arithmetic, not replay of that search.

The checker verifies:

- all 64 six-choice words at depths 6 and 8 against independent
  literal carry updates and exact omitted-tail valuations;
- positive finite blocks giving the literal preceding-run
  congruence at 3;
- the full formal orders, primitive coefficients, actual evaluated
  remainders, denominator losses, nonvanishing and height margins
  of the retained 512-run rows;
- the minimum-degree basis reconstructed on the same changing-bias
  word, whose actual reduced margins remain -3941 and -3992;
- a pair of formally independent rows whose evaluated determinant
  vanishes;
- two proper approximants with the wrong sign after allowed dyadic
  contact, including an integer check at the actual depth 1990028;
- the exact denominator degree and first forbidden quotient of
  the two-period construction for periods (2,3), (3,4), (5,6),
  (11,12) and (31,32).

Changing a retained row's constant coefficient is an explicit
negative control for the order check. The data describe exact
mathematical inputs and expected quantities, not independent
review findings.

The uniform kernel-height argument and the symmetric-square
propagation proof are on the mathematical pages. These finite
checks establish no arbitrary-choice row-selection theorem,
infinite realizer exclusion or verification tier.
