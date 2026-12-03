---
name: theory/g0_cycles/L13552_low_head_return_count/evidence
desc: |
  Exact checks of the steps in the proof of the bound on the odd
  elements of a cycle whose next run starts low: the constants, the
  identity of one run on real orbits, the published bound on a box of
  gaps and heads, the product identity and the count on cycles of the
  maps with 3x + q, and the threshold 2^4400, with two controls. No
  cycle of the claim's kind is known, so the checks test the steps of
  the proof and not instances of the claim.
tags: []
sources: []
created: 2026-12-03T05:50:30Z
updated: 2026-12-03T05:50:54Z
---

# theory/g0_cycles/L13552_low_head_return_count/evidence

[[theory/g0_cycles/L13552_low_head_return_count/_index|..]]

[[theory/g0_cycles/L13552_low_head_return_count/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13552_low_head_return_count/evidence/main.py

The run takes about two seconds; `--quick` uses shorter ranges. Exit
status 0 means every check passed.

Integer and rational arithmetic is exact. Logarithms are taken in ball
arithmetic, and a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The constants: `54.29 < c = 72/(ln 3)^3 < 54.31`, `10 ln 3 > 10`,
   and, for `1 <= g <= 200` and odd `y` from 5 to 2001 prime to 3, the
   quantity `b' = g/ln y + 1/ln 3` of the theorem has
   `ln b' + ln ln 3 < ln(g + 1)`.
2. One run, on the orbits of the odd starts below `2^16` (`2^12` with
   `--quick`): at every run with head x, d odd terms, g even terms
   after them and next head y, `x + 1 = 2^d a` with a odd,
   `3^d a = 2^g y + 1`, and 3 does not divide y.
3. The bound of the theorem as the proof uses it, on a box: for
   `1 <= g <= 400` (100 with `--quick`) and odd y from 5 to 4001 prime
   to 3, `v_3(2^g y + 1)` is below
   `c max(ln b' + ln ln 3 + 2/5, 10 ln 3)^2 ln y`. The run prints the
   largest valuation in the box, which is 12, and the least value of
   the bound, which is above 10500. The theorem is far from sharp
   there: the check guards against a misreading of its statement and
   proves nothing. Control, the pair
   that the theorem excludes, `y = 1`: `v_3(2^g + 1)` is `1 + v_3(g)`
   at odd g and 0 at even g, for `g <= 2000`.
4. Cycles of `x -> x/2, (3x + q)/2` on the positive integers, for q
   among 1, 5, 7, 11, 13, 17, 23 and the starts up to 3000, and the
   three known cycles of the shortcut map on the negative integers:
   `2^n` is the product of `3 + q/x` over the odd elements; every head
   has one incoming run; and the number of odd elements whose next
   head is at most Y, counted from the definition, is the sum of the
   depths of the runs that come into the heads up to Y, at every
   cutoff. On the negative cycles `n < 2K`.
5. The threshold of (c). With `t_0 = 4400 ln 2`: `t_0 + 2/5 > 10 ln 3`;
   `10 c (t_0 + 2/5)^2 t_0 < e^(t_0/100)`, the difference of the
   logarithms being above 0.13; and `1/100 - 2/(t + 2/5) - 1/t > 0` at
   `t = 300`. Control: at `4300 ln 2` the inequality fails.

**What is not checked.** Theorem 3 of Bugeaud and Laurent and L13496
(a) are consumed as stated. The claim is about cycles that are not
known to exist, so no instance of it is tested.
