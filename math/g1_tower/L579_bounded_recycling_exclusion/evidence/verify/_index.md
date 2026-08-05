---
name: g1_tower/L579_bounded_recycling_exclusion/evidence/verify
desc: |
  The keeper harness of the independent verification wave whose
  adversarial pass adjudicated the pre-repair statement
  refuted-as-stated -- the literal ~0.42 asymptotics fail by integer
  certificates and the counterinventory B = 1, G -> infinity -- while
  sparsity, depth pinch, window exclusion, bounded-tail exclusion, and
  the exact telescope survived; the repaired card consumed those
  findings.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L579_bounded_recycling_exclusion/evidence/verify

[[g1_tower/L579_bounded_recycling_exclusion/evidence/_index|..]]

[[g1_tower/L579_bounded_recycling_exclusion/evidence/verify/README|README]]: Run sheet for the independent L579 attack harness: the exact rerun
command, structural disjointness from the author route (Cartesian
(a,b) carry grid covering both signs, exact-fraction telescope
product), the per-leg mutation failing inputs, and the
integer-power certificate refuting the statement's literal 0.42P
asymptotic.

[[g1_tower/L579_bounded_recycling_exclusion/evidence/verify/main.py|main.py]]: The structurally disjoint checker: jumps anchor-to-anchor, generates
signed-carry recurrence solutions from a Cartesian (a, b) grid
covering both carry signs, and evaluates the bank telescope as a
direct product of exact fractions; certifies the d* upper bounds 17,
28, 261 and the two integer asymptotic-attack certificates
3^200 < 2^317 and 317^50 < 3^21 * 200^50, with a named mutation
failing input per leg.

[[g1_tower/L579_bounded_recycling_exclusion/evidence/verify/results.json|results.json]]: The recorded output of the wave's keeper run (zero evidentiary
weight; re-run main.py and compare).

***

Exact rerun from the repository root:

```sh
python3 math/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --a-max 60 \
  --b-max 60 \
  --odd-max 15 \
  --carry-max 15 \
  --threshold-search-cap 1000 \
  --output /tmp/L579_verify_results.json
```

GREEN prints the signed-type census (162 inhabited types, 26 recurrent
pairs: 11 positive-carry, 15 twin-sign), orbit counts seeds=1513 and
hops=22724, all twelve saturation skeletons 2^N-1, 2^N-3, 2^N-5 for
N in {32, 64, 128, 256}, the d* upper certificates 17, 28, 261, the
asymptotic attack certificates, and every mutation failing input, and
ends

```text
PASS all L579 finite arithmetic, hop, threshold-upper, and telescope checks
REFUTATION witness: the two advertised ~0.42 asymptotics fail as literal ~ claims
```

with exit code 0; the fresh scratch output must match the committed
`results.json`.
