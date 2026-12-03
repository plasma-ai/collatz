---
name: theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/evidence
desc: |
  Exact checks of the constants, the identity of a block of even terms
  and the cycle bookkeeping in the proof of L13557: the budget and the
  height of the gap form, the grouped identity on orbit segments, the
  constants behind the bound of the least element and behind clause
  (c), and the reading of a cycle from its least element and from the
  element after a longest gap, on positive rational cycles. The
  conclusions begin at 2^1000 and no instance of them is tested.
tags: []
sources: []
created: 2026-12-03T08:23:17Z
updated: 2026-12-03T08:23:17Z
---

# theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/evidence

[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|..]]

[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/evidence/main.py

The run takes a few seconds; `--quick` uses smaller samples. Exit
status 0 means every check passed. All arithmetic is exact, in
integers and fractions, and the random samples use a fixed seed.

**What is checked.**

1. The constants of clause (a): `200 * 2.25e-7 = 0.000045`; the
   budget `1.01 (8/Q + 0.00009 + eta) + 2 eta < 0.0000987`; the
   height below 0.2001; and `L/100 <= N^(4/5)/10^7` at `N = 2^1000`.
2. The grouped identity (1.1) of the proof page on 400 orbit segments
   (100 with `--quick`): the even terms of a block add up to
   `3^j q^sigma (2^g - 1)`, the sum over the blocks is
   `2^N 3^(-(N-e)) (T^N(n) + 1) - (n + 1)`, and
   `3^j (2^g - 1) < 3^e`.
3. The constants of section 2: `e < 2.7183` from its series with the
   remainder; `2^29 > 2.7183^20`, which gives `120/ln 2 + 1 < 175`;
   `175^50 < 2^373`, which gives `log2 175 < 7.46`; and
   `5 (1/100 + 117/200) < 3`.
4. The constants of clause (c): `1002^2 < 402 * 2500`; the inequality
   `((L - 2)^2 - 10^6)/400 >= L^2/402 - 2500` at every integer L from
   1002 to 6000, with `L^2/80400 >= L/100` from 804 on; and
   `100 (11 + 14.3 L + L^2/402) < L^2` from 1905 on.
5. The bookkeeping of sections 2 to 4 on 300 positive rational cycles
   (80 with `--quick`), each the periodic orbit of a random word with
   `2^n > 3^K`: the product identity behind Lemma 2.1; the least
   element is odd and the element before it even; the blocks of even
   terms of a period read from the least element are the m gaps; from
   the element z after a longest gap the first `K + E'` terms hold
   `E'` even terms in `m - 1` blocks and end in an odd term;
   `z + 1 <= 2^E' (x_min + 1)`; and the windows `[4^j, 4^(j+1))` have
   the sum of `rho_j - 1` at most m.
6. The cycle `{1, 2}`.

**What is not checked.** The conclusions of the four clauses start at
`2^1000`, and no positive integer cycle other than `{1, 2}` is known.
The rational cycles of check 5 test the counting steps, which do not
use that the elements are integers; they do not test the floor, which
does.
