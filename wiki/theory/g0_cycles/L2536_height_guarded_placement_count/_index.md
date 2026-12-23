---
name: theory/g0_cycles/L2536_height_guarded_placement_count
desc: "For two primitive rational V sources, every displacement allowed by the height guard fails the full conductor congruence."
tags: []
sources: []
id: L2536
statement: |
  For every primitive u=V_(r_1)...V_(r_N), r_i>=1, with D=2^(3R+2N)
  -3^(2R+N)>0, R=sum r_i, G=gcd(D,rho_u), assume G does not divide
  rho_w for w=P^r_1 E...P^r_N E, P=(1,2), E=(2). Let Y_i be the
  positive rational w-cycle phase immediately before E_i plus five,
  Y_max=max Y_i, T_i=sum_(j<=i) r_j, and
  B_i=2^(3T_i+2(i-1))*3^(2(R-T_i)+N-i). There exist integers d_i>=0,
  cyclically indexed, such that r_i+d_i-d_(i-1)>=0,
  (9/8)^d_i Y_i<(7/6)Y_max, and
  sum_i B_i*(8/9)^d_i=0 mod G, with modular inverses of nine.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-22T21:08:03Z
---

# theory/g0_cycles/L2536_height_guarded_placement_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2536_height_guarded_placement_count/_refutation|_refutation]]: Two primitive rational sources of period 58 have no zero residue in the full height bounds. Both admit the same lower-rank binary placement.

[[theory/g0_cycles/L2536_height_guarded_placement_count/evidence/_index|evidence/]]: Exact rotation, height and residue checks for two counterexamples, one common target and a positive control.

***

**Standing.** Tier 0 (author-recorded), refuted-as-stated. The
[refutation](_refutation.md) gives two primitive rational sources
with $(K,A)=(58,92)$ and $G=275863$. For each, all 138240 vectors
allowed by the height guard miss the congruence, even before
imposing nonnegative target runs.

The [[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|displacement criterion]]
proves closure, conductor retention and strict rank descent
for any solution. Both counterexamples admit the same lower-rank
target under [[theory/g0_cycles/L2532_full_conductor_binary_placement/_index|L2532's unrestricted binary placement]].
Their reduced denominator $D/G$ exceeds one.

**Verification.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2536_height_guarded_placement_count/evidence/main.py`.
The [[theory/g0_cycles/L2536_height_guarded_placement_count/evidence/_index|integer check]]
reconstructs the cycles, bounds and full counts, checks the common
target and recovers four solutions on a positive control.

**Other finite cases.** Every one of 109 selected singular primitive
rational sources has a solution with $0\le d_i\le2$. Eighty-eight
already have a binary solution. The other 21 have no binary solution,
but each admits a solution using a value two only where its actual
height bound permits it. The
[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/_index|complete finite count replay]]
retains the sources and counts every allowed vector in these stated
windows. None is an ordinary unit-forcing source.

The binary restriction is false even at coprime primitive totals
$(K,A)=(94,149)$, with source minimum above 1,000. Its full G is
215663. In that case the guarded three-choice search has exactly
54 closing vectors. That example rules out binary displacements alone.

## Roadmap

The universal count is settled. The restriction to ordinary sources
with $G=D$ and the unrestricted placement question in L2532 remain
open. The [[research/g0_cycles/higher_support_literal_descent/joint_placements|joint-placement analysis]]
also leaves coverage of arbitrary least-source words for L526 open.
