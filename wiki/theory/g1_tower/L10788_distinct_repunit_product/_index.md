---
name: theory/g1_tower/L10788_distinct_repunit_product
desc: |
  Distinct repunit quadratics multiply at the correct coefficient scale, while two explicit central families fail primary precision.
tags: []
sources: []
id: L10788
statement: |
  Let x=2^e with e>=2, s in {-1,1}, a>=1 and j integers, b=(2x+1)a-(s+1)(x+1)+j*x^2 and c=ab-2sa+s+1+s*j*(1-x). If b,c>0, then (a*x^2-s*x+s)(b*x^2-s*x-s)=c*x^4-s*x^2-1, and the second factor minus (2x+1) times the first is R_j=j*x^4-(s+1)*x^3+(s-1)*x^2-2s*x-2s. For any prime q, the product valuation is the sum and the lesser factor valuation is at most v_q(R_j) when R_j is nonzero. At new exponent 2e, the native central family j=-1,a=x/2+1,b=x/2-1,c=x^2/4-2 fails the L10785 primary modulus at every admissible clock for q=3 or 5 and e>=4; the negative-three family j=-1,a=b=x/2,c=x^2/4+1 likewise fails. The native three family j=-2,a=x+2,b=3x,c=3x^2+6x-4 fails at every such clock for e>=22. These conclusions do not exclude general changing a,j.
status: proved
tier: 0
depends_on: [L10785]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:41:49Z
---

# theory/g1_tower/L10788_distinct_repunit_product

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10788_distinct_repunit_product/_proof|_proof]]: Distinct repunit quadratics multiply at the correct coefficient scale, while two explicit central families fail primary precision.

***

Distinct repunit quadratics multiply at the correct coefficient scale, while two explicit central families fail primary precision.

**Dependency roles.** [[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785 identifies the exact new-clock primary modulus and bit]]. The product and valuation identities are elementary.

**Standing.** Author-recorded tier 0. The complete argument is in
[_proof.md](_proof.md). No independent review or Lean verification is claimed.
Finite identity checks support the stated scopes and do not prove an infinite
statement by enumeration.

**How to verify.** Read the proof and run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py --lifts-only
~~~

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence page specifies the finite domains and controls]].

## Roadmap

The stated claim has no remaining mathematical gap at author standing.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary selection and distinct-factor construction]]
remain open at simultaneous arithmetic admission and the separate full return.
