---
name: theory/spine_potential/paid_excursion/L11404_native_small_relation_propagation/_proof
title: "L11404: Proof"
desc: "A positive infinite binary source has no zero state relation with both coefficient-sign sums below its denominator."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11404: Proof

***

Suppose one infinite positive integer
native source has sum_j c_j Z_j=0 and delta(c)<q. Then c=0.

Indeed qS_(i+1)=pS_i+d R_i, with R_i=sum_j c_j e_(i+j).
If S_i=0, then q divides dR_i and hence R_i, since gcd(d,q)=1.
But -q<R_i<q by binary digits and delta(c)<q. Thus R_i=0
and S_(i+1)=0. Induction gives R_i=0 for every i>=0.
If c!=0, its highest nonzero coefficient determines each next binary
digit from a fixed finite tuple of preceding digits. A repeated tuple
then forces eventual periodicity, as excluded by the following direct argument.

The last contradiction can also be checked directly: for a periodic
tail of length h the affine iterate is q^h Z_(n+h)=p^h Z_n+A,
A>=0. With D=p^h-q^h, the positive integer D Z_n+A is
multiplied by p^h/q^h at each period. Coprimality would make it
divisible by every q^(kh), impossible.

**Native kernel consequence, proved.** If q^3>p^2, then at every
sufficiently large M on an infinite native source,

    c in ker_Z A_(M,2M), c!=0  ==>  delta(c)>=q.         (IR)

For delta(c)<=q-1, its weighted norm is at most
2(q-1)rho^(2M-1). At the unchanged original, the kernel source-price lemma forces
S_0=0 once

    M log(q^3/p^2)
       >= log(2(q-1)(Z_0+1)/rho).

Propagation then gives the contradiction. The threshold retains that
one Z_0; shifting to Z_1 makes the same statement with that fixed cost.

This is not a uniform upper height estimate. It is a
necessary arithmetic condition on the actual sufficiently long windows.
It excludes cheap four-term antiperiodic kernel vectors; the filtered construction of L11402 still satisfies it.
