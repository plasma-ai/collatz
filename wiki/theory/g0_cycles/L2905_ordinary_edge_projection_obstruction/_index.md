---
name: theory/g0_cycles/L2905_ordinary_edge_projection_obstruction
desc: "Exact positive integer edge balances rule out strict pointwise descent for quadratic moments and residue-tagged prime-valuation potentials."
tags: []
sources: []
id: L2905
statement: |
  Let F(n)=(3n+1)/2^v_2(3n+1) on positive odd integers and let
  D={n>=5: n odd, 3 does not divide n, F(n)>1}. There are 22
  distinct inputs in D with distinct successors, for which the input
  and successor sets have equal products, sums and sums of squares,
  but are different sets. There is also a positive integer weighted
  family of 51 distinct edges n->F(n), n in D, of total weight 2099311,
  with equal weighted first and second moments, equal counts in every
  residue modulo 12, and equal weighted prime valuations separately
  in every residue modulo 12, but with nonzero boundary on actual
  integer values. Consequently no real-valued potential of the form
  V(n)=a*n+b*n^2+sum_r c_r*1_(n=r mod 12)
       +sum_(p prime,r) d_(p,r)*v_p(n)*1_(n=r mod 12)
  is strictly decreasing on every edge n->F(n) with n in D.
  Each prime sum is finite at any n; its coefficients may be arbitrary.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T09:00:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2905_ordinary_edge_projection_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_proof|_proof]]: Two exact positive edge certificates and the resulting obstruction to strict linear feature-potential descent.

[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence/_index|evidence/]]: Recompute literal edges, prime factors, quadratic moments, residue-tagged balances and actual boundaries for two exact positive certificates.

***

The [proof](_proof.md) uses the retained positive certificates and the
linearity of weighted drift. These are actual ordinary integer edges, not
rational cycles or independent modular lifts. The failure is in discarding
the full source/target value correspondence.

**Standing.** Author-recorded finite certificates and proof, tier 0.
No independent examination. No minimum witness size, exhaustive search,
optimality, nonlinear-potential obstruction or integer countercycle is claimed.

**Verification.** Run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence/main.py`.
The [[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence/_index|exact evidence]]
reads the two small JSON witnesses, recomputes every literal edge and prime
factor, checks all feature balances and confirms the nonzero actual boundary.
It takes seconds, uses no optimizer and writes no output files.

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
a hypothetical orbit has zero boundary at each actual value. A weighted
balance after a feature projection is weaker, as these certificates show.
The [[research/g0_cycles/ordered_gap_transport/matching|shared-value matching repair]]
retains information lost by this projection; it is not refuted by the present
claim. The [[research/g0_cycles/changing_mass_trace/_index|whole cycle sketch]]
still needs ordinary source closure rather than another finite family of
pointwise aggregate identities.
