---
name: theory/g0_cycles/L2161_residue_matching_lift
desc: >-
  L2161: a positive rational affine cycle lifts edge by edge to a perfect
  matching of residue-filtered integer rank domains of explicit width.
  The incoming and outgoing integer witnesses at a rank need not agree.
tags: []
sources: []
id: L2161
statement: >-
  Let m>=3 and c be odd integers, m positive, and let distinct positive
  rationals y_0<...<y_(K-1), a permutation pi and integers 1<=e_i<=E
  satisfy m*y_i+c=2^e_i*y_pi(i). Suppose y_i=p_i/q with all p_i and q
  odd integers, q>0, and gcd(q,2*m*M)=1 for an integer M>=1. Define
  R=M*max(2*m,2^(E+1)) and D_i={u positive odd integer:
  y_i<=u<=y_i+R and u congruent to p_i*q^(-1) modulo M}.
  The bipartite graph on two copies of the rank set, with edge i->j
  whenever m*u+c=2^e*v for some u in D_i, v in D_j and e>=1,
  contains every edge i->pi(i), with e=e_i, and therefore a perfect
  matching. In particular every Hall neighborhood inequality holds.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:17:24Z
---

# theory/g0_cycles/L2161_residue_matching_lift

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2161_residue_matching_lift/_proof|_proof]]: An affine integer parameter on each edge supplies positive odd endpoints in the prescribed residue class, with explicit one-sided error bounds.

***

The [constructive proof](_proof.md) gives a positive integer pair on each
edge with both endpoints in the stated domains. Congruence of a rational
uses the inverse of its denominator modulo $M$; at $M=1$ it is vacuous.

**Significance.** Hall deficiency in this graph cannot detect a failure to
choose the *same* integer at a rank as source and target. This is a precise
limitation of edgewise existence, not of matching with that extra coupling.
In the tested 306-state example the rank intervals are disjoint even for
$M=12$, and all individual rows have multiplier 3 and literal offset 1.
Thus overlap, arbitrary rational edges, and forgetting the offset are not
the explanation for survival.

**Standing and scope.** Author-recorded proof, tier 0. No independent
examination or formal proof is claimed. This does not construct an integer
cycle or assert that every choice of smaller rank boxes has a matching.
The width grows linearly in $M$ and exponentially in $E$. The
[[research/g0_cycles/ordered_gap_transport/matching|matching comparison]]
tests fixed-width residue refinement and value consistency, with their
remaining uniformity gap.

The shared [[research/g0_cycles/ordered_gap_transport/evidence/_index|exact evidence]]
checks the edge construction on the required rational fixtures and integer
controls. Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/ordered_gap_transport/evidence/main.py
```

## Roadmap

The stated lifting result is complete at author standing. A cycle-exclusion
application needs a uniform source of narrower domains or an argument using
the equality of incoming and outgoing values at each rank.
