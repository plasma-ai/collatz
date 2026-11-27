---
name: theory/models_computation/relational_induction/L8251_original_price_half_ladder
title: "A binary half of a long departure has a smaller original head"
desc: "An exact merger at the original price for r=15 through 22, with the full ternary source guard retained."
id: L8251
statement: >-
  Let V=OOOOEOOOEEE, B=EO V^5, A=3^36, D=2^57, C5=19*3^34*(A^5-D^5)/(A-D). For 15<=r<=22 let g=7r+182, w3=47/2^(11r+3) mod9, Ystar=(A^5*3^(7r)*w3+C5)/D^5 mod3^g, kappa=2^(11r+3)*D^5/(3*A^5*3^(7r)), beta=-2^(11r+3)*C5/(3*A^5*3^(7r))-47/3. For s>=84 and positive odd U with Y=5+4^s U=Ystar mod3^g, n=kappa*Y+beta is a positive odd integer and OOE V^r B^5 takes n natively to 3Y-17. If U=1 mod4, h=(Y-7)/2 is a positive integer below n. The source continues by E O^(2s-1) EE and the head by O^(2s-1) EO to the common value (9^s U-1)/4. Modular divisions invert units.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# A binary half of a long departure has a smaller original head

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8251_original_price_half_ladder/_proof|_proof]]: Full source reconstruction and an original-price merger on a binary half of the long departure family.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** The proof reconstructs every source guard and uses the original integer price. The complementary binary classes and r>=23 remain outside the half-head assertion.

**Conventions.** Words act from left to right. E and O on an actual
integer trajectory require their native even and odd guards. Formal
signed anchors are used only where explicitly stated.

**Consumer.** [[research/models_computation/relational_induction/prefix_grafts/_index|The guarded prefix-graft construction]]
uses this result at its displayed scope and retains complete guard
coverage and the global decreasing-trace obligation.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/prefix_grafts/evidence/main.py
```

[[research/models_computation/relational_induction/prefix_grafts/evidence/_index|The exact evidence specification]]
separates the finite calculation, native calibrations, and the analytical
arguments carrying unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research states the remaining coverage and trace problem.
