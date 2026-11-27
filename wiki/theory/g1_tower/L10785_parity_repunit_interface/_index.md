---
name: theory/g1_tower/L10785_parity_repunit_interface
desc: |
  Either repunit factor and either excess parity give an exact seed, common endpoint, size filter and necessary first-drop law.
tags: []
sources: []
id: L10785
statement: |
  Let q in {3,5}, s in {-1,1}, d,h,e,u>=1, Q=q^d>A=2^h, B=Q-A, x=2^e, eta in {0,1}, E=2e+eta, H=2^E, epsilon in {-1,1}, T=x+epsilon, k=v_q(T), du>k, M=q^(du-k), and F_w=w x^2-sx+s epsilon for w>=1. If M divides F_w, wT-s>0, v2(wT-s)=eta and wT=s modulo B, then z=(T/q^k)F_w/M yields an exact positive odd integer seed (h,...,h,h+E) of length u from m=(A^u z-s)/B to n=(wT-s)/(2^eta B). Under the signed clock, z<=Z is equivalent to w<=W(u) with Z and W as in the proof. An equal-clock partner exists exactly when the deterministic odd orbit of n has a length-u prefix with all letters at least h, excess E and endpoint m. It then gives a positive integer cycle on natural units. With alpha=Bn+s, alpha=0 cannot give positive excess; otherwise a necessary first-drop condition is v2(alpha)=hr for some 1<=r<=u. This includes k=0 and makes no unbounded existence claim.
status: proved
tier: 0
depends_on: [L10773]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:23:12Z
---

# theory/g1_tower/L10785_parity_repunit_interface

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10785_parity_repunit_interface/_proof|_proof]]: Either repunit factor and either excess parity give an exact seed, common endpoint, size filter and necessary first-drop law.

***

Either repunit factor and either excess parity give an exact seed, common endpoint, size filter and necessary first-drop law.

**Dependency roles.** [[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies the necessary numerator size bound and the equal-clock partner criterion]].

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
