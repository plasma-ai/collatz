---
name: theory/g1_tower/L3364_complete_endpoint_optimizer
desc: "Complete nonroot endpoint one-norm optimization by Gauss reduction and coordinate kinks, with an actual-source fixed-window counterexample."
tags: []
sources: []
id: L3364
statement: |
  For rational s_a<s_b, integer Y, e>=1 and rho modulo 2^e, the
  minimum of D(u,v)=|(s_b*u-v)/(s_b-s_a)|+|(v-s_a*u)/(s_b-s_a)|
  over Gamma_e={(u,v) in Z^2:rho*u+v=0 mod 2^e}, Yu+v!=0,
  is attained among the following finite candidates. Gauss-reduce
  a basis b1,b2 in the squared Euclidean norm of the two endpoint
  coordinates; test b1,b2 and i*b1+b2 for the integers from floor(k)-1
  through floor(k)+2 at each existing coordinate kink k. This is a
  complete algorithm, with no bound on the sizes of those integers.
  For Y=28, s_a=0, s_b=4/9, rho=28 and e=16, the paid minimum
  (Y+s_b)*D is 65536, attained at (2304,1024). Searching only a
  radius-four integer window around the Euclidean center for
  -4<=j<=4 instead returns paid cost 593152/9.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:17:06Z
---

# theory/g1_tower/L3364_complete_endpoint_optimizer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3364_complete_endpoint_optimizer/_proof|_proof]]: Complete nonroot endpoint one-norm optimization by Gauss reduction and coordinate kinks, with an actual-source fixed-window counterexample.

[[theory/g1_tower/L3364_complete_endpoint_optimizer/evidence/_index|evidence/]]: Exact re-runnable author evidence for L3364, with full source and primitive payment.

***

Author-recorded, tier 0. The complete argument and exact author checks
have not received independent review. No proof of L527 is asserted.

The [proof](_proof.md) states the conventions, controls and exact
limitations. The [evidence](evidence/_index.md) recomputes the finite
checks from the full source.

## Roadmap

The finite optimization problem is closed. A bound on its output along one actual H1 source remains open; a fixed-cutoff mismatch equivalence does not prohibit such an estimate.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/_index|The ordered-block sketch retains the actual bank, full primitive price and unresolved cofinal estimate]].
