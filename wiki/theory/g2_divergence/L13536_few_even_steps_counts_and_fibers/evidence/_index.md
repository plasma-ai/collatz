---
name: theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence
desc: |
  Exact checks for the counts of starts with few even steps: the
  identity of a segment on integers of both signs, the meeting of two
  starts and the count on small intervals by enumeration, exact fibers
  by a recurrence, the shell inequality, the endpoints of the lower
  bound, an enclosure of gamma and of z_0, and the numbers of the
  three bounds. The bounds for large sizes are not tested.
tags: []
sources: []
created: 2026-12-02T02:43:25Z
updated: 2026-12-02T02:43:25Z
---

# theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence

[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|..]]

[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence/main.py

Exit status 0 means every check passed. The run takes a few seconds;
`--quick` shortens checks 4 and 5. Integer and rational arithmetic is
exact, and the logarithms are in ball arithmetic at 200 bits.

**What is checked.**

1. **Lemma 0.1** on every integer of `[-300, 300]` and every clock up
   to 40, in exact rationals.
2. **Clause (a)** by enumeration on 15 intervals of `2^h` integers,
   `h = 6, 8, 10`, twelve of them away from `[0, 2^h)`: the starts with
   one number of earlier even positions and one word on the stretch
   have one state, and lie within `2^i - 1` of each other.
3. **The bound (0.2)** on the same intervals, for `k = 1, 2, 3` and
   every `s <= h`.
4. **Fibers, exactly**, by the recurrence on the endpoint modulo a
   power of 3, for at most 24 even and 10 odd positions: the sizes sum
   to a binomial coefficient, the largest is at most `2^s` and at most
   the shell bound at `v = 9/5`, and with twice as many even positions
   as odd ones it is at least the lower bound of (c).
5. **The shell inequality (3.1)** and the constancy of `n + S_t(n)` on
   the fibers found among the integers of `[-2^11, 2^11)`.
6. **The endpoints of the lower bound** of (c), for `m <= 5`.
7. **The constants**: `gamma` in `(0.661186, 0.661188)` by an
   enclosure on cells, `2^gamma`, `z_0`, and the tangent and the
   quadratic of Lemma 4.2.
8. **The spread of the images** in the stages of section 4, on windows
   of `2^h` integers, `h <= 10`.
9. **The numbers of section 5.**
10. **The largest fibers, as data**, at 6, 12, 18 and 24 even
   positions.

**What the run cannot show.** Theorem 4.1, clause (d) and clause (e)
concern large sizes, and nothing here tests them. Check 4 computes
exact fibers for at most 10 odd positions, so its largest values are
lower bounds for `M_s`. The finite checks accompany the proof and do
not replace it.
