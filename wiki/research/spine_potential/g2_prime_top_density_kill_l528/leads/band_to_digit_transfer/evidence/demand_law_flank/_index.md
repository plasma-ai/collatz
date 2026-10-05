---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank
desc: |
  Exact-integer evidence for the demand-law flank (a construction
  from another page folded into this lead): main.py (greedy word, formula
  (11), band/strip/carry, the cylinder tower on T, factor counts vs
  O(q^4), collision/c-family certificates, the firing condition on
  orbit data, the positive-entropy boundary word);
  middle_row_checks.py and mutation_controls.py (the theta = 1/4
  bracket word, corner membership, collision certificates, six
  mutation controls). Stdlib only; integer/Fraction verdicts.
tags: []
sources: []
created: 2026-07-30T16:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank/middle_row_checks.py|middle_row_checks.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank/mutation_controls.py|mutation_controls.py]]: ...

***

Run commands (from this directory):

```sh
python3 main.py
python3 middle_row_checks.py /tmp/middle_row_output --depth 3000 --factor-starts 2700
python3 mutation_controls.py
```

Green lines, as printed by a green run from this directory (exit 0 on
all three legs):

```
BAND_TO_DIGIT_TRANSFER PASS depth=2000 factor_starts=1800 certificates=4 family=3 gates=6
MIDDLE_ROW_CHECKS PASS depth=3000 starts=2700 checks=41 fails=0 certificates=4 report=<scratch>/report.json
MUTATION_CONTROLS PASS controls=6 escaped=0
```

Committed outputs carry zero evidentiary weight; the drivers
regenerate everything they judge.
