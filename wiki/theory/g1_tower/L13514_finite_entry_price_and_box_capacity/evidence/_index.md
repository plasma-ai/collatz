---
name: theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence
desc: |
  Exact checks for the entry price, the capacity of a box and the
  grouped example: the proof of the entry price run step by step at
  depths 7 to 10, the capacity bound on every small box, and the
  grouped example at three pairs of depth and group length.
tags: []
sources: []
created: 2026-11-30T22:03:00Z
updated: 2026-11-30T22:03:00Z
---

# theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence

[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|..]]

[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence/main.py

The run takes a few seconds, and `--quick` less. Exit status
0 means every check passed. All arithmetic is exact, in integers and
rationals.

**What the checks can and cannot show.** Clause (a) is strong only at
large depths: its bound is about `a^2` bits, and it needs words of
about `2 a^2` blocks. The run executes the proof of clause (a), step by
step, at depths 7 to 10, where every step can be computed and the
bound itself is weak. A failure there would show an error in a step.
Clause (b) is checked on every small box, which tests the statement and
each step of its proof but comes nowhere near the ceiling. Clause (c)
is an explicit example, and the run recomputes it exactly at three
sizes; the general case is the short calculation on the
[proof page](../_proof.md).

**What is checked.** Section and equation numbers are those of the
proof page.

1. **Section 2, the entry price.** At depths 7, 8, 9 and 10 the
   parameters are `(p, m, k, n) = (2, 4, 0, 5)`, `(3, 6, 0, 7)`,
   `(5, 10, 2, 13)` and `(6, 12, 2, 15)`. For two words of the least
   admissible length at each depth, and two followers of each word: the
   records of the box are integers between 0 and `(m + 1) 2^p`, below
   `A`; the box has more than `2^(p^2)` vectors and `p^2 > a k`; two
   vectors with the same records are found by sampling; their
   difference Q has contact n and a first coefficient of valuation
   below a; `A_n P_n` has integer coefficients, the j-th within
   `2^j R_0`; the identity (2.2) holds at `t = n`; the cleared integer
   is divisible by `2^(a n) c_(n-p)` and is not 0; and the bound (2.1)
   holds. `--quick` stops at depth 9.
2. **The length.** The least admissible length is
   `max(n, floor(a + 1 + m h) + 1)`, and one letter fewer fails the
   hypothesis `2^L > 2^(a+1) D^m`.
3. **Section 3, the capacity.** For `a = 2` with lags among 0 to 3, and
   `a = 3` with lags among 0 to 2, with weights `2^0` to `2^3` and
   every range of digits: the boxes that meet the hypothesis number 75
   and 340, the largest have 4 and 20 vectors, and in each of them
   every column satisfies the three inequalities of the proof. For
   `a = 1, ..., 8` the allowances `(a - |j|)_+` sum to `a^2`.
4. **Section 4, the grouped example.** At `(d, l) = (41, 8)`,
   `(41, 13)` and `(67, 21)`: `2^(l j)` divides `Q_j` and the sum of
   the `|Q_j|` is below `2^(S+2) < 2^(a l / 2)`; the `m - 2` records
   vanish; the next record equals `2^(S - 1 - (m-1) l) s^(l-1)` and has
   valuation `a l + 3 l - 1`; and the word has a positive integer
   follower, found and followed block by block. `--quick` runs the
   first pair only.
