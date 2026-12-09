---
name: theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence
desc: |
  Exact checks for the bounds on followers at one depth: the setting on
  actual followers at depths 7 to 11, the polynomial pairs of section 2
  and the grouped variable of section 4 where they can be run, the
  divisibility and the widths of section 7, the constants at the ends
  of their ranges, and controls. The bounds themselves begin at depth
  256 and cannot be tested by enumeration.
tags: []
sources: []
created: 2026-11-30T21:57:00Z
updated: 2026-12-09T06:58:27Z
---

# theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|..]]

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence/main.py

The run takes a few seconds, and `--quick` less. Exit status
0 means every check passed. All arithmetic is exact, in integers and
rationals.

**What the checks can and cannot show.** The bounds of the claim begin
at depth 256. A follower of a few hundred blocks there has more than a
hundred thousand bits, and the bounds say that no small one exists; no
enumeration can test that. The run does three other things. It tests
the setting of section 1 on actual followers at depths 7 to 11, step by
step under the map. It runs the constructions of sections 2, 4 and 7 on
those followers and checks the identities and divisibilities the proofs
take from them. And it checks the inequalities between constants that
the proofs use at the ends of their ranges. A failure would show an
error in a step. The proofs are the arguments on the
[proof page](../_proof.md).

**What is checked.** Section and equation numbers are those of the
proof page.

1. **Section 1, on actual followers.** For depths 7 to 11 and words of
   1, 2, 3, 5, 8 and 12 letters, the least follower and two larger
   ones: the parity word, step by step; the rows (1.1); the growth
   (1.2) with each multiplier between 2 and 8; every head is -1 modulo
   `2^d` and `-v` modulo `A`; and the unrolled row (2.1).
2. **Section 2, the polynomial pair.** On the same followers, for the
   orders `m = 1, ..., 4` at every cut that leaves `2m + 1` blocks: the
   pair `(Q, P)` has `Q(0)` not 0, joint degree `p <= m` and contact at
   least `m + p + 1`, and does not vanish at s in both members; the
   norm of Q is at most `2^(4 m^2)`; `|P(s)| < 2 |Q|_1`; and
   `D^(p+1) (X_i Q(s) + v P(s))` is an integer divisible by
   `2^(a (m + p + 1))`.
3. **Section 4, the grouped variable.** For paired words of 2, 4, 8 and
   14 letters at the same depths: `Z_i = sigma Z_(i+1) - eps_i`; `B Z_i`
   is the integer the proof states; `B < D^4` and `v_2(B) = a`;
   `4X < Z_0 < 30X`; and the two growth bounds.
4. **Section 7.** For words with a repeated factor of `2r` letters,
   `r = 1, 2, 3`, at three distances: `2^(d+1) (AD)^r` divides the
   difference of the two central heads, and the difference is positive.
   Over all 1024 words of ten letters: the largest width below 1 is
   `9/10`, attained by `0^9 1`; the words of width below 1 number 136;
   and each of them has at most `j + 1` factors of each length j.
5. **The constants.** `3^65 > 2^103` and `3^41 < 2^65`. Section 2: for
   every depth from 256 to 300 and every k with `d < k <= a^2/256`, the
   inequalities on `m = ceil(16k/a)` that the proof uses. Sections 3 to
   6: the inequalities used at a threshold, at `a = 2^14`, `d = 10^7`
   and `d = 10^6`, with `103/65 < log2 3 < 65/41`.
6. **Controls, section 8.** At depth 7 the rational `-2059/1675` is
   fixed by the hop with letter 0 and follows `0^6`. A positive
   rational below 1 follows the five blocks of an integer follower. On
   `1^r 0^r` the least value of the largest prefix error is `r/3`, for
   `r = 3, 6, 9`.

`--quick` uses depths 7 to 9, fewer words, and the depths 256 to 265 in
check 5.
