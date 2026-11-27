---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/packets
title: Precision packets and paid resets
desc: Signed-cycle plateaus refute scale-free local matching; exact paid resets have a source-height limit and no universal acceptance theorem.
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:12:00Z
---

# Precision packets and paid resets

***

## Long actual prefixes


For h>=1 and odd u>=1 put

    n=2^(3h+1)u-5,  y=2n+9,  s0=1.

The first 2h original odd exponents are (1,2)^h. On those clocks the
companion exponents are all one. Write p_j=q_j+2^(-s_j). Then

    p_(2k)=5, p_(2k+1)=7, s_j=1+floor(j/2),
    1<=q_j<7, d_x(L_(2k))=2, d_x(L_(2k+1))=1.

These follow directly from p'=(3p-1)/2^a on e=1 and the actual
integer identities

    x_(2k)+5=2^(3(h-k)+1)*9^k*u,
    x_(2k+1)+7=3*2^(3(h-k))*9^k*u.

The companion's initial depth is 3h+2. The endpoint is
x_(2h)=2*9^h*u-5, s_(2h)=h+1. Thus a run comparison with a constant
depending only on the normalized carry bound, and a uniformly nearby
original odd clock, is false. For any proposed K, choose 2h>K and
3h+2>K+2; the first K original clocks have depth at most two.
This does not refute H2 transfer for an infinite bounded actual pair.

For u=9v, v odd, the prefix is already fully paid at the initial anchor:

    m=2^(3h+4)v-1,   (two odd steps of exponent one) m -> y,
    Q=9/4>2,  Q/2=9/8.

Here n=1 mod 3 and n=3 mod 8, so the simplest minimum-source head
conditions do not dispose of the family. The assertion that the same
bound |q|<=7 continues indefinitely is false: with h=4,v=1 it first
fails at aligned clock 36, x=1201,y=19,s=-6,q=15. With h=8,v=1 it
fails at clock 27 with q=-140307/16384. The h=1,2 members instead
have normalized mergers at clocks 8,9. Every tested member continues
to 1; a source-dependent larger bound on an infinite divergent pair
is neither supplied nor refuted.

This construction uses the signed 3x-1 cycle 5,7 as a *finite shadow*
of a positive 3x+1 source. It does not treat that signed cycle as a
counterexample to the positive conjecture. It exposes the exact
precision debt: v2(n+5)=3h+1 pays 2h aligned steps, after which the
integer shadow cannot continue with the same exponent-one/exponent-two
cycle because v2(x_(2h)+5)=1.


## Priced reset and its limitation

[[theory/g2_divergence/L4728_signed_cycle_packet/_index|L4728 proves the exact common-tail rewrite with gain 2^h]]
and its source-height obstruction at late original anchors. The same
rewrite cannot be iterated immediately because the new m has
v2(m+5)=2. These are restrictions on this construction alone.

## A larger paid reset bank


At the packet endpoint x=2*9^h*u-5, each integer 0<=s<h gives

    y_s=2^s(x+5)-1,
    m_s=2^(2h+s+1)u-1,
    2h exponent-one steps m_s -> y_s,
    Q/(2^s P)=2^(h-s)>1.

This varies the companion while retaining the one original source.
The portable evidence tested all these s for h=2,4,8 and
u=1,3,5,7,9,11,13,15,57: 126 actual candidates on 27 source
histories. Ten histories have a normalized merge within 64 further
aligned odd steps. Seventeen have no such hit within that horizon;
that is a finite negative, not an all-length exclusion. For example
h=2,u=1 gives original123, endpoint157, and neither s=0 nor s=1
hits within the horizon. The source 7291 gives both s=0 and s=1
mergers, with gains4 and 2. The next ordinary-realization input is
acceptance beyond the explicitly certified exit phases, not binary
or ternary phase availability for the tails in this bank.

This bank has the same late-anchor height limitation as the rewrite theorem.
It is a tested head reduction mechanism. It cannot be promoted to the
cofinal H2 supplier without a different source-dependent operation
that survives the height bound and the failed immediate composition.


## Evidence and standing

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence/_index|portable exact evidence]] keeps the
fixed source domains, complete continuations and finite merge horizons.
All statements have author standing. No divergent ordinary source or
general acceptance theorem follows from these checks.
