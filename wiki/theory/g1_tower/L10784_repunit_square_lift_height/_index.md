---
name: theory/g1_tower/L10784_repunit_square_lift_height
desc: |
  Every positive whole-square repunit lift has a cubic coefficient lower bound, excluding the large-depth size window.
tags: []
sources: []
id: L10784
statement: |
  Let e>=6, x=2^e, epsilon=(-1)^(e+1), v>=1 and F=2v x^2-x+epsilon. If positive integers w,G satisfy 2w x^4-x^2-1=G F^2, then w>=x^3/2304. For e>=256 this exceeds the upper bound 1081 x^2(8e)^14 for a native L10778 candidate at exponent 2e and d_new>=max(256,2h_new). Consequently no such positive whole-square lift lands in that size window. No assertion is made for preservation of only the three-primary part of F^2.
status: proved
tier: 0
depends_on: [L10778]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:23:12Z
---

# theory/g1_tower/L10784_repunit_square_lift_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10784_repunit_square_lift_height/_proof|_proof]]: Every positive whole-square repunit lift has a cubic coefficient lower bound, excluding the large-depth size window.

***

Every positive whole-square repunit lift has a cubic coefficient lower bound, excluding the large-depth size window.

**Dependency roles.** [[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778 supplies the eventual coefficient size cap at the new exponent]].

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
