---
name: g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/final_output/mutations/thread_stride/TABLES
title: Mandatory-visit class-weighted census
desc: ...
tags: []
sources: []
created: 2026-08-01T02:29:34Z
updated: 2026-08-01T02:29:34Z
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
| (19,12) | all | plus | 124962 | 111190 | 117007 | 7955/124962 |
| (19,12) | all | twin | 124982 | 111631 | 118346 | 6636/124982 |
| (19,12) | down2 | plus | 62469 | 55597 | 58520 | 3949/62469 |
| (19,12) | down2 | twin | 62490 | 55817 | 59193 | 3297/62490 |
| (19,12) | down8 | plus | 482 | 452 | 463 | 19/482 |
| (19,12) | down8 | twin | 502 | 472 | 490 | 12/502 |
| (19,12) | up_entry | plus | 21062 | 18734 | 19833 | 1229/21062 |
| (19,12) | up_entry | twin | 20592 | 18491 | 19579 | 1013/20592 |
| (13,8) | all | plus | 435 | 355 | 392 | 43/435 |
| (13,8) | all | twin | 442 | 442 | 442 | 0/442 |
| (13,8) | down2 | plus | 209 | 170 | 189 | 20/209 |
| (13,8) | down2 | twin | 228 | 228 | 228 | 0/228 |
| (13,8) | down8 | twin | 6 | 6 | 6 | 0/6 |
| (13,8) | up_entry | plus | 84 | 70 | 74 | 10/84 |
| (13,8) | up_entry | twin | 57 | 57 | 57 | 0/57 |
| (12,7) | all | plus | 1933 | 1825 | 1871 | 62/1933 |
| (12,7) | all | twin | 1937 | 1835 | 1864 | 73/1937 |
| (12,7) | down2 | plus | 967 | 913 | 939 | 28/967 |
| (12,7) | down2 | twin | 968 | 917 | 935 | 33/968 |
| (12,7) | down8 | plus | 6 | 6 | 6 | 0/6 |
| (12,7) | down8 | twin | 9 | 9 | 9 | 0/9 |
| (12,7) | up_entry | plus | 325 | 305 | 310 | 15/325 |
| (12,7) | up_entry | twin | 321 | 306 | 309 | 12/321 |

## Supply-law verdict at this proxy

The positive law `every C_down2 orbit thread supplies at least one
read over the three required rungs` is false on both sign sheets.
The machine certificates in `census.json` replay every orbit visit,
not only the designated descending visits.  The sharp universal lower
bound at this finite local proxy is therefore zero. Exactly 92/100 =
23/25 of the keyhole-admissible eight-halving threads are read-free
at all three designated visits (92/2048 = 23/512 of the full thread
census).
