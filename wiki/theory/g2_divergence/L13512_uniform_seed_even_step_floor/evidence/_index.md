---
name: theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence
desc: |
  Exact checks of the interfaces of the proof: the moves of the game as
  steps of a chain, the reachable sets through five paid moves, the walk
  of L13506 (b) as a chain with few defects, the growth inequality of
  L982 (i), the seed 2^t - 1, and the seed -1. No computation can test
  the constants.
tags: []
sources: []
created: 2026-11-30T21:33:00Z
updated: 2026-11-30T21:33:00Z
---

# theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence

[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|..]]

[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence/main.py

The full run takes a few seconds, and `--quick` less. Exit
status 0 means every check passed. All arithmetic is exact, in integers
and rationals.

**What the checks can and cannot show.** Both clauses are asymptotic,
with constants that come from L13511 and are not effective. No
computation can test them, and none here tries. The run tests the
places where the proof joins three claims: that a walk of the game is a
chain in the sense of L13511, that the walk which L13506 (b) builds for
an orbit is such a chain with at most as many non-zero defects as the
orbit has even steps, and the inequality of L982 (i) with the
bookkeeping around it. A failure would show an error in a joint. The
proof is the argument on the [proof page](../_proof.md).

**What is checked.** Section numbers are those of the proof page.

1. **Section 2, Lemma 2.1.** Every paid and free move from every state
   up to 4000 is a step `8 y = m x + d` with m in `{9, 27, 81}` and
   `|d| <= 44`, with `d = 0` on a free move; and every such move has
   `y + 2 <= (81/8)(x + 2)`, the step inequality that L13511 (b) uses
   with `K = 2`.
2. **The sets.** `R_0, ..., R_5` are built from the definition. They
   have 1, 16, 184, 2097, 24153 and 280639 elements and the largest
   elements 1, 27, 1458, 531441, 18160335 and 704848230, as L13506 (e)
   states, and `R_k` contains every integer from 1 to `10^k`. `--quick`
   stops at `R_4`.
3. **Section 4, the walk of L13506 (b).** For the seeds 1 to 3000 and
   seven seeds of up to 200 binary digits, and every number N of
   triples of steps up to 40: the walk from `p_0` to `T^(3N)(n) + 1`
   consists of steps with numerator 27 and defect 0 and steps with
   numerator 9 and defect at most 26; the latter number at most
   `E_(3N)(n)`; and `1 <= p_0 <= n + 1 <= 10^r`, with r the number of
   decimal digits of the seed. `--quick` uses the seeds 1 to 600.
4. **Section 4, the endpoint in the built sets.** In each of those
   cases with `E_(3N)(n) + r <= 5`, the endpoint `T^(3N)(n) + 1` lies
   in the set `R_k` built in check 2 and is at most `M_k`. The number
   of cases is pinned.
5. **Section 4, the growth inequality.** For the same seeds and every t
   from 2 to 120, with `s = 3 floor(t/3)` and `e = E_s(n)`:
   `3^(s-e) (n + 1) <= 2^s (T^s(n) + 1)`, `t <= s + 2` and
   `E_t(n) >= e`.
6. **Remark 4.2.** For `n = 2^t - 1` and every t up to 300, the first t
   steps are odd, so `E_t(n) = 0`.
7. **A control.** At `n = -1` the step is odd and returns -1, and the
   shifted state is 0.
