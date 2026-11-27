---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/arithmetic_controls
title: "Arithmetic controls for inverse depth weights"
desc: "Ordinary convergent chains and ternary recharge test pointwise repairs of the averaged depth potential."
tags: []
sources: []
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:30:50Z
---

# Arithmetic controls for inverse depth weights

***

These author-recorded constructions explain the pointwise limits of [[theory/g2_divergence/L4564_inverse_depth_density/_index|the density potential]].

## Bounded correction on ordinary convergent chains

No bounded positive multiplicative correction to this particular Phi can
make it nonincreasing on every actual inverse high-D edge. Put
L>=7, M=3^{L-1} and

    u_j=2^j(2^M+1)/3^j-1,             0<=j<=L.

The elementary identity v_3(2^M+1)=L makes these ordinary positive integers.
For j>=1 their depth is j, T(u_j)=u_{j-1}, u_0=2^M, and their FULL envelope
is 3j. They all converge. From j=6 onward they are in one high-D boundary
tree. Every odd inverse edge raises Phi by more than 54/25. A correction
whose global positive lower and upper bounds are fixed cannot offset an
arbitrarily long such chain. This excludes bounded correction of Phi,
not every finite-state argument or every possible potential.

### Exact ternary content repairs the odd edge but introduces recharge

Let g(x)=3^{v_3(x+1)} and Psi(x)=Phi(D(x),d(x))*g(x).
An inverse odd edge divides g by three exactly, realizing the factor
one third in L4564's averaged child inequality. On the inverse even edge
x->2x, g(2x) can instead be large
while g(x)=1. A proposed bound on that recharge fails on a known convergent
all-parameter family, not merely on formal tapes.

For b>=6, let A_b=3^b-2^{b+1}. For every r>=1 choose a positive odd K with

    v_3(2^{K+b+1}-A_b)=b+r.                                (5)

Such a K exists because 2 generates the units modulo each power of three;
choose the correct class modulo 3^{b+r}, then one of the two lifts that
fails at the next modulus, and add a full exponent period to make K>1.
The order 2*3^{m-1} follows by the elementary lifting identity. Since

    2^{b+1}(2^K+1) = (2^{K+b+1}-A_b)+3^b,

we also have v_3(2^K+1)=b. Set

    x=2^b(2^K+1)/3^b-1.

Then d(x)=b, g(x)=1, and b literal odd steps reach 2^K. Hence D(x)=3b,
while D(2x)=3b-2 and g(2x)=3^r. For b=6 the single-edge Psi gain is
800*3^r/7137, unbounded. The explicit checks r=1,2,3,4 use exponents
2673,1215,9963,23085. A full trajectory census is unnecessary because
the displayed word proves convergence and every depth used.

That b=6 recharge lands at a dead high-D leaf, so deleting leaves is a
credible repair and must be tested. It does not repair the corresponding
live blocks. Take b=10 and r>=6 in (5), then follow the even inverse edge
by r odd inverse edges. Their states after the even edge are

    (max(3j,28-2j),j),       0<=j<=r.

The minimum envelope is 18. The entire block survives pruning, ends with
g=1, and its collapsed Psi gain is

    Phi(3r,r)/Phi(30,10) -> infinity.

All its vertices converge by the same fixed displayed word. This defeats
the proposed local charging over a complete maximal odd inverse run.
It does not rule out paying the block through its original source word.

### A price-weighted block repair survives, with an exact remaining loss

The complete inverse block has multiplier price lambda=2^{r+1}/3^r.
Multiplying its potential by lambda^3 changes its gain to

    4[(64/125)^r+(96/125)^r]/Phi(30,10) < 1    (r>=6).       (6)

Both geometric bases are less than one and Phi(30,10)>8, which proves
the displayed strict inequality throughout the stated range.

This pays exactly the live recharge family which defeated the local
potential. The first tests r=6,8,12 check (5), every depth state, the raw
gain and (6). The large exponents are checked by modular arithmetic and
closed formulas; no integer with twenty billion binary digits is built.

The repair is not a global contraction: an inverse even edge with d=0
and unchanged ternary content multiplies the cubic-price potential by
8/a^2=50/9. Such an ordinary edge occurs at x=2046; both it and 4092 have
depth zero, content one, and full D at least 28 and 26, respectively.
Thus the next missing estimate is a whole-original-word payment of these
even excursions, or a construction that exits them. L4515 charges visits
along a branch but supplies no suitable branch. Pure period templates or
the formal averaged bound cannot replace that availability statement.

All these controls and formula checks are in the exact arithmetic evidence.

[[theory/g2_divergence/L4565_full_price_depth_obstruction/_index|The complete-word price obstruction]] decides the full-price contraction proposal. [[theory/g2_divergence/L4566_inverse_depth_credit_bound/_index|The reciprocal-price estimate]] repairs accounting with its running maximum explicit. Neither supplies a boundary to a forward no-exit ray.
