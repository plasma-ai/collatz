---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket
desc: |
  The two-sided rigorous cost bracket for the census computation: the
  ceiling 2^64.44 (s = 3.5, optimum h = 70; 2^65.14 at the measured
  s = 6 rate) by exact word-DP with the self-anchoring
  ballot(25) = 573,162 assert, and the floor 2^56.15 / 2^56.93
  (attained at h = 72) from the exact safe budget cap with 60-digit
  head. Both ends exact computations, no growth fit.
tags: []
sources: []
created: 2026-07-30T05:41:06Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket/price_lower_bound.py|price_lower_bound.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket/rigorous_price_bound.py|rigorous_price_bound.py]]: ...

***

`main.py` runs both DP bounds fresh and asserts the recorded bracket
figures; exit 0 iff all pass (~1–2 minutes). Run:

```sh
python3 collatz/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket/main.py
```
