---
name: research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence
desc: |
  Evidence for the pd ladder and W-star package: two independent
  drivers plus family_certificate.py, every verdict-determining
  comparison exact-integer. One checks the ladder inequalities at each
  pd pair and builds W-star from its greedy rule; the other
  reimplements W-star with factor counts to K = 512 and exclusion
  arithmetic to 2^1000, cross-pinned on the 30k factor table; the
  certificate walks five exact schedule-family members with mutation
  controls. Exit 0 = green on every driver.
tags: []
sources: []
created: 2026-07-30T18:45:00Z
updated: 2026-10-03T02:46:41Z
---

# research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/family_certificate.py|family_certificate.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/verify/_index|verify/]]: Independent verification leg adopted from the post-repair verifier
(its first subject, frozen on 2026-07-31): a disjoint finite-state attack
on the schedule-family theorem — exhausts every nondecreasing five-block
prefix with depths in {21..25}, constructs each greedy word by exact
integer power tests, recovers the schedule backwards from maximal
runs, and compares complete finite factor sets with the claimed
uniform quadratic ceiling. Named red input --mutate-head.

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

***

`family_certificate.py` certifies the schedule-family section of the lead's
`_index.md` — the proof of record for the family theorem — (run
`python3 family_certificate.py out.json`; expected tail
`checks=107 failures=0`): five exact family members at two offsets, the
boundary-band invariant and per-block pd criterion per member, prefix factor
counts below `256(K+1)^2`, formula-level unboundedness witnesses at explicit
far indices (a bounded schedule cannot pass them: the b+5-capped control must
and does fail, so the `D_i → ∞` clause is exit-determining rather than a
finite-prefix consistency note), exclusion-law firing at three seed scales
with the minimal-depth-minus-one control, pairwise-distinct sampled words,
and the W★ head cross-pin `(21,7),(22,9),(22,8),(23,9),(23,9),(23,9)` against
the section above.
