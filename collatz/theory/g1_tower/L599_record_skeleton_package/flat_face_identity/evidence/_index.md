---
name: theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence
desc: |
  Machine evidence for the flat-face bank price: the score/bank
  identity, the per-hop 15th-power price, the Mersenne flat-hop
  exclusion corollary, and the per-run telescope bound — 347,947
  anchor hops over 20,000 odd seeds plus eight fixed extras, exact
  integers, four mutation controls.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence

[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/_index|..]]

[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence/main.py|main.py]]: ...

***

One exact-integer driver, its definitions re-implemented from the live
ledger rows rather than imported. `main.py` replays every anchor hop of
every sampled odd orbit and holds the seven identity/price checks on
each hop, then measures the per-run telescoped price on every maximal
flat run. The mutation controls M1–M4 count how often each mutated
claim fails, so a zero count would expose a vacuous check.
