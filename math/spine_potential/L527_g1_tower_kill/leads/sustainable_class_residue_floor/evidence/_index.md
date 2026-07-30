---
name: spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence
desc: |
  The fixed-t floor's machine face: residue_floor.py enumerates
  min I_0(j, j-t) exactly by cylinder residues (validated against a
  direct carry recurrence through j = 12); check_proved_floor.py checks
  every enumerated minimum against the candidate proof's rational
  certificate floor(log2(n+1))*(8^(t+1)-5^(t+1)) >= 3*5^t*(j-t). main.py
  runs both bounded (j <= 20, t = 2..6) and exits 0 iff all checks pass.
tags: []
sources: []
created: 2026-07-30T08:21:36Z
updated: 2026-07-30T08:21:36Z
---

# spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/check_proved_floor.py|check_proved_floor.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/residue_floor.py|residue_floor.py]]: ...

***

Run `python3 main.py` (no arguments; ~a minute). The exhaustive j <= 60
record (56,048,997 patterns, no collapse, minima quoted on the lead page)
was produced by an optimized exact enumerator; the Python enumerator here
reproduces every row it covers.
