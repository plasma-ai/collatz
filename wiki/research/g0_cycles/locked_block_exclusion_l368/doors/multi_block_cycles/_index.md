---
name: research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles
desc: |
  Open door: extend the rank-rotation mechanism past one binade --
  a two-block window has three letters {1, 2, 3} and two cuts, the
  sandwich becomes an interval-exchange order pattern, and the open
  question is whether a three-letter analog of the adjacent-swap
  smooth-difference module exists to power the coprimality endgame.
tags: []
sources: []
status: open
created: 2026-07-23T20:20:00Z
updated: 2026-12-04T04:00:22Z
---

# research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles

[[research/g0_cycles/locked_block_exclusion_l368/doors/_index|..]]

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/_index|cyclic_carry_differences/]]: A complete cyclic comparison gives nonnegative affine carries, a
smaller numerator at a specified cut, and an exact whole-conductor
transfer with a recovery congruence. Prime-period supports block
iteration, global heights can grow, and signed differences need
separate size control.

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/three_band_rank_rotation|three_band_rank_rotation]]: Integer spacing and cycle injectivity force a rank rotation after
normalization of a cycle in three adjacent dyadic bands. Height
decorations remain in the cycle numerator, and general first
returns do not preserve the required circular order.

***

**The approach.** The theorem's scope fence is exact: cycles meeting two
or more binades are untouched, and they are the entire residual class of
the cycle face. The natural continuation is the same finite
order-combinatorics on a two-block window B_j union B_{j+1}: letter
forcing gives three letters {1, 2, 3} and two cuts, and the image
sandwich becomes an interval-exchange order pattern instead of a
rotation. The proof's engine room -- the intercept-shift/adjacent-swap
lemma feeding the smooth-difference kill (sections 4(b)-(d) of
[_proof.md](../../../../../theory/g0_cycles/L368_locked_block_exclusion/_proof.md)) -- is genuinely two-letter; whether a
three-letter analog exists is the open question, and it is where this
method meets the window program on the few-descent-runs side.

**Why open.** Nothing is walled: the rank argument itself (a finite
orbit self-certifying its coding) does not obviously break at three
letters -- but the mechanical-word family of an interval exchange is
richer than a rotation class, and the coprimality proposition would have
to hold across all of it. An in-block cycle has ~0.58q falling runs; a
two-block cycle interpolates toward the Hercher-side geometry, so any
success here bites directly into the residual class from the opposite
side to the m-graded window instruments. On the three-band class a
computation reports that the coprimality proposition fails
([[theory/g0_cycles/L368_locked_block_exclusion/_index|L368's Roadmap has the reported figures]]),
so on that class the endgame would have to show that the determinant
does not divide the numerator. The computation is not in the
repository, and no second reader has read it.

**A first-return induction that fails.** An attempted way to reach
arbitrary excursions is to normalize each odd point x in [M,8M)
as x/2^b in [M,2M), and require the induced first-return map to
preserve circular order. This universal assertion is false for the
integer Syracuse map. At M=4 the exact first-return paths are

```text
23 -> 35 -> 53 -> 5,
25 -> 19,
27 -> 41 -> 31.
```

The intermediate points 35,53,41 lie outside [4,32). The ordered
normalized inputs are 23/4<25/4<27/4, whereas their images are
5,19/4,31/4. These images have two descents around the cyclic seam,
since 19/4<5<31/4; they are not a cyclic-order-preserving image.
Each arrow follows by removing all powers of two from 3x+1.

This refutes the proposed universal first-return lemma, not an
assertion restricted to a hypothetical complete cycle. The
post-mortem is specific: higher excursions can reorder the normalized
points, so source and target bands alone lose information needed for
induction. A replacement must retain the induced permutation and its
full affine translations, then prove a uniform arithmetic consequence.
Neither the example nor a larger census supplies the missing
adjacent-difference or whole-conductor bound.
