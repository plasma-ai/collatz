---
name: spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence
desc: |
  Two independent exact-integer drivers for the pd ladder and the
  W-star package: the ladder's two inequalities as integer comparisons
  at every consecutive pd pair on four words to 30,000 letters, W-star
  built from its greedy rule (boundary band, P_k >= 1, peak envelope,
  DIV* certified lower bound, exact per-block pd criterion, cylinder
  representatives by running T); and an independent implementation
  with exact q_d power tests, the peak envelope at every peak, the
  in-stretch cylinder bound, factor counts to K = 512 on a
  250,000-letter prefix, and the exclusion arithmetic at four seeds to
  2^1000. Cross-pinned on the 30k factor table. Exit 0 = green.
tags: []
sources: []
created: 2026-07-30T18:45:00Z
updated: 2026-07-30T18:45:00Z
---

# spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence

[[spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/main.py|main.py]]: ...

***

`main.py` runs both legs and the cross-pin, exiting nonzero if anything fails
(expected runtime ~60 s):

```sh
python main.py
```

1. `util/reach_law_and_witness.py` — the pd ladder on the L614 saturation
   word, the AP ramp, the near-critical greedy word, and W★ (30,000-letter
   prefixes, pd computed from the score with a 900-letter suffix margin;
   both ladder inequalities as integer comparisons at every consecutive pd
   pair); W★ built from its greedy rule with the boundary-band invariant,
   `P_k ≥ 1` at every position, the polynomial-height peaks, the `DIV*`
   certified lower bound, and the exact per-block pd criterion executed in
   every fully-reported block; measured factor counts; W★'s cylinder
   representatives to 384 hops found by running `T` (unique lift at every
   hop, jumps in `{0, 2^N}` — finite scope, not offered as evidence of
   unboundedness).
2. `util/complexity_lemma_check.py` — an independent W★ implementation
   sharing no code with leg 1: stretch structure `D_i = ⌈log₂(i+2)⌉ + 20`,
   exact `q_d` power tests and `m_i ∈ {q_d, q_d+1}`, the boundary band at
   every boundary, the `2^{14}(k+2)^{3/5}` peak envelope at all 3,681 peaks
   of a 250,602-letter build (as `3^{5O} ≤ 2^{70+5k}(k+2)^3`), anchor-score
   monotonicity, the in-stretch cylinder bound (Lemma B, measured side),
   factor counts to `K = 512` against `13K² + 130K + 10`, and the §"kill"
   exclusion arithmetic at `M ∈ {1, 2^{20}, 2^{100}, 2^{1000}}`.

`main.py` then cross-pins the two implementations: their independently
computed 30,000-letter factor tables must both equal
`{8:17, 16:33, 32:119, 64:564, 128:1445, 256:2858}` — a word-build drift in
either leg fires here. Every number the lead states is printed or written to
`output/` by these drivers; nothing is carried from a committed output.
