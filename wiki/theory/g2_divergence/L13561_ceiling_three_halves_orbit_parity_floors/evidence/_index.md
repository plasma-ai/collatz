---
name: theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/evidence
desc: |
  Exact checks of the steps of the proof of L13561 and of its data:
  the two walks along an orbit of x -> ceil(3x/2); the walks from 1,
  with d(m) found by a search for m up to 20000; the walk that the
  two floors are applied to; and the counts of odd terms along the
  orbit of 1 up to 200000 terms.
tags: []
sources: []
created: 2026-12-03T09:59:31Z
updated: 2026-12-03T09:59:31Z
---

# theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/evidence

[[theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/_index|..]]

[[theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/evidence/main.py

The run takes about two seconds, and under a second with `--quick`.
Exit status 0 means every check passed. All arithmetic is exact, in
integers.

**What is checked.**

1. Clause (a), the two walks. For `1 <= n <= 300` and 200 steps, the
   edge from x to `V(x)` has `a = 1` at odd x and `a = 0` at even x,
   and the edge from `x + 1` to `V(x) + 1` has `a = 0` at odd x and
   `a = -1` at even x.
2. Clause (a), the walks from 1. For `2 <= m <= 20000` the integer x
   nearest to `2m/3` has `|2m - 3x| <= 1` and `1 <= x < m`; and
   `d(m)`, found by a search over the walks that stay at most m, is
   finite, with `d(1) = 0` and `d(2) = 1`.
3. The walk of clauses (b) and (c). For `1 <= n <= 300` and
   `J = 200`, a cheapest walk from 1 to n followed by the orbit is a
   walk from 1 with `d(n) + O` paid edges, and a cheapest walk from 1
   to `n + 1` followed by the orbit plus one is a walk from 1 with
   `d(n + 1) + E` paid edges.
4. The data of the card. The orbit of 1 begins 1, 2, 3, 5, 8, 12, 18,
   27, 41, 62 and has 492, 5059 and 49998 odd terms among its first
   `10^3`, `10^4` and `10^5` terms. Without `--quick`: 99873 among
   its first 200000, and for `1000 <= J <= 200000` the least share of
   odd terms among the first J is `511/1043` and the least share of
   even terms is `830/1718`.

**What is not checked.** The floor of clause (b) is negative for J
below `2^1002`, so no run can compare it with an orbit; it rests on
L13543 (c). Clause (c) is conditional on a hypothesis that is not
proved.
