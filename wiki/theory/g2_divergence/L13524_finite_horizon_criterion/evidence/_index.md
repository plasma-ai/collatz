---
name: theory/g2_divergence/L13524_finite_horizon_criterion/evidence
desc: |
  Exact checks for the finite-horizon criterion: the constants, the
  residues modulo 3 along orbits, the bijection of parity words on the
  shells up to 15 bits, the windows of clause (c) on one shell, two
  steps of clause (d) on small cases, and a control on the map with
  3n - 1, whose cycles hold the weak count above half of the starts.
  The clauses themselves cannot be tested.
tags: []
sources: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T20:03:03Z
---

# theory/g2_divergence/L13524_finite_horizon_criterion/evidence

[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|..]]

[[theory/g2_divergence/L13524_finite_horizon_criterion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13524_finite_horizon_criterion/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; everything else is exact, in integers.
With `--quick` the bijection is checked on the shells up to 13 bits.

**What the run checks.**

1. **The constants.** `3/log(4/3)` lies between 10.42817 and 10.42818,
   below the clock 10.46; `p = log 2 / log(10/3) = 0.5757... > 1/2`,
   so `1 - H(p) > 0`; `3/(2 log 2) = 2.16404...`;
   `3/((2 - log2 3) log 2) = 3/log(4/3)`;
   `eta = 1 - H_2(1/log2 3) = 0.0500444...`; `z^theta < 2`; and
   `10.46 log 2 / 2 < 3.63`. **Two steps of clause (d).** For every
   `8 <= n < 2^12` and `kappa = 1`, whenever a time holds a witness the
   least value of the orbit up to that time is odd and is a witness.
   For `4 <= h <= 20` and every `q <= h - 1`, the odd values of h bits
   that stay at or above themselves for q shortcut steps number at
   most `2^(h - eta q)`.
2. **The residues.** For every start below 20,000, no term after the
   first odd term is divisible by 3. The cycle of 1 is 4, 2, 1, and its
   one term at least 3 falls at once.
3. **The bijection.** On each shell `[2^m, 2^(m+1))`, m from 4 to 14,
   the first m shortcut parities take every word exactly once.
4. **The windows of clause (c), on the shell m = 14.** Of the 114,688
   windows of eight shortcut steps at the first seven positions, 8,512
   start at a value `y >= 3` and stay at or above it. Each of them has
   b odd inputs with `10^b >= 2^8 3^b`, so `b >= 5`. At each position
   exactly `2^6 * 93 = 5,952` starts have a window with at least five
   odd inputs, as the bijection gives.
5. **The end of the word.** On the same shell, 6,476 words end before
   the ordinary time 21, 3,432 at 21 and 6,476 after it.
6. **The skipped states.** For odd x below 20,000, `3x + 1` is even and
   its next state is smaller.
7. **A control.** The map with `3n - 1` has the cycles of 5 and of 17.
   The least term of each is at least 3, is not divisible by 3 and
   never goes below itself. At `X = 4096` and `kappa = 12` its weak
   count is 2,394, more than half of the starts, and its strict count
   is 8. For the map with `3n + 1` both counts are 396.
8. **The floor for the counts.** At `X = 4096` and `kappa = 1` and 2,
   with `M = 5` and 9: each of the 128 and 8 starts `2^M m - 1` up to X
   follows the two formulas of the card, stays above itself for `2M`
   steps, and `2M >= kappa log n`; and the strict count at X is at
   least their number.

The figures of checks 3 to 5 agree with those of the reading named on
the card, which this program does not use.

**What the run cannot show.** Clauses (a) and (b) rest on a theorem on
predecessors whose density constant is `1/2^(2^(2^163))`; no
computation reaches it. Clauses (c) and (d) are asymptotic, and the
descent of a typical path that clause (c) uses is not tested here: it
is section 1 of the proof of L13523. The control shows the
mechanism on a map that has other cycles: the weak count keeps a
positive proportion there, and the strict count does not see cycles.
The counts for the map with `3n + 1` are data at one small size, where
`kappa log n` is at most 99 steps; they say nothing about the limit.
