---
name: g2_divergence/L568_coset_minimum_reduction/routes/composed_deep_head_cap/evidence
desc: |
  Two exact stdlib probes for the joined two-species lattice: the
  joined-zone re-certification of the eight recorded Zone-II
  witnesses (exactly one re-zones, with its exact certificate and
  planted/outside controls) and the exhaustive inverse-origin
  smooth-presentation scan at the base rung (occupancy zero).
  main.py runs both and pins the recorded verdicts.
tags: []
sources: []
created: 2026-07-31T21:30:00Z
updated: 2026-07-31T21:30:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/composed_deep_head_cap/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/composed_deep_head_cap/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/composed_deep_head_cap/evidence/main.py|main.py]]: Entry point: runs both util probes into a temporary directory and
exits 0 only if the joined-zone summary is exactly 1/7 with 47's
exact certificate (delta=15, epsilon=+1, beta=0, residue 2201),
every planted/outside control passes, and the inverse-smooth scan
returns zero presentations for all four base-rung heads.

***

`main.py` runs the two probes under `util/`; exact integer arithmetic
and the standard library only; no floating-point value decides any
verdict; probe outputs land in a temporary directory and are never
committed.

- `util/joined_zone_recert.py` -- for each recorded Zone-II witness
  ({25,47,73,75} at (19,12); 7 at (46,29), (65,41), (84,53); 11 at
  (149,94)) decides membership of the inverse-anchor species
  x*2^delta == +-3^beta*D_{k-1}^{-1} (mod D_k) over the exact finite
  ranges |delta| <= rho_k, 0 <= beta < K_k, while reconstructing the
  statement of record's forward anchor cover (mediant translate rule
  included) and requiring every witness to reproduce its recorded
  forward-zone status bit-for-bit; controls: a planted inverse anchor
  recovered at distance zero and an odd unit outside the joined cover
  found below 10,000, at every rung.
- `util/inverse_smooth_scan.py` -- exhausts, at (19,12), every inverse
  origin +-3^gamma*13^{-1} in each head's coset and every smooth
  cofactor 3^beta, 0 <= beta <= 40, in the presentation equation
  y + 3^beta*D = a*2^i, for each head in {25, 47, 73, 75}; the
  recorded verdict is zero presentations (the re-zoned head 47
  included), with the five committed forward/supplemental-origin
  smooth-class controls reconstructed.
