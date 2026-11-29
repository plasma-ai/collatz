---
name: theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence
desc: |
  Exact and certified checks for the family of rational flat cycles: the
  continued fraction facts on thirty convergents, the first eight
  members, exact replays of three cycles, one larger cycle in ball
  arithmetic, and two controls.
tags: []
sources: []
created: 2026-11-29T10:06:35Z
updated: 2026-11-29T10:06:35Z
---

# theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence

[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_index|..]]

[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence/main.py

The full run takes about a second; `--quick` leaves out the larger
cycle. Exit status 0 means every check passed.

Integer and fraction arithmetic is exact. `log2 3` enters only in ball
arithmetic, where a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The integer comparisons of [the proof](../_proof.md), and its
   numbers at the two smallest sizes it treats.
2. The continued fraction of `log2 3` to thirty terms, each partial
   quotient a certified integer part, with the four classical facts the
   proof uses.
3. The first eight members of the family: the crossing that defines
   each, that `n/K` is reduced, exceeds its convergent and is none of the
   first thirty convergents, and the bounds on `K eta^2`.
4. Exact replays of the cycles `(n, K) = (21, 13)`, `(241, 152)` and
   `(5251, 3313)`, every point as an integer over `2^n - 3^K`: the word,
   the parities, closure after n steps, n distinct points, the number of
   run starts, the bounds on the spread, that the cycle is flat, that no
   point is an integer, and the prefix identity with its size bound.
5. The cycle `(1086934, 685779)` with the same bounds in ball
   arithmetic.
6. Two controls: scaled by its denominator, one cycle becomes an integer
   cycle of a map `x -> (3x + D)/2`, and there the divisibility that the
   proof excludes holds; and with a shorter prefix the divisibility test
   decides nothing.

**What is not checked.** The classical facts are cited from the library
and checked only on thirty convergents.
[The claim](../_index.md) covers every member of the family; the checks
of single members accompany the proof and do not replace it.
