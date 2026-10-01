---
name: research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/README
title: THETA R1/R2 independent core harness
desc: |
  Exact rerun command and named failing inputs for the second
  independent cycle's core leg: exact-Fraction regrouping identity, VW
  threshold bracket, cell membership, and R2 scaling — each with a
  deliberately red negative control.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-09-05T00:54:50Z
---

# THETA R1/R2 independent core harness

***

All claim-bearing decisions in `check_core.py` use Python integers or
`fractions.Fraction`; no floating-point value is computed; stdlib
only. The route is structurally disjoint from the author's: finite
runs are grouped as exact rationals, the finite telescope's terminal
boundary term is retained, and exact `Fraction` coefficients are
compared; the threshold bracket comes from million-scale integer-power
inequalities. Rerun from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/check_core.py
```

The following named inputs make the corresponding legs go red, proving
they are not decorative:

```sh
! python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/check_core.py --negative-control identity
! python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/check_core.py --negative-control threshold
! python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/check_core.py --negative-control membership
! python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/check_core.py --negative-control r2
```

- identity: `(d0,g0,c,h,blocks) = (1,1,2,1,7)` with the second
  coefficient changed from `2^{−g0}` to `2^{−(g0+1)}`;
- threshold: `(c,h) = (5,1)`, which lies below the certified `theta*`
  bracket;
- membership: `(d0,g0,c,h) = (1,1,1,1)`, for which `3^c < 2^{c+h}`
  and DIV* fails;
- R2: `(c,h,k) = (2,1,2)` with `h` scaled by `k` instead of `k^2`.

The pure q-series/schedule leg realizes no positive-integer orbit, so
the standing saturation seeds are not inputs to it.
