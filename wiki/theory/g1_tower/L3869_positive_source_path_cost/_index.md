---
name: theory/g1_tower/L3869_positive_source_path_cost
desc: Every positive source path has an exact integer cofactor cost, and splitting comparisons cannot lower its total primitive height.
tags: []
sources: []
id: L3869
statement: |
  Fix an odd prime q and a positive primitive row t_0+sum_(i=1..m)t_i=z,
  with t_0=q^p_0 C_0, t_i=2^b_i q^p_i C_i, z=2^K Z,
  0=b_1<...<b_m<K, p_0>p_1>...>p_m=0, and all C_i,Z positive
  and coprime to 2q. Write out(n) for the factor remaining after
  removing all 2 and q factors. For disjoint sets A,G of toll indices,
  G nonempty, let s_A=t_0+sum_(i in A)t_i, U_A=out(s_A),
  C_G=out(sum_(i in G)t_i), g=gcd(U_A,C_G), and b_A the least
  omitted binary clock, with b_all=K. For a nonzero zero-sum relation,
  divide its full gcd and define R as its maximum absolute coordinate
  divided by the product of the coordinates' outside parts; Phi=log2 R.
  The comparison (s_A,sum_G t_i,-s_(A union G)) has
  R=2^(b_(A union G)-b_A)*g^2/(U_A*C_G). Every ordered partition
  of the tolls therefore has product R=2^K/F_path, where
  F_path=product_edges (U_A/g)*(C_G/g) is a positive integer.
  With L=log2 C_0+sum_i log2 C_i, its full original/output defect
  is D_path=log2 F_path-L. Moreover its product of primitive
  comparison heights is at least that of the direct comparison
  (t_0,sum_i t_i,-z). Thus if the direct path maximizes sum Phi,
  it minimizes epsilon*S+D for every epsilon>=0, where S is the
  sum of the primitive logarithmic comparison heights.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T07:06:00Z
---

# theory/g1_tower/L3869_positive_source_path_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3869_positive_source_path_cost/_proof|_proof]]: Distinct binary clocks and multiplier phases give an exact cofactor telescope; a gcd divisibility proves height monotonicity.

***

**Standing.** Author-recorded proof, tier 0. [_proof.md](_proof.md) derives
the complete gcd formula and height monotonicity, including arbitrary
nonconsecutive toll groups. The theorem concerns positive source paths;
additional signed columns are outside its hypotheses.

The strict ordering concerns normalized multiplier phases, including the
multiplier factors inside every toll coefficient. General complete rows
need not satisfy it. [[theory/g1_tower/L3870_complete_path_valuation_ledger/_index|L3870 supplies the additional multiplier-valuation charges for those rows]];
its exact ledger does not by itself provide the H1 upper bound.

The formula gives an exact finite subset recurrence, not an upper bound
along an H1 orbit. Its role in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/path_costs|H1 full-norm consumer]]
is to identify both quantities that still need control: log2 F_path and
the sum of comparison heights.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence/main.py --section paths`.
The full default enumerates the declared two-comparison and all-partition
domains. A separate direct-norm enumeration checks every ordered partition
of small positive and control-map fixtures. Finite optimality has exactly
those domains, not arbitrary depths or extra signed columns.

## Roadmap

The exact ledger is complete at author standing. Bounding its minimum with
the height penalty on cofinal normalized prefixes of one H1 source remains
open. The finite direct-path optima do not refute such an asymptotic supplier.
