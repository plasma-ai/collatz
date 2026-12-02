---
name: theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence
desc: |
  Exact checks for the criterion by odd counts at a horizon: the
  constants and the two examples of allowances, the floor 7 and the
  size inequality on every start below 20000, the lift and the run of
  odd terms on boxes, and one small instance of the family of starts
  that merge. The clauses themselves cannot be tested.
tags: []
sources: []
created: 2026-12-02T10:21:48Z
updated: 2026-12-02T10:22:44Z
---

# theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence

[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|..]]

[[theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; everything else is exact, in integers.

**What the run checks.**

1. **The constants.** `kappa = 1/(2 - log2 3) = 2.40942...`;
   `1 + kappa log2 3 = 2 kappa = 4.81884...`;
   `kappa + (3/5)(5 - 2 kappa) = 2.51811... > 2.51`; the second
   allowance at `(17/16, 6)` is `0.00635...`, above `1/256`, and the
   floor of clause (c) there is `0.0476...`; the first
   allowance at `(3419/2000, 21)` is `0.0843...`, above `1/20`; and at
   five pairs `(z, L)` past `2 kappa` the floor of clause (c) exceeds
   the two allowances by `(2/5)(L - 2 kappa) log2 z` and
   `((2/5) L + 3/5 - kappa) log2 z`, both positive.
2. **Two exact inequalities.** `22^3 < 32 * 7^3`, so
   `log2(22/7) < 5/3`; and
   `3419^144 * 4000^252 > 2 * 5419^252 * 2000^144`, which gives the
   first allowance at the horizon 21 above `1/12`.
3. **The floor 7 and the residues.** The integers 1 to 6 reach 1. For
   every start below 20000, after the first odd term no term is
   divisible by 3.
4. **The size inequality (1) of the proof.** For every `7 <= y < 20000`
   and every r up to the first time the orbit goes below 7, at most 200:
   `T^r(y) 2^r 7^a <= y 22^a` with a the number of odd terms among the
   first r, and `5 a >= 3 (r - log2 y)`. This is 1,148,359 pairs.
5. **The lift.** `T^s(n + 2^s K) = T^s(n) + 3^(a_s(n)) K`, with equal
   parities on the first s terms, for `1 <= n < 600`, `s <= 9`,
   `|K| <= 4`.
6. **The run.** A number that is `-1` modulo `2^r` starts with r odd
   terms, for `r <= 12` and absolute value below `2^15`.
7. **One instance of the family of clause (c).** At 18 bits, with the
   time `s = 60` and `q = 110`: 3,446 odd starts share the value 2 and
   27 odd terms at the time s; with the K of the proof, each start
   `n + 2^s K` has `27 + 50 = 77` odd terms among its first 110, and
   they lie in one set of `2^18` consecutive positive integers.

**What the run cannot show.** Clauses (a) and (b) rest on a count of
predecessors whose constant is `1/2^(2^(2^163))`; no computation
reaches it. The typical path that the second cases and clause (c) use
is asymptotic and is not tested here. Check 7 shows the construction of
the family at one small size, where the shared value is already in the
cycle of 1; it does not test the count of the family.
