---
name: g1_tower/L599_record_skeleton_package/evidence/verify
desc: |
  The keeper harness of the independent adversarial pass that
  adjudicated the pre-repair statement refuted-as-stated -- the
  unqualified twin-symmetry clause fell to the exact 5 -> 7 -> 10 -> 5
  certificate this leg carries -- while the plus-lane package (a)-(h)
  survived: direct all-pairs comparisons at every relevant
  time/anchor, no suffix-array primitive shared with the author. The
  repaired statement's PLUS-LANE ONLY fence consumed those findings.
tags: []
sources: []
created: 2026-07-30T15:57:27Z
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L599_record_skeleton_package/evidence/verify

[[g1_tower/L599_record_skeleton_package/evidence/_index|..]]

[[g1_tower/L599_record_skeleton_package/evidence/verify/README|README]]: Run sheet for the independent L599 attack harness: the exact
bounded rerun command, structural disjointness (direct all-pairs
maxima against the author's suffix pass, explicit 1,2-cycle tail),
what the leg establishes — parts (a)-(h), the fences, and the
twin-cycle certificate behind PLUS-LANE ONLY — and the three
printed failing inputs.

[[g1_tower/L599_record_skeleton_package/evidence/verify/l599_direct_pairs.py|l599_direct_pairs.py]]: Structurally disjoint exact-integer reproduction of (a)-(h): every
relevant time/anchor compared directly with every later one, the
post-1 tail certified by the explicit 1,2 cycle's two-step score
loss, the standing boundary family included, the seed-3 Q = 0 and
seed-27 tie/predecessor controls, and the exact twin-cycle
certificate 5 -> 7 -> 10 -> 5 (hop factor 8/9 < 1) behind the
statement's PLUS-LANE ONLY fence.

***

Exact bounded rerun from the repository root:

```sh
python3 math/g1_tower/L599_record_skeleton_package/evidence/verify/l599_direct_pairs.py \
  --seed-max 1000 --boundary-max-n 64 --step-cap 2000000 --tail-steps 96
```

GREEN prints 508 seeds and 6,584 anchors in the counts line, all nine
standing boundary seeds `2^N-1, 2^N-3, 2^N-5` at `N in {16, 32, 64}`,
the three plus-lane boundary controls (`NEGATIVE Q=0 CONTROL`,
`NEGATIVE PREDECESSOR CONTROL`, `TIE CONTROL`), the line
`TWIN CONSEQUENCE REFUTED: 3x-1 cycle 5->7->10->5 has factor=8/9<1,
not displayed plus factor=10/9>1`, and ends
`L599 DIRECT-PAIR REPRODUCTION PASS: ...` with exit code 0.
