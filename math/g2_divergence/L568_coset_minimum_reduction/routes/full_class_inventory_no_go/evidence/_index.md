---
name: g2_divergence/L568_coset_minimum_reduction/routes/full_class_inventory_no_go/evidence
desc: |
  One exact driver: the six budget-law quotient rows with their
  t*±3 mutation controls, the species riders (defect witnesses
  and non-defect congruence proofs), the planted harness control, and
  a predeclared 12-cell full-cap slice of the recorded exhaustion
  grid.  main.py exits 0 only on the recorded figures.  Beside it a
  standalone regenerate-on-demand checker for the census-ceiling
  block: the quadratic-signature identities and the (19,12)/(27,17)
  twin-emptiness closures with the Jacobi-shadow comparison.
tags: []
sources: []
created: 2026-07-31T13:10:00Z
updated: 2026-07-31T13:10:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/full_class_inventory_no_go/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/full_class_inventory_no_go/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/full_class_inventory_no_go/evidence/main.py|main.py]]: Entry point, stdlib-only exact integers: recomputes all six
B(k,t) rows as Euclidean divisions with nonzero remainders (floor/ceil
pairs 360/361, 10493/10494, 12817/12818, 3690/3691, 117057/117058,
5604989/5604990) and the t*±3 controls at both licensed rungs; checks
the six base-member defect witnesses and the unbounded congruence
exclusions for 463 and 17787 (both sides) and 4571 (the 2^a−3^b side
only, the other side left OPEN); rebuilds the radius-3 enriched
alphabet (exactly 46,530 odd elements), recovers a synthetic planted
certificate through the same search kernel, and verifies zero
certificates for root 463 in 12 predeclared offset/leg cells at the
full lambda <= 2^17 cap.

***

`main.py` runs argument-free from this folder and exits 0 only if
every recorded figure reproduces exactly.  The 12-cell slice is a
predeclared spot check of the recorded 1,206-cell exhaustion at its
full lift cap — the page cites the recorded exhaustion at its recorded
scope, and this driver deliberately does not claim to rerun it.
`util/probe_budget_rows.py` carries the six-row table (rung pairs,
expected floor/ceil values, roles) the driver imports.
`util/census_ceiling_check.py` is standalone (regenerate-on-demand,
not run by main.py): it verifies the census-ceiling block's mod-8
identity (2|D) = (-1)^K and diagonal tie A*v2 = K*v3 at (19,12) and
(27,17), the twin-pool emptiness at both cells by direct enumeration
over the deepest-shell domain, and the (19,12) Jacobi-shadow
comparison (2 Jacobi candidates, 0 signature candidates), exiting 0
only on exact reproduction.
