---
name: theory/g0_cycles/L13505_cycle_spread_five_halves/evidence
desc: |
  Exact checks for the cycle spread five halves: the four finite
  computations of the proof (least common multiples up to 2^18, bounds
  for the integrand on cells, the continued fraction of log2 3 past
  2^8192, the tree of least elements below 2^53), the closed forms and
  denominators of the two integrals, every integer comparison, model
  checks of the rank rotation and of the two pair-sum lemmas, and
  controls.
tags: []
sources: []
created: 2026-11-30T02:52:10Z
updated: 2026-11-30T03:17:22Z
---

# theory/g0_cycles/L13505_cycle_spread_five_halves/evidence

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|..]]

[[theory/g0_cycles/L13505_cycle_spread_five_halves/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13505_cycle_spread_five_halves/evidence/main.py

The full run takes a few seconds. `--quick` uses reduced ranges. Exit
status 0 means every check passed.

Integer and fraction arithmetic is exact. Logarithms enter only in ball
arithmetic, where a comparison counts only when it holds for every real
number in the balls.

**What the checks can and cannot show.** [The proof](../_proof.md)
marks four finite computations as **Certificate**; items 2, 4 and 6
below rerun them, item 2 holding two, and the proof is wrong if one of
them fails. The
other items confirm identities and constants. No nontrivial cycle is
known, so the lemmas about cycles cannot be run on one: items 5 and 7
test their combinatorial parts on model data, and item 8 runs the
steps on rational cycles, where the last step must fail.

**What is checked.** Section and lemma numbers are those of the proof
page.

1. **Section 3.** For `m = 1, 3, 5, 7` the residue r and the rational
   parts of `J_1` and `J_2` are computed exactly from the expansion of
   `R_m` in powers of `v = x (70 - x)`, and `C = 70 * 2^m * d_(2m)`
   clears all three (Lemma 3.2). At `m = 1` the cleared triple is
   (9076, -2611, -1069). The closed forms agree with a rigorous
   numerical integration at `m = 1` and `m = 3`, and `J_1 > 0 > J_2`
   (Lemma 3.1).
2. **Section 4.** *The certificate of Lemma 4.1:* for every even h from
   4000 to `2^18`, `64 * bitlength(d_h) <= 93 h`; the largest ratio is
   9263/6380, at `h = 6380`. The comparisons that the lemma uses above
   `2^18` hold. On the circle of radius 25, `|f|` at 201 rational
   points is at most `f(-25) = 73122192/9025`, which is below 8192
   (Lemma 4.2). *The certificate of Lemma 4.3:* `|f| < 1/251` on each
   of the 4900 cells of `0 <= s <= 49`, and `f > 1/253` on each of the
   65 cells of `10.24 <= s <= 10.89`, each factor being replaced by its
   extreme value on the cell.
3. **Section 5.** The integer comparisons of Proposition 5.1.
4. **Section 6.** *The certificate:* two enclosures of `log2 3`, one by
   integer series for `ln 2` and `ln 3` at 16700 bits and one by ball
   arithmetic, have the same partial quotients through the first
   denominator above `2^8192`. There are 4748 of them, the largest is
   8228, and the last denominator at most `2^8192` and the first above
   it have 8191 and 8201 bits. Through `2^48` the numbers are 30, 55, 46
   and 49. Lemma 6.1 is tested on every fraction with denominator up to
   2000, and clause (b) at each of the 2374 upper convergents in the
   range.
5. **Sections 7 and 8.** For four triples `(K, s, M)` and clocks k, the
   cells are intervals, there are at most `3k + 1` of them, their ending
   ranks are consecutive, and their available positions add up to
   `k M`. The integer comparisons of Lemma 8.3 hold.
6. **Section 9.** The two comparisons hold at `h = 48` and `h = 24` and
   from there on. *The certificate:* the tree of least elements below
   `2^53` has its first empty level at depth 41; its widest level has
   2048 rows and it has 9651 rows in all, the root included. Below
   `2^12` the tree agrees with direct iteration at every depth.
7. **Sections 10 to 12.** The integer comparisons hold. On three convex
   lists the triples `(i, d, e)` of Lemma 11.1 are distinct. On the cube
   `{0, 1}^3` each of the 6435 laws with masses in eighths has collision
   probability at least `(3/8)^3`, with equality at the uniform law
   only (Lemma 11.2). `0.191609 < sigma < 0.191610`, and
   `(31/6) sigma < 124/125`. For the remark of section 13 on wider
   bands: the exponent of the second count times `31/6` passes 1
   between the factors 2.505 and 2.506.
8. **Controls**, each of which must fail the conclusion it is named
   for. The bound of Lemma 4.1 fails at `h = 2866`. The constant 251 of
   Lemma 4.3 cannot be 252. `Lambda > 1/(1000 K)` fails at an upper
   convergent. On an arithmetic progression the triples of Lemma 11.1
   repeat. `(31/6) log3(5/4) > 1`, so the first count alone does not
   meet clause (b); and `(53/10) sigma > 1`, so the exponent `43/10` in
   place of `25/6` would not do. For `3x - 1` the odd points 5 and 7
   form a cycle of spread `7/5`. The rational cycle `23/5, 37/5, 29/5`
   lies in one octave. A rational cycle of 17 odd points, with
   denominator 1015513, has all its points below `5z/2`, ranks that
   rotate, a strictly convex normalized list and the endpoint identity
   of Lemma 8.1; yet two starting ranks in one cell have the same tolls
   and endpoints that differ by `3^6 * 14108 / 1015513`.

With `--quick`, item 2 stops the least common multiples at `2^14`,
item 4 stops at `2^48`, and item 6 runs the tree below `2^45`, where
the three numbers are 35, 512 and 3207.

**Limits.** The program does not touch the two published results that
the proof uses: the bound for the sum of `ln p` over primes, and the
two theorems on continued fractions. Lemmas 7.1 to 7.3, 8.1 to 8.3,
10.2 and 12.1 are statements about a cycle that does not exist; the
program tests their parts on model data and proves none of them. The
pinned numbers are what this program computes.
