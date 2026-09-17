---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/evidence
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
updated: 2026-09-17T10:05:17Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/evidence/main.py|main.py]]: ...

***

The identity-chain battery: one exact driver and one independent
recurrence-based verifier, run together by main.py into a temporary
directory and exiting 0 only when the recorded V-counts,
intersection and genesis identities, and individual witnesses all
reproduce. No outputs are committed; the figures regenerate on
demand.

`util/driver.py` imports `numpy` for the direct A_2 enumeration at
the 46075 row; it is not in the repository's dependency groups, and
`main.py` runs the driver under its own interpreter, so supply it
on the command line. From the repository root:

```sh
uv run --no-sync --with numpy python collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/evidence/main.py
```

The battery takes a few seconds.
