---
name: spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/evidence
desc: |
  One stdlib exact-integer gate: (M1)'s 32-cell exhaustion (exact
  criticality and depth-symmetry), the pinned onset's exact integer
  margin, extinction of the full unbeamed all-odd supercritical tree
  at depth exactly 465, the realized density's headroom above (M2)'s
  floor, and the contrapositive length bound; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T22:00:59Z
updated: 2026-07-30T22:00:59Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/evidence/main.py|main.py]]: the green gate — exits 0 only if every printed assertion
holds; standard library only, arbitrary-precision integers
throughout, `log_2 3` handled by exact rational brackets (under a
second).

***

Three checks: (M1) the mod-16 carrier's exact `[2,2,2,2]` split,
exact criticality (mean offspring exactly 1 over the 32 cells), and
exact depth-symmetry, by finite exhaustion; (M2) the Archimedean
depth-2 density floor, evaluated with a strict rational bracket on
`log_2 3` so the printed floor is a valid lower bound; (X) extinction
of the full unbeamed all-odd exactly-supercritical tree from the
pinned onset at depth exactly 465, with the deepest surviving path's
realized density, its headroom above (M2)'s floor, and the
contrapositive length bound it tests. The wider measurements the lead
quotes (the constraint-free 2683-depth tree, the 112-onset horizon
sweep, the 450-hop certificate's margin trace) are the 4.11 detached
chain records'.

Printed tail of a green run:

```
(M2)/(X) Archimedean density floor and extinction:
  (M2) pinned onset: D=2288 H=3575 exact integer margin m0=51
  (M2) p* in (0.709511291351, 0.709511291351)
  (X)  full tree extinct at depth 465 (peak frontier 365)
  (X)  deepest surviving path: 464 hops, depth-2 density 242/464 = 0.521551...
  (M2) required floor at n=464, m0=51: 0.514244
  (X)  headroom above the Archimedean floor at extinction: +0.007308
  (M2) length bound at that density: n <= 482.0; observed 464 -- binds, tight to 3.7%

ALL CHECKS PASS
```

Exit code 0. No third-party dependency (stdlib only, Python 3.13).
