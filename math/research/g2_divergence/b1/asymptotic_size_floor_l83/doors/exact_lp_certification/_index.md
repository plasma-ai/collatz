---
name: research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification
desc: |
  Open door: discharge part (c)'s provenance flag by certifying the
  k = 11 feasible point of the Krasikov-Lagarias linear program in
  exact arithmetic (or re-deriving a feasible point at any k with
  exact rational entries), upgrading the constant pair
  (C_max, gamma_11) from numeric-LP grade to certified.
tags: []
sources: []
status: open
created: 2026-07-23T21:12:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification

[[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/_index|..]]

***

The gap this door addresses is exact support for part (c)'s numerical LP
input: [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2's k = 11 data]],
lambda = 1.7922310 and C_max = 98.4009647, attributed to D. Applegate in
the held arXiv:math/0205002v1 preprint (printed/file page 16). The table
entries are claims checked, but supply no exact feasible-vector or
rounding-error certificate. The claim consumes them at numeric-LP grade;
this source extraction does not remove that qualification.

The [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Theorem 2.2 extraction]]
records the program's direct residue-class domain and the conflicting
printed auxiliary indices on pages 4-5. Its definition coverage is
partial. Before an exact certificate could support this import, the
program specification and its correspondence with the invoked theorem
would need to be reconciled; no reconciliation, certificate or consumer
bridge is established by the source extraction. The door remains open.

The route: feasibility of a linear program is a finite certificate --
a single rational feasible point checked against finitely many linear
inequalities in exact arithmetic. Two variants:

- **Re-certify k = 11.** Reconstruct the paper's inequality system
  at k = 11 (states mod 3^11; the paper prints the k = 2 system in
  full in its appendix, from which the general construction is
  mechanical) and verify a rational perturbation of the published
  point. Any lambda' slightly below 1.7922310 that admits an exact
  rational feasible point certifies gamma' = log2 lambda' arbitrarily
  close to 0.84175; the display constant then becomes that point's
  own max c, not necessarily 98.4009647.
- **Certify a lower rung.** The same certificate at k = 2 or k = 3
  (gamma_2 ~ 0.4366, gamma_3 ~ 0.6113) is far smaller and would
  already give (c) a certified variant beating L104's 27/64 at k = 3
  -- at the price of a weaker exponent than 0.84.

Either variant, if executed, upgrades (c) in place (same statement
shape, better constant grade) and would be recorded as a statement
repair on the claim, or as a successor claim if the exponent moves.
No obstruction is known -- this is work, not a wall: the system size
at k = 11 (3^11 = 177147 residue classes with per-class inequality
rows) is the only reason it has not been done in-tree.
