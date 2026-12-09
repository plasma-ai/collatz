---
name: research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/evidence
desc: |
  The exact-arithmetic pack behind the route: the independent
  cone-certificate dynamic program (uniform floors, par-deflation
  checks, both mutations firing), the two bounded adaptive deficit
  hunts with their JSON records, the exact cocycle form of the open
  obstruction, the increment-law and chain-lift probes with their
  records, the exact borrowing witness, and the 31.4M-state
  window-tree starvation exhaust.
tags: []
sources: []
created: 2026-07-30T15:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/evidence/common.py|common.py]]: ...

***

The probes use standard-library Python with exact integer/`Fraction` arithmetic
and explicit bounds. `common.py` supplies the H1 window, carry recurrence,
canonical addresses and pins. Assets retain finite witnesses, constructions and
coverage; assertion fields are cached observations and do not replace rerunning.

- `util/probe_cone.py` is the independent cone dynamic program. It retains the
  largest exact rational multiplier `Π(3^{d_i}+1)/2^{d_{i+1}+1}` per depth,
  constructs uniform seed floors and checks bottom/mid/top path par-deflation.
  `assets/cone_breadth.json` retains the frontier and minimizing paths for
  `d0 = 10`, ten levels and width denominator 6. Floors are
  14, 20, 30, 43, 60, 79, 112, 155, 216 and 300 bits; the 30 par differences
  lie in `[−8, 0]`, with carry-sign and dropped-`2^N` mutations firing.
- `util/search_deficit_words.py` and `util/deep_search.py` search adaptively for
  a designed-word deficit enemy: at least 32 deficit bits at eight consecutive
  anchors and odd mass at least 500. `assets/deficit_breadth.json` is a
  bounded sample: 135,680 transitions, eleven complete beam levels and 4,303
  transitions into the twelfth, the count its retained run reached;
  `--max-transitions 135680` reproduces that coverage.
  `assets/deficit_deep.json` is a bounded sample: 765,952 exact transitions,
  thirteen complete beam levels and 53,109 transitions into the fourteenth;
  `--max-transitions 765952` reproduces it. Both retain their bounds, actual
  best schedules and finite coverage. Across 901,632 transitions the maximum
  observed deficit is 19 bits. The retained records list the allowance each
  recorded run ran under; the counts above are the bounds that now govern.
  These beam searches establish no range theorem.
- [The shrinking-target formulation](../obstruction_form.md) states the exact
  open cocycle problem: the pin walk is a `×2^{−1}` orbit segment modulo `3^O`
  under `O⁺ = O + d` and `C⁺ = 3^d C + 2^N(3^d − 2^d)`.
- `util/probe_increment_law.py` checks both coordinate forms against the
  cylinder formula, with carry-sign and dropped-`2^N` mutations, on random
  schedules, the actual orbits 27/703/26623 and a ramp to a 2,012-bit modulus.
  Its reconstructible finite scope has 389 random, 83 realized-anchor and
  46 ramp transitions plus 363 dichotomy transitions. Its JSON success
  summary belongs in ignored output and must be regenerated.
- `util/probe_chain_lift.py` exhausts unit addresses for `O ≤ 8` and H1
  windows with `d_prev ≤ 10`, checking exact doubling, shallow-member
  top-half landing and desuspension. `assets/chain_lift.json` retains the
  strict-boundary counterexample and explicit sample addresses from the
  41,309-pair, 287,634-pin and 82,618-desuspension finite scope.
- `assets/borrowing_witness.json` is the exact enemy-side exhibit: prefix
  `(1, 4, 6, 3, 5)`, pin `424630669 ≡ 2445 (mod 2^12)`, run `(3, 4, 5)`,
  deficits `2 → 6 → 13`, borrowed integer `3397045351` and forced crash.
- `assets/starvation_level12.json` retains bounded window-tree coverage
  through 12 blocks and depth cap 30, totaling 31,394,102 states: the sole
  inheritance entry `(2, 3)` is at ceiling and dies immediately. The
  strict-growth mutation produces 41 hits by level 8.

The parameterized probes accept an explicit output path. Use `output/` for
new runs and compare the mathematical fields against assets; do not overwrite
the retained witnesses with a cached success summary.

`common.py` is a shared helper module imported by the probe scripts under
`util/`; this folder has no `main.py` or `# evidence: entry` point enrolled
in `collatz evidence`, and the scripts are archived research probes.
