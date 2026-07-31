---
name: spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence
desc: |
  The witness family at three horizons (60/120/240 periods of the
  (1,1)+m*(2,1) schedule) with the m = 2 negative control: tame-ratio
  growth per period, shallow-pd density > 0.3, per-width tame-set
  closure strictly inside the largest horizon (widths 0-8), and the
  flat dyadic-visit maximum across a quadrupling horizon (the
  driver's countermodel_exists Boolean is hard-coded to a visit-max
  <= 4 threshold the m = 3 witness rows never meet, and main.py does
  not read it — see the lead's verification record); plus the
  cocycle-collapse leg (the depth-1 mantissa cocycle, its twin sign
  reversal on genuine twin orbits, the exact telescoping identity,
  the 1/(2P) floor, two negative controls). Exact integers
  throughout; standard library only.
tags: []
sources: []
created: 2026-07-30T11:30:00Z
updated: 2026-07-30T15:29:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/cocycle_collapse.py|cocycle_collapse.py]]: the cocycle-subsumption leg (run `python3 cocycle_collapse.py`
from this folder, exit 0 = green, ~30 s): the exact cocycle
2^(g+s) m' = 3^s m + 3^(s-1)(2^g - 1) on every consecutive
depth-1 pair of eight {P,Q} members via their cylinder realizers;
the twin's opposite sign verified on 44k+ consecutive depth-1
pairs of GENUINE T_- orbits at depth v_2(x-1); the telescoping
identity (c) exactly on all eight complete member chains (a
no-vacuity count guards the chain leg); the 1/(2 P_seg) floor;
and two negative controls that must fire (sign-flipped plus form,
plus-signed twin form). Exact Fractions; stdlib only.

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/main.py|main.py]]: runs the driver at the three horizons plus the negative control and
requires every clause; exit 0 = green.

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/out/_index|out/]]: Run artifacts of the fence driver (JSON per horizon); regenerated
by main.py, no evidentiary weight — the printed run is the record.

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/word_fence.py|word_fence.py]]: the driver: builds the schedule family (m in {2, 3, 5}), computes
tame ratios, shallow-pd times, per-width last tame times, and
dyadic-block visit counts, exact integers.

***
