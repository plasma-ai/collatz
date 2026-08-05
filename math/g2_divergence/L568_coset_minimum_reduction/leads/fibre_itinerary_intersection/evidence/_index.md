---
name: g2_divergence/L568_coset_minimum_reduction/leads/fibre_itinerary_intersection/evidence
desc: |
  One exact driver plus a separate verifier for the identity chain at
  the four enumerable decided rows: (V_1, V_2) = (52,0), (719,10),
  (327,1), (2301,16) by parity itinerary, halving recurrence, and
  forced-bit membership (plus direct A_2 enumeration at 46075); the
  intersection identities |W meet 2^S W| = |W meet 3^Delta W| = |V_2|;
  the genesis residues (38922 at 46075); ten 46075 witnesses checked
  individually both ways.
tags: []
sources: []
created: 2026-08-01T01:00:00Z
updated: 2026-08-01T01:00:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/fibre_itinerary_intersection/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/fibre_itinerary_intersection/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/fibre_itinerary_intersection/evidence/main.py|main.py]]: Entry point: runs the exact identity-chain driver and its
separate verifier from util/ into a temporary directory (no outputs
are committed) and exits 0 only if the recorded figures reproduce --
the three-implementation V-counts at all four enumerable decided rows,
the direct A_2 enumeration at 46075, the intersection and genesis
identities row-wise, and the ten 46075 witnesses individually.  util/
carries the driver (driver.py) and the independent recurrence-based
verifier (verify.py).

***

The identity-chain battery: one exact driver and one independent
recurrence-based verifier, run together by main.py into a temporary
directory and exiting 0 only when the recorded V-counts,
intersection and genesis identities, and individual witnesses all
reproduce. No outputs are committed; the figures regenerate on
demand.
