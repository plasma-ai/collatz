---
name: theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify
desc: |
  The keeper harness of the independent verification wave whose
  adversarial pass adjudicated the pre-repair statement
  refuted-as-stated -- seed 27 gives a hop satisfying reset and carry
  simultaneously -- while the anchor formulas, hop identity, and
  tending equivalence survived; the repaired statement on the card
  consumed those findings. Anchor-jump route, mutation-controlled.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/_index|..]]

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/README|README]]: Run sheet for the independent L577 attack harness: the exact rerun
command, the harness's structural disjointness from the author's
route (anchor-to-anchor batch map, direct all-pairs future maxima,
explicit 1 <-> 2 tail), the mandatory saturation skeletons, and the
per-leg mutation and quantifier controls with their failing inputs.

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/results.json|results.json]]: ...

***

Exact rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --max-threshold 64 \
  --output /tmp/L577_verify_results.json
```

GREEN prints `seeds=1512 times=82378 anchors=22677`, lists all twelve
saturation skeletons 2^N-1, 2^N-3, 2^N-5 for N in {32, 64, 128, 256},
prints every mutation/boundary witness, and ends

```text
PASS all L577 finite identities and fixed-threshold quantifier checks
```

with exit code 0; the fresh scratch output must match the committed
`results.json`.
