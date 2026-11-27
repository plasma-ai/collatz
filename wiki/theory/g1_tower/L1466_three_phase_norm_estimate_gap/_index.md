---
name: theory/g1_tower/L1466_three_phase_norm_estimate_gap
desc: |
  The proved three-phase content bounds leave a negative cubic norm
  estimate, including all window shifts a/n at least -1/4.
tags: []
sources: []
id: L1466
statement: |
  Use the three-phase determinants and primitive P_n=P_(n,0) of L1464,
  and A_n,C_n,C of L1465. Put V_n=v2(P_n(rho)), N_n=||P_n||_1,
  L=log2(3), beta=23/600. Then along n=7b,
  liminf (V_n-log2 N_n)/n^3 >= 247/882-(2/9)L
                           +liminf log2(odd(C_n))/n^3.
  Using only the content lower rate of L1465 gives the certified leading
  estimate eta=247/882-(2/9-beta-C)L, which is strictly less than
  -8531/5292000. This is a negative lower estimate, not an upper bound
  on the actual primitive margin. For shifted windows a/n -> sigma>=-1/4,
  put u=1+sigma, E=u^2/6+1/18 and
  beta_sigma=u^2/20-7u^3/600 if u<=10/7, and u/14-5/147 otherwise.
  The analogous estimate is eta_sigma=17/294+sigma/14+E(1-L)
   +(beta_sigma+C)L. It is uniformly less than -845401/4543182000.
  These estimates do not supply a positive cubic margin, and do not
  exclude a larger actual margin from extra content or a sharper norm.
  [algebraic norm comparison; no irrationality conclusion]
status: proved
tier: 0
depends_on: [L1464, L1465]
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1466_three_phase_norm_estimate_gap

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_proof|_proof]]: An integer normalization cancels dyadic content exactly; rational
bounds certify the remaining cubic deficit and its shifted repair.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) bounds the
coefficient norm and certifies the negative sign by rational inequalities.
It records a failure of this estimate, not failure of every Hankel method.

**Dependency roles.** [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 supplies the exact seed valuation and shifted nonvanishing]].
[[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465 supplies the q-power and cyclotomic dividends]] used here.
The [shared exact evidence](../L1464_three_phase_hankel_valuation/evidence/_index.md)
checks all rational sign certificates. [[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467 retains the unresolved actual margin]]
and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|whole-target sketch]] state the
remaining input without promoting finite numerical growth.

## Roadmap

The estimate and its negative sign are closed at author standing. The
actual primitive margin has not been bounded above or proved divergent.
