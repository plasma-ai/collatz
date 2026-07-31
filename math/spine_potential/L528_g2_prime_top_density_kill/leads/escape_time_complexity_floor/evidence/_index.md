---
name: spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence
desc: |
  Machine evidence for the escape-time complexity floor: the
  factor<->residue identification on 622k prefix pairs (zero
  failures); tau(N) floors on 198 windows; the pole identity and
  Lemma Q on 10k prefixes with the two-sided exchange; the
  bounded-depth budget with equality witnesses; the A=1 extinction
  bound; the finite floor criterion on 1,967 windows; corrected CAP,
  memberwise-transport, and G=0 convention controls. Exact
  int/Fraction, stdlib only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T02:11:11Z
updated: 2026-07-31T13:33:49Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/main.out|main.out]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/main.py|main.py]]: The whole battery in one driver behind one `OVERALL=PASS`: factor/escape, counting form, pole identity, bounded-depth table, Lemma Q + exchange + budget + extinction prefix legs, worst-case sharpness, finite floor criteria, and repair controls. The repair leg records `64<256`, the strict boundary `4=4`, the period-11 positive-drift/bounded-complexity member, and `1/0=+infinity`. Default bounds reproduce the quoted counters; every check is an `assert`, so a violated identity exits non-zero.

[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/run.log|run.log]]: Printed output of a fresh run (committed output carries no evidentiary weight — re-run `main.py` to verify; it exits 0 and reprints these counters).

***

How to run, from the repository root:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/main.py \
  --output /tmp/escape_floor.out
```
