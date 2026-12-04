---
name: research/models_computation/guarded_mod8_termination/controls
desc: "Cycle-preserving 3x-1 and 5x+1 controls and the finite-numeral integrality boundary."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-12-04T02:20:16Z
---

# research/models_computation/guarded_mod8_termination/controls

## 3. Controls and the positive-integer input

For 3x-1, use the guarded SINGLE-DIGIT labelled system with tR->1R,
excluding odd sources 1 mod 8. The literal triple-suffix variant misses
the small numerals 5,7 and is not a valid cycle control. The corrected
system contains the explicit rewrite loop

    LftR -> Lf1R -> L0tR -> LttR
          -> Lt1R -> L2fR -> LftfR -> LftR,

with values 5 -> 7 -> 10 -> 5 at its dynamic steps. Prefix labelling
lifts this entire loop. Therefore a complete B- or D-removal certificate
for that corrected control cannot exist.

The 5x+1 base-5 analogue retains the trajectory

    17 -> 43 -> 108 -> 54 -> 27 -> 68 -> 34 -> 17.

Every odd source is 1,3 or 5 mod 8 and every value has at least three
digits below its leading 1, so the triple-suffix control retains the
cycle. Its canonical carry derivations use B, and all steps use D;
neither removal mode can complete. The local evidence checks these finite rewrite cycles exactly.

On the full T system, dimension-1 success is an encoding-error signal.
The finite checks below are certificate replays and cycle checks; they make no SAT/UNSAT claim about that full system.

The rewriting equivalence uses a finite numeral with a left boundary
equal to 1. It does not apply to left-infinite 2-adic words. The arctic
obstruction also uses genuine positive finite numerals, through the
Terras residues and a finite positive high parameter. It proves an
inability of a specified certificate class, so it implies no false
termination statement on either cyclic control.

## Controls for slope statements at depth at most 2

*Report. The cycles below were replayed exactly in the source and
again by a second reader; the corpus has not rerun them. The
inequality is derived here.*

Write `u = x + 5`. On a stretch with `v_2(x + 1) <= 2` the blocks are
`110`, which sends u to `9u/8`, `10`, which sends it to `(3u + 6)/4`,
and `0`, which sends it to `(u + 5)/2`. A **slope statement** bounds
the number L of blocks `110` of every stretch from a positive integer
by `c_1 log2(u_0) + sigma k + c_0`, with k the number of other blocks.
On an orbit that diverges with `v_2(x + 1) <= 2` from some time on,
the blocks `110` number at least `ln(4/3)/ln(9/8) = 2.4424...` for
each other block, in the limit, because the other blocks multiply u
by at most `3/4` times a factor that tends to 1. So a slope statement
with sigma below that value excludes such an orbit.

**Every such statement also excludes cycles.** On a cycle of blocks
the product of the block multipliers is 1:

    (9/8)^L  *  product over blocks 10 of (3/4)(1 + 2/u)  *  product over blocks 0 of (1/2)(1 + 5/u)  =  1.

Let `x_min >= 3` be the least value, so that every `u >= 8`. Then
each of the k other blocks contributes at least
`ln(4/3) - 2/(x_min + 5)` to `L ln(9/8)`, and

    L/k  >=  ln(4/3)/ln(9/8) - 2/((x_min + 5) ln(9/8))  =  2.4424... - 16.98.../(x_min + 5).

The source states this with a rougher constant. Going M times through
the cycle, a slope statement gives `L/k <= sigma`. So a slope
statement with `sigma < 2.4424...` excludes every cycle with
`v_2(x + 1) <= 2` whose least value is large, and cannot be proved
without excluding those cycles.
[[research/models_computation/guarded_mod8_termination/integer_subcase|A growth statement, on the integer subcase page, has no such clause]].

**No margin is uniform in a denominator.** Take a cyclic word with f
blocks `110` and k blocks `10`, so `A = 3f + 2k` steps and
`B = 2f + k` odd steps, with `2^A > 3^B`. The rational with that
periodic parity word is `c/(2^A - 3^B)` for a positive integer c, and
c itself lies on a cycle with the same word for the map that sends an
odd x to `(3x + D)/2` and an even x to `x/2`, with
`D = 2^A - 3^B`. Words with the blocks `10` spread evenly give:

| f, k | A, B | f/k | Least value, divided by D |
|---|---|---|---|
| 2, 1 | 8, 5 | 2 | about 24.5 |
| 12, 5 | 46, 29 | 2.4 | about 281.9 |
| 17, 7 | 65, 41 | 2.4285... | about 867.1 |
| 127, 52 | 485, 306 | 2.4423... | about 72058.1 |

The first row is the cycle of `3x + 13` through 319. The word
`110 10` gives the cycle 23, 37, 58, 29, 46 of `3x + 5`, with one
block `110` for each block `10`. Along the convergents of `log2(3)`
the quotient `f/k` tends to the critical value. In these maps the
values are integers, the parities are forced and the constant has the
true sign. So a slope statement with a fixed margin below the
critical value is false for the maps `(3x + D)/2` with these D, and a
proof of it must use that the constant is 1.

**With the sign changed, classes of expanding blocks have cycles.**
Take the map that sends an odd x to `(3x - D)/2` and an even x to
`x/2`.

- For `D = 139 = 3^7 - 2^11` the cycle
  3767, 5581, 8302, 4151, 6157, 9166, 4583, 6805, 10138, 5069, 7534
  has the word `(110)^3 10`, with `u = x - 5D = 3072` at its start.
  For `r = 4, 5, 6` and `D = 3 * 9^r - 4 * 8^r`, which is 3299, 46075
  and 545747, the start `x = 5D + 6 * 8^r`, which is 41071, 426983
  and 4301599, lies on a cycle with the word `(110)^r 10`.
- For `d >= 2` and `D = 3^d - 2^(d+1)` the start `D + 2^d` lies on a
  cycle with the word `1^d 0`: an odd step multiplies `x - D` by
  `3/2`, so the values are `D + 2^(d-j) 3^j` for `j = 0, ..., d`, and
  `(D + 3^d)/2 = D + 2^d`. At `d = 2` this is the cycle 5, 7, 10 of
  `3x - 1` above.

So a proof that a class of expanding blocks, such as the words in
`(110)^r 10` with `r >= 3` or the words in `1^d 0` and `1^(d+1) 0`,
holds no positive integer must use the sign of the constant or its
value 1.
