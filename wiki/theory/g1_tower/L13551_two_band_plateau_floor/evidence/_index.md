---
name: theory/g1_tower/L13551_two_band_plateau_floor/evidence
desc: |
  Checks for the two-band plateau entering-integer floor: block identity,
  coefficient heights at places infinity, 2, and 3, minors, and
  size/divisibility of the row-forcing integer on real-orbit windows with
  varying run lengths; range constants, comparison-lemma algebra, binary-tape
  spread, and conclusion on six words at minimum depth. No forced row occurs
  in the runs, so checks verify proof steps rather than nontrivial theorem
  instances.
tags: []
sources: []
created: 2026-12-03T03:31:00Z
updated: 2026-12-09T05:59:14Z
---

# theory/g1_tower/L13551_two_band_plateau_floor/evidence

[[theory/g1_tower/L13551_two_band_plateau_floor/_index|..]]

[[theory/g1_tower/L13551_two_band_plateau_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13551_two_band_plateau_floor/evidence/main.py

The run takes about three seconds; `--quick` uses 60 windows in the
place of 300. Exit status 0 means every check passed.

Integer and rational arithmetic is exact. Logarithms are taken in ball
arithmetic, and a comparison counts only when it holds for every real
number in the balls.

**What is checked.**

1. The constants of [the proof](../_proof.md): the bracket of
   $\log_23$, the bounds of (1.4), each entry of the table of section
   7 with the bounds on $\beta$ and the failure of (7.2) at $M=64$ and
   at $M=4096$, and the constants of section 8.
2. On 300 windows of 7 to 12 blocks, with odd runs between $d-1$ and
   $d+2$ and even runs between 1 and 3, $6\le d\le14$: the least
   positive integer that follows the word is found block by block and
   checked letter by letter; then the block identity (1.2), the
   identity (1.3) at every $N$, the lower bound (1.5), the three
   bounds of Lemma 2.1 and the four of Lemma 2.2.
3. On the same windows, for each degree from 1 to 3 whose minor vector
   is not zero (897 pairs): the vector lies in the kernel of $T_m$;
   the four bounds (3.1); the two bounds on sizes of Lemma 3.2; the
   contact $N$ of the pair is at least $2m+1$; the number $I$ of
   Lemma 4.1 lies in $\mathbb Z[1/2]$, its valuation at 2 is at least
   the bound (4.2), its size is below the bound of the proof, and
   $\log\lvert I\rvert-v_2(I)$ is below the bound that (4.1) uses,
   taken before the constants of the claim; and the two bounds of
   Lemma 6.1, on the denominator and on the numerator.
4. The two differences of the functional of Lemma 5.1, as identities
   in exact rationals, on 2000 random parameters.
5. The spread of a binary tape about its own mean slope is at most
   $M/4$, on 2000 random tapes; it is exactly $M/4$ for
   $1^{M/2}0^{M/2}$.
6. At $d=600$ and $M=64$, on six words inside the hypothesis: two with
   both tapes of spread at most one, two with constant runs, and two
   with odd runs $d-1$, $d$ and $d+1$. In each $W\le d/100$, and the
   least positive follower has more than 38000 bits, against the
   floor of 1536.

**Control.** At $N$ one above the contact of a pair, the valuation
bound (4.2) fails, on 42 of the pairs. So the bound comes from the
contact.

**What is not checked.** Clause (i) of L13486, from which the facts
on convergents come, is an input. On the windows of checks 2 and 3 the
number $I$ is never zero: no row is forced, and the windows are far
from the depth of the claim, so these checks test the steps of the
proof and not its conclusion. The six words of check 6 satisfy the
conclusion with a wide margin and say nothing about its constant. The
finite checks accompany the proof and do not replace it.
