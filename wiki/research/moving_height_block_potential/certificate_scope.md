---
name: research/moving_height_block_potential/certificate_scope
desc: |
  The exact validity domain of invariant-certificate floors, a two-slack counterexample, and an unbounded three-slack repair.
tags: []
sources: []
created: 2026-10-29T00:50:00Z
updated: 2026-10-29T00:50:00Z
---

# research/moving_height_block_potential/certificate_scope

***

The native signed-phase construction lies outside the domain of an
arbitrary-rearrangement certificate. The distinction below retains the
actual obstruction without extending it to source/carry-dependent
identities. Every proof and counterexample is author-recorded.

## Invariant certificates require an invariant validity domain

The following statement has an author-recorded proof: suppose U bounds sum g(r)B_r for every
multiset in an entire permutation orbit of B, or in an entire translation
orbit, and U is constant on that orbit. If g is nonnegative and has a value
at least one, then U>=1 whenever the nonnegative integer occupancy
vector B is nonzero. An allowed rearrangement can put an occupied class
on that support. For translation invariance the validity domain must
contain the entire translation orbit, not only translations staying in
one height interval.

For 3x+1 at H>=8, a self-noncontracting source is x=2^(H+1)-1.
Its first H odd valuations are one, reaching 2*3^H-1. The next endpoint
is (3^(H+1)-1)/2^v with v=v2(3^(H+1)-1), and 2^v<=4(H+1).
Indeed v=1 for odd H+1; for H+1=2^s u, u odd and s>=1,
factoring successive squares gives v=s+2. The inequality
(3/2)^n>=1+4n for n>=9 follows from its base n=9 and induction,
and yields B(x)>x. Thus a universal self-noncontraction majorant has
nonempty support at every such height.

The words "depends only on an invariant statistic" do not by themselves
supply validity on every rearrangement. The validity domain must contain
those rearrangements. The native tuples include original x, affine carry,
original interval, clock guards and previous survival. Arbitrarily moving
an endpoint need not preserve any of these constraints. Nor is every use
of Cauchy-Schwarz, a sieve, or Fourier coefficients an assertion of an
unrestricted invariant upper bound. Such an inequality can be embedded
inside a calculation retaining native phases or domain restrictions.

This domain-qualified floor does not close the native CRT/weighted route.
It does not obstruct the exact source/carry phase construction.

An additional interface distinction matters: a majorant for B(y)>=y need
not majorize B(y)>=x when y>=x. The native example 41 -> 161 -> 155 still
survives against 41 at the second boundary. A self-noncontraction test
is not itself a certificate for the original-source survivor set.

## Fourier sup cancellation is sufficient, not necessary

A native exact example is

    x=275: 275 -> 395 -> 283 -> 911 -> 325 -> 53.

Complete enumeration of height eight gives E_4(8)={275} and E_5(8)=empty.
For the odd residues modulo 256, identify r with y=256+r and take

    g(r)=1[B(y)>=min(275,y)].

This contains self-noncontracting endpoints, is the correct original-275
survival test on the admissible endpoints y>=275, and has g(69)=0 at
325. It has nonempty support, for example at y=511. The exact Fourier
pairing of this g with the single atom at 69 is zero. Every Fourier
coefficient of that atom has modulus one. Cancellation of the combined
phases proves the result without any cancellation in the endpoint sum
itself. The universal invariant majorant for arbitrary translations still
has floor one, consistently with the domain-qualified floor.

Consequently a bound on a supremum of individual Fourier magnitudes is a
possible sufficient template, not a necessary property of every
phase-sensitive proof. A large norm of the test alone refutes no phase method.
No comparison to a published mixing theorem is needed for this correction.
The small native example is a scope counterexample, not a high-height
convergence theorem.

## A false two-slack occupancy premise

Set Z_H=floor((H+1)(1-log_3 2)). The two-slack hypothesis H1 says that every odd class
with at most Z_H-2 zeros among its first m shortcut bits, m<=H-3,
contains a self-noncontracting block start of height H.

It is FALSE. An exact high-height witness is

    H=102, m=99, Z_H=38,
    r=195704651186000145443823650147,
    x_q=r+2^99 q,  q=8,...,15.

These are the eight integers of the class in that height interval. They
share the retained 99-bit prefix, with 63 ones and 36 zeros. All eight
have B(x_q)<x_q. Their endpoints, in increasing q order, are

    2674657548710892150867591043117
    4494848110294972794456396592855
    3318473265015738241740937747357
    3640381123168161287177611099477
    2641525987547056221742856301065
    4284196839473007378050957803717
    1727289261609536408807861683439
    462001177104173762711653547621.

The largest endpoint/source ratio is exactly

    4494848110294972794456396592855 /
    5900132352213032452178988074339 < 1.

The integer check 3^64 < 2^103 < 3^65 certifies Z_102=38 without a
floating logarithm. The complete prefix and valuation words are retained in the evidence assets; the checker independently recomputes all original carries and endpoints.

A smaller witness is H=40,m=37,Z=15,r=107897186395, with x_q=r+2^37 q
for q=8,...,15 and 13 prefix zeros. Its maximum endpoint/source ratio is
1165888961015/1344847767643. Its complete word certificate is retained in the evidence assets.

H1 would give a stronger certificate floor by its claimed support
inclusion. The counterexamples refute that support premise, not every
conditional consequence of it. In particular a universal threshold
2^47 at H=71 does not follow from H1. A finite check through H=20
cannot supply the missing universal support inclusion.

## A three-slack repair

The failed two-slack assertion has a credible repair, which can be proved
rather than extrapolated from another height panel:

**H3.** For H>=8, 1<=m<=H-3, every odd class whose first m shortcut
bits have at most Z_H-3 zeros contains a height-H integer y with B(y)>y.

This is an author-recorded proof with a finite exact covering lemma.

Put l=H-3. Extend the prescribed m bits by ones through l. The parity
bijection gives one class modulo 2^l. Its eight height-H members have

    n_q=T^l(y_q)=n_0+3^k q, q=0,...,7,
    k=l-z, z<=Z_H-3.

Here n_0 means the first member's transformed value. The positive carry
gives n_q>=3^k y_q/2^l. Since 3^(H+1-Z_H)>2^(H+1),

    3^k/2^l >= 3^(H-Z_H)/2^(H-3) > 16/3.

For an integer n, run four shortcut steps and then strip any remaining
powers of two. If u is the odd count of those four steps and D the total
number of shortcut divisions including this final strip, its homogeneous
multiplier is 3^u/2^D. The following finite lemma holds:

    For every b mod256 and every k mod64, among b+3^k q, q=0,...,7,
    at least one has u,D determined within eight parity bits,
    D<=7, and 3^u/2^D >=27/64.                         (cover)

It is checked exactly in the exact support checker: all 64*256 cases, using
3^64=1 mod256. A tail whose odd endpoint is not determined by those eight
bits is assigned lower bound zero. Thus no large valuation is truncated
into a good case. The minimum over the 16384 cases is 27/64, attained
for instance at k=8,b=234. This finite statement applies to arbitrary
large positive n in the stated classes because these short parity words
are fixed modulo 256.

For the chosen lift, the resulting endpoint is precisely the first odd
state after shortcut time H+1, hence the actual block endpoint. Its
positive carry yields

    B(y_q)/y_q >= (27/64)*(3^k/2^l) > 9/4 >1.

The selected trajectory cannot have absorbed at one earlier: that would
keep the later shortcut states in {1,2}, contradicting these lower
bounds. This completes H3 for every stated H and m.

The corresponding restricted certificate theorem follows at author scope.
Let g be a nonnegative 2^m-periodic majorant of 1[B(y)>=y] on the
height-H odd integers. The three-slack theorem forces g>=1 on every
class whose first m parities have z<=Z_H-3 zeros. For a certificate U
constant and valid on the entire permutation orbit of its occupancy vector,
if |Y|<=2^(2Z_H-7), then U>=|Y|/2; if additionally m>=2Z_H-5, then
U>=|Y|. For completeness, S has cardinality
sum_(z<=Z_H-3) binom(m-1,z) out of 2^(m-1) odd classes. If
m<=2Z_H-5 this is at least half the classes, so the largest |S|
occupancies sum to at least |Y|/2. If m>=2Z_H-5, then
|S|>=sum_(z<=Z_H-3) binom(2Z_H-6,z)>=2^(2Z_H-7)>=|Y|.
Placing the nonzero occupancies in S then pays all of Y. Universal
validity on every such permutation, not invariance of a statistic alone,
is the required hypothesis. At H=71 the uniform count threshold is 2^45.

This repairs the quantitative theorem for its actual class of
certificates. It does not enlarge that class to native phase-sensitive
certificates and does not decide D16, NW32, CORE2 or C.

**Verification and scope.** The
[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/_index|shared exact checker]]
replays both eight-source counterexamples, the entire finite covering
lemma and the source-relative example at 275. The three-slack theorem
uses the written finite-to-unbounded reduction, not a height panel.
The hypothetical certificate is valid on all permutations of its
occupancy vector or all translations stated in its domain. Native
source, carry, original-threshold and clock constraints need not survive
those operations. None of these observations proves a lower bound
against all native phase-sensitive certificates.

The surviving repair is the
[[research/moving_height_block_potential/native_phase|exact signed interval and CRT construction]],
whose uniform aggregate phase bound remains open. No imported mixing
result or comparison with a literature decay rate is used here.
