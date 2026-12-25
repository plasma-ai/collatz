---
name: theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/evidence
desc: |
  Exact counts and a move for every lift of every surviving class
  modulo thirteen times the twelfth power of three.
tags: []
sources: []
created: 2026-12-23T21:17:54Z
updated: 2026-12-23T21:17:54Z
---

# theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/evidence

[[theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/_index|..]]

[[theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/evidence/main.py
~~~

The entry point runs `paper/checks/avoidance.py` with assertions
enabled. The calculation needs only integer arithmetic in standard
Python. Allow a few seconds and 50 MB for the calculation.

The program constructs a set of classes modulo $R=13\cdot3^{12}$
by deleting classes with no remaining move. It then checks the conditions
directly on this set, including each of the three lifts modulo $3R$
when doubling fails. It verifies that every retained residue is prime
to three, that none is zero or four modulo thirteen, that $5$ remains
and that the counts are as follows.

~~~text
2340691 classes modulo 6908733, 345572 requiring an odd move.
~~~

The [[theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/_proof|proof]] explains how a move for each lift gives
an infinite walk. It excludes periodic roots in the density estimate.
The calculation makes no claim that the set contains every possible
root.
