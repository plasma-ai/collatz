---
name: theory/g2_divergence/L13525_finite_horizon_converse/evidence
desc: |
  Exact checks of the steps of the converse that can be checked: the
  constants of the clock of a hit, the ordinary time of the first small
  odd term and its bound on 16,384 cases, and the finite set of values
  on the orbits of 1 to 64. The preprint statement, the clause of
  L13524 for the early times and the claim cannot be tested.
tags: []
sources: []
created: 2026-12-01T09:38:15Z
updated: 2026-12-01T20:03:03Z
---

# theory/g2_divergence/L13525_finite_horizon_converse/evidence

[[theory/g2_divergence/L13525_finite_horizon_converse/_index|..]]

[[theory/g2_divergence/L13525_finite_horizon_converse/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13525_finite_horizon_converse/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; the rest is exact, in integers. With
`--quick` the clock is checked for the starts up to 1,024.

**What the run checks.**

1. **The constants.** `d = 3/log(4/3)` lies between 10.42817 and
   10.42818. The coefficient
   `1/log 2 + (1 + log2(3 + 1/B)) / log(4/3)` is above d, decreases
   along `B = 2, 5, 16, 64, 1024, 10^6`, and is within `10^-5` of d at
   `B = 10^6`; and `1/log 2 + (1 + log2 3)/log(4/3) = d`.
2. **The clock of a hit.** For every start up to 4,096 and each B in
   2, 5, 16, 64: the ordinary orbit is at the first odd term at most B
   at the time `h = a + j + v_0 + ... + v_(j-1)`, and
   `2^(sum v) u_j B^j <= (3B + 1)^j m`, the inequality of the card in
   integers.
3. **The finite set.** The orbits of 1 to 64 hold 203 values, and each
   value at least 3 reaches a smaller one, after at most 96 steps.

**What the run cannot show.** The claim assumes that every orbit
reaches 1 and rests on a preprint statement and on an asymptotic clause
of L13524, whose content begins far beyond any computation. Nothing
here bears on them.
