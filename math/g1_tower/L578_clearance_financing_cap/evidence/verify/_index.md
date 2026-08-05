---
name: g1_tower/L578_clearance_financing_cap/evidence/verify
desc: |
  The keeper harness of the independent verification wave whose
  adversarial pass adjudicated the pre-repair statement
  refuted-as-stated -- positive-clearance windows admit the O = 0
  boundary that the packing display's log_2 O never fenced -- while
  the exact financing identity, caps, canonical witness, and telescope
  survived; the repaired statement on the card consumed those findings.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L578_clearance_financing_cap/evidence/verify

[[g1_tower/L578_clearance_financing_cap/evidence/_index|..]]

[[g1_tower/L578_clearance_financing_cap/evidence/verify/README|README]]: Run sheet for the independent L578 attack harness: the exact rerun
command, structural disjointness from the frozen author evidence
(anchor-to-anchor batch map, window values from 3^t 2^(d-t) m - 1,
direct all-later-anchor clearances), the per-leg mutation failing
inputs, and the realized O = 0 positive-clearance boundary window.

[[g1_tower/L578_clearance_financing_cap/evidence/verify/main.py|main.py]]: The structurally disjoint checker: jumps anchor-to-anchor by the
closed batch map, reconstructs odd window values from 3^t 2^{d-t} m - 1,
and obtains clearances and pd status by direct all-later-anchor score
comparison; checks the pd cap, the exact integer financing
certificate, the even-step budget, the canonical-next-pd witness, and
the telescope, with a named mutation failing input per leg and the
realized O = 0 positive-clearance boundary witness.

[[g1_tower/L578_clearance_financing_cap/evidence/verify/results.json|results.json]]: The recorded output of the wave's keeper run (zero evidentiary
weight; re-run main.py and compare).

***

Exact rerun from the repository root:

```sh
python3 math/g1_tower/L578_clearance_financing_cap/evidence/verify/main.py \
  --seed-limit 3000 \
  --hop-cap 20000 \
  --output /tmp/L578_verify_results.json
```

GREEN prints `seeds=3013 anchors=49898 positive_Q_windows=34004
O_zero_positive_Q=31360`, lists all twelve saturation skeletons 2^N-1,
2^N-3, 2^N-5 for N in {32, 64, 128, 256}, prints the exact constant
certificates and every mutation/boundary failing input, and ends

```text
PASS all L578 finite identity, cap, canonical-witness, and telescope checks
```

with exit code 0; the fresh scratch output must match the committed
`results.json`.
