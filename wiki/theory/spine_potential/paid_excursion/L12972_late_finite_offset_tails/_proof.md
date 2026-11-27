---
name: theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails/_proof
title: "L12972: Arbitrary finite offset tails after source digits"
desc: "Arbitrary finite offset tails after source digits."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12972: Arbitrary finite offset tails after source digits

***

Put W=x+1. A block of five odd steps and an even step sends W to
(243W+32)/64. Define, for0<=j<=r,

    W_j=32*(243^j*64^(r-j)-1)/179.

The finite congruences243=64 mod179 and64^89=1 mod179 make every W_j
integral. For j<r, W_j/32 is positive odd, and
64W_(j+1)=243W_j+32. Since W_0=m+1, these are exactly the first r
native five-block returns.

For r=89*2^h*s with s odd and h>=1,

    v_2(243^r-1)=h+2,   v_2(W_r)=h+7=L,
    V_r=W_r/2^L=(243^r-1)/(179*2^(h+2)).

Indeed v_2(243^2-1)=3. For a number congruent to1 mod4, odd powers
preserve the valuation of its difference from1 and each squaring adds1,
by factoring z^2-1=(z-1)(z+1). This proves the valuation formula.

Let A=243^(89*2^h), and on nonnegative integers define

    F_h(s)=(A^s-1)/(179*2^(h+2)).

These values are integral. Factoring A^min(u,v) from a difference and
using the same valuation formula gives, for u!=v,

    v_2(F_h(u)-F_h(v))=v_2(u-v).

Hence F_h induces a permutation modulo every2^q, with odd classes sent
to odd classes. This also gives a direct one-bit lifting algorithm.

The desired next run lengths prescribe one odd residue v modulo2^q on
V_r. To construct it, start with the last core modulo2 equal to1.
Moving backwards through the list, enlarge the modulus by2^(k_(i+1)+1),
multiply the residue by that power, subtract1, and multiply by the
inverse of3^k_i, with k_0=L. The recurrence

    V_(i+1)=(3^k_i*V_i+1)/2^(k_(i+1)+1)

then holds with every next core odd. Thus all valuations are exact.
The permutation gives the unique odd1<=s<2^q with F_h(s)=v mod2^q.
This proves all prescribed native tail steps, including the complete
last block.

For real admission, put t*=32/179 after the final block and pull back
through the prescribed tail by

    f_k(t)=(2/3)^k*(1+2t).

For k>=5 it maps(0,1/4) into itself. The offset immediately before the
zero is1+2t in(1,3/2); one odd step earlier it is less than1. Hence it
gives exactly the required strict forced real branch. The offset t_r
at the long block is less than t*, since L>=8. For0<=j<r set

    t_j=t*+(64/243)^(r-j)*(t_r-t*).

These values lie in(32/243,32/179) and satisfy the exact five-block
recurrence. Take Gamma=m+1+t_0. Every intermediate state and the
terminal endpoint therefore satisfy the strict offset constraint on
this unchanged original. Equivalently, Gamma lies strictly between
both endpoints of the full initial cylinder intersection.

All block lengths are at least5. Their coefficient multipliers
3^k/2^(k+1) exceed1, with the only decrease inside a block at its final
step. Thus every coefficient remains at least1. Finally,

    2^(6r-3) < m < 2^(6r-2),

so the original has6r-2 binary digits and the tail starts two steps
after its binary cutoff.

The explicit finite realization is not an infinite realization at a
fixed ordinary source. It gives no small source price. In particular,
for a fixed number of following five blocks, increasing h makes the
exhibited horizon6r+L+O(1), while log_2(m) is about6r and r>=89*2^h.
This does not contradict quadratic source separation.
