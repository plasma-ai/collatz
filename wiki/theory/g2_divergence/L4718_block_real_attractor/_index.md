---
name: theory/g2_divergence/L4718_block_real_attractor
title: The real inverse-block attractor is an interval with one integer periodic source
desc: The inverse maps of blocks 110 and 1110 cover a real interval, and the only ordinary integer periodic source realizing such a block word is minus five.
tags: []
sources: []
id: L4718
statement: >-
  For shortcut 3x+1 blocks 2=110 and 3=1110, the inverse affine maps
  g_2(y)=(8y-5)/9 and g_3(y)=(16y-19)/27 have attractor
  J=[-5,-19/11], with g_2(J) union g_3(J)=J. The only ordinary
  integer periodic source whose actual parity tape is a periodic
  concatenation of these blocks is -5, with only block 2. For the
  analogous shortcut 5x+1 blocks there is no integer periodic source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:50:44Z
---

# The real inverse-block attractor is an interval with one integer periodic source

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof, tier 0; no independent
examination is claimed.

Direct evaluation gives

$$g_2(J)=[-5,-23/11],\qquad g_3(J)=[-11/3,-19/11].$$

These intervals overlap and their union is J. Both maps contract,
so repeated inverse images have diameters tending uniformly to zero.
Choosing a containing image at each stage shows every point of J
has an address; the inverse-system attractor is exactly J.

Any periodic block source is the fixed point of a composition of
these contractions. Such a fixed point lies in J. Its only candidate
odd integer values are -5 and -3. The actual parity tape of -3 starts
100, so it cannot begin an F block. The source -5 has the cycle
-5,-7,-10 and only block 2. This proves the integer-periodic assertion.

For 5x+1, the forward block maps are (25x+7)/8 and (125x+39)/16.
Their fixed points are -7/17 and -39/109. Their inverse contractions
preserve the interval between these points, which lies strictly
between -1 and 0. Every composition has its fixed point there, so
there is no integer periodic block source.

Under sign reversal, the first conclusion preserves the 3x-1 cycle
5,7,10. Neither conclusion excludes a negative or positive divergent
block orbit. An interval real projection also does not rule out useful
correlations between real and binary cylinder data.

## Roadmap

The attractor and periodic-point statements are complete at author
standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_tapes|joint real and 2-adic integer-point question]]
remains open, including the positive divergent case relevant to L528.
