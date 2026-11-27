---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/quadratic_moments
title: "Selected quadratic moments and the missing direction"
desc: "Exact closure, positive-cone counterexamples and the unresolved primitive source direction."
tags: []
sources: []
created: "2026-10-29T01:20:00Z"
updated: "2026-10-29T01:20:00Z"
---

# Selected quadratic moments and the missing direction

***

All statements here have author standing. Put r=p/q, R=p-q and w=y+1, s=1-e for the positive binary chart q*y_next=p*y+R*e.

For the selected construction it suffices to hold the two moments constant
at shifts0,...,L-1, imposing2(L-1) difference rows on T+1 coordinates.
The resulting homogeneous values are defined at0,...,L and have L
transitions; no extra endpoint constraint is needed.
Writing z_i=w_i^2 and u_i=w_i*s_i gives the useful exact identity

    f_i=(p+q)z_i-2p*u_i+R*s_i=(q^2/R)(z_(i+1)-z_i).

For an ordinary positive chart, w_i=y_i+1>1, so f_i>0. Also
f_i<=(p+q)w_i^2 and w_i<=w_0*r^i. Thus the stated conductor and full
source bill are correct. None of these statements says that a signed
kernel vector has a nonzero f-value.

The merged constraint using v_i=2p*w_i*s_i-R*s_i would need only L-1
difference rows. It preserves the same quadratic homogeneous identity,
but discards the separate bounded binary stream. Its better generic box
exponent is not a nonvanishing theorem. The following control also covers
that merger.

**Proved control.** Start the actual infinite ceiling sequence
y_(i+1)=ceil(p*y_i/q) at y_0=1, at each of the SAME three ratios.
Put w=y+1, a_i=q*y_(i+1)-p*y_i in[0,q-1], and d_i=R-a_i. Then

    q*w_(i+1)=p*w_i-d_i,
    F_i=(p^2-q^2)w_i^2-2p*w_i*d_i+d_i^2
       =q^2(w_(i+1)^2-w_i^2)>0.

Hold the weighted moments of d,wd,d^2 constant for shifts0,...,L-1.
Then F(gamma) propagates by q^2 F_next=p^2 F, and q^(2L) divides F_0.
There are3(L-1) constraint rows. Only the wd group has a growing height;
the other two groups have bounds depending on p,q alone. With
K=(q-1)/R, D=max(R,q-1-R), and C=p^2-q^2+2pD+D^2, the full bound is

    |F_0| <= C*(w_0+K)^2*sum |gamma_i|r^(2i).

The same box argument, with L=floor(alpha*T), now gives some nonzero
gamma of height exponent

    [alpha(1+alpha)/(1-3alpha)]log r+epsilon.

At alpha=1/6, the conductor-minus-price margins are positive:
0.4117765954 for9/8,0.0859911594 for243/128,2.3846684129 for2187/2048.
The positive source exists for every time. Therefore every sufficiently
cheap row obtained by this argument has F_0=0. Generic pigeonhole plus
growth plus the doubled conductor cannot force nonvanishing. This is an
infinite fixed-source control, not a finite inference of divergence for
a five-map orbit. A theorem that uses the two binary streams more strongly
is not refuted.

**Stronger two-group control.** A constant sum of d was unnecessary.
Holding only sums of wd and d^2 constant already gives the same identity.
There is one bounded stream and one growing stream, exactly as in the
binary construction. Thus the two-group box exponent at alpha1/4 applies to
this full-digit control with NO extra group. The positive margin is
equivalent to the exact integer inequality q^25>p^21, verified at all
three ratios. Binary specialization merely gives F=R*N, a constant
content factor. The doubled-conductor exponent gain is therefore not
itself a use of the binary alphabet. At T32,L8, all three exact
two-group tests have constraint rank14, kernel rank19,18 strictly cheap
zero-value basis rows and one nonzero row, with image q^(2L)Z.

The retained finite tests have the following scope:

- Nine binary prefixes, L=3,5,8 and T=4L at each ratio, have complete
  guarded ordinary realizers, including every ordinary parity, bank and
  coset. Their sources change between tests. They all have selected rank
  2(L-1), kernel dimension2L+3 and f-image exactly q^(2L)Z. Every tested
  weighted LLL row has nonzero value and pays its large original source.
- Six fixed-source ceiling tests, L=4,8 and T=6L, verify the generalized
  identity and source bill. At T48,L8, every ratio has rank28 kernel,
  27 strictly affordable zero-value basis rows and one nonzero basis row.
  The scalar image is exactly q^(2L)Z. Thus even many cheap independent
  vectors and the full allowed scalar image do not pay the final direction.
- Three U_(3/2),1 binary tests retain its fixed source. Its box exponent margin stays negative. All assertions are exact; LLL only
  supplies displayed vectors, never shortest-vector claims.
- The merged one-stream constraints were also replayed in seven first
  tests: the four binary ratios at L3 and the three same-ratio ceiling
  controls at L4. All retain the conductor and their full source prices.

**Exact directional gap.** Let Lambda be the saturated selected kernel,
and G>0 generate f(Lambda), when this image is nonzero. If pi is orthogonal
projection onto its real span, pi(f)/G is a nonzero primitive dual-lattice
vector. The conductor supplies q^(2L)|G. For every integer gamma in
Lambda, its pairing with this dual vector is f(gamma)/G in Z. Cheap
vectors can all lie in its annihilator. No lower bound for the norm of
this specific dual vector, no affordable escaping representative, and no
full-spanning theorem is supplied by the box count. The image being
exactly q^(2L)Z does not settle any of those quantities.

## Positive coefficients, primitive price and exact failures

The next repair chooses gamma_i>=0, not all zero. Since f_i>0, it would
give nonvanishing immediately. Its feasibility and its integer price are
separate obligations.

**False at the finite scope: every selected kernel has a positive ray.**
Already e alternating01 has s of period2. If L>=3, the shift2 ws
difference is strictly positive where s_i=1 and zero elsewhere. A
nonnegative kernel vector must vanish on those coordinates. The shift1
s difference then forces it to vanish on all the others. The same
argument applies to any periodic s with a one when the shifts cover its
period. Periodic words can instead be handled by the existing periodic
source argument; this failure alone does not end the repair.

**The immediate recurrence repair also fails at its finite scope.**
At T32,L8 the following guarded ordinary prefixes have no nonnegative
nonzero selected kernel vector and no current weak Pade jump:

    9/8:       1100000100110110000101001010100010000100
    243/128:   0000001010000010000111001111011010101000
    2187/2048:  0100011010101110110011001010100101010001

Each selected constraint matrix has rank14. Exact Farkas certificates in
evidence/assets/cones.json give integer combinations of its rows that
are strictly positive in EVERY column. A nonnegative kernel vector would
pair positively with that combination, a contradiction. These are
rationally checked certificates, not floating infeasibility statuses.
For F(X)=sum e_i X^i and every delta=0,...,10, the matrix of coefficients
[e_(k-j)] with delta+1<=k<=delta+11 and0<=j<=delta has full column rank.
Consequently no denominator with nonzero constant term gives
F=U/V mod X^(delta+12), deg U,deg V<=delta. The full40-symbol rational
linear complexity is20 in all three cases. Their minimal finite periods
are40,37,34. The GE word retains its native coset, complete ordinary replay and a strict separating certificate. Thus cone-or-this-weak-jump is false at this stated finite
scope, not proved false on a cofinal fixed-source family.

**Positive rays need their primitive denominators.** Exact positive rays
were found for7 of the9 guarded binary tests. Their weighted heights
range from about82.78 to2105.16 bits; these are witness heights, not
lower bounds for every ray. Primitive clearing of a rational feasible
point can be expensive. The same-ratio infinite control U_(9/8),1 has
exact positive rays at(T,L)=(24,4),(48,8), with primitive masses
113588516 and5164694413269188592218252936776 and weighted heights
about30.80 and112.88 bits. They pay the conductor and source bound.
Positive nonvanishing alone therefore does not make the price affordable.

A generic basic feasible ray has support at most2(L-1)+1 in the binary
case. Its integer coordinates can be obtained from minors, but Hadamard
still charges up to L-1 growing ws rows. The resulting generic logarithmic
bound is O(L*(T+L)log r+L log w_0+L log L), quadratic in T for fixed
aspect. It does not pay a conductor with logarithm2L log q. No all-prime
minor-content cancellation improving that estimate was proved.

The cone evidence checks25 cases:21 main tests, three guarded
period-two controls and the additional GE word. It retains exact primitive rays or exact strict
separating certificates for EVERY case. Floating optimization proposes
supports only; exact rational arithmetic verifies all outputs. No
uncertified LP outcome is used.

## Gluing the separating operator

The next attempted repair uses the Farkas certificate, rather than
discarding an infeasible cone. Such a certificate is a strict inequality

    A(S)s_i+B(S)(w_i*s_i)>0,
    A(1)=B(1)=0,  deg A,deg B<=L-1.

A constant-height, fixed operator could have been much stronger than
unrelated certificates at different scales. It still does not force a
periodic word from positivity and the binary alphabet alone.

**Proved explicit failure of that combinatorial implication.** Choose h
with r^h>2 and take

    A=0,  B=X^h+X^(h+1)-2.

If e has no adjacent ones, then at least one of s_(i+h),s_(i+h+1) is1.
The positive chart gives w_(i+h)>=1+r^h(w_i-1). Therefore, for

    w_i > (r^h-1)/(r^h-2),

one has w_(i+h)*s_(i+h)+w_(i+h+1)*s_(i+h+1)-2*w_i*s_i>0.
This is an exact fixed separator with coefficients1,1,-2. One may take
h=6,2,11 at the three ratios, so the selected lengths are L=8,4,13.

To avoid explaining this example by a long constant run or low word
complexity, concatenate all finite binary words and encode each0 as001
and each1 as010. The resulting infinite e has no adjacent ones, zero
runs of length at most3, and at least2^m distinct words of length3m.
It is not eventually periodic and has no linear upper bound on its
subword complexity. Starting a positive rational chart above the displayed
threshold gives the SAME fixed separator at every time. Its integrality
fails; the example is explicitly not an infinite ordinary orbit.

Every finite prefix separately has a fully guarded positive ordinary
realizer. The first tests use T=4L at all three ratios and replay those
realizers, along with256 steps of the rational control. The latter starts
at y_0=39,3,19 respectively and is already nonintegral at time1. Thus the
precise missing input in any stronger separator repair is the unchanged
integer source, not an unsupported claim that the labels must become
periodic. Source-paid long constant blocks and a linear complexity
lower bound do not by themselves remove this labelled example.

## A normalized equality would exclude growth

This is a different, still-live conditional route; a strict separator
from the separating-operator example is not such an equality.

Suppose f vanishes on the ENTIRE rational selected kernel. Row-space
duality then gives polynomials a,b of degree at most L-2 with

    (q^2/R) Delta z = a(S)Delta s+b(S)Delta(ws)

on the T+1 window positions. Since

    2pR*Delta(ws)=(p^2-q^2 S)Delta z+R^2 Delta s,

this becomes C(S)Delta z=D(S)Delta s, where

    C(X)=1-b(X)(p^2-q^2 X)/(2p q^2),
    D(X)=(2pR*a(X)+R^2*b(X))/(2p q^2),
    C(r^2)=1, deg C<=L-1, deg D<=L-2.

The row-span conversion is exact; its residual identity is replayed on the guarded traces. It
retains rational coefficients; their denominators and primitive content
are not normalized away.

**Proved conditional exclusion for a fixed equality.** Along an infinite
positive chart, y_i/r^i converges to a positive number eta in[y_0,y_0+1].
Thus Delta(w_i^2)/r^(2i) tends to(r^2-1)eta^2>0, whereas Delta s is
bounded. If one fixed pair C,D with C(r^2)=1 held on an eventual tail,
dividing the equality by r^(2i) would give a positive limit on the left
and zero on the right. Contradiction.

**Open exact failure points.** The box supplies vanishing on some short
vectors, not on the entire kernel; the ceiling controls exhibit this
distinction sharply. Even if whole-kernel vanishing were supplied at
selected scales, the identities here mix two sequences, Delta z and
Delta s, and have growing degrees and unpaid coefficients. The earlier
scalar Pade gluing theorem cannot simply be applied to this mixed
identity. Neither a paid spanning/escape estimate nor a compatible fixed
normalized equality has been constructed. Both inputs are unknown, not
refuted by the real separator example.


The [[theory/models_computation/growing_burst_arithmetic/L8218_ceiling_moment_control/_index|ceiling theorem]] formalizes the generic counting control. The missing useful quadratic source direction is unknown, and no transfer to the full native Gamma direction is asserted.

## Actual affine controls

The exact evidence replays the positive 3x-1 cycles through5,7,17, with
original banks-5,-7,-2363, and the 5x+1 cycles through1,13, with banks7,39.
At a complete cycle normalize w=n/n_0=1 and s=1, and set R=p-q using
that cycle's actual p and q. Its quadratic value is(p+q)-2p+R=0.
The binary3x+1 argument uses the native positive carry and w=y+1>1;
the controls lack its strict growth. The two five-map cycle ratios are
25/32 and125/128. No finite five-map trace establishes divergence.
