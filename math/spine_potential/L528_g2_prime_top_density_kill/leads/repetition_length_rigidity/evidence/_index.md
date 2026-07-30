---
name: spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence
desc: |
  Machine evidence for the repetition-length rigidity lead: the law
  on 97k real repetitions with a sharpness control firing on every
  case; the enemy grammar's prefixes obeying the law with the exact
  crossover table; the 8^j | x+5 form with saturation; the
  member-family checks on four words; the early-square demo; the
  scans of the four dead constructions; the density-wall windows;
  and the law-affordable member census (survivor_word.py: T-A no
  early squares on the 100k prefix, the S0 = 906 affordability
  certificate on every near-binding stretch, family membership, the
  (F) gamma/rho closure). Exact int/Fraction, stdlib only; every
  driver exits 0 = green.
tags: []
sources: []
created: 2026-07-30T00:07:18Z
updated: 2026-07-30T15:29:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/enemy_refutation.py|enemy_refutation.py]]: The enemy grammar's finite prefixes obey the law; the exact (x+1)-clock recursions; the crossover table.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/family_and_evasion.py|family_and_evasion.py]]: The member-family checks, the early-square demo, the four dead constructions, the bounded-demand search with its density-free control.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/main.py|main.py]]: Orchestrates the three law legs; exits 0 only if all pass.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/pinning.log|pinning.log]]: Printed output of pinning.py, fresh run.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/pinning.py|pinning.py]]: The density-wall windows (run from this directory; it reads family_and_evasion.py beside itself).

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/repetition_law.py|repetition_law.py]]: The law on every odd seed < 4000, all block lengths L <= 6, with the sharpness control.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/run.log|run.log]]: Printed output of main.py, fresh run.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/sharpened.py|sharpened.py]]: The inequality-free form, the saturation measurement, the crossover computed twice as a mutual control.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/survivor_word.py|survivor_word.py]]: The law-affordable member census (run `python3 survivor_word.py`
from anywhere, ~3 min, exit 0 = green): machine-picks the survivor
start from the q = 12 early-square tree, builds the 100,275-letter
prefix of c, checks T-A (no square of period > 25 at t <= L
anywhere), runs the full T-B repetition census (78k+ maximal
stretches) with the exact-integer affordability certificate
2^(demand+t) <= 2^906 3^(O_t) on every near-binding stretch, and
verifies T-C family membership (d-word {1,2}, g == 1, density
exactly 2/9, NT margin certificate) and T-D's member-independent
(F) gamma/rho closure. Prints the per-dyadic-bucket deficit table
(rise, turn at t ~ 60.5k) as the record.

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/swing_run.log|swing_run.log]]: Printed output of family_and_evasion.py, fresh run.

***

## How to run

```sh
python3 -u evidence/main.py
python3 -u evidence/family_and_evasion.py
cd evidence && python3 -u pinning.py
```

Exit 0 on each = green. Committed logs carry zero evidentiary weight;
re-run to verify.
