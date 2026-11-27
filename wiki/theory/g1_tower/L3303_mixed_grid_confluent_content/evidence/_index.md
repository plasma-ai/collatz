---
name: theory/g1_tower/L3303_mixed_grid_confluent_content/evidence
desc: |
  Complete generic coefficient gcds test the confluent divisor on
  varied finite phase, depth, sign and shift parameters.
tags: []
sources: []
created: 2026-10-27T14:35:00Z
updated: 2026-10-27T14:36:52Z
---

# theory/g1_tower/L3303_mixed_grid_confluent_content/evidence

[[theory/g1_tower/L3303_mixed_grid_confluent_content/_index|..]]

[[theory/g1_tower/L3303_mixed_grid_confluent_content/evidence/main.py|main.py]]: ...

***

From the repository root, run

    uv run --no-sync python wiki/theory/g1_tower/L3303_mixed_grid_confluent_content/evidence/main.py

The default exact python-flint calculation takes about ten seconds.
It constructs n+1 polynomial evaluations in X, so their gcd over Q[q]
is the full coefficient gcd for a polynomial of degree at most n.
Every Bareiss division is checked. The cases cover h=1,...,5,
orders through 12, both signs, positive shifts and depths one and two.
The h=4,n=12 generic multiplicities and absence of a residual factor
are also reconstructed. A wrong phase count or excessive asserted
multiplicity makes the divisor check fail.

`--quick` uses three smaller symbolic cases. All checks use explicit
failures and remain active under Python optimization. The all-order
rank argument and the asymptotic constant are proved in prose;
finite coefficient gcds do not prove those assertions or any tape exclusion.
