---
name: theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence
desc: Check the two contraction factors and replay the unequal-gap identity exactly.
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence

[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_index|..]]

[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence/main.py`.
Both modes evaluate the two endpoint inequalities with python-flint
balls at 40 decimal digits. A separate rational calculation pushes
the residue law through five levels and compares the collision
increment to the geometric series of affine correlations. Gaps are
grouped only for constructing the residue law. For the correlation
sum the shift has period dividing $3^j$ by the binomial expansion of
$4^{3^j}$. The run takes a few seconds or less. The entropy argument
and the extension to all depths are on the proof page.
