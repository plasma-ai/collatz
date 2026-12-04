---
name: theory/g2_divergence/L13564_terminal_gap_even_step_floor/evidence
desc: |
  Exact checks of the proof of L13564: the identity of the even
  steps with the last gap subtracted, its divisibility by 2^N and its
  real size, on every start below 2^12 at five lengths; the rational
  constants of the two clauses; and the two inequalities that place
  a long gap past the middle of the window. The clauses start at
  2^1000 steps and no instance of them is tested.
tags: []
sources: []
created: 2026-12-03T14:35:04Z
updated: 2026-12-03T14:35:04Z
---

# theory/g2_divergence/L13564_terminal_gap_even_step_floor/evidence

[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|..]]

[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13564_terminal_gap_even_step_floor/evidence/main.py

The run takes about a second. Exit status 0 means every check passed.
All arithmetic is exact, in integers and fractions.

**What is checked.**

1. Identities (1.1) and (1.2), for every start `n < 2^12`
   (`n < 2^9` with `--quick`) and the lengths 5, 9, 13, 16 and 24.
   With s the start of the last gap, or N, and `e'` the even terms
   before it: `n + 1` plus the sum over the earlier gaps of
   `3^j q^sigma (2^g - 1)` is `2^s 3^(-(s-e')) (T^s(n) + 1)`; less
   `3^e' q^s` it is `2^s 3^(-(s-e')) T^s(n)`, with odd denominator
   and 2-adic valuation at least N; the second is at least 2/3 of
   the first; and each earlier gap has `j + g <= e'`. The least ratio
   met is exactly 2/3, and the valuation exceeds N by 0 to 10.
2. The constants of clause (a): `200 * 2.25e-7 = 0.000045`; the
   budget `1.01 (8/Q + 0.00009 + eta) + 2 eta < 0.0000987 < 1/10000`;
   the height `(1 + eta)/5 + 2 (1 + alpha)/(100 Q) < 0.2001` with
   `alpha < 317/200`; and `1/d <= 0.001 m` at `d = 10`, `m = 100`.
3. The constants of clause (b): `81/101 - 4/5 = 1/505`;
   `2^1600 < 3^1010`, that is `(16/9)^505 < 2^420`;
   `(2.25/4)(16/9) = 1`; and `L - 2 >= (100/101) L` at `L = 202`.
4. A long gap: `3^5 < 2^8` and `1/4 + (5/3)(1/4 - 1/10) = 1/2`; and
   for every start `n < 2^12` (`n < 2^9` with `--quick`) every gap of
   the first 400 terms (160 with `--quick`), of length G from the
   position P, has `2^G <= T^P(n)`,
   `T^P(n) + 1 <= (3/2)^P (n + 1)` and `5 G < 3 P + 5 b(n)`. The full
   run sees 767,805 gaps. None of them has `G >= N/4` in a window
   with `N >= 10 (1 + b(n))`: for starts this small such a gap does
   not occur.

**What is not checked.** Clause (a) of L13555, on which both clauses
rest; the grid of Lemma 2.1 of its proof, which needs
`N >= 2^1000`; and the two clauses themselves.
