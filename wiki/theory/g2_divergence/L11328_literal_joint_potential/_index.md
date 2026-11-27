---
name: theory/g2_divergence/L11328_literal_joint_potential
title: A joint price and quality budget for literal renewal
desc: "A product controls two primitive prices and qualities, while exact triangle, transport and conductor charges allow temporary losses."
tags: []
sources: []
id: L11328
statement: |
  Let n be a positive integer and T its shortcut 3x+1 map. Write
  2^t X_t=3^s_t n+C_t. For a primitive original ray (A,B), A>0,
  E=An+B nonzero, put nu=v2(E), H=A+abs(B), Q=2^nu/H,
  g_t=gcd(2^t A,3^s_t B-A C_t), and
  P_t=max(abs(2^t A/g_t),abs((3^s_t B-A C_t)/g_t)).
  Then g_t=2^min(t+v2(A),nu)*3^min(s_t,v3(A)) and Q<=n.
  For two different such rays, R_t=(P_t(r1)/Q(r1))*(P_t(r2)/Q(r2))
  satisfies P_t(ri)<=n^2 R_t and Q(ri)>=1/(n R_t), i=1,2.
  Transport multiplies R exactly by the product of the two price ratios.
  For a literal clearing triangle alpha*b-beta*a=gamma*c with signed
  complete original contents, the complete price upper bound U_c and
  quality lower bound L_c defined in the proof give N_c<=U_c/L_c,
  where N=P/Q. Replacing the more costly input therefore multiplies R
  by at most (U_c/L_c)/max(N_a,N_b). A positive conductor drop obeys
  the exact native level identity and joint charge stated in the proof.
  These identities assert no supply of new rows or cofinal bound on R.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T04:22:11Z
---

# A joint price and quality budget for literal renewal

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11328_literal_joint_potential/_proof|_proof]]: Complete primitive normalization, two paid triangle norms and exact transport and level charges for one ordinary source.

[[theory/g2_divergence/L11328_literal_joint_potential/evidence/_index|evidence/]]: Exact original-source replays of literal joint charges, complete finite move components, and the initial-budget counterexample.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary.
The finite evidence checks actual partial clearings, complete contents and
counterexamples to stronger renewal rules. It does not prove L528 or give
independent verification.

**Role.** The product pays both directions at one common cut while allowing
intermediate quality loss. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|renewal sketch uses this product to state its remaining cofinal supplier]].

## How to verify

Read the proof, then run the exact finite evidence:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11328_literal_joint_potential/evidence/main.py
```

The [[theory/g2_divergence/L11328_literal_joint_potential/evidence/_index|evidence scope]] specifies each finite domain and the source tuples.

## Roadmap

The stated identities and conditional bounds are complete at author scope.
Forcing a bounded or subcritical product at cofinal full-depth cuts remains
open in the linked research sketch.
