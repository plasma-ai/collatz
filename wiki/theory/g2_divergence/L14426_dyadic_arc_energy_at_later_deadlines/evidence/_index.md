---
name: theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence
desc: |
  Exact lift and weight calculations for 4374 units modulo
  the eighth power of three. The minimum expansion after
  rounding gives the exponent for the inverse tree.
tags: []
sources: []
created: 2026-12-23T03:04:59Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence

[[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/_index|..]]

[[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/main.py --quick
~~~

Allow a few seconds with the repository tools. No input
files are needed. Both modes use exact integers and fractions.
For [[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/_proof|the inverse tree in Section 1]],
check the two fifth-power inequalities defining each of the
22 floors, the 4374 unit residues, their 13122 lifts and
the 11 integral child gaps per lift before excluding nonunits.

Full mode starts with weight $10^9$ on units and zero elsewhere.
It computes 28 simultaneous updates, taking the minimum over
the three lifts at each update. It checks positivity on units
at step 27 and the minimum ratio of step 28 to step 27,
$7474427107/7382161348$, first attained at residue 3077.
Quick mode skips these updates. Both modes use this fraction
to check the loss at gap 22 on raising the exponent from
$4/5$ to $2401/3000$, and check $(201/200)^{200}>2$.

The calculation supplies only the finite inequalities.
The count of distinct predecessors by the deadline, the
step function comparisons and both asymptotic bounds require
the proof. The program tests no permanent miss.
