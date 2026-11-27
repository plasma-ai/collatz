---
name: theory/g1_tower/coherent_carry/L12611_virtual_phase_budget
desc: A complete prefix from source 103561 refutes the triangular source budget for the maximum virtual binary-run potential.
tags: []
sources: []
id: L12611
statement: |
  For integers z>=0 let V(z) be the sum of ell(ell+1)/2 over the maximal
  one-runs of its finite binary expansion. Set
  Phi(x)=max_{j>=0}(V(3^j(x+1)-1)-16j^2).
  For every positive odd integer M, every integer B with M<2^B,
  and every N>=0 on its shortcut-3x+1 orbit, put
  D(N)=sum_{n<N}v_2(x_n+1). Then
  Phi(x_N)-Phi(M)+D(N)-2N <= B(B+1)/2.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12611_virtual_phase_budget

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12611_virtual_phase_budget/_refutation|_refutation]]: The exact 51-letter source prefix and globally evaluated terminal energy that exceed the proposed budget.

***

**Standing.** Refuted at author standing, tier 0. For $M=103561$,
$B=17$, $N=51$, the proposed left side is $156>153$.
The [refutation](_refutation.md) retains the complete word, carry,
depth sum and exact phase maxima. No independent review is recorded.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/phase_repairs|phase-payment analysis]]
retains the terminal term responsible for this failure and tests repairs.
This does not refute the depth-only bound, another rate or source budget,
or a statement restricted to H1 orbits. In particular L527 is not refuted.

## How to verify

Read the refutation and run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

## Roadmap

The stated universal bound is refuted. The actual-word replacement and
its remaining payment are stated in
[[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613]].
