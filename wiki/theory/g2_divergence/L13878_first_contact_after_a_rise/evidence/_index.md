---
name: theory/g2_divergence/L13878_first_contact_after_a_rise/evidence
desc: |
  Check the offsets, five retained residue classes and uniform majority margin.
tags: []
sources: []
created: 2026-12-15T06:10:19Z
updated: 2026-12-15T06:10:27Z
---

# theory/g2_divergence/L13878_first_contact_after_a_rise/evidence

[[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|..]]

[[theory/g2_divergence/L13878_first_contact_after_a_rise/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L13878_first_contact_after_a_rise/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13878_first_contact_after_a_rise/evidence/main.py --quick
~~~

Both modes run the full calculation with Python integers and
fractions. The calculation takes less than a second. The check
reconstructs the two tables, the five residue classes of total
mass $335/729$, and the upper bound $497667/10^6$ for the charge
before rounding errors. The [[theory/g2_divergence/L13878_first_contact_after_a_rise/_proof|proof]]
supplies the reduction to these counts and controls the asymptotic
error.
