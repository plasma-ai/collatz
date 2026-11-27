---
name: theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation
desc: "A dyadic coefficient staircase bounds the first useful Taylor order linearly and pays its complete original-bank height; value-sensitive first-pair selection remains open."
tags: []
sources: []
id: L10572
statement: "Let gamma=13/10, R=2^(-gamma), a in {3,5}, and B be a nonzero integer polynomial with v2(B_n)>=max(0,floor(gamma(n-d))). Then ord_(1/a)(B)(log2(a)-gamma)<=log2(sum |B_n|R^n)+gamma d+1. For the direct source deformation of L10563, an integral degree-d tuple of coefficient one-norm H has every nonzero scalar output F vanishing at u=1 to order at most [h+14+(11(m+D+1)+10)log2(a)+log2 H+d log2(a)]/(log2(a)-13/10). For a=3 and formal descent tuples with d=O(h), log2 H=O(h), F nonzero, the first nonzero F-Taylor coefficient and the corresponding G coefficient, after the full multiplier 2a^Emax, form a nonzero integer pair of bank precision K_h and height at most Emax log2(3)+O(h log h). Its surplus is [111761/9000-(4673/600)log2(3)]h^2-O(h log h)>0 eventually. Two independent such first pairs cofinally, or one with separately proved nonzero bank value, exclude a rational bank. Neither selection conclusion is supplied, and later independent Taylor pairs need not retain K_h precision."
status: proved
tier: 0
depends_on:
- L3693
- L10562
- L10563
- L10564
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T14:44:05Z
---

# theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_proof|_proof]]: A dyadic coefficient staircase bounds the first useful Taylor order linearly and pays its complete original-bank height; value-sensitive first-pair selection remains open.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, fixed-tape exclusion, whole-pillar result or strict-keystone
classification is asserted.

[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_proof|The proof]] gives the definitions, complete prices and scope.

**Dependency roles.** [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the safe denominator exponents]]; [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 identifies the original source normalization]]; [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct deformation, five descent equations and coefficientwise precision]]; [[theory/g1_tower/L10564_proportional_gap_formal_scalar_image/_index|L10564 supplies the actual finite polynomial inputs used to test Taylor extraction]].

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --taylor-quotient-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the finite domain and
required inputs. Finite replay supplements the uniform author argument;
it does not establish a cofinal selection theorem or raise its tier.

## Roadmap

The stated auxiliary result is complete. The remaining value-sensitive
selection and minimum bounds are open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|the first-coefficient and quotient sketch]].
