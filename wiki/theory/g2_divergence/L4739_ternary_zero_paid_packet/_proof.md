---
name: theory/g2_divergence/L4739_ternary_zero_paid_packet/_proof
title: "Proof and finite exhaustion for the zero-residue packet"
desc: "Affine word identities construct the positive source; a complete short-word enumeration excludes every tape-only supplier."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# Proof and finite exhaustion for the zero-residue packet

***

**Verification.** Author-recorded argument; no independent review.

Set

    tau = 111111101001100,
    V   = 011011000101101.

Their affine data are

    (o,T,c_tau) = (10,15,68137),
    (k,L,c_V)   = (8,15,74698),
    c_V-c_tau  = 6561 = 3^8.

Therefore the actual original n and the even companion 9n-1 meet after
the respective length-15 words tau and V. The parity-cylinder identity
proves this for every n realizing tau. The original cylinder is

    n = 18559 modulo 32768.

Every nonempty prefix price of tau exceeds one. There is NO strict
tape-only supplier: a paid word with k<=10 must have L<15, and deleting
leading even steps can only increase its price. Independent enumeration
of every one of the 16,383 words of lengths 1 through 14 starting with 1
checks all 2,057 price-eligible words; none passes the ternary congruence.
This is a complete finite proof of this clause, not a depth heuristic.

For h>=3 and 3^(h-2) dividing n, define the ordinary odd source

    m_h = 2^h n/3^(h-2)-1.

It has exactly h initial odd steps, since

    m_h+1=2^h(n/3^(h-2))

has binary valuation h. Those steps reach 9n-1. Then V reaches the
original endpoint. The COMPLETE relative price is

    (3^(8+h)/2^(15+h))/(3^10/2^15) = 3^(h-2)/2^h,

which is greater than one exactly when h>=6. In particular

    n = 1820799 + 2654208 t,
    m = 1438655 + 2097152 t = 64n/81-1,       t>=0,

have the literal words tau and 111111011011000101101, with full gain 81/64.
At t=0 they meet at 3281141, at times 15 and 21. The original and its
earlier prefix are not changed. Congruence n=0 modulo 81 makes the
formal zero residue killed at K=4, although no tape-only supplier exists.
The reverse search also excludes K=1,2,3 for this tape.


The no-supplier clause is a finite computation over a mathematically bounded
domain: with k<=10 and price greater than 3^10/2^15, the competing length is
less than 15. Delete leading even steps, which raises price. The retained
direct enumeration checks all 16,383 odd-starting words of lengths 1 through
14, of which 2,057 pass the price inequality. None passes the required
ternary congruence. Exact inverse enumeration separately verifies that the
first killed zero class for this particular tape is at excess four.

The evidence replays h=3 through 17 with four positive lifts each, all four
two-block GE extensions, and the complete three comparison histories. The
last histories contain no occurrence of tau during their retained entry and
GE segments. These finite tests do not assert an infinite positive GE source.

At a fixed n the parameter is bounded by h<=v_3(n)+2. At a later original
anchor z the full condition is 3^(h-2)/2^h>P_entry. The left side is at most
z^(1-log_3(2))/4, so the packet has no unlimited amplification at one source.
The research page explains the additional asymptotic premise for ruling out
cofinally late payment on a fixed divergent orbit.

For 3x-1 the source intercept changes to +1 at h=6. The positive signed
cycles remain valid. For native 5x+1 the same word prices have ratio 625/64,
but the source intercept is -1845064867/6103515625. The ternary divisibility
condition is not a quinary source construction. No control exclusion follows.
