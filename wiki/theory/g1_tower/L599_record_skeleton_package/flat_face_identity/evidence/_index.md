---
name: theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence
desc: |
  Machine evidence for the flat-face bank price: the score/bank
  identity, the per-hop 15th-power price, the Mersenne flat-hop
  exclusion corollary, and a run-summed form of the per-hop price —
  347,947 anchor hops over 20,000 odd seeds plus eight fixed extras,
  exact integers, four mutation controls.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-10-07T22:39:30Z
---

# theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence

[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/_index|..]]

[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence/main.py|main.py]]: ...

***

One exact-integer driver, its definitions re-implemented from the live
ledger rows rather than imported. `main.py` replays every anchor hop of
every sampled odd orbit and holds the per-hop checks on each hop (I1,
I2, E1 on every hop; I4–I6 on flat hops). Its run-level check I7 tests
a run-summed form of the per-hop price (a), `(2m_0)^15 ≥
2^{Σd_i + 25Σg_i}` up to a slack factor `2^{15·bitlen(L+1)}`, on every
maximal flat run that a non-flat hop closes; a flat run ending at the
orbit's last hop is counted but not checked, and the per-run depth
bound (b) is not tested directly. The mutation controls M1–M4 count how
often each mutated claim fails, so a zero count would expose a vacuous
check.
