---
name: research/spine_potential/g1_tower_kill_l527/leads/compactified_sag_gauge/evidence
desc: |
  The exhaustive least-odd family scan: all 87,722 admissible gap-1
  pairs through depth 512, exact integer thresholds (9,719 at
  theta >= 1/2, zero at 3/4 or beyond), with the top candidates
  verified as genuine pd anchors on their complete positive orbits.
tags: []
sources: []
created: 2026-07-30T15:55:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/compactified_sag_gauge/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/compactified_sag_gauge/_index|..]]

***

`util/search_sag.py` uses exact integer threshold tests for the least-odd-realizer
gap-1 family: `2 ≤ d ≤ d_max` and `d + 1 ≤ d' ≤ ⌊(5d+2)/3⌋`. It computes
the local gauge `θ_loc = (3d' − 2)/(3·log₂(3^d·m) + 3)` and checks the
top-ranked candidates on their actual positive orbits.

`assets/bounded512.json` retains the finite family through depth 512: 87,722
pairs, threshold counts 9,719 / 0 / 0 / 0 at 1/2, 3/4, 7/8 and 15/16,
the dyadic maxima, candidate anchors and eight actual-orbit checks. This is
finite mathematical data, not a certificate of a fresh execution. The `m_sha`,
`m_prime_sha` and `x0_sha` fields are SHA-256 digests of the decimal strings
of the computed integers m, m' and x0, not pins of any file.

From this evidence directory, reproduce the data into ignored output:

```sh
mkdir -p output
python3 util/search_sag.py --d-min 2 --d-max 512 --top-k 16 --actual-orbit-top 8 --orbit-cap 200000 --timeout-seconds 120 --json-out output/bounded512.json
```

Check the reported completed depth and timeout flag before comparing coverage.
