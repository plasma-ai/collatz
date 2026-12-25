---
name: theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/evidence
desc: |
  Finite inequalities for the separation of paths and the two
  exponential moments for return times.
tags: []
sources: []
created: 2026-12-23T22:00:40Z
updated: 2026-12-23T22:00:41Z
---

# theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/evidence

[[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_index|..]]

[[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/evidence/main.py
~~~

The entry point runs `paper/checks/increments.py` with assertions
enabled. The calculation uses integer arithmetic and the Python
standard library. Allow a few seconds and 20 MB for the calculation.

The first check deletes residues with no allowed move, verifies
the potential after 27 iterations, and computes the possible
intervals of common offsets, scaling the endpoints at depth $i$
by $3^i$. One interval remains at depth 20 and none at 21.

The second check minimizes over all possible residues of the odd
successor. It gives a lower bound of $8/5$ on the expected number
of divisions by two after adding the change of the potential,
for the uniform law on each alphabet.

~~~text
505 classes, potential range 3 to 27, no common offset at depth 21.
Increments (1, 3), minimum 32/20 on 16 classes.
Increments (1, 3, 5), minimum 24/15 on 8 classes.
~~~

The [[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_proof|proof]] deduces separation of affine maps,
reachability and exponential moments from these inequalities.
The computation alone does not prove any of those assertions.
