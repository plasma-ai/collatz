---
name: theory/g2_divergence/L13515_game_bound_digit_forms/evidence
desc: |
  Exact checks for the forms of the game bounds: the two inequalities
  between the recursion B and the game on every state with at most four
  paid moves, both constructions between walks and sparse sums, the
  division and its bound, the telescoping identity and the first eight
  maxima for polynomials, and one numerical example. The bounds
  themselves are open and are not tested.
tags: []
sources: []
created: 2026-11-30T22:45:00Z
updated: 2026-11-30T22:45:00Z
---

# theory/g2_divergence/L13515_game_bound_digit_forms/evidence

[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|..]]

[[theory/g2_divergence/L13515_game_bound_digit_forms/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13515_game_bound_digit_forms/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers and rationals.

**What the checks can and cannot show.** The claim is a set of
equivalences between open bounds. The run cannot test a bound, and it
does not test an equivalence as a whole. It tests the inequalities and
constructions that the proofs use to pass from one form to another, on
every state of a finite range or on sampled walks. A failure would show
an error in a step. Sections 6 and 7 of the
[proof page](../_proof.md), on arbitrary coefficients and on the
sufficient estimate, are not exercised.

**What is checked.** Section numbers are those of the proof page.

1. **Section 3, the recursion B.** The sets `R_0, ..., R_4` are built
   from the definition, which gives `K(u)` for each of the 24153 states
   of `R_4`. For each: `B(u) <= 7 K(u)` and `K(u) <= B(u) + 2`. For
   every n up to 300000: `|B(n+1) - B(n)| <= 1`.
2. **Section 2, from a walk to a sum.** For 300 sampled walks from 1,
   of 4 to 43 moves: the sum built from the walk is a representation;
   its prefix through exponent i equals `8 * 3^(H - s_i) rho^i x_i`;
   its cost is at most `2k + 1`; and its valuation is
   `3 (N + 1) + v_2(x_N)`.
3. **Section 2, from a sum to a walk.** For the same sums: the lifted
   `X_i` are integers up to `floor(v/3)`, `3^(H_(i-1))` divides `X_i`,
   and the quotients satisfy `8 Y_(i+1) = 3^b Y_i + a` with b in
   `{2, 3, 4}`.
4. **Section 4, one division.** For every m up to 20000: the division
   reverses from 1 with digits within 13, and
   `m <= (13/19)((27/8)^L(m) - 1)`; each m with `D(m) <= 4` lies in the
   set `R_(D(m))` built in check 1. For every pair `(k, u)` with
   `k <= 3` and u in `R_k`: `D(3^k u) <= 8 (k + 1)^2`.
5. **Section 5, polynomials.** For every m up to 5000 the polynomial of
   its digits has the value `8^L m / 27^(L-1)` at `rho`, of valuation
   `3 L + v_2(m)`. The maxima `V(1), ..., V(8)`, found by listing every
   integer with at most eight non-zero digits, are 3, 8, 13, 17, 22,
   31, 35 and 41. The polynomial `8 - 27 X + X^N` has valuation `3N`
   at `rho` for `2 <= N <= 60`.
6. **Section 8, the example on relative error.** The stated
   coefficients give positive prefixes, valuation at least 21, and the
   ratio `106173873388/176255663093`, which exceeds `396/729`.

`--quick` stops at `R_3`, at 60000 in check 1, at 60 walks, at 4000 and
1000 in checks 4 and 5, and at `V(6)`.
