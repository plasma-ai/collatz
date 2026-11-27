---
name: theory/g1_tower/L3191_integral_root_deflation
desc: The actual integer root factors a carry approximation through an integral positive series with an asymmetric numerator degree.
tags: []
sources: []
id: L3191
statement: |
  Let the shortcut 3x+1 orbit of one positive integer M have infinitely
  many odd times t_j, indexed from zero. Put Y=M+1, let E_j count the
  even steps before t_j, set E_(-1)=0, c_j=2^E_j-2^E_(j-1), and
  f(q)=sum c_j q^j. The formal series G=(f+Y)/(2-3q) has positive integer
  coefficients satisfying 2G_j=2^E_j(x_(t_j)+1). If P,B are integer
  polynomials of degrees at most n, where 0<=n<N are integers, and Pf-B=0 modulo q^N, then
  B(2/3)+Y P(2/3)=0 if and only if there is an integer polynomial D of
  degree at most n-1 with B+YP=(2-3q)D and PG-D=0 modulo q^N.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:12:18Z
---

# theory/g1_tower/L3191_integral_root_deflation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3191_integral_root_deflation/_proof|_proof]]: Successive odd states give positive integral deflated coefficients and elementary integer division characterizes the root branch.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) retains
the one original positive integer at every degree. Positivity and integer
coefficients do not by themselves supply a height estimate for this
asymmetric approximation problem.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/transport_geometry|root geometry and continuation]]
explain its role in the exceptional zero branch. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/evidence/_index|finite evidence]]
checks an actual root lift and the sign and multiplier controls.

## How to verify

Check the recurrence from successive odd states and the integral linear
factor division. A formal parity word realized by different finite seeds
does not satisfy the fixed-integer hypothesis of this statement.

## Roadmap

The identity is complete. A cofinal bound excluding persistent cheap root
directions, or paying for their independent replacements, remains open.
