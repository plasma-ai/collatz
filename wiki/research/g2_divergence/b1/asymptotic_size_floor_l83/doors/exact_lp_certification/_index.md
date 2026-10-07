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
updated: 2026-10-07T22:29:16Z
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

- **Re-certify k = 11.** Reconstruct the paper's program
  LNT_11(lambda) (the general program is printed as (2.7)-(2.14) on
  pages 4-5, with the index conflicts the Theorem 2.2 extraction
  records; the appendix on pages 18-20 prints only the k = 2
  difference inequalities and the different L_2^EL program) and find
  and verify a rational feasible point: the paper prints the
  parameter and the objective value, not the feasible vector.
  Any lambda' slightly below 1.7922310 that admits an exact
  rational feasible point certifies gamma' = log2 lambda' arbitrarily
  close to 0.84175; the display constant then becomes that point's
  own max c, not necessarily 98.4009647.
- **Certify a lower rung.** The same certificate at k = 2 or k = 3
  (gamma_2 ~ 0.4366, gamma_3 ~ 0.6113) is far smaller, but its
  exponent falls below the in-corpus certified floor 41/64 = 0.640625
  of [[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191]], which
  needs no divergence hypothesis; such a certificate would test the
  method, not raise the floor. The least rung whose printed exponent
  exceeds 41/64 is k = 4 (gamma_4 ~ 0.6891 in Table 2), still on (c)'s
  divergence hypothesis and below 0.84.

Either variant, if executed, upgrades (c) in place (same statement
shape, better constant grade) and would be recorded as a statement
repair on the claim, or as a successor claim if the exponent moves.
No obstruction is known -- this is work, not a wall: the system size
at k = 11 (3^10 = 59049 principal variables, one per class mod 3^11
with m = 2 mod 3, and, on the page-5 reading of the auxiliary index
set, 3^9 = 19683 auxiliary variables, with their inequality rows)
is the only reason it has not been done in-tree.
On 2026-10-07 this page's system size was corrected from 3^11
residue classes, and its k = 11 route from a published point and an
appendix construction that the paper does not supply, and its
lower-rung variant from a bar at L104's 27/64 to L191's 41/64.
