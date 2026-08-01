---
name: spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence
desc: |
  Exact-integer driver for the carry-seed alignment recurrence section:
  main.py runs carry_seed_recurrence_laws.py (LEMMA Z closed form +
  append recursion + carry identity + sign law exhaustively on all
  32,767 words of length <= 14; the corrected nested hit identity on
  652,732 positive forced-window pairs; boundary and nested transfer,
  positive-term hit, and valuation laws on the explicitly sampled pd
  sites of seeds 1..4095, depth zero included -- 72,630 boundary pairs,
  59,985 nested pairs; plus red-capable window-cylinder and integer-wall
  checks), then requires each of six named mutation controls to exit
  nonzero. Exact census assertions gate every displayed count. Stdlib only.
tags: []
sources: []
created: 2026-07-31T18:55:00Z
updated: 2026-07-31T23:43:02Z
---

# spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence

[[spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence/carry_seed_recurrence_laws.py|carry_seed_recurrence_laws.py]]: ...

[[spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence/toll_deficit_criterion_probe.py|toll_deficit_criterion_probe.py]]: ...

***

`python3 main.py` — baseline plus six firing mutation controls
(`n1_zero_carry_sign`, `n2_nested_center`, `n2_forced_length_factor`,
`n3_valuation_off_by_one`, `n4_least_rep_zero`,
`coverage_boundary_double`), each at its named law.
