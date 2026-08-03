---
name: spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence
desc: |
  Exact-integer driver for the carry-seed alignment recurrence section:
  main.py runs carry_seed_recurrence_laws.py (LEMMA Z closed form +
  append recursion + carry identity + sign law exhaustively on all
  32,767 words of length <= 14; boundary and nested transfer laws,
  positive-term hit recurrence, and the valuation law on the full pd
  stream of seeds 1..4095 -- 54,423 boundary pairs, 42,682 nested
  pairs), then requires each of the three named mutation controls to
  exit nonzero. Stdlib only; exit 0 = green.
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

`python3 main.py` — baseline green plus three firing mutation controls
(`n1_zero_carry_sign`, `n2_nested_center`, `n3_valuation_off_by_one`),
each at its named law.
