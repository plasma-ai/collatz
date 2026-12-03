---
name: theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/evidence
desc: |
  Checks of the elementary steps in the proof that no maximum of edge
  sums of a reader from the top is a rank: the change of the bit
  length at a step, the digits that adding one changes, the constants,
  the rate of sample readers on long pseudo-random words, and a reader
  from the lowest digit for which adding one moves the value by the
  whole length. L5348 and L5983 are not rerun, and no instance of the
  claim's conclusion is tested.
tags: []
sources: []
created: 2026-12-03T06:29:02Z
updated: 2026-12-03T06:29:43Z
---

# theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/evidence

[[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_index|..]]

[[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/evidence/main.py

The run takes about a second; `--quick` uses shorter ranges. Exit
status 0 means every check passed. The decisive arithmetic is exact,
in integers and fractions; check 4 is a sample with a fixed seed and a
stated tolerance.

**What is checked.**

1. Bit lengths along a step, for `1 <= n < 2^16` (`2^12` with
   `--quick`): `L(T(n)) - L(n)` is 0 or 1 at odd n and -1 at even
   `n >= 2`.
2. Adding one, for `2 <= v < 2^16` whose numeral has a zero below the
   leading one: `v + 1` has as many digits as v and differs from it
   exactly in the last `r + 1` digits, r the number of final ones of
   v. For 40 random readers from the top, of 2 to 5 states with 3
   weightings, on integers of 200 bits: the runs on v and `v + 1`
   agree before those digits and `|G(v + 1) - G(v)| <= 2 M (r + 1)`.
3. The constants of Section 3 of the proof: `3^2 > 2^3`;
   `2x/(1 + x)` is `6/5` at `x = 3/2` and increases;
   `(lam - 1)/(lam + 1)` is `1/21` at `lam = 11/10` and increases.
4. The rate of Lemma 2.1 on a sample: for 12 random readers of 2 to 4
   states with 3 weightings and 6 pseudo-random integers of 20000
   bits each, the run ends in a bottom component C, whose stationary
   law is computed exactly, and `|G(v) - rho(C) L| <= L/10`. The lemma
   is a statement about limits; this is an illustration at one length.
5. The scope: a reader from the lowest digit with three states, in
   which the lowest digit chooses between a state that charges 1 for
   every later digit and one that charges nothing. For every even v
   from 2 to 4096, `G(v + 1) - G(v) = L(v)`.

**What is not checked.** L5348 and L5983 are consumed as stated. The
conclusion of the claim concerns a reader that satisfies an inequality
at every integer; none is known, so no instance is tested.
