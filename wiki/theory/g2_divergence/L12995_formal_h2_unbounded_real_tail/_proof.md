---
name: theory/g2_divergence/L12995_formal_h2_unbounded_real_tail/_proof
title: "Growing stages and an exact lower tail bound"
desc: "Stage growth makes the real series converge, while the zero runs force arbitrarily large tails at depth-two anchors."
tags: []
sources: []
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T04:36:36Z
---

# Growing stages and an exact lower tail bound

This proves [[theory/g2_divergence/L12995_formal_h2_unbounded_real_tail/_index|L12995]]
at author standing. All objects are defined by the displayed formal word;
the argument makes no assertion of a positive integer address.

Stage j consists of12j copies of110 and then j zeros. Its multiplier is

    rho^j,   rho=(9/8)^12/2>2.

The exact inequality is9^12>4*8^12. Within each110 block P never drops
below its value at that block's start. During the final zero run the
multiplier decreases to rho^j times its value at the stage start, still
larger than that start. Thus P throughout stage j is at least
2^(j(j-1)/2), and P_t tends to infinity.

There are24j odd positions in stage j. Its contribution to the real series
is at most8j*2^(-j(j-1)/2). The sum of those bounds converges, proving
S<infinity. Every tail contains infinitely many odd positions.

For any such normalized tail with finite real sum, let i_r be the position
of its r-th one, counting from r=0. Since i_r>=r, its real tail is at least

    sum_(r>=0) 2^r/3^(r+1)=1.

The backward tail transformations are R_t=2R_(t+1) for a zero and
R_t=(2R_(t+1)+1)/3 for a one. Therefore the inverse transformation through
one110 block is

    R_t=5/9+(8/9)R_(t+3).

At the last such block before the j-th zero run, the following j zeros give
R_(t+3)>=2^j. Hence R_t>=5/9+(8/9)2^j, proving unboundedness at the
stated anchors.

All runs of ones have length at most2. At any110 block start d_t=2, while
d_(t+h)<=2 for every h. Thus 3d_(t+h)<=6<=6+2h, which proves full pd
there. There are infinitely many of these depth-two anchors.

The conclusion refutes a tail bound deduced only from formal H2 and the
two real-growth conditions. Passing to an actual positive integer would add
an unproved realization premise. The formal construction neither removes
that premise nor establishes a counterexample to the ordinary target.
