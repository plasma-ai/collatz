---
name: g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/final_output/mutations/sheet_collapse/TABLES
title: Mandatory-visit class-weighted census
desc: ...
tags: []
sources: []
created: 2026-08-01T02:28:18Z
updated: 2026-08-01T02:28:18Z
---

# Mandatory-visit class-weighted census

All fractions below are exact. `C_down2` is the primary proxy:
one canonical oriented germ `2m -> m -> m/2` is assigned to every
even `m`.  It is an actual segment only when the orbit's predecessor
is `2m`; this holds for every designated state in the thread sweep.
`C_up` is the control germ entered from below by an odd step.
Plus is `H=<2>` modulo `D`; twin is `-H`. Dip threshold: `v=6`.
The complete endpoint-pattern table is `joint_patterns.csv`.

| rung | class | sheet | total | dip-free | read-free | reading |
|---|---|---:|---:|---:|---:|---:|
| (19,12) | all | merged | 124962 | 111190 | 117007 | 7955/124962 |
| (19,12) | down2 | merged | 62469 | 55597 | 58520 | 3949/62469 |
| (19,12) | down8 | merged | 482 | 452 | 463 | 19/482 |
| (19,12) | up_entry | merged | 21062 | 18734 | 19833 | 1229/21062 |
| (13,8) | all | merged | 435 | 355 | 392 | 43/435 |
| (13,8) | down2 | merged | 209 | 170 | 189 | 20/209 |
| (13,8) | up_entry | merged | 84 | 70 | 74 | 10/84 |
| (12,7) | all | merged | 1933 | 1825 | 1871 | 62/1933 |
| (12,7) | down2 | merged | 967 | 913 | 939 | 28/967 |
| (12,7) | down8 | merged | 6 | 6 | 6 | 0/6 |
| (12,7) | up_entry | merged | 325 | 305 | 310 | 15/325 |

## Supply-law verdict at this proxy

The positive law `every C_down2 orbit thread supplies at least one
read over the three required rungs` is false on both sign sheets.
The machine certificates in `census.json` replay every orbit visit,
not only the designated descending visits.  The sharp universal lower
bound at this finite local proxy is therefore zero. Exactly 92/100 =
23/25 of the keyhole-admissible eight-halving threads are read-free
at all three designated visits (92/2048 = 23/512 of the full thread
census).
