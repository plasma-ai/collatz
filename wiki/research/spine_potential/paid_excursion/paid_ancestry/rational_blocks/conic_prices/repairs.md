---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/repairs
title: "Residual and positivity repairs"
desc: "Exact cascade boundaries, source-zero counterexamples and quotient controls explain why the positive native cone still needs its primitive upper price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Residual and positivity repairs

***

This page supplies the failed interfaces behind the
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|source-paid conic construction]].
All statements concern the actual recurrence
qZ_(i+1)=pZ_i+d e_i, d=p-q, with the same positive integer original.
For a finite integer c put R_i(c)=sum_j c_j e_(i+j),
S_i(c)=sum_j c_j Z_(i+j), phi(c)=c(p/q) and
delta(c)=max(sum_(c_j>0)c_j,-sum_(c_j<0)c_j).

## Residual composition loses an alphabet and a boundary

If c kills the first h digit rows and S_0(c)=0, its shifted residual
s_k=S_(h+k)(c) starts at zero and obeys

    q s_(k+1)=p s_k+d r_k, r_k=R_(h+k)(c).

The digits now lie in [-delta(c),delta(c)], not in {0,1}. A second
filter b killing h2 of these rows has a valid tail bound
delta(c)||b||_1 beta^h2; substituting the binary delta(b) drops the
alphabet charge. Its real growth constant has absolute value at
most delta(c), because it starts at zero.

A zero initial state does not force a bounded-digit recurrence to
vanish. Set v_0=0, r_0=q, v_1=1, and then
r_k=(-pv_k) modq, v_(k+1)=(pv_k+r_k)/q. The states s_k=dv_k
strictly increase and satisfy the residual recurrence with digits
in [0,q]. This is an exact control in all four dictionaries, not
a claim that every such residual is a convolution of a binary survivor.

There are also unavoidable bounded residuals. With D(x)=qx-p,

    S_i(DP)=d R_i(P),
    R_i(DP)=qR_(i+1)(P)-pR_i(P), phi(DP)=0.

If P kills h+1 rows, DP kills h rows and has S_0=0. For J=2h
there are at least h-2 such independent directions. Qualitative
nonperiodicity does not eliminate them. A retained exact fixture is
h=5,c=(-9,8), and a binary word beginning with six zeros, then 1,
then the deterministic irregular tape used in the evidence. It has
a fully replayed positive finite original; its shifted residual
states are the bounded binary values e_(h+k), while its residual
digits are nonzero and signed.

If b kills h2 rows of r, c*b kills rows h through h+h2-1.
Its earlier zeros are guaranteed only through h-J2 when b has
length J2, because

    R_i(c*b)=sum_j b_j R_(i+j)(c).

As many as J2-1 intervening boundary rows remain unpaid. Moreover
the evaluated shifted state is S_h(c*b), not S_0(c*b). Nine exact
second-filter basis products at (h2,J2)=(2,4),(3,6),(4,8) all lose
an earlier row. Requiring the entire prefix system fixes the
boundary: small repaired kernels are zero, while wider ones exist.
Multiplication still preserves the factor D and does not prove a
nonzero actual source sum. A repair must choose a different direction
and pay the whole contiguous interval.

## A non-coboundary direction can still have zero state sum

The proposed transfer
[[theory/spine_potential/paid_excursion/L11417_nonzero_rational_evaluation_transfer/_index|L11417]]
is refuted by Z_0=198535, h=3,J=6 and c=(-8,-24,-11,12,12,7), with
phi=-1/32768, S_0=0 and a strict slab bound. Its literal original
Collatz source is 397065. The retained binary word is 101011011;
its next required carry is 6 and is not silently admitted.

Complete source-evaluation kernels also find small body vectors in
seven of twelve retained positive-source fixtures. The input file
stores those twelve originals and h values, and replay reconstructs
every digit. A partial LLL basis or pair scan cannot establish body
emptiness. Fifteen further source-kernel scans construct non-coboundary
directions, but do not certify optimal height or an asymptotic rate.

Deeper carry is a valid conditional nonvanishing test:
[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|L11408]]
starts a virtual carry at zero and prices its first nonintegral
transition at the actual endpoint. Of72 retained actual-target lifts,
53 satisfy the dominance test and 53 have a nonzero next-row residue;
these sets differ. The next-row test rescues15 dominance failures.
Deeper carry certifies all72, including19 missed by the one-row test,
with at most16 extra transitions. None contradicts its paid source.
Nonvanishing has been checked for these vectors, not proved for
arbitrary future target choices at a useful price.

## Quotients retain two coordinates and their integral lifts

[[theory/spine_potential/paid_excursion/L11409_native_quotient_and_transport/_index|L11409]]
identifies the exact zero-evaluation sublattice
(qx-p)ker_Z A_(h+1,J-1). At a normal window its quotient has rank 2
with integral coordinates E=q^(J-1)phi and Y=S_0/q^h.
Complete Hermite image bases have actual integral preimages; a
rational image basis by itself is not a certificate. A change of
original by kq^(h+J-1) shears Y by d k E without changing the image
index. Thus an index-only estimate cannot recover source payment.

The adjacent-window index recurrence and Bezout correction preserve
all old rows, but cost C delta(c)+|a|delta(t). The scalar seeds
c=1 and c=x^j(qx-p) with e_j=1 preserve slopes which force,
respectively, the real or tail term to pay at least the nonzero
integer lower bound. Mixing quotient directions is not refuted;
no useful integral mixing price has been proved.

## Periodic alternatives and binary surjectivity have exact limits

[[theory/spine_potential/paid_excursion/L11410_arbitrary_width_residue_barrier/_index|L11410]]
applies to proper reduced rational periodic generating functions.
It does not apply unchanged to a rational function with a polynomial
transient, or to an unadmitted periodic continuation. Its residual
order obstruction holds at every finite width, but a global periodic
annihilator has a separate positive source evaluation.

[[theory/spine_potential/paid_excursion/L11411_positive_periodic_source_price/_index|L11411]]
pays that evaluation at the actual original. Eight periodic product
tests, D=39 or 1479 in the four dictionaries, retain every native
phase and terminal state. Four changed cyclic targets of periods
64,128,256,512 have an earlier positive relation x^(P+1)-x killing
2P-1 rows; their changed next digit remains. This does not reduce
the bad prescribed-target clearing or reopen the failed
prefix-departure right-inverse width construction.

[[theory/spine_potential/paid_excursion/L11412_source_paid_binary_surjectivity/_index|L11412]]
supplies clearing one when q^K>(Z_0+1)p^(2^(h-1)). The proof
uses binary injectivity modulo every prime and a finite
eventual-period comparison. Its guaranteed exponential width loses
the earlier weighted margin, and it gives no inverse norm. The
positive full-alphabet recurrence v_n=2w_n, w_(n+1)=ceil(9w_n/8),
has all-even digits and rank zero modulo 2, demonstrating the precise
alphabet dependency.

## A positive-difference cone needs a different factor

Filters (x-1)b with b>=0 have positive evaluation at increasing
native states. Thirty-five of 36 tested windows admit exact such
vectors. The other window, the square-root-two tape at h=16,J=32,
has the exact strict dual

    (128,163,288,268,272,380,291,476,
     308,399,286,319,310,292,193,121).

[[theory/spine_potential/paid_excursion/L11413_positive_difference_price_obstruction/_index|L11413]]
strengthens the finite obstruction with explicit monotone-score
words: any wider positive-difference vector also loses the price.
These moving words begin with h zeros, so c=1 is a different
positive relation. The result does not exclude all positive filters.

The native repair C+(qx-p)b proves its sign from C Z_0+d a_0.
[[theory/spine_potential/paid_excursion/L11415_finite_native_cone_existence/_index|Finite existence]]
and all first tests survive. The exact open link is the
[[theory/spine_potential/paid_excursion/L11416_native_primitive_conic_price/_index|primitive source and endpoint price]],
not further finite feasibility or another unrestricted optimum.
