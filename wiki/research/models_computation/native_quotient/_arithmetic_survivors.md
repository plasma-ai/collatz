---
name: research/models_computation/native_quotient/_arithmetic_survivors
desc: "The three native survivor questions as signed maps and stopped multiplication, with exact implication directions and an open integer-intersection gap."
tags: []
sources: []
created: 2026-10-28T22:03:39Z
updated: 2026-10-28T22:03:39Z
---

# research/models_computation/native_quotient/_arithmetic_survivors

The three exclusions remain whole ordinary-positive questions, including
aperiodic words. Their coordinate identities and the uniform signed theorem
identify the missing arithmetic; they do not supply its exclusion.

## Native maps and the signed correspondence

For shortcut letters1=(3x+1)/2 and0=x/2 the exact block maps are:

| target | block | map | native source residue |
| --- | --- | --- | --- |
| GE_bin | 1101110 | (243x+287)/128 | 91 mod128 |
| GE_bin | 1110110 | (243x+251)/128 | 39 mod128 |
| GE_9_8 | 110 | (9x+5)/8 | 3 mod8 |
| GE_9_8 | 101 | (9x+7)/8 | 1 mod8 |
| GE_2187_2048 | 11110111000 | (2187x+2363)/2048 | 2031 mod2048 |
| GE_2187_2048 | 11110110100 | (2187x+2491)/2048 | 1647 mod2048 |

The full continuing-coordinate proofs are beside
[[theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_index|GE_bin]],
[[theory/models_computation/source_elimination/L10059_short_block_survivors/_index|GE_9_8]] and
[[theory/models_computation/source_elimination/L10060_long_block_survivors/_index|GE_2187_2048]].
A finite block alone need not land on its next entry lattice: u=4 in
x=2u-5 reads110 but lands on an even point. Both continuing directions,
with ordinary positivity, are needed for the infinite equivalences.

For coprime p>q>=2 let M(2qj+delta)=2pj+delta, delta in{-1,1}.
[[theory/models_computation/source_elimination/L10061_uniform_signed_band/_index|L10061 proves the all-class nearest-integer equivalence]]
and the ceiling conjugacy for1-q<=r<=-1. The specializations are:

| target | p,q | source coordinate | signed coordinate | invariant class | r |
| --- | --- | --- | --- | --- | ---: |
| GE_bin | 243,128 | x=36v+31 | sigma=230v+213 | 213 mod230 | -107 |
| GE_9_8 | 9,8 | x=2u-5 | sigma=2u+1 | 1 mod2 | -1 |
| GE_2187_2048 | 2187,2048 | x=128u-17 | sigma=278u+1 | 1 mod278 | -1 |

The ceiling carries q*u'-p*u are106/107,0/1 and0/1, respectively.
The permitted source coordinates modulo q are18/87,0/7 and0/221.
All offsets lie in the proved range. The assertion for arbitrary r is
false: p=9,q=8,r=0,u=9 gives induced10 rather than ceil(81/8)=11.

Let D_(p/q) mean that no eta>0 satisfies
||eta*(p/q)^n||<1/p for every n>=0. Then

    GE_9_8 <=> D_(9/8),
    D_(243/128) => GE_bin,
    D_(2187/2048) => GE_2187_2048.

The first is an equivalence because p-q=1 leaves one odd invariant
class. Fixed sigmas1 and-1 correspond to u=0,-1 and are excluded from
the positive source question. In the other two cases the target is a
single invariant class. No converse to either one-way implication is
proved. The signed map is odd, so choosing a positive rather than negative
unbounded signed orbit is not additional arithmetic information.

## The published open-problem interface

[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas--Mossinghoff's stopped approximate-multiplication problem]]
is defined in Section1, equation(1.1), of *Lower bounds for Z-numbers*,
Math. Comp.78(2009),1837--1851,
[doi:10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X).
The paragraph after its conjecture on printed page1838 explicitly poses
the family p=q+1, S={0,q-1}. Thus the q=8 member is exactly the short
native target; the q=3 member is the named4/3 problem. The other two
parameter choices instantiate the general stopped-map definition; the
paper does not separately name those large pairs.

The implication directions are

    Collatz => GE_bin <=> DM(243,128,{18,87}),
    Collatz => GE_9_8 <=> DM(9,8,{0,7}) <=> D_(9/8),
    Collatz => GE_2187_2048 <=> DM(2187,2048,{0,221}).

The full DM termination conjecture implies each particular case. No
implication is proved from one particular case to Collatz or between the
q=8 and q=3 instances. These targets are unresolved here; identifying the
published formulation is not a comprehensive literature-status survey.

One useful one-way bridge can be derived directly. Suppose p<2q and
eta>0 has fractional parts r_n={eta*(p/q)^n}<1/q for all n. With
integer parts g_n, the integer

    q*g_(n+1)-p*g_n=p*r_n-q*r_(n+1)

lies in(-1,2), hence is0 or1. After shifting to g_n>0, this is the
stopped ceiling map on{0,-p^(-1) mod q}. At(9,8) and(2187,2048)
these are exactly{0,7} and{0,221}. Their native coordinates are
positive on an infinite such orbit. Thus existence of such a Z-number
implies the corresponding positive block survivor; each GE exclusion
would imply nonexistence of those Z-numbers. No converse is asserted,
and this does not transfer the single GE_bin class to all signed classes.

## Integer intersection and the cycle obligation

For q=8 the two inverse ceiling branches on Z_2 are
I_0(v)=8v/9 and I_1(v)=(8v-1)/9. They have disjoint images modulo8.
At depth k there are2^k disjoint balls of radius8^(-k). The equal
Bernoulli mass and these coverings give Hausdorff dimension1/3 and
Haar measure zero. For completeness, a ball of radius8^(-k) meets
at most one level-k cylinder, of mass2^(-k); intermediate dyadic
radii change the bound only by a fixed factor. This proves the lower
dimension bound matching the upper covering bound.

The set contains the ordinary fixed integers0 and-1. Its intersection
with the positive integers is precisely the open GE_9_8 question.
Neither dimension nor zero Haar mass excludes a countable arithmetic
subset. A solenoid or entropy repair needs an additional
integer-intersection theorem; the cylinder computation does not give it.

All three languages strictly expand at block boundaries and so have
no positive periodic survivors. This does not address arbitrary Collatz
cycles. A closing word with t letters and o odd letters gives
x=kappa/(2^t-3^o); positivity requires2^t>3^o and native integrality
still must be proved impossible outside the trivial cycle. Directly,
with y=x+1 around any positive cycle,

    t*log2-o*log3=sum_(even cycle points x)log(1+1/(x+1))>0.

Odd letters multiply y by3/2; even letters multiply it by
(1+1/y)/2, proving the identity by multiplication around the cycle.
It supplies the necessary contraction condition, not the missing
native divisibility exclusion. The full3x-1 and5x+1 control cycles
remain represented in the decoder.
