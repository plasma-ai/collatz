---
name: theory/g0_cycles/L11057_weighted_context_occupancy
desc: "Positive affine closure controls reciprocal occupancy, and common-context spacing gives a harmonic bound for ordinary orders of the literal full-U alphabet."
tags: []
sources: []
id: L11057
statement: |
  Let S_0,...,S_(J-1)>0 satisfy S_(k+1)=lambda_k*S_k+mu_k
  cyclically, with lambda_k,mu_k>0 and Lambda=product lambda_k<1.
  Put s=min S_k, O=sum s/S_k, mu_min=min mu_k and mu_max=max mu_k.
  Then s*(1-Lambda)/mu_max<=O<=s*(1-Lambda)/(Lambda*mu_min).
  For a primitive positive ordinary source formed from an odd number J>=3
  of L2729's alternately reflected blocks, with eleven fixed edges for A
  and twelve for B, put G=2^17*3^31 and H=sum_(j=1)^(J-1)1/j.
  For every integer L>=0, O<=2^L*(1+s*H/(G*3^(27L))).
  In particular, with eta=log(2)/log(3^27),
  s*(1-Lambda)<=4*mu_max*max(1,(s*H/G)^eta).
status: proved
tier: 0
depends_on: [L2729, L11056]
created: 2026-10-28T23:40:00Z
updated: 2026-10-29T01:58:43Z
---

# theory/g0_cycles/L11057_weighted_context_occupancy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11057_weighted_context_occupancy/_proof|_proof]]: Exact positive closure and harmonic packing within context classes give a necessary conductor restriction.

[[theory/g0_cycles/L11057_weighted_context_occupancy/evidence/_index|evidence/]]: Exact reciprocal enclosures and context thresholds on nine retained rational full-U block orders, with a native multiplier control.

***

The [_proof.md](_proof.md) separates positive affine closure from ordinary
integer spacing. The latter bounds the sum of reciprocal heights within
each common-context class. The result is a necessary restriction on the
surviving orders, not an exclusion of all such orders.

**Dependency roles.**
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|L2729 supplies the literal paired anticycle and its A/B block maps]].
[[theory/g0_cycles/L11056_local_context_minimum/_index|L11056 supplies distinct ordinary boundary values and their common-context divisibility]].
Only that elementary part of L11056's proof is consumed; its conditional
period exclusion and ordinary-minimum premises are not used.

**Standing.** Author-recorded proof, tier 0. The evidence reconstructs nine
retained rational controls and checks exact occupancy enclosures and context
thresholds. They omit ordinary S and do not establish universal selection.

## How to verify

Read the proof and run from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L11057_weighted_context_occupancy/evidence/main.py`.
The [evidence index](evidence/_index.md) states its finite scope and inputs.

## Roadmap

The stated bounds have an author proof. Excluding all ordinary orders
satisfying the remaining small-occupancy condition is open in the
[[research/g0_cycles/full_u_weighted_selection/occupancy|ordinary-source selection sketch]].
For globally least sources,
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|an explicit affine construction supplies an ordinary boxed half target for every order of this alphabet]].
That separate descent does not require the occupancy bound.
