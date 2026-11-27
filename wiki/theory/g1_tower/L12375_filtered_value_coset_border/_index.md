---
name: theory/g1_tower/L12375_filtered_value_coset_border
desc: Exact value cosets partition escaping contacts, and a complete border has an explicit value index and compatibility test.
tags: []
sources: []
id: L12375
statement: |
  Let L be a finite-rank free abelian lattice, phi:L->Z with phi(L)=delta Z,
  delta>0, V in L with phi(V)=delta, and L0=ker phi. The nonzero-value
  elements of L are the disjoint union over j>=0 of
  C_j=2^j V+(L0+2^(j+1)Z V), and phi has exact binary valuation
  v2(delta)+j on C_j. For an integer functional ell on L suppose the image
  of (ell,phi) has rank two. In an integer basis write b_i=ell(U_i),
  v_i=phi(U_i), d=gcd_i b_i and Delta=gcd_(i<j)(b_i v_j-b_j v_i).
  Then phi(ker ell)=(Delta/d)Z. Put delta_new=Delta/d. The coset C_j
  meets ker ell exactly when gcd(ell(L0),2^(j+1)ell(V)) divides
  -2^j ell(V), equivalently j>=v2(delta_new/delta). These statements
  give compatibility and value ideals, not a norm bound on a correction.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12375_filtered_value_coset_border

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12375_filtered_value_coset_border/_proof|_proof]]: Exact value cosets partition escaping contacts, and a complete border has an explicit value index and compatibility test.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite evidence support the stated scope. No independent examination or
whole-L527 conclusion is claimed.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|declared exact evidence coverage]]. From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py`.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|The direct-quotient sketch]] explains
how this result affects the selected nonroot-value construction.

## Roadmap

The partition, ideal and compatibility assertions are closed. Pricing an escaping correction through cofinal literal borders is open.
