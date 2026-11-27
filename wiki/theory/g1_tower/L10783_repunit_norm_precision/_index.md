---
name: theory/g1_tower/L10783_repunit_norm_precision
desc: |
  Polynomial norm powers preserve too little three-adic precision to reach a new large-depth repunit clock.
tags: []
sources: []
id: L10783
statement: |
  Let e,v>=1, x=2^e, s in {-1,1}, s2=s(-1)^(e+1), F=2v x^2-sx+s2, L_0=2, L_1=s and L_j=s L_(j-1)-2v s2 L_(j-2). Then F divides R_j=(2v)^j x^(2j)-L_j x^j+s2^j for every j>=1. If 3 does not divide v and n=v3(F)>=2, then v3(R_j)=n+2v3(j). If the original data satisfy the signed L10778 clock and size conditions with d>=max(512,2h), then for every j>=2 this valuation is smaller than the prime divisibility required by any preferred-factor signed three-map clock at exponent je and positive floor. Thus direct norm matching cannot give such a new candidate, even if its middle and constant coefficients match.
status: proved
tier: 0
depends_on: [L10778, L10779]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:23:12Z
---

# theory/g1_tower/L10783_repunit_norm_precision

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10783_repunit_norm_precision/_proof|_proof]]: Polynomial norm powers preserve too little three-adic precision to reach a new large-depth repunit clock.

***

Polynomial norm powers preserve too little three-adic precision to reach a new large-depth repunit clock.

**Dependency roles.** [[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778 specifies the signed clock and preferred repunit interface]]; [[theory/g1_tower/L10779_repunit_coefficient_height/_index|L10779 supplies the elementary clock and coefficient upper bounds used before its logarithm theorem]].

**Standing.** Author-recorded tier 0. The complete argument is in
[_proof.md](_proof.md). No independent review or Lean verification is claimed.
Finite checks have their declared scopes and do not replace the argument.

**How to verify.** Read the proof, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared evidence page specifies the exact inputs, domains and limitations]].

## Roadmap

The stated claim has no remaining mathematical gap at author standing.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|joint arithmetic selection and complete integer return remain open]].
