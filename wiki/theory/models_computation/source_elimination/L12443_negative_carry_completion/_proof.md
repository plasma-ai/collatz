---
name: theory/models_computation/source_elimination/L12443_negative_carry_completion/_proof
title: "Deterministic completion under negative-carry confinement: argument"
desc: "Closed walks with positive exponent difference and negative carry contract; an exact finite-region certificate gives a long-clock ordinary completion."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T22:55:00Z
---

# Deterministic completion under negative-carry confinement: argument

***

For d>=1,c<0, with base bit b, the native relation updates are

    c even, b=0: (d,c/2),
    c even, b=1: (d,(3c+1-3^d)/2),
    c odd, b=0:  (d+1,(3c+1)/2),
    c odd, b=1:  (d-1,(c-3^(d-1))/2).

Only transitions with positive new exponent remain in the graph. These
follow by applying the actual parity letters to Y=3^d X+c, without
exchanging physical labels. The packet source prefix and price used below
come from [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's packet construction]].

## Every closed path at negative carry contracts

Keep the physical labels fixed while

    Y_t=3^(d_t) X_t+c_t,   d_t>=1, c_t<0.

The exact transitions are those in the formulas above; no exchange of tracks
occurs before d reaches zero. Negative c stays negative as long as d>0.

**Claim.** Every nonempty closed walk in these states has common homogeneous
multiplier 3^a/2^l<1. This is a statement about the whole infinite state graph,
not a bounded search result.

Suppose the walk starts at d_0=D and returns after l letters. The two physical
words have the same odd count a, since their exponent difference returns to D.
If 3^a>2^l, their unique real fixed points under repetition are negative.
Let x_k and y_k denote the zero-based clock of the kth odd letter on the two
infinite repeated words. Their absolute values at the beginning of a period
are

    U=sum_(k>=1) 2^(x_k)/3^k,
    V=sum_(k>=1) 2^(y_k)/3^k.

These converge because the multiplier per period is greater than one. This
identity follows by summing the odd affine constants, or by a geometric sum
of one period's constant divided by 3^a.

At every prefix, a_X<=a_Y+D-1. By the time X has made its (k+D)th odd step,
Y has made at least k+1 odd steps. In particular y_k<x_(k+D). Consequently

    3^D U
      =sum_(h=1)^D 3^(D-h)2^(x_h)
         +sum_(k>=1) 2^(x_(k+D))/3^k
      > V.

The real fixed points also obey Y=3^D X+c_0, since the pair relation is
preserved by the closed walk. With X=-U,Y=-V this gives
c_0=3^D U-V>0, a contradiction. Equality 3^a=2^l is impossible for l>0.
Thus every such closed walk contracts. The same proof holds for every odd
multiplier m>=3 with the positive affine constant +1, replacing 3 by m.

In any finite subgraph, a long path decomposes into a bounded simple path and
simple cycles. There are finitely many of the latter, each with product less
than one. Hence all homogeneous products decay uniformly and exponentially
with path length. The additive constants also have a finite uniform bound,
by summing these suffix products. Therefore every positive ordinary pair
that remains in such a finite subgraph is eventually bounded. This last
conclusion is boundedness, not automatic termination or a claim about a
particular known region's coverage.

This repairs one missing deterministic implication: finite negative-carry
confinement supplies real descent without a fresh-bit hypothesis. It does not
prove that a prescribed pair remains confined.


## An explicit finite region and its original clocks

For the packet's fixed k=1 donor, put z=3^A. A=2 modulo 4, hence z=9 modulo
16. The source exit z-10 has four O letters and the donor exit 3z-1 has
EOEE. After these four common exit clocks, reverse the physical order once:

    X=(9z-1)/16           (the donor track),
    Y=(81z-745)/16        (the source track),
    Y=9X-46.

Consider S={(d,c):1<=d<=4,-82<=c<=-1}, with all native relation transitions
that remain in S. The certificate has 328 vertices. Its integer potentials
P and bounds K satisfy on every retained edge u -> v with base bit b:

    0<=P<=16,
    5b-3 <= P(v)-P(u),
    (3^b K(u)+b)/2 <= K(v).

The complete arrays and every edge check are retained in evidence/assets/certificates.json.
Their maxima are

    max K=71,  max_(d,c in S) (3^d K(d,c)+c)=242.

All ordinary integers 1 through 242 are replayed to 1, with maximum first
hitting clock 81. These are complete exact checks, not samples of the region.

Along a native path staying in S,

    max(X_t-K(s_t),0) <= (3^a/2^t) max(X_0-K(s_0),0).

The potential gives 5a-3t<=16. For t=25k this implies

    3^a/2^t <= 27*(27/32)^(5k) < 27*2^(-k),

since 2*27^5<32^5. Take k=2A+10 and L=50A+250. Since
X_0<3^(A+2)<2^(2A+4), the remaining excess after L letters is less than
1/2. X_t and K are integers, so X_L<=K(s_L) and 0<Y_L<=242.

**Conditional native completion.** If the actual pair stays in S for those
L letters after the first four, both tracks reach 1 within another 81 steps.
The original source reaches 1 by N+40+L+81, and Q=2 is then a strictly
cheaper canonical donor. Alternatively retain Q0=2^(A+1)<R: if tau_Y,tau_X
are the two actual final hitting clocks, their independent full clocks are

    source: N+40+L+tau_Y,
    donor:  A+5+L+tau_X,             0<=tau_X,tau_Y<=81.

The words need not have equal suffix clocks, equal odd counts or zero
homogeneous defect. The L hypothesis is literal and source-conditioned.
It is not known for a new astronomical packet member; no coverage is inferred
from the number of finite graph states.

**Positive calibration.** At A=6, the two exits are 719 and 2186. Their
relation stays in S, reaching (X,Y)=(1,2), (d,c)=(2,-7), at exit clock 34.
It then alternates with (X,Y)=(2,1), (d,c)=(1,-5). Thus the two exit orbits
never meet at a common clock, but reach 1 at separate clocks 24 and 35.
Restoring the original R=320 prefix OO and the donor Q=128 prefix O^7 gives

    T^37(319)=T^31(127)=1,  128<320.

The full cross-multiplied homogeneous term is nonzero and canceled exactly
by its constant; both words and both terms are in evidence/assets/certificates.json. This
is a repair of the finite affine-power obstruction by genuinely unequal
exit clocks. It is not a substitution of A=6 for the unchanged huge source.


## A Cantor set of affine exceptions and its deterministic completion

This construction tests whether the measure-one proof could be upgraded by
claiming only finitely or countably many exceptional inputs. That claim is
false, including on the packet's binary cylinder.

From (2,-46), choose one base-zero bit, obtaining (2,-23). At any state
(2,c), c<0, halve c with zero bits until it is odd. Choose either upward
mismatch (bit 0 to exponent 3) or downward mismatch (bit 1 to exponent 1).
Again use zero bits until c is odd; then choose the opposite mismatch to
return to exponent 2. Every word is finite, has exactly one base O letter,
and has length at least two. The reachable return carries are exactly

    -23,-19,-16,-14,-13,-8,-7,-5,-1.

The 18 explicit edge words are retained. Each infinite sequence of binary
choices therefore gives a native infinite pair history, with exponents
always in {1,2,3}, and with infinitely many parity mismatches. Different
choice sequences differ at a finite actual bit. The resulting injection
from binary sequences to the initial 2-adic X is continuous; finite-choice
prefixes require only finitely many actual letters. Its compact image is
a Cantor set. The affine relation never reaches (0,0); the physical values
never coincide at a common clock either, since such equality would prevent
all later mismatches.

All intermediate states lie within S. Thus every positive ordinary packet
realization of this set would be paid by the deterministic theorem in section
3, at independent clocks. No ordinary exponential realization of this
particular Cantor sublanguage has been established here. The point of the
construction is the exact size and mechanism of the exceptional 2-adic set,
and that finite confinement can handle any positive ordinary member without
mistaking its nonperiodic 2-adic members for positive integers.


## The actual confinement failure and a tested reanchoring repair

The sufficient region is not invariant on the actual packet source. The three
specified large fixtures j*, j*+2^256 and j*+2^1160 all leave it at peak clock
6, at (d,c)=(3,-109), after base bits 10 following the forced four letters.
For j=0 the first exit is at peak clock 7, d=0, normalized carry 7, after
base bits 011. These are exact unchanged-source residue checks.

Enlargement of a finite region supplies no confinement theorem.
The fixed-source selection gap remains even if a larger finite prefix fits.

A structurally different repair reanchors the actual relation at the first
return, replacing an equal-exponent relation by a positive exponent again.
At j=0, keep the physical donor/source order. At peak clock 7,
with full donor/source clocks A+8 and N+43,

    X=(81z+151)/128,  Y=(81z-745)/128=X-7.

Writing Y=3X-q is exact, but the new ordinary carry and its canonical entrance
are

    q=(81*3^A+599)/64,
    Q_carry=(q+1)*(2/3)=(27*3^A+221)/32.

Here q is odd and v3(q+1)=1, so Q_carry is the actual canonical rank, not
an unreduced price. Its head reaches q by one literal O. Nevertheless

    Q_carry > (27/32)*3^A
            > (27/32)*2^(3A/2)
            = (27/4)*2^N > R,

using N=3A/2-3. Thus using this newly positive ordinary carry as the cheaper
inductive donor fails the full original price on an actual packet member.
The reanchoring identity itself is valid. It replaces a constant carry by
one on the original exponential scale and does not prove further bounded
carry evolution. Keeping the old cheap donor leaves that evolution open.

The exact next input for this route is a source-conditioned confinement or
escape certificate that preserves a cheaper original entrance. Neither the
finite region, its enlargement, nor the tested reanchoring supplies it.


## Controls and remaining whole-C gaps

For 3x-1, bounded negative-carry graphs can have expanding cycles. Pair the
5-cycle point 5 with its next point 7 and start exponent 2. Its states are

    (2,-38) -> (2,-53) -> (1,-25) -> (2,-38),

with base word OOE and multiplier 9/8. The full 17-cycle gives the analogous
countercontrol with multiplier 3^7/2^11>1. The real-fixed-point contradiction
in the closed-walk argument uses the positive +1 constant and is inapplicable to these.

For 5x+1, the negative-carry cycle contraction argument remains valid, but
boundedness does not imply reaching 1. The complete cycles through 13 and 17
both have multiplier 5^3/2^7=125/128<1 and remain disjoint from 1. Their own
pair carries are replayed through the full cycles. This is why the finite-region argument
includes an actual complete ordinary replay of its small terminal range.

There is no bridge from every unpaid canonical original to the packet family.
Even within the packet there is no theorem that an ordinary parameter either
has a retained affine guard, stays in a certifiable finite region, or has a
cheaper native entrance after an unbounded carry excursion. The Haar theorem
does not decide that disjunction. None of these missing suppliers is called
a strictly weaker keystone.
