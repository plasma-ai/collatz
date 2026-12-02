---
name: theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence
desc: |
  Exact checks for the equivalent forms of the linear floor: the
  constants, the height inequality and the count of runs on real
  orbits, cycles, the endpoint of a word, the signed sum against the
  count by direct enumeration at small sizes, the arithmetic of the
  coarse bound, the mirror interval, the staircase valuation against
  the first mismatch, and counts at computable sizes.
  The statements are open and the implications are asymptotic.
tags: []
sources: []
created: 2026-12-02T00:43:51Z
updated: 2026-12-02T00:43:51Z
---

# theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|..]]

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence/main.py

Exit status 0 means every check passed. The run takes about half a
minute; `--quick` shortens the last check. Integer and rational
arithmetic is exact, and the logarithms are in ball arithmetic at 300
bits.

**What is checked.**

1. **The constants** of the setting: `1 + alpha kappa = 2 kappa`,
   `L* - kappa = L* p`, `L* = 6.52835... > 2 kappa`, the ratio
   `D(z)/log2 z`, and `H_2(1/100) < 0.081`.
2. **Clause (a)** on every start below `2^12` and every `t <= 300`,
   written without logarithms, in exact integers.
3. **Lemma 2.1**: the cycle 1, 2; and, on the words of at most 12
   parities, that the rational cycle of a word is positive exactly
   when `3^U < 2^P`.
4. **The count of runs** used in clause (b): at most `E_t + 1`.
5. **Lemma 5.1** and the steps of its proof, for `h <= 12`.
6. **Clause (e) by enumeration**, with small parameters chosen by
   hand in place of `h/100` and of the formulas for r and `tau`: the
   fine end of the sum is the count, the sum telescopes to the count
   less the coarse end, and the coarse end obeys the bound by
   progressions and residues for every `r <= h`.
7. **The arithmetic of clause (e)**: `2 W^2/2^r <= 1/(16 W)`, and
   `r <= h`, `tau <= h - s` at `h = 10^4, 10^5, 10^6`.
8. **The mirror interval**: the start `-1` makes the count at least 1.
9. **Clause (f), the staircase**: for every list of positions below 10
   and every `y <= 300`, the valuation is the first position at which
   the orbit of `y - 1` leaves the word that is even exactly at the
   listed positions; and on real orbits it is the position of the next
   even term.
10. **The arithmetic of clause (g).**
11. **Sizes that can be computed, as data**: the least `E_(D h)(n)`
   over `1 <= n < 2^h` for `h = 12, 14, 16` and `D = 2, 5, 7`.

**What the run cannot show.** Clauses (c) and (d) concern all large h
and rest on the proof of L13523 and on L13522; nothing here tests
them. Check 6 uses small parameters, at which the coarse end need not
be below 1: it checks the identity and the two counting steps, not the
sizes. Check 9 tests the lemma of clause (f), not the bound (SV). The
statements of the claim are open.
