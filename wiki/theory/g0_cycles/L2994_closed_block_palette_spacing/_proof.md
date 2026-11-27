---
name: theory/g0_cycles/L2994_closed_block_palette_spacing/_proof
desc: "Incoming and outgoing native classes give paid spacing bounds for closed block palettes and defective words."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2994_closed_block_palette_spacing/_proof

***

Let a finite palette consist of literal odd blocks with the same K and A,
native odd prime multiplier mu and forcing c. Write

    V_i(x)=(u*x+S_i)/v, u=mu^K, v=2^A, D_V=v-u != 0.

Assume that at least two translations differ, and put

    g=gcd_i(S_i-S_0),
    M_2=gcd(g,v), M_mu=gcd(g,u), M=M_2*M_mu.

At a boundary between two palette blocks, an ordinary label x satisfies

    x=-S_0*u^(-1) mod M_2,
    x= S_0*v^(-1) mod M_mu.                         (BP1)

The first congruence is the outgoing integer row, reduced modulo M_2;
the second is the incoming row, reduced modulo M_mu. All inverses exist.
Thus these boundaries lie in one exact class r+MZ. No independent residue
choice and no normalized rational source is substituted for this class.

If all blocks in a closed word belong to this palette, their boundary
labels lie in the convex hull of the fixed points S_i/D_V. For u/v<1,
unroll the positive affine contractions. For u/v>1, unroll the inverses,
which are contractions with the same fixed points. If more than one
translation is used, every boundary lies strictly inside that hull.
Consequently a primitive ordinary word with N blocks obeys

    N-1 < (max_i S_i-min_i S_i)/(|D_V|*M).           (BP2)

In particular, width at most M excludes every nonconstant mixture.
Constant mixtures are not excluded: they return the original block's fixed
point and may be ordinary. Distinct *visits* cannot replace distinct labels
in (BP2) without the primitive-source hypothesis.



## Exceptional blocks

Suppose palette blocks are interspersed with E exceptional blocks, all
literal affine contractions whose fixed points belong to a paid interval
J of width W. Every closed boundary lies in J. Boundaries whose incoming
and outgoing blocks both belong to the palette satisfy (BP1). If W<M,
primitivity permits at most one such boundary. With N good blocks there
are at least N-E good-good boundaries, so

    N<=E+1.                                        (BP3)

This statement uses the actual global boundary interval. A minimum-only
height bound is not a substitute for W.

## Complete two-block contexts

For possibly different incoming and outgoing blocks
(u_i,v_i,S_i) and (u_j,v_j,S_j), every ordinary boundary has the class

    x=S_i*v_i^(-1) mod u_i,
    x=-S_j*u_j^(-1) mod v_j,
    modulus=u_i*v_j.                               (BP4)

This includes the full past and future blocks and does not require equal
slopes or a common translation gcd. If a paid boundary interval has width
less than every applicable u_i*v_j, each ordered pair of block types occurs
at most once in a primitive source. For an alphabet of size ell, N good
blocks and E exceptional blocks, this gives N-E<=ell^2.

The convex-hull assertion follows explicitly by unrolling a finite cycle
of contractions x_(i+1)=lambda_i*x_i+(1-lambda_i)*f_i. The coefficient of
each f_i is positive, and the sum of the coefficients after dividing by
1-product(lambda_i) is one. If two fixed points differ, each boundary is
strictly between their extremal values. The all-expanding equal-slope case
uses the inverse maps and the same argument. With defects the contraction
hypothesis is essential to the stated real interval bound.

For the class assertions, reduce the outgoing equation u_j*x+S_j=v_j*y
modulo v_j and the incoming equation v_i*x=u_i*z+S_i modulo u_i.
The two moduli are coprime powers of different native primes, so CRT gives
exactly the stated class for these two endpoint integrality conditions.
It need not encode any additional parity conditions inside the blocks.
Only containment of the actual ordinary boundary labels is used.

Primitivity supplies pairwise distinct boundary labels: a repeated label
in a deterministic native shortcut orbit repeats the whole subsequent
orbit. Equal residue classes with width W<M therefore contain at most one
boundary. In the nonconstant all-palette case every boundary is in an open
interval of width W, yielding (N-1)M<W, including the strict equality case
W=M. Constant mixtures are preserved. Literal clearing by a native unit q
leaves the native moduli unchanged and scales residues and real widths by q.


## Verification record

Author-recorded proof, tier 0. The executable checks are author checks of the
declared finite instances and algorithms. They confer no independent tier and
no uniform positive-cycle conclusion.
