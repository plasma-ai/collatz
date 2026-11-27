---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/hankel_price
title: "Hankel normalization and the unpaid weighted price"
desc: "Unbounded normal indices supply integer certificates; weighted source payment isolates the remaining denominator and coefficient estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# Hankel normalization and the unpaid weighted price

***

The target remains the original-source price S for L529. This construction
attacks its three necessary binary block instances at
(p,q,r)=(9,8,0),(2187,2048,0),(243,128,106). Excluding all three would
still leave general changing odd cores unpaid. All results here have
author standing; no asymptotic upper estimate is proved.

## Argument and the exact gap

On a hypothetical positive infinite native source, put

    qv_(s+1)=pv_s+r+e_s, e_s in {0,1},
    Z_s=(p-q)v_s+r, beta=q/p, rho=p/q.

The [[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|literal block dictionaries]]
and the GE normalization on the [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|rational-block page]]
retain the initial source, actual multiplier and next-block guards.
Every translated estimate uses this same Z_0.

1. [[theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_index|Positive integer admission implies aperiodicity]].
2. [[theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices/_index|Unbounded leading Hankel normal indices]] then provide full-rank
   banks at unbounded h. They also give positive normalization for the
   delayed degree-3n/order-4n polynomial system at unbounded n=h+1.
3. Construct an integer matrix B and a positive integer C with
   A_(h,K) B=C I_h, where
   A_(h,K)=(e_(i+j+1))_(i<h,j<K) and K>=h. Rational rank supplies
   a clearing factor but says nothing about its price.
4. [[theory/spine_potential/paid_excursion/L11396_weighted_hankel_source_price/_index|The weighted source consumer]] pays the actual target and delay.
   With the cost below it forces a necessary lower bound at the original.
5. **[GAP JW]** [[theory/spine_potential/paid_excursion/L11399_native_weighted_hankel_lifting/_index|A subcritical upper price]] on these actual nonrepeating banks would
   contradict the consumer. The denominator and coefficient estimate is
   unknown. No strict weakness relative to L529 is asserted.

The complete integer price is

    V=sum_(j<K) beta^(K-1-j) sum_(i<h)|B_ji|,
    Lambda=max(C,V),
    tau=min{a>=1:beta^a V<C}.

At t=K+tau choose y_i=e_(t+i), b=-B y. The window relation gives
q^h dividing S=C Z_t+sum_j b_j Z_(j+1). Its weighted earlier mass is
less than C, so S is positive. Keeping the full endpoint t+h and the
original envelope yields

    Lambda > q^h beta^K/[2rho(Z_0+1)].                    (WH)

Thus an upper construction with
h log q-K log rho-log Lambda tending to positive infinity would exclude
the source. The constant Z_0+1 cannot change with h. At K=2h the allowable
exponential factor is q^3/p^2.

For comparison, G=C+sum|B_ji| and the conservative delay
ceil(log(4G/C)/log rho) give G>q^h beta^K/[5rho(Z_0+1)]. A squared
cost G^2/C is unnecessary. The improvement follows by evaluating the
actual state sum, rather than bounding every polynomial coefficient by G
before evaluation. It supplies a stronger consumer, not an upper price.

## Constructing and paying a finite bank

The retained algorithm computes row Hermite form of A^T with its
unimodular transform. It inverts the full-rank square lattice basis,
clears every rational denominator, and reconstructs an integer right
inverse. Exact LLL and nearest-plane reduction modulo the integer kernel
reduce coefficients. The equation AB=C I is checked after reduction.
No minimum-norm or optimality claim is made.

For a particular actual target y, solve A b=-C y instead. If R is the
nonzero square block in row Hermite form, the least possible C is the
common denominator of -(R^T)^(-1)y. This can be much smaller than the
all-target clearing factor. It introduces a target-dependent delay:
changing tau changes y, so one cannot choose an inexpensive target and
then delay it for free.

Without dominance, the same S is integral and divisible by q^h, and

    |S|<(Z_0+1)rho^(K+tau)(C+W),
    W=sum_j |b_j| beta^(K+tau-j-1).

An actual-target upper supplier must pay (C+W)rho^tau and prove S!=0.
Minimal C alone supplies neither. Negative S still permits the
absolute-value comparison; zero S does not. The source-zero controls in
[[theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_index|the polynomial consumer]]
remain relevant.

## Exact failures and repairs

The [[theory/spine_potential/paid_excursion/L11397_uniform_binary_target_price/_index|changed cyclic target]]
at h=512 has minimum C with 1576 bits and C>(512/81)^h. This defeats a
unit-constant uniform price over all fully admitted finite targets. Yet
an unchanged cyclic target has C=1 and cost 2. A bank's all-target
denominator is therefore neither dispensable nor the price of every
actual window. The counterexample changes the original as h changes;
it does not refute JW at one infinite source.

[[theory/spine_potential/paid_excursion/L11398_period_departure_width_barrier/_index|A first departure from a prefix period]]
produces a unimodular triangular bank and an inverse with
G<=2^(h+1)-1. Its required K=r+h is nevertheless too large on a
hypothetical positive source: the equal prefix forces

    q^h beta^K<q rho (Z_0+1)beta^h -> 0.

Even Lambda=1 would fail the needed margin. Sharpening that inverse's
norm cannot repair its width. The surviving construction must use
relations among nonrepeating windows rather than this long prefix match.
Complementary factors also pay the same source through
q^l dividing Z_i+Z_j+1; reflection is not a free reset.

Hadamard adjugate estimates of order exp((h/2)log h+O(log h)) do not
give the required exponential rate. This is an insufficient upper
estimate, not a lower bound on every possible reduced inverse.
Qualitative lattice saturation, many columns and generic random-matrix
behavior likewise do not establish the native upper price.

## First tests and controls

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact local entry point]]
regenerates all inputs without scratch files. It checks 3534 determinant
jump identities and 108 banks at h=1,2,3,4,6,8,12,16,24, K=h,2h.
The 244 covered polynomial certificates are checked again through their
exact state evaluations; another 244 certificates recompute the weighted
delay and verify WH. Every tape/parameter retains one 320-symbol original
across its tested dimensions. These are finite realizations.

The tapes are Thue--Morse, exact fractional bits of sqrt(2), a specified
six-bit feedback word, a specified high-bit recurrence and a late-one
control. The positive 3/2 tape instead comes from the genuine original 1.
The late-one bank fails rank at the tested dimensions, as required.
The direct-target tests cover 72 targets, with no zero evaluation in that
finite sample; this does not prove zero escape on an infinite source.
The cyclic, departure and complement controls retain their full inputs.

For h=24,K=48 at 9/8, the sqrt(2) bank has C=1,G=482,
Lambda=76.527... and weighted tau=37, so its complete endpoint is 109.
Its unchanged original was admitted for 320 symbols. No sampled price
or shortened delay is an asymptotic upper estimate.

At K=2h, q^3/p^2<1 for positive 3/2 and native five (25,8,12).
Lambda>=1 keeps those controls outside the proposed contradiction.
The native negative fixed controls fail positivity and aperiodicity.
For GE the literal initial block and next-boundary normalization are
checked; no phase or source change is suppressed.

The next mathematical input is a quantitative bound for the actual
nonrepeating-window lattice or its actual target relations. The deterministic
construction and first tests are retained; its fixed-source subsequence
version remains unrefuted. The general S price remains open even if the
three necessary languages could be excluded.

## Kernel source restrictions

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] gives a complete spanning-set consumer, explicit failures of uniform binary heights even with a fixed relation cutoff, and a quantitative unchanged-source restriction. Its upper spanning price remains open; these results do not alter the weighted inverse gap or the first-departure width barrier.
