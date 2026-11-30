---
name: theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence
desc: |
  Exact checks for the paid-move game: the reachable sets through six
  paid moves and the maximum at seven, walks that reach the stated
  values through fourteen, the walk of the inclusion on several thousand
  seeds, rigorous enclosures of the transform, both constructions of
  the equivalence on data, and controls.
tags: []
sources: []
created: 2026-11-30T16:57:06Z
updated: 2026-11-30T17:00:43Z
---

# theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|..]]

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence/main.py

The full run takes a few seconds. `--quick` stops the exhaustive sets
one step earlier and uses fewer seeds. Exit status 0 means every check
passed.

Integer and fraction arithmetic is exact. The transform is enclosed in
ball arithmetic, where a comparison counts only when it holds for every
real number in the balls.

**What the checks can and cannot show.** [The proof](../_proof.md) marks
one finite computation as **Certificate**; item 1 below reruns it, and
clause (e) of the statement is wrong if it fails. The other items
confirm identities and run the constructions of the proof on data. No
orbit with few even steps over a long time is known, and none of the
four assertions of clause (d) is decided: the checks say nothing about
whether they hold.

**What is checked.** Section numbers are those of the proof page.

1. **Section 2 and section 9.** The sets `R_0, ..., R_6` are built
   exhaustively. Their sizes, their largest elements and the ends of
   their initial runs of consecutive integers are pinned. `M_7` is
   certified from `R_6` as section 9 describes. For every `k <= 14` a
   stored walk with k paid moves is replayed and ends at the stated
   value. `70^14` is below the value at `k = 13`. On each stored walk
   the two bounds and the valuation count of Remark 8.1 hold.
2. **Section 3.** The eight constants of Lemma 3.1 are recomputed and
   the identity is checked on every seed below 2000. The launch reaches
   every target up to 20000 within its budget. For seeds from 1 to 3000,
   thirty seeds of 64, 200 and 700 bits, and nine seeds beside powers of
   2, and for six lengths up to 120 steps, the walk of Proposition 3.2
   is built and replayed under the rules of the game. It is legal, it
   ends at the shifted endpoint, it stays within its budget, and its
   paid moves after the launch have defect at most 26. Where the budget
   is at most 6 the endpoint is also found in the exhaustive set.
3. **Section 4.** The inequality taken from L982 is checked on orbits.
4. **Section 5.** The inequalities of Lemma 5.1 hold at 1001 points. The
   equation `phi(u) = g(u) [phi(8u/81) + 2 phi(8u/27) + phi(8u/9)] / 4`
   holds at six points. The enclosures of `phi` at `M_8`, `M_10` and the
   value at `k = 14` lie in pinned intervals, the least value of
   `-ln phi(m) / ln m` over the table is at `M_6`, and the lower bound
   of Lemma 5.2 holds at every integer from 0 to 144.
5. **Section 6.** On each reversed stored walk: the contraction above
   100, the divisibility at the start of each free stretch, integer
   states and the same end for three assignments of letters with the
   required sum, and the two bounds for the errors. The inequality
   `binomial(2l, l) (2l + 1) >= 4^l` holds for `l <= 2000`.
6. **Section 7.** From six starting integers, on twenty random
   sequences of letters each: the defects of the rounded states are at
   most 44, a non-zero defect has a neighbouring frequency at distance
   at least `1/89` from the integers, and the walk rebuilt from the
   rounded states is legal and within the count of Lemma 7.2.
7. **Controls.** The identity of three odd steps fails for `3x - 1` and
   for `5x + 1`. The seed `-1` has shifted value 0. For the seed `1/7`
   the rounded states are not joined by a free move. Two frequencies
   joined by `b = 4` round to states with defect exactly 44.
