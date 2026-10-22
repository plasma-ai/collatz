---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence
desc: |
  Exact modular-lift controls and a retained 130-vector kernel span,
  with polynomial contact, arithmetic selection and actual height checks.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T15:24:48Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence/produce.py|produce.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence/main.py
```

Default and `--quick` run the same full finite suite. The dependencies
are Python integers, `Fraction`, `python-flint` and the repository
`Checker`. One thread is used. Runtime is about a minute, dominated
by the inherited large-depth sign control. Every failed obligation
exits nonzero, including under `python -O`. The checker performs no
lattice reduction and reads no saved success report.

The exact input `assets/spanning_witness.json` holds a 512-bit word,
130 integer coefficient-kernel vectors and a selected polynomial
row. The input word is the changing-bias word retained in
`../../evidence/assets/witnesses.json`. The new certificate was
produced by integer lattice reduction on the graph lattice with
T=2^(3M). Verification checks its equations and ranks directly;
the discovery output's own rank and height summaries are not trusted.
The input is below 1 MB and is retained as ordinary JSON.

The new checks cover:

- the rank-five/rank-four phase matrix, obstructing dual row and
  nonliftable selected residue at M=14,15,16,32,128,512;
- the height-four full-contact replacement on those same words;
- the exact functional ideal 3Z and the valuation-one replacement,
  including its monomial determinant with a second row;
- constant-choice proper approximants and explicit full coefficient
  spans, distinguishing coefficient independence from evaluation rank;
- all integer equations for the 130 retained vectors, rational and
  mod-3 ranks, and the computed coefficient heights and selection count;
- primitive normalization, full polynomial contact, leading valuation,
  actual remainder/tail valuations, evaluated gcd, and both height margins
  of the selected row at depth 16 and start 1024;
- rejection of an altered vector by the actual kernel equations.

The driver also imports the unchanged interval-approximation checker
at `../../evidence/main.py`, and executes all its literal-block,
minimum-degree, wrong-sign, evaluated-determinant and quadratic-delay
controls on that owner's retained inputs. It does not duplicate or
modify that checker or its data. These imports and the local
`produce.py` definitions are part of the executable dependency closure.
Importing the discovery definitions performs no lattice reduction.

Optional discovery uses `produce.py`, with `--length`, `--depth` and
an explicit `--output` path. Write candidates only into ignored
`output/` or other explicit working storage. The full 512-run
construction took about eight minutes on one thread; it is not needed
for replay. The program implements graph extraction and top-functional
selection. Saturation and the other sufficient branches are proved
and specified in the account, not claimed to be automated by this code.
Changing the graph scale does not certify a uniform success bound.

The complete suite has 55 checks. Their role is finite consistency
and witness replay. The infinite nonliftability family, bounded
saturation and polynomial-module alternative have their elementary
proofs on the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/_index|owning
account]]. No finite check establishes uniform short spanning,
rational-exception exclusion, L527 or an independent verification tier.
