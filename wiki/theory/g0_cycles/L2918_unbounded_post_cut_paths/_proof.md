---
name: theory/g0_cycles/L2918_unbounded_post_cut_paths/_proof
desc: "An all-length ordinary CRT construction after a separate cut, together with exact clock, gap and popcount constraints."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:34:35Z
---

# theory/g0_cycles/L2918_unbounded_post_cut_paths/_proof

Use the literal W expansion of
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|L2915]].
The statements concern ordinary paths and distinguish them from closed sources.

## 1. The target and where this attack fits

For a literal W(k,r) return put q=k-1, s=r+2, b=2^H and

    Z=9(h+1)/4, l=(Z-1)/2^q, l+1=2^s t,
    Y=C_q(Z)=Z-1+2^q=2^(q+s)t, Z'=3^s t.

In a closed W source, t is odd. The boundary is

    J'={odd multiples of 9 with 3b+3/2 <= Z <= 9b/2}.

The homogeneous map on I=[3b,6b) is F(u)=3u/2 below 4b and
F(u)=3u/4 at or above 4b. The literal expansion, guarded converse,
distinctness for primitive closed W sources, and complete-context spacing
consumer are those of L2915. In particular two equal full contexts containing
J homogeneous rows force a nonzero integer terminal difference divisible by
3^J. The whole-W consumer would follow from

    p_H(L)<N,   3^floor(2L/3)>3b.

[GAP C] No adequate bound on the complete decorated context count p_H(L) is
proved. The q at each reset is part of a complete context. The proposed repair
was to constrain reset contexts by comparing a finite set of homogeneous
guides until their finite dyadic clocks expire, and to use a forced merge or
exit when guides separate at the normalization cut.

[GAP W] An exclusion of closed W sources would still require a separate
coverage or replacement argument for all countercycles. This note does not
claim that W exclusion is equivalent to L526 or strictly weaker than it.

## 2. The final-row and popcount facts

A U row starts at u>=3b and ends at 3u/2>=9b/2. An odd boundary
endpoint is at most 9b/2; for H>=2 equality is impossible because 9b/2 is
even. At H<=1 there is no admissible boundary source with l>=3. Thus the final row of every legal
return with odd endpoint is D. Its preceding vertex has v2 exactly two.

Every preceding bulk vertex is even. If one had v2 equal to one, it could
not take D integrally; taking U would instead end at the first odd point,
which is outside J'. Therefore every even vertex in the expanded closed-W
graph is divisible by four. This observation also holds separately for each
ordinary W return with odd terminal t, without assuming a cycle.

For binary popcount B, write

    Z=2^(q+s)t-2^q+1
     =2^(q+s)(t-1) + 2^q(2^s-1) + 1.

The displayed blocks do not overlap, and t is odd. Therefore

    B(Z)=B(t-1)+s+1=B(t)+s,
    B(C_q(Z))=B(t),
    B(C_q(Z))-B(Z)=-s.

Power-of-two divisions preserve popcount. Consequently, in a closed source
with K total homogeneous rows,

    sum_over_bulk_rows ( B(3u)-B(u) ) = K.                 (1)

There is no proved strict inequality in (1). In fact individual legal
returns have popcount changes of both signs, and zero:

    H=7:  Z=423 -> 477, change +1;
    H=7:  Z=477 -> 405, change -2;
    H=9:  Z=1719 -> 1935, change 0.

Thus unsigned binary popcount itself is not a decreasing return rank.
Equation (1) is an exact ordinary-integer conservation requirement, not
evidence that an actual cycle violates it.

## 3. Exact exceptional-event dynamics

Suppose an even upper guide u and an odd lower source z have d=u-z>=0.
Put p=v2(u), a=v2(d+1), and q=v2(z-1). Since z-1=u-(d+1),

    q=a                         if p>a,
    q=p                         if p<a,
    q=p+v2(u/2^p-(d+1)/2^p)     if p=a.                  (2)

The reset changes the gap exactly by

    d -> d+1-2^q.                                         (3)

The first case is the negative-reset law already present in L2915. The
unequal-valuation cases cannot overtake the guide: 2^q<=d+1. Overtaking
requires the tie p=a. In a legal closed W source the new divisibility fact
gives p>=2. Equality in (3) would be an actual coincidence; for two distinct
phases of one primitive closed W source that is ruled out by L2915's
determinism. Nonzero ties are not excluded by that argument.

If both compared points are odd and reset, their gap changes by

    d -> d + 2^q_upper - 2^q_lower.                        (4)

If just the upper guide is odd, its reset instead adds 2^q_upper-1 to the
gap. Thus exhausting a guide does not preserve the one-sided negative-reset
law.

Shared homogeneous rows multiply d by 3/2 or 3/4. At a separate cut,
u>=4b>v, one instead has

    F(u)-F(v)=3(u-2v)/4<0,
    2F(u)-F(v)=3(u-v)/2>0.                                (5)

The order is reversed in the chosen interval, while the dyadically lifted
order is preserved. Maintaining that lift changes the comparison interval;
it is not a strict rank in the original bounded ordinary coordinate system.

These formulas explain exactly where a guide comparison needs an additional
closure argument. They do not supply such an argument.

## 4. A separate cut can be followed by arbitrarily long ordinary paths

### The two initial returns

Take H divisible by 54, so b=2^H is 1 modulo 81. Choose positive odd
integers a,c satisfying

    a=53 mod81,       c=14 mod81.                         (6)

For b sufficiently large compared with a,c, the two ordinary sources

    Z_A = 32(b+a)/9 - 3,
    Z_C = 32(b-2c)/9 - 3                                 (7)

are in J'. Both are odd multiples of nine by (6). The first is a literal
R=W(3,1), hence q=2,s=3; the second is a literal V=W(3,2), hence
q=2,s=4. Their normalized bulk paths are exactly

    Y_A=32(b+a)/9
       -> 16(b+a)/3 -> 4b+4a -> 3b+3a,                   (8)

    Y_C=32(b-2c)/9
       -> 16(b-2c)/3 -> 4b-8c -> 6b-12c
       -> 9b/2-9c.                                      (9)

All intermediate values are ordinary integers. For large b, the bulk words
are UDD and UDUD respectively. At the third bulk step the guides are on
opposite sides of 4b. The first guide exhausts its dyadic clock there and
becomes the odd boundary point 3b+3a. The second is still even and ends one
step later at the odd boundary point 9b/2-9c.

### Prescribing any finite number of continuations

In Z coordinates the P and R return maps are

    P(Z)=9(Z+1)/8,       R(Z)=27(Z+3)/32.                 (10)

Their exact admissible odd source residues are 7 modulo 16 and 29 modulo
64 respectively. Starting with a coarse value beta=3 or beta=9/2, choose
P when beta<4 and R when beta>4, and update beta by the corresponding
homogeneous multiplier 9/8 or 27/32. The value 4 never occurs: these beta
values are positive powers of three divided by powers of two. Every updated
beta is strictly between 3 and 9/2. Hence either starting value provides
an infinite coarse P/R itinerary whose every finite prefix has strict
interior endpoint guards after its first step.

For a finite word w in P,R there is an odd source residue r_w modulo
2^(E_w+1), where E_w is the sum of its row denominator exponents, which
realizes every requested q,s and gives an odd endpoint. One direct recursion
starts with terminal residue 1 modulo 2 and works backwards. For a row
(A Z+B)/2^d replace modulus m by m*2^d and residue r by

    (2^d r-B) A^(-1) modulo m*2^d.                       (11)

The inverses exist because A is odd. This is a finite-word ordinary residue
condition, not a claim that its infinite inverse limit is a positive integer.

Fix M. Let w_A,w_C be the first M coarse letters from 3 and 9/2,
with residues r_A modulo m_A and r_C modulo m_C from (11). In addition
to (6), impose

    3a = r_A mod m_A,
    -9c = r_C mod m_C.                                   (12)

The Chinese remainder theorem solves these conditions independently, since
81 is coprime to each power-of-two modulus. We can take positive a,c and
increase c by multiples of 81 m_C at will. Now take H sufficiently large,
still divisible by 54, with 2^H divisible by m_A and 2^(H-1) divisible
by m_C. The two actual boundary points after (8),(9) have precisely the
residues in (12). Every required division and odd-endpoint condition follows.

All real endpoint and first-return guards follow for sufficiently large H
from the strict coarse margins. The initial outer endpoint is just above
3b and the initial inner endpoint just below 9b/2, with the correct signs.
The subsequent finite endpoint perturbations are bounded while their margins
grow proportionally to b. The guarded converse of L2915 supplies literal
ordinary W paths. The executable test also checks every physical odd step
directly, including the absence of an earlier hole.

### Distinctness can be retained

These paths can be chosen internally distinct and mutually disjoint,
including their inserted reset vertices. In each path all coarse homogeneous
vertices have the form constant*3^j/2^e. Different bulk times cannot have
equal leading values; a reset and its source have the same leading value
but distinct constant terms. For the cross-path comparisons, choose c large
enough that every inner affine perturbation is negative throughout the
selected finite prefix. All outer perturbations are positive. Equal leading
values across the paths then have different constant terms. Among the
finitely many remaining unequal leading values, taking H still larger
prevents equality. Increasing H through multiples of 54 preserves every
congruence condition. Thus no coalescence is hidden in the construction.

This proves: for every M there are two disjoint, positive, ordinary W paths
with the separate-cut and clock-exhaustion event (8),(9), each followed by M
more full legal returns. Neither path is claimed to close. The construction
does not refute a bound depending on H, a rank using the entire closed source,
or a different language argument.

## 5. Guard defect and controls

For the larger graph that omits the D-count guard, put
s0=v2((Z-1)/2^q+1), let s be the actual bulk length to the first odd
endpoint, and d its D count. Conservation of powers of two gives

    s0-s=d-q.

This defect has both signs even with integral boundary endpoints:

    H7: 405 -> 408 -> 612 -> 459,
        q=2, s0=1, s=2, d=1, defect=-1;

    H10:3519 -> 3520 -> 5280 -> 3960 -> 5940 -> 4455,
        q=1, s0=5, s=4, d=2, defect=+1.

Neither segment is a literal W return with those displayed endpoints.

The negative-gap recurrence still contains 8 -> 12 -> 9 -> 8, the
3x-1 sign control already retained in L2915. No strict decrease of that
recurrence is claimed. The new formulas use the actual positive 3x+1 carry
2^q-1 and the homogeneous multiplier three. They assert no exclusion for
3x-1 or 5x+1, whose known ordinary cycles remain untouched. Positivity and
ordinary integrality enter the construction explicitly through positive
a,c,b and the simultaneous integer residue conditions; no rational or
2-adic cycle is substituted for a positive integer orbit.

## Exact remaining link

The [retained evidence](evidence/_index.md) reconstructs all the
specified witnesses directly, including the M=100 pair. The
infinite construction is the congruence and strict-margin argument
above; no finite census is promoted to that quantifier.

Finite clock exhaustion and an isolated cut event carry less
information than closure. A repair must use how all actual guides
are regenerated around the same finite primitive source. Literal
first-return guards, integrality and arbitrarily long continuation
do not supply that relation. An invariant on the full cyclic family
of resets could bound complete q-decorated contexts or force a
collision, but no such invariant is proved. It must permit the
constructed finite paths. The popcount identity and exact event
formulas are constraints for that tool, not the missing strictness.

The bounded post-cut assertion is false. The closed-source language
bound remains open. The unrestricted
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|descent state
graph]] supplies a separate whole-target representation, with its
own scale labels and reset-anchored spacing; it does not close the
W-language gap asserted here.
