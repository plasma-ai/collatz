---
name: theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence
desc: Exact Gaussian countervectors, determinant gcds and projection ideals check the scope of the valuation-only obstruction.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:31:09Z
---

# theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence

[[theory/g1_tower/L3476_valuation_clock_price_obstruction/_index|..]]

[[theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence/main.py`.

At orders eight and ten the program constructs the displayed Gaussian
polynomial explicitly, checks every coordinate divisibility and contact,
and verifies N^(2(n+1))*2^(52n(n+1))<det(BB^t) using integers. The basis
comes from the saturated kernel. Reduction helps compute the determinant;
it does not select the countervector.

All 174 maximal minors at orders one through four are used to verify the
common factor V_n away from two and three. A separate direct determinant
and integer-normal-form replay gives 2433 checks of the projection formula,
including all supports at binary orders one through three on three tapes
and complete-plateau orders one and two.

The support calculation at n=2,4,6,8 uses the exact minor valuation
formulas, not lattice-vector enumeration. Its lower bounds miss the
required binary thresholds. The default includes zero, one, popcount and
complete-plateau sources. --quick retains all minor/projection checks,
omits the order-eight/ten vectors and reduces the support test to n=2.
No external data is read. Expected runtime is under two minutes.

All checks are author evidence. The infinite claims are established by
the written arguments; finite grids do not prove their asymptotics.
