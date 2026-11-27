---
name: theory/g1_tower/L3866_four_feature_pd_obstruction
desc: Globally present-dominated terminating orbits rule out a linear four-feature cheap-price potential.
tags: []
sources: []
id: L3866
statement: |
  Write T(x)=(3x+1)/2 for odd x and x/2 for even x, and call an
  odd anchor x=2^d u-1 present-dominated when
  3*v2(T^j(x)+1)-2j<=3d for every j>=0. Put alpha=log2(3),
  delta=1-3*alpha/5, c_d=3^d-2^(d+1), and H_d(u)=v2(c_d*u+1).
  Fix 0<c<delta, a=delta-c and 0<epsilon<c/alpha.
  There are no real beta_1,...,beta_4 and integer d_*>=2 such that
  Phi(u,d)=beta_1*log2(u)+beta_2*d+beta_3*H_d(u)+beta_4*H_(d+1)(u)
  is bounded below on all positive odd present-dominated states with
  d>=d_*, and Phi(u,d)-Phi(v,e)>=(1-a)*(e+1)-epsilon*alpha*d
  on every unit-gap row 2^(e+1)*v=3^d*u+1 whose two anchors are
  present-dominated and d,e>=d_*. Counterfamilies may all be chosen
  to terminate at the 1,2 cycle. The statement does not concern a
  potential restricted to hypothetical divergent H1 orbits.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3866_four_feature_pd_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3866_four_feature_pd_obstruction/_proof|_proof]]: A terminal power of two makes arbitrarily deep refill witnesses globally present-dominated and contradicts the four coefficient constraints.

***

**Standing.** Author-recorded proof, tier 0. The exact terminating
construction in [_proof.md](_proof.md) supplies globally present-dominated
witnesses, including their entire infinite tail. A finite recognizer or
floating linear-programming verdict is not used as its substitute.

The cheap parameters are those whose role in the larger argument is proved
by [[theory/g1_tower/L3865_pd_chain_clock_budget/_index|L3865's positive
H1 clock budget]]. That result motivates the family but is not needed to
prove this obstruction. This is a limitation of four specified features,
not a refutation of L527 or of nonlinear state potentials.

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence/main.py --section refills`.
It reconstructs exact terminal exponents and checks the integer prefix and
the global tail certificate. The infinite family is justified in prose.

## Roadmap

The stated obstruction is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/refill_states|source-pulled anticipatory repair]]
retains the refill but still needs an accumulated height and cofactor bound.
