---
name: theory/g1_tower/L613_pair_uniform_census_rate/evidence/verify
desc: |
  The keeper harness of the pooled independent docket pass whose
  audit adjudicated the pre-repair card refuted-as-stated -- clause
  (f)'s even-M threshold was only sufficient, not exact, and the
  Eulerian word cannot by rotation prove an infinite-sequence
  onset/rarity no-go -- while the orbit-free pair count,
  vertical-family bound, orbit census, diversity inequality,
  window-record law, Eulerian sharpness construction, and square-root
  ceiling survived; the repaired card consumed those findings.
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L613_pair_uniform_census_rate/evidence/verify

[[theory/g1_tower/L613_pair_uniform_census_rate/evidence/_index|..]]

[[theory/g1_tower/L613_pair_uniform_census_rate/evidence/verify/main.py|main.py]]: ...

***

Exact rerun from this directory:

```sh
python3 main.py --saturation-max-n 2000 --max-anchor-hops 160 \
  --max-span 3 --max-window-n 50 --max-word-parameter 5 \
  --max-word-depth 40 --fresh-symbol-count 500 --log-terms 128
```

GREEN prints `checks: 24/24` and `RESULT PASS` with exit code 0,
listing all twelve saturation rows 2^N-1, 2^N-3, 2^N-5 for
N in {64, 257, 1024, 2000}. The named failing inputs — `--break
drop-loops`, `--break word-length`, `--break force-faster`, `--break
swap-d2` (real witness: the 2^64-1, W=1, N=50, t=80 window with D=47,
B=1), `--break drop-distinctness` (real witness: source anchor 1
repeated at indices 129 and 130), `--break drop-odd-step` — each print
`RESULT FAIL` and exit nonzero. Every decision uses exact `int` or
`fractions.Fraction`; no floating-point value enters a decision.
