---
name: theory/g0_cycles/L13045_two_prefix_integer_lattice
desc: "Two ordinary exponent prefixes give an exact carry lattice and five uniform exclusions over completing tails."
tags: []
sources: []
id: L13045
statement: |
  For a positive exponent word w of length t and mass b, write
  rho(w)=sum_(i<t)3^(t-1-i)2^(sum_(j<i)w_j) and Q=2^(b+1).
  Its exact positive odd input cylinder is q_w+Q Z, restricted to
  positive inputs, where q_w=(2^b-rho(w))*3^(-t) modulo Q.
  Let alpha,beta have equal length t and mass b. Put
  R=q_beta-q_alpha modulo Q, B_j=sum beta[:j],
  c_j=rho(beta[:j])-rho(alpha[:j]), and
  L_j=(3^j L_0+c_j)/2^B_j. The integer initial differences of actual
  positive ordinary pairs are exactly R+Q Z. For specified 0<=j<t-1
  and integer m, the conditions L_j>=1, L_(j+1)<0, -L_(t-1)>=m
  have such a pair iff the first lattice point above
  ell=(2^B_j-c_j)/3^j is below -c_(j+1)/3^(j+1) and at most
  (-m*2^B_(t-1)-c_(t-1))/3^(t-1).
  For the five explicit prefix pairs in the shared evidence asset
  prefix_pairs.json, with all their recorded crossings and m=5,
  no such lattice point exists. Their terminal debt is one and their
  terminal outgoing exponents are (1,2), so positive -L_(t-1) is
  necessarily 5 modulo 8. Thus no ordinary pair realizes any of these
  seeded reversals with positive terminal reversal, regardless of
  the completing tails. This is not coverage of arbitrary prefixes.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T23:54:08Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L13045_two_prefix_integer_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13045_two_prefix_integer_lattice/_proof|_proof]]: Exact odd cylinders, their difference lattice, and rational interval certificates.

***

**Standing.** Author-recorded proof and exact finite certificates, tier 0;
no independent review. The [proof](_proof.md) distinguishes the exact
prefix criterion from admission to one closed source.

The five input pairs are specified in
`wiki/research/g0_cycles/source_context_carries/joint_profiles/evidence/assets/prefix_pairs.json`.
The [shared evidence](../../../research/g0_cycles/source_context_carries/joint_profiles/evidence/_index.md)
regenerates their complete native sources and checks every stated interval.

The [[research/g0_cycles/source_context_carries/joint_profiles/paired_prefixes|unequal-tail
argument]] uses this local necessary condition to repair five failures of
a real bound. Uniform prefix selection is still missing.

## Roadmap

The stated fixed-prefix exclusions are complete. Proving that every relevant
ordinary source supplies an excluded prefix is an open supplier problem.
